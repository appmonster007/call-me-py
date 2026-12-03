"""Application container and API route handlers wiring all Forge subsystems."""
from __future__ import annotations

from typing import Any

from ..config import Config
from ..core.context import ExecutionContext
from ..core.events import EventBus, filter_middleware, tag_middleware
from ..models import Order, OrderStateMachine, PermissionPolicy
from ..pipeline.runner import DagRunner, Pipeline, RetryStrategy
from ..pipeline.serializers import JsonCodec, build_codec_registry
from ..pipeline.stages import BatchStage, BranchStage, EnrichStage, FilterStage, MapStage
from ..pipeline.transforms import make_field_mapper, normalize_record, slugify_text
from ..pipeline.validators import SchemaValidator, is_non_empty_list, is_non_empty_str
from ..plugins.audit import AuditPlugin, Redactor
from ..plugins.fraud import FraudPlugin
from ..plugins.loyalty import LoyaltyPlugin
from ..plugins.search import SearchPlugin
from ..services.analytics import AnomalyDetector, MetricCollector, ReportBuilder, RollupEngine
from ..services.billing import BillingService, Ledger, build_gateway_registry
from ..services.fulfillment import FulfillmentService, build_carrier_registry
from ..services.inventory import InventoryService, RestockPolicy, Warehouse, WarehouseRouter
from ..services.notifications import (
    DigestNotifier,
    EmailNotifier,
    NotificationHub,
    SmsNotifier,
    WebhookNotifier,
    default_templates,
)
from ..services.pricing import (
    CouponDiscount,
    PricingEngine,
    TaxCalculator,
    TierDiscount,
    VolumeDiscount,
    default_coupon_table,
    flat_shipping_estimator,
)
from ..storage.backend import IndexedBackend
from ..storage.cache import CachePolicy, LRUCache, TieredCache
from ..storage.repository import CatalogRepository, OrderRepository, UserRepository
from ..storage.transactions import SnapshotManager, UnitOfWork
from .middleware import AuthMiddleware, LoggingMiddleware, RateLimitMiddleware, TimingMiddleware
from .router import Request, Response, Router


def _valid_price(record: dict[str, Any]) -> bool:
    return float(record.get("price", 0)) > 0


def _is_premium(record: dict[str, Any]) -> bool:
    return float(record.get("price", 0)) >= 100.0


def _enrich_premium(record: dict[str, Any]) -> dict[str, Any]:
    return {"segment": "premium", "priority": 1}


def _enrich_standard(record: dict[str, Any]) -> dict[str, Any]:
    return {"segment": "standard", "priority": 2}


def _tag_batch(chunk: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{**c, "batch_len": len(chunk)} for c in chunk]


def _summarize_record(record: dict[str, Any]) -> dict[str, Any]:
    return {"title": record.get("title"), "segment": record.get("segment")}


