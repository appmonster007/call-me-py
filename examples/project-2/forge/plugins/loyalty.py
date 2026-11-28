"""Loyalty points plugin calculating tier multipliers and rewarding customers."""
from __future__ import annotations

from collections.abc import Callable

from ..core.events import Event, EventBus
from ..models import Customer, Order
from ..storage.repository import OrderRepository, UserRepository


def base_points_formula(order: Order) -> int:
    return order.grand_total().cents // 100


def tier_multiplier(customer: Customer) -> float:
    table = {"standard": 1.0, "silver": 1.25, "gold": 1.5, "platinum": 2.0}
    return table.get(customer.tier, 1.0)


class LoyaltyPlugin:
    """Awards loyalty points on captured orders and promotes customer tiers."""

    def __init__(
        self,
        orders: OrderRepository,
        users: UserRepository,
        formula: Callable[[Order], int] = base_points_formula,
    ) -> None:
        self.orders = orders
        self.users = users
        self.formula = formula
        self.awarded_total = 0

    def compute_points(self, order: Order, customer: Customer) -> int:
        raw = self.formula(order)
        return round(raw * tier_multiplier(customer))

    def maybe_promote(self, customer: Customer) -> str:
        if customer.points >= 2000:
            customer.tier = "platinum"
        elif customer.points >= 1000:
            customer.tier = "gold"
        elif customer.points >= 400:
            customer.tier = "silver"
        return customer.tier

    def handle_captured(self, event: Event) -> int:
        order_id = str(event.payload.get("order_id", ""))
        order = self.orders.get(order_id)
        if order is None:
            return 0
        account = self.users.get(order.customer_id)
        if not isinstance(account, Customer):
            return 0
        pts = self.compute_points(order, account)
        account.award_points(pts)
        self.maybe_promote(account)
        self.awarded_total += pts
        return pts

    def attach(self, bus: EventBus) -> None:
        bus.subscribe("billing.captured", self.handle_captured, priority=5)
