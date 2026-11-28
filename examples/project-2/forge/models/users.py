"""User account hierarchy, roles, and composable permission policies."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from ..errors import PermissionError_
from .base import BaseEntity, NonEmptyText


@dataclass
class Role:
    """Named permission bundle attached to user accounts."""

    name: str
    scopes: set[str] = field(default_factory=set)

    def allows(self, scope: str) -> bool:
        return "*" in self.scopes or scope in self.scopes


class PermissionPolicy:
    """Evaluates action authorization via pluggable rule predicates."""

    def __init__(self) -> None:
        self._rules: dict[str, list[Callable[[Account, dict[str, Any]], bool]]] = {}

    def register_rule(self, action: str, rule: Callable[[Account, dict[str, Any]], bool]) -> None:
        self._rules.setdefault(action, []).append(rule)

    def is_allowed(self, account: Account, action: str, context: dict[str, Any] | None = None) -> bool:
        if not account.role.allows(action):
            return False
        ctx = context or {}
        for rule in self._rules.get(action, []):
            if not rule(account, ctx):
                return False
        return True

    def enforce(self, account: Account, action: str, context: dict[str, Any] | None = None) -> None:
        if not self.is_allowed(account, action, context):
            raise PermissionError_(f"{account.email} cannot perform {action}")


class Account(BaseEntity, kind="account"):
    """Base user account with role and verification state."""

    def __init__(self, entity_id: str, email: str, role: Role, region: str = "eu-west") -> None:
        super().__init__(entity_id)
        self.email = email.strip()
        self.role = role
        self.region = region
        self.active = True

    def tier_discount_rate(self) -> float:
        return 0.0

    def can_access(self, scope: str) -> bool:
        return self.active and self.role.allows(scope)

    def to_dict(self) -> dict[str, Any]:
        data = super().to_dict()
        data.update({"email": self.email, "role": self.role.name, "region": self.region, "active": self.active})
        return data


class Customer(Account, kind="customer"):
    """Standard retail or VIP customer with loyalty tier and points balance."""

    def __init__(self, entity_id: str, email: str, tier: str = "standard", region: str = "eu-west") -> None:
        role = Role("customer", {"order:create", "order:view", "catalog:view"})
        super().__init__(entity_id, email, role, region=region)
        self.tier = tier
        self.points = 0

    def tier_discount_rate(self) -> float:
        rates = {"standard": 0.0, "silver": 0.05, "gold": 0.10, "platinum": 0.15}
        return rates.get(self.tier, 0.0)

    def award_points(self, delta: int) -> int:
        self.points += max(0, delta)
        return self.points


class Merchant(Account, kind="merchant"):
    """Seller account allowed to publish catalog items and inspect fulfillment."""

    def __init__(self, entity_id: str, email: str, store_name: str, region: str = "eu-west") -> None:
        role = Role("merchant", {"catalog:view", "catalog:write", "order:view", "fulfillment:update"})
        super().__init__(entity_id, email, role, region=region)
        self.store_name = store_name

    def tier_discount_rate(self) -> float:
        return 0.08


class Admin(Account, kind="admin"):
    """Administrative account with full wildcard scope."""

    def __init__(self, entity_id: str, email: str, region: str = "eu-west") -> None:
        role = Role("admin", {"*"})
        super().__init__(entity_id, email, role, region=region)

    def tier_discount_rate(self) -> float:
        return 0.20