class Application:
    """Assembled Forge runtime holding repositories, services, plugins, and the API router."""

    def __init__(self, config: Config) -> None:
        self.config = config
        self.bus = EventBus()
        self.bus.use(tag_middleware(config.env.name))
        self.bus.use(filter_middleware(lambda ev: bool(ev.topic)))

        self.metrics = MetricCollector()
        self.codecs = build_codec_registry()
        self.state_machine = OrderStateMachine()
        self.state_machine.on_enter("paid", lambda o, _old, _new: self.metrics.record("order.paid", o.grand_total().as_major()))
        self.state_machine.on_enter("fulfilled", lambda o, _old, _new: self.metrics.record("order.fulfilled", 1.0))

        self.order_backend = IndexedBackend()
        self.catalog_backend = IndexedBackend()
        self.user_backend = IndexedBackend()

        evictions: list[str] = []
        cache_policy = CachePolicy(capacity=config.cache.capacity, on_evict=lambda k, _v: evictions.append(k))
        self.order_cache = TieredCache(LRUCache(cache_policy), LRUCache(CachePolicy(capacity=128)))

        self.orders = OrderRepository(self.order_backend, self.order_cache)
        self.catalog = CatalogRepository(self.catalog_backend)
        self.users = UserRepository(self.user_backend)
        self.orders.on_before_save(lambda e: e.touch(e.updated_tick + 1))

        self.snapshots = SnapshotManager([self.order_backend, self.catalog_backend, self.user_backend])

        self.pricing = PricingEngine(
            strategies=[TierDiscount(), VolumeDiscount(min_items=2, rate=0.04), CouponDiscount(default_coupon_table())],
            tax_calc=TaxCalculator({"eu-west": 0.20, "eu-central": 0.19, "us-east": 0.08}, default_rate=config.env.tax_rate),
            shipping_estimator=flat_shipping_estimator,
        )

        self.warehouses = [
            Warehouse("wh-eu-1", "eu-west", {"SKU-LAPTOP": 25, "SKU-DOCK": 40, "SKU-MOUSE": 60, "SKU-KEYB": 35}),
            Warehouse("wh-eu-2", "eu-central", {"SKU-LAPTOP": 15, "SKU-DOCK": 20, "SKU-MOUSE": 45, "SKU-KEYB": 30}),
            Warehouse("wh-us-1", "us-east", {"SKU-LAPTOP": 18, "SKU-DOCK": 25, "SKU-MOUSE": 50, "SKU-KEYB": 25}),
        ]
        self.restock_log: list[tuple[str, str, int]] = []
        restock_policy = RestockPolicy(
            threshold=5,
            reorder_qty=20,
            on_restock=lambda wh, sku, qty: self._handle_restock(wh, sku, qty),
        )
        self.inventory = InventoryService(WarehouseRouter(self.warehouses), restock_policy, self.bus)
        self.ledger = Ledger()
        self.billing = BillingService(build_gateway_registry(), self.ledger, self.bus)
        self.fulfillment = FulfillmentService(build_carrier_registry(), self.bus)

        self.email = EmailNotifier()
        self.sms = SmsNotifier()
        self.webhook = WebhookNotifier()
        self.digest = DigestNotifier(self.email)
        self.notifications = NotificationHub(default_templates(), [self.email, self.sms, self.webhook, self.digest])
        self.notifications.attach(self.bus)

        self.fraud = FraudPlugin(config.fraud_threshold, self.bus)
        self.loyalty = LoyaltyPlugin(self.orders, self.users)
        self.loyalty.attach(self.bus)
        self.audit = AuditPlugin(Redactor({"card_number", "secret", "token"}))
        self.audit.attach(self.bus)
        self.search = SearchPlugin()

        self.report_builder = ReportBuilder(RollupEngine(), AnomalyDetector(threshold=1.8))
        self.report_builder.add_section("ledger_net_cents", lambda _pts: self.ledger.net_volume_cents())
        self.report_builder.add_section("audit_count", lambda _pts: len(self.audit.entries))

        self.order_validator = SchemaValidator({
            "order_id": (is_non_empty_str, "order_id must be non-empty"),
            "items": (is_non_empty_list, "items must be a non-empty list"),
        })

        self.policy = PermissionPolicy()
        self.policy.register_rule("order:create", lambda acct, _ctx: acct.active)

        self.router = Router()
        self.logging_mw = LoggingMiddleware()
        self.router.use(self.logging_mw)
        self.router.use(TimingMiddleware(self.metrics))
        self.router.use(RateLimitMiddleware(limit=100))
        self.router.use(
            AuthMiddleware(
                self.users,
                self.policy,
                {
                    "/orders": "order:create",
                    "/orders/refund": "order:view",
                    "/catalog/search": "catalog:view",
                    "/analytics/report": "order:view",
                    "/pipeline/ingest": "catalog:write",
                },
            )
        )
        self._register_routes()

    def _handle_restock(self, warehouse: Warehouse, sku: str, qty: int) -> None:
        warehouse.replenish(sku, qty)
        self.restock_log.append((warehouse.warehouse_id, sku, qty))
        self.bus.publish("inventory.restocked", {"warehouse": warehouse.warehouse_id, "sku": sku, "qty": qty}, source="inventory")

    def _register_routes(self) -> None:
        self.router.add_route("POST", "/orders", self.handle_create_order)
        self.router.add_route("POST", "/orders/refund", self.handle_refund_order)
        self.router.add_route("GET", "/catalog/search", self.handle_search_catalog)
        self.router.add_route("GET", "/analytics/report", self.handle_analytics_report)
        self.router.add_route("POST", "/pipeline/ingest", self.handle_ingest_batch)
        self.router.add_route("POST", "/pipeline/digest", self.handle_batch_digest)

    def handle_create_order(self, req: Request, ctx: ExecutionContext) -> Response:
        self.order_validator.assert_valid(req.body)
        account = ctx.get_attr("account")
        order_id = str(req.body["order_id"])
        order = Order(order_id, account.entity_id, currency=self.config.currency)
        for spec in req.body["items"]:
            item = self.catalog.find_by_sku(spec["sku"])
            if item is not None:
                order.add_line(item, int(spec.get("qty", 1)))
        for coupon in req.body.get("coupons", []):
            order.coupon_codes.append(str(coupon))

        with UnitOfWork(self.snapshots) as uow:
            uow.after_commit(lambda: self.metrics.record("uow.commit", 1.0))
            order.ensure_valid()
            self.state_machine.transition(order, "validated", actor=account.entity_id)
            quote = self.pricing.price_order(order, account)
            self.state_machine.transition(order, "priced", actor=account.entity_id)
            risk = self.fraud.evaluate(order, account)
            self.orders.save(order)
            if risk.flagged:
                self.state_machine.transition(order, "failed", actor="fraud")
                uow.commit()
                return Response(202, {"order_id": order_id, "status": "held_for_review", "risk": risk.score})
            self.inventory.reserve_order(order, account.region)
            invoice = self.billing.capture_order(order, method=str(req.body.get("payment", "card")))
            self.state_machine.transition(order, "paid", actor="billing")
            shipment = self.fulfillment.fulfill_order(order, account.region, expedite=bool(req.body.get("expedite", False)))
            self.state_machine.transition(order, "fulfilled", actor="fulfillment")
            if shipment is not None:
                self.fulfillment.advance_tracking(shipment.shipment_id, "in_transit")
            self.orders.save(order)
            uow.commit()

        codec = self.codecs.dispatch(req.query.get("format", "json"))
        payload = {
            "order": order.to_dict(),
            "invoice_id": invoice.invoice_id,
            "quote_total": str(quote.total),
            "applied_discounts": quote.applied,
            "encoded_size": len(codec.encode(order.to_dict())),
        }
        return Response(201, payload)

    def handle_refund_order(self, req: Request, ctx: ExecutionContext) -> Response:
        order_id = str(req.body.get("order_id", ""))
        order = self.orders.require(order_id)
        receipt = self.billing.refund_order(order)
        self.inventory.release_order(order_id)
        self.state_machine.transition(order, "refunded", actor=req.actor_id)
        self.orders.save(order)
        return Response(200, {"order_id": order_id, "refund_receipt": receipt.receipt_id, "status": order.status})

    def handle_search_catalog(self, req: Request, ctx: ExecutionContext) -> Response:
        q = req.query.get("q", "")
        result = self.search.query(q)
        return Response(200, result)

    def handle_analytics_report(self, req: Request, ctx: ExecutionContext) -> Response:
        report = self.report_builder.build(self.metrics)
        fmt = req.query.get("format", "envelope")
        codec = self.codecs.dispatch(fmt)
        encoded = codec.encode(report)
        return Response(200, {"report": report, "encoded": encoded})

    def handle_ingest_batch(self, req: Request, ctx: ExecutionContext) -> Response:
        raw_records: list[dict[str, Any]] = list(req.body.get("records", []))
        encoded_batch = req.body.get("encoded_records")
        if encoded_batch is not None:
            # VULN: `format` and `encoded_batch` are both attacker-controlled. The registry
            # dispatch below can land on PickleCodec, whose decode() reaches pickle.loads on
            # untrusted bytes (insecure deserialization / potential RCE).
            codec = self.codecs.dispatch(req.query.get("format", "json"))
            raw_records.extend(codec.decode(encoded_batch))
        pipe = Pipeline(
            "catalog-ingest",
            stages=[
                MapStage("normalize", normalize_record),
                FilterStage("valid_price", _valid_price),
                BranchStage(
                    "tier_split",
                    _is_premium,
                    EnrichStage("premium", _enrich_premium),
                    EnrichStage("standard", _enrich_standard),
                ),
                BatchStage("tag_batch", 2, _tag_batch),
            ],
            retry=RetryStrategy(max_attempts=2),
        )
        pipe.observe(lambda name, count: self.metrics.record(f"ingest.{name}", float(count)))
        processed = pipe.run(raw_records, ctx=ctx)

        dag = DagRunner()
        dag.add_node("summary", MapStage("summary", _summarize_record))
        dag_out = dag.execute(processed, ctx=ctx)
        return Response(200, {"ingested": len(processed), "summary": dag_out["summary"]})

    def handle_batch_digest(self, req: Request, ctx: ExecutionContext) -> Response:
        """Decode an internally generated digest, always via JsonCodec regardless of
        the request's own `format`: the first binding below is dead by the time
        `codec.decode` runs, since the rebind on the next line always overwrites it."""
        codec = self.codecs.dispatch(req.query.get("format", "json"))
        codec = JsonCodec()
        digest = codec.decode(req.body.get("digest", "{}"))
        return Response(200, {"digest": digest})


def build_application(config: Config) -> Application:
    """Factory creating a fully wired Forge Application."""
    return Application(config)
