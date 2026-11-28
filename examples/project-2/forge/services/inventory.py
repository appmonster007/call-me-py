"""Inventory management, warehouse routing, reservations, and restock triggers."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from ..core.events import EventBus
from ..errors import InventoryError
from ..models import Order


@dataclass
class Warehouse:
    """Regional warehouse holding SKU stock counts."""

    warehouse_id: str
    region: str
    stock: dict[str, int] = field(default_factory=dict)

    def available(self, sku: str) -> int:
        return self.stock.get(sku, 0)

    def reserve(self, sku: str, qty: int) -> None:
        if self.available(sku) < qty:
            raise InventoryError(f"{self.warehouse_id} lacks {qty}x {sku}")
        self.stock[sku] = self.available(sku) - qty

    def replenish(self, sku: str, qty: int) -> int:
        self.stock[sku] = self.available(sku) + qty
        return self.stock[sku]


class WarehouseRouter:
    """Selects candidate warehouses for an order using pluggable scoring functions."""

    def __init__(self, warehouses: list[Warehouse], scorer: Callable[[Warehouse, str], int] | None = None) -> None:
        self.warehouses = list(warehouses)
        self.scorer = scorer or (lambda wh, region: 10 if wh.region == region else 1)

    def pick(self, sku: str, qty: int, region: str) -> Warehouse:
        candidates = [wh for wh in self.warehouses if wh.available(sku) >= qty]
        if not candidates:
            raise InventoryError(f"no warehouse can fulfill {qty}x {sku}")
        return max(candidates, key=lambda wh: (self.scorer(wh, region), wh.available(sku)))


class RestockPolicy:
    """Checks low-stock thresholds and triggers restock handlers."""

    def __init__(self, threshold: int, reorder_qty: int, on_restock: Callable[[Warehouse, str, int], None]) -> None:
        self.threshold = threshold
        self.reorder_qty = reorder_qty
        self.on_restock = on_restock

    def inspect(self, warehouse: Warehouse, sku: str) -> bool:
        if warehouse.available(sku) <= self.threshold:
            self.on_restock(warehouse, sku, self.reorder_qty)
            return True
        return False


class InventoryService:
    """Coordinates reservations across warehouses and emits stock events."""

    def __init__(self, router: WarehouseRouter, restock: RestockPolicy, bus: EventBus) -> None:
        self.router = router
        self.restock = restock
        self.bus = bus
        self.reservations: dict[str, list[tuple[str, str, int]]] = {}

    def reserve_order(self, order: Order, region: str) -> list[tuple[str, str, int]]:
        allocated: list[tuple[str, str, int]] = []
        for line in order.lines:
            if not line.item.requires_shipping():
                continue
            wh = self.router.pick(line.item.sku, line.quantity, region)
            wh.reserve(line.item.sku, line.quantity)
            allocated.append((wh.warehouse_id, line.item.sku, line.quantity))
            self.restock.inspect(wh, line.item.sku)
        self.reservations[order.entity_id] = allocated
        self.bus.publish("inventory.reserved", {"order_id": order.entity_id, "count": len(allocated)}, source="inventory")
        return allocated

    def release_order(self, order_id: str) -> None:
        entries = self.reservations.pop(order_id, [])
        by_id = {wh.warehouse_id: wh for wh in self.router.warehouses}
        for wh_id, sku, qty in entries:
            if wh_id in by_id:
                by_id[wh_id].replenish(sku, qty)
        self.bus.publish("inventory.released", {"order_id": order_id}, source="inventory")
