"""Entry point exercising the full Forge multi-package application."""
from __future__ import annotations

from forge import load_config
from forge.api import Request, build_application
from forge.core.functional import branch, curry, fanout, map_and_filter, memoize, pipe
from forge.errors import make_recovery, safe_call
from forge.models import (
    Admin,
    Bundle,
    Customer,
    DigitalItem,
    Merchant,
    Money,
    Product,
    Subscription,
)
from forge.pipeline.serializers import CsvCodec, EnvelopeCodec, JsonCodec
from forge.pipeline.validators import RuleEngine


def seed_data(app) -> None:
    """Populate repositories and search index with sample users and catalog items."""
    alice = Customer("cust-1", "alice@example.com", tier="gold", region="eu-west")
    bob = Customer("cust-2", "bob@example.com", tier="standard", region="us-east")
    merchant = Merchant("merch-1", "ops@hardware.example", store_name="Forge Gear", region="eu-west")
    admin = Admin("admin-1", "root@forge.local", region="eu-west")
    for user in (alice, bob, merchant, admin):
        app.users.save(user)

    laptop = Product("item-1", "SKU-LAPTOP", "Forge Pro Laptop 14", Money.from_major(1299.0), weight_grams=1450)
    dock = Product("item-2", "SKU-DOCK", "Thunderbolt Studio Dock", Money.from_major(199.0), weight_grams=620)
    mouse = Product("item-3", "SKU-MOUSE", "Precision Wireless Mouse", Money.from_major(79.0), weight_grams=110)
    ebook = DigitalItem("item-5", "SKU-BOOK", "Static Analysis Field Guide", Money.from_major(39.0), "https://forge.local/book")
    sub = Subscription("item-6", "SKU-CLOUD", "Forge Cloud Suite", Money.from_major(15.0), months=12)
    bundle = Bundle("item-7", "SKU-WORKSTATION", "Complete Desk Bundle", [dock, mouse], discount_ratio=0.12)

    items = [laptop, dock, mouse, ebook, sub, bundle]
    for item in items:
        app.catalog.save(item)
    app.search.sync_catalog(items)


def run_order_scenarios(app) -> list[dict]:
    """Exercise order creation, payment gateways, carriers, fraud checks, loyalty, and refunds."""
    requests = [
        Request(
            method="POST",
            path="/orders",
            actor_id="cust-1",
            body={
                "order_id": "ord-1001",
                "items": [{"sku": "SKU-DOCK", "qty": 1}, {"sku": "SKU-MOUSE", "qty": 2}, {"sku": "SKU-BOOK", "qty": 1}],
                "coupons": ["WELCOME10"],
                "payment": "card",
                "expedite": True,
            },
            query={"format": "json"},
        ),
        Request(
            method="POST",
            path="/orders",
            actor_id="cust-2",
            body={
                "order_id": "ord-1002",
                "items": [{"sku": "SKU-LAPTOP", "qty": 1}, {"sku": "SKU-CLOUD", "qty": 1}],
                "coupons": ["SPRING5"],
                "payment": "wallet",
                "expedite": False,
            },
            query={"format": "compact"},
        ),
    ]
    responses = [app.router.handle(req) for req in requests]
    refund_resp = app.router.handle(
        Request(method="POST", path="/orders/refund", actor_id="admin-1", body={"order_id": "ord-1001"})
    )
    responses.append(refund_resp)
    return [r.payload for r in responses]


def run_aux_workflows(app) -> dict:
    """Exercise catalog search, batch ingestion DAG, codecs, rules, queries, and reporting."""
    search_resp = app.router.handle(
        Request(method="GET", path="/catalog/search", actor_id="cust-1", query={"q": "wireless dock keyboard"})
    )
    ingest_resp = app.router.handle(
        Request(
            method="POST",
            path="/pipeline/ingest",
            actor_id="merch-1",
            body={
                "records": [
                    {"Title": "  Ultra  Monitor 27  ", "Price": 449.95, "Category": "hardware"},
                    {"Title": "USB-C Cable 2m", "Price": 19.50, "Category": "accessories"},
                    {"Title": "Noise Cancelling Headset", "Price": 229.00, "Category": "audio"},
                ]
            },
        )
    )
    report_resp = app.router.handle(
        Request(method="GET", path="/analytics/report", actor_id="admin-1", query={"format": "envelope"})
    )
    digest_resp = app.router.handle(
        Request(method="POST", path="/pipeline/digest", actor_id="merch-1",
                query={"format": "pickle"}, body={"digest": '{"ok": true}'})
    )
    app.digest.flush("ops@forge.local")

    # QueryBuilder + functional combinators + RuleEngine + codecs
    expensive = (
        app.catalog.query()
        .where(lambda item: item.unit_price.cents >= 10_000)
        .order_by(lambda item: item.unit_price.cents, reverse=True)
        .limit(5)
        .execute()
    )
    titles = map_and_filter(expensive, lambda it: it.title, lambda t: len(t) > 5)

    score_calc = memoize(
        branch(
            lambda n: n > 100,
            curry(lambda factor, x: x * factor, 2),
            lambda x: x + 10,
        )
    )
    combined = fanout(score_calc, lambda x: pipe(x, lambda v: v + 1, lambda v: v * 3))
    scores = combined(150)

    rules = RuleEngine()
    rules.register("has_orders", lambda st: st["orders"] > 0, lambda st: "active")
    rules.register("has_audit", lambda st: st["audits"] > 0, lambda st: "compliant")
    rule_out = rules.evaluate({"orders": len(app.orders.all()), "audits": len(app.audit.entries)})

    csv_text = CsvCodec().encode([{"sku": it.sku, "cents": it.unit_price.cents} for it in expensive])
    env_text = EnvelopeCodec(JsonCodec()).encode({"titles": titles, "scores": scores, "rules": rule_out})

    recovery = make_recovery({"recovered": True}, hook=lambda err: app.metrics.record("errors", 1.0))
    missing = safe_call(app.orders.require, recovery, "ord-missing")

    return {
        "search": search_resp.payload,
        "ingest": ingest_resp.payload,
        "report": report_resp.payload,
        "digest": digest_resp.payload,
        "csv_len": len(csv_text),
        "env_len": len(env_text),
        "missing": missing,
    }


def main() -> dict:
    """Boot Forge with the production config and run all end-to-end workflows."""
    cfg = load_config("prod")
    app = build_application(cfg)
    seed_data(app)
    order_results = run_order_scenarios(app)
    aux_results = run_aux_workflows(app)
    return {
        "config": cfg.describe(),
        "orders": len(order_results),
        "audit_entries": len(app.audit.entries),
        "aux_keys": sorted(aux_results.keys()),
    }


if __name__ == "__main__":
    summary = main()
    print(summary)
