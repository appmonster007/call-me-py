"""Order, line items, shipment, invoice, and order lifecycle state machine."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from ..errors import ValidationError
from .base import BaseEntity
from .catalog import CatalogItem, Money


@dataclass
class LineItem:
    """Single item line inside an Order."""

    item: CatalogItem
    quantity: int
    discount_cents: int = 0

    def subtotal(self) -> Money:
        raw = self.item.effective_price(self.quantity)
        if self.discount_cents:
            return raw - Money.from_cents(self.discount_cents, raw.currency)
        return raw

    def weight_grams(self) -> int:
        return self.item.shipping_weight_grams() * self.quantity


@dataclass
class Shipment:
    """Fulfillment shipment record created for shippable orders."""

    shipment_id: str
    order_id: str
    carrier: str
    tracking_code: str
    weight_grams: int
    status: str = "created"
    checkpoints: list[str] = field(default_factory=list)

    def add_checkpoint(self, label: str) -> None:
        self.checkpoints.append(label)
        self.status = label


@dataclass
class Invoice:
    """Billing document emitted once an order is priced and captured."""

    invoice_id: str
    order_id: str
    subtotal: Money
    tax: Money
    total: Money
    paid: bool = False

    def mark_paid(self) -> None:
        self.paid = True


class OrderStateMachine:
    """Validates and executes state transitions with optional transition hooks."""

    TRANSITIONS: dict[str, set[str]] = {
        "draft": {"validated", "cancelled"},
        "validated": {"priced", "cancelled"},
        "priced": {"paid", "failed"},
        "paid": {"fulfilled", "refunded"},
        "fulfilled": {"completed", "refunded"},
        "failed": {"cancelled"},
        "refunded": set(),
        "completed": set(),
        "cancelled": set(),
    }

    def __init__(self) -> None:
        self._hooks: dict[str, list[Callable[[Order, str, str], None]]] = {}

    def on_enter(self, state: str, hook: Callable[[Order, str, str], None]) -> None:
        self._hooks.setdefault(state, []).append(hook)

    def can_transition(self, current: str, target: str) -> bool:
        return target in self.TRANSITIONS.get(current, set())

    def transition(self, order: Order, target: str, actor: str = "system") -> str:
        old = order.status
        if not self.can_transition(old, target):
            raise ValidationError(f"illegal transition {old} -> {target}")
        order.status = target
        order.record_change(actor, f"status:{old}->{target}")
        for hook in self._hooks.get(target, []):
            hook(order, old, target)
        return target


class Order(BaseEntity, kind="order"):
    """Customer order aggregating line items, pricing totals, and fulfillment state."""

    def __init__(self, entity_id: str, customer_id: str, currency: str = "EUR") -> None:
        super().__init__(entity_id)
        self.customer_id = customer_id
        self.currency = currency
        self.status = "draft"
        self.lines: list[LineItem] = []
        self.coupon_codes: list[str] = []
        self.tax_amount = Money.zero(currency)
        self.shipping_cost = Money.zero(currency)
        self.discount_total = Money.zero(currency)
        self.shipment: Shipment | None = None
        self.invoice: Invoice | None = None

    def add_line(self, item: CatalogItem, quantity: int = 1) -> LineItem:
        line = LineItem(item=item, quantity=quantity)
        self.lines.append(line)
        return line

    def raw_subtotal(self) -> Money:
        acc = Money.zero(self.currency)
        for line in self.lines:
            acc = acc + line.subtotal()
        return acc

    def grand_total(self) -> Money:
        net = self.raw_subtotal() - self.discount_total
        with_tax = net + self.tax_amount
        return with_tax + self.shipping_cost

    def total_weight_grams(self) -> int:
        return sum(line.weight_grams() for line in self.lines)

    def needs_shipping(self) -> bool:
        return any(line.item.requires_shipping() for line in self.lines)

    def __len__(self) -> int:
        return len(self.lines)

    def __iter__(self) -> Any:
        return iter(self.lines)

    def validation_rules(self) -> list[Any]:
        return [
            lambda: "order has no lines" if not self.lines else None,
            lambda: "missing customer" if not self.customer_id else None,
        ]

    def to_dict(self) -> dict[str, Any]:
        data = super().to_dict()
        data.update({
            "customer_id": self.customer_id,
            "status": self.status,
            "line_count": len(self.lines),
            "total_cents": self.grand_total().cents,
        })
        return data
