"""Order fulfillment, shipping carrier hierarchy, and tracking updates."""
from __future__ import annotations

from ..core.events import EventBus
from ..core.registry import Registry
from ..models import Order, Shipment


class Carrier:
    """Base shipping carrier interface."""

    carrier_name: str = "generic"

    def estimate_days(self, weight_grams: int, region: str) -> int:
        return 5

    def make_tracking_code(self, order_id: str) -> str:
        return f"{self.carrier_name.upper()}-{order_id}"

    def dispatch(self, order: Order, region: str) -> Shipment:
        weight = order.total_weight_grams()
        ship = Shipment(
            shipment_id=f"shp-{order.entity_id}",
            order_id=order.entity_id,
            carrier=self.carrier_name,
            tracking_code=self.make_tracking_code(order.entity_id),
            weight_grams=weight,
        )
        ship.add_checkpoint(f"dispatched:{region}:{self.estimate_days(weight, region)}d")
        return ship


class PostalCarrier(Carrier):
    """Standard economy postal carrier."""

    carrier_name = "postal"

    def estimate_days(self, weight_grams: int, region: str) -> int:
        return 4 if weight_grams < 1000 else 6


class ExpressCarrier(Carrier):
    """Next-day air express carrier."""

    carrier_name = "express"

    def estimate_days(self, weight_grams: int, region: str) -> int:
        return 1 if region.startswith("eu") else 2


class RegionalCarrier(Carrier):
    """Local courier optimized for heavy regional parcels."""

    carrier_name = "regional"

    def estimate_days(self, weight_grams: int, region: str) -> int:
        return 2 if weight_grams <= 5000 else 3


class FulfillmentService:
    """Selects carriers, creates shipments, and updates delivery checkpoints."""

    def __init__(self, carriers: Registry, bus: EventBus) -> None:
        self.carriers = carriers
        self.bus = bus
        self.shipments: dict[str, Shipment] = {}

    def select_carrier(self, order: Order, expedite: bool = False) -> Carrier:
        if expedite:
            return self.carriers.resolve("express")
        if order.total_weight_grams() > 1500:
            return self.carriers.resolve("regional")
        return self.carriers.resolve("postal")

    def fulfill_order(self, order: Order, region: str, *, expedite: bool = False) -> Shipment | None:
        if not order.needs_shipping():
            self.bus.publish("fulfillment.digital", {"order_id": order.entity_id}, source="fulfillment")
            return None
        carrier = self.select_carrier(order, expedite=expedite)
        shipment = carrier.dispatch(order, region)
        order.shipment = shipment
        self.shipments[shipment.shipment_id] = shipment
        self.bus.publish(
            "fulfillment.dispatched",
            {"order_id": order.entity_id, "carrier": carrier.carrier_name, "tracking": shipment.tracking_code},
            source="fulfillment",
        )
        return shipment

    def advance_tracking(self, shipment_id: str, checkpoint: str) -> Shipment:
        ship = self.shipments[shipment_id]
        ship.add_checkpoint(checkpoint)
        self.bus.publish(
            "fulfillment.checkpoint",
            {"shipment_id": shipment_id, "status": checkpoint},
            source="fulfillment",
        )
        return ship


def build_carrier_registry() -> Registry:
    """Create the default shipping carrier registry."""
    reg = Registry("carriers")
    reg.register("postal", PostalCarrier())
    reg.register("express", ExpressCarrier())
    reg.register("regional", RegionalCarrier())
    return reg
