"""Catalog item hierarchy and Money value object with operator dunders."""
from __future__ import annotations

from typing import Any

from ..errors import ValidationError
from .base import BaseEntity, NonEmptyText


class Money:
    """Immutable monetary amount supporting arithmetic and comparison operators."""

    def __init__(self, cents: int, currency: str = "EUR") -> None:
        self.cents = int(cents)
        self.currency = currency

    @classmethod
    def zero(cls, currency: str = "EUR") -> Money:
        return cls(0, currency)

    @classmethod
    def from_major(cls, amount: float, currency: str = "EUR") -> Money:
        return cls(round(amount * 100), currency)

    def __add__(self, other: Money) -> Money:
        if self.currency != other.currency:
            raise ValidationError(f"currency mismatch: {self.currency} vs {other.currency}")
        return Money.from_cents(self.cents + other.cents, self.currency)

    def __sub__(self, other: Money) -> Money:
        if self.currency != other.currency:
            raise ValidationError(f"currency mismatch: {self.currency} vs {other.currency}")
        return Money.from_cents(self.cents - other.cents, self.currency)

    def __mul__(self, factor: float) -> Money:
        return Money.from_cents(round(self.cents * factor), self.currency)

    @classmethod
    def from_cents(cls, cents: int, currency: str = "EUR") -> Money:
        return cls(cents, currency)

    def __lt__(self, other: Money) -> bool:
        return self.cents < other.cents

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return False
        return self.cents == other.cents and self.currency == other.currency

    def __str__(self) -> str:
        return f"{self.cents / 100:.2f} {self.currency}"

    def as_major(self) -> float:
        return self.cents / 100.0


class CatalogItem(BaseEntity, kind="catalog_item"):
    """Abstract base for all sellable catalog items."""

    sku = NonEmptyText("sku")

    def __init__(self, entity_id: str, sku: str, title: str, unit_price: Money, category: str = "general") -> None:
        super().__init__(entity_id)
        self.sku = sku
        self.title = title
        self.unit_price = unit_price
        self.category = category
        self.tags: list[str] = []

    def effective_price(self, quantity: int = 1) -> Money:
        return self.unit_price * quantity

    def requires_shipping(self) -> bool:
        return True

    def shipping_weight_grams(self) -> int:
        return 0

    def validation_rules(self) -> list[Any]:
        return [
            lambda: "negative price" if self.unit_price.cents < 0 else None,
            lambda: "missing category" if not self.category else None,
        ]

    def to_dict(self) -> dict[str, Any]:
        base = super().to_dict()
        base.update({
            "sku": self.sku,
            "title": self.title,
            "price_cents": self.unit_price.cents,
            "currency": self.unit_price.currency,
            "category": self.category,
        })
        return base


class Product(CatalogItem, kind="product"):
    """Physical product stored in warehouses and shipped via carriers."""

    def __init__(
        self,
        entity_id: str,
        sku: str,
        title: str,
        unit_price: Money,
        weight_grams: int,
        category: str = "hardware",
    ) -> None:
        super().__init__(entity_id, sku, title, unit_price, category=category)
        self.weight_grams = weight_grams

    def shipping_weight_grams(self) -> int:
        return self.weight_grams

    def to_dict(self) -> dict[str, Any]:
        data = super().to_dict()
        data["weight_grams"] = self.weight_grams
        return data


class DigitalItem(CatalogItem, kind="digital"):
    """Downloadable digital item that needs no physical shipping."""

    def __init__(
        self,
        entity_id: str,
        sku: str,
        title: str,
        unit_price: Money,
        download_url: str,
        category: str = "software",
    ) -> None:
        super().__init__(entity_id, sku, title, unit_price, category=category)
        self.download_url = download_url

    def requires_shipping(self) -> bool:
        return False

    def to_dict(self) -> dict[str, Any]:
        data = super().to_dict()
        data["download_url"] = self.download_url
        return data


class Bundle(CatalogItem, kind="bundle"):
    """Composite catalog item grouping several items with a bundle discount."""

    def __init__(
        self,
        entity_id: str,
        sku: str,
        title: str,
        components: list[CatalogItem],
        discount_ratio: float = 0.10,
    ) -> None:
        total = Money.zero(components[0].unit_price.currency if components else "EUR")
        for comp in components:
            total = total + comp.effective_price(1)
        super().__init__(entity_id, sku, title, total * (1.0 - discount_ratio), category="bundle")
        self.components = list(components)
        self.discount_ratio = discount_ratio

    def requires_shipping(self) -> bool:
        return any(item.requires_shipping() for item in self.components)

    def shipping_weight_grams(self) -> int:
        return sum(item.shipping_weight_grams() for item in self.components)

    def __iter__(self) -> Any:
        return iter(self.components)


class Subscription(DigitalItem, kind="subscription"):
    """Recurring digital service billed over multiple billing periods."""

    def __init__(
        self,
        entity_id: str,
        sku: str,
        title: str,
        monthly_price: Money,
        months: int = 12,
    ) -> None:
        super().__init__(entity_id, sku, title, monthly_price, download_url="https://forge.local/sub", category="plan")
        self.months = months

    def effective_price(self, quantity: int = 1) -> Money:
        base = super().effective_price(quantity)
        discount = 0.85 if self.months >= 12 else 1.0
        return base * self.months * discount
