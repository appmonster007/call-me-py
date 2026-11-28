"""Pricing engine, discount strategy hierarchy, and regional tax calculators."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from ..core.decorators import traced
from ..models import Account, Money, Order


class DiscountStrategy:
    """Base strategy computing a discount Money amount for an Order."""

    name: str = "base"

    def compute(self, order: Order, account: Account) -> Money:
        return Money.zero(order.currency)


class TierDiscount(DiscountStrategy):
    """Applies a percentage discount derived from the customer's account tier."""

    name = "tier"

    def compute(self, order: Order, account: Account) -> Money:
        rate = account.tier_discount_rate()
        return order.raw_subtotal() * rate


class VolumeDiscount(DiscountStrategy):
    """Applies a tiered discount when the order exceeds a line-item count threshold."""

    name = "volume"

    def __init__(self, min_items: int = 3, rate: float = 0.05) -> None:
        self.min_items = min_items
        self.rate = rate

    def compute(self, order: Order, account: Account) -> Money:
        total_qty = sum(line.quantity for line in order.lines)
        if total_qty >= self.min_items:
            return order.raw_subtotal() * self.rate
        return Money.zero(order.currency)


class CouponDiscount(DiscountStrategy):
    """Looks up coupon codes in a map of discount calculators."""

    name = "coupon"

    def __init__(self, table: dict[str, Callable[[Order], Money]]) -> None:
        self.table = dict(table)

    def compute(self, order: Order, account: Account) -> Money:
        total = Money.zero(order.currency)
        for code in order.coupon_codes:
            calc = self.table.get(code)
            if calc is not None:
                total = total + calc(order)
        return total


class TaxCalculator:
    """Computes sales/VAT tax using regional rate lookup and optional exemptions."""

    def __init__(self, rates: dict[str, float], default_rate: float = 0.20) -> None:
        self.rates = dict(rates)
        self.default_rate = default_rate

    def rate_for(self, region: str) -> float:
        return self.rates.get(region, self.default_rate)

    def calculate(self, taxable: Money, region: str) -> Money:
        return taxable * self.rate_for(region)


@dataclass
class Quote:
    """Pricing breakdown returned by PricingEngine."""

    subtotal: Money
    discount: Money
    tax: Money
    shipping: Money
    total: Money
    applied: list[str]


class PricingEngine:
    """Orchestrates discount strategies, shipping estimate, and tax calculation."""

    def __init__(
        self,
        strategies: list[DiscountStrategy],
        tax_calc: TaxCalculator,
        shipping_estimator: Callable[[Order], Money],
    ) -> None:
        self.strategies = list(strategies)
        self.tax_calc = tax_calc
        self.shipping_estimator = shipping_estimator

    @traced("pricing.quote")
    def price_order(self, order: Order, account: Account) -> Quote:
        subtotal = order.raw_subtotal()
        discount = Money.zero(order.currency)
        applied: list[str] = []
        for strat in self.strategies:
            delta = strat.compute(order, account)
            if delta.cents > 0:
                discount = discount + delta
                applied.append(strat.name)
        if subtotal < discount:
            discount = subtotal
        taxable = subtotal - discount
        tax = self.tax_calc.calculate(taxable, account.region)
        shipping = self.shipping_estimator(order) if order.needs_shipping() else Money.zero(order.currency)
        order.discount_total = discount
        order.tax_amount = tax
        order.shipping_cost = shipping
        return Quote(
            subtotal=subtotal,
            discount=discount,
            tax=tax,
            shipping=shipping,
            total=order.grand_total(),
            applied=applied,
        )


def default_coupon_table() -> dict[str, Callable[[Order], Money]]:
    """Return built-in coupon evaluators."""
    return {
        "WELCOME10": lambda o: Money.from_cents(1000, o.currency),
        "SPRING5": lambda o: o.raw_subtotal() * 0.05,
        "FREESHIP": lambda o: Money.from_cents(500, o.currency),
    }


def flat_shipping_estimator(order: Order) -> Money:
    """Estimate shipping cost from total order weight."""
    weight = order.total_weight_grams()
    cents = 499 if weight <= 500 else (999 if weight <= 2000 else 1799)
    return Money.from_cents(cents, order.currency)
