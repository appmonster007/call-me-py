"""Fraud detection plugin with composable risk rules and alert hooks."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from ..core.events import EventBus
from ..models import Account, Order


@dataclass
class RiskAssessment:
    """Risk evaluation output for a single Order."""

    order_id: str
    score: float
    reasons: list[str] = field(default_factory=list)
    flagged: bool = False


def high_value_rule(order: Order, account: Account) -> tuple[float, str | None]:
    if order.grand_total().cents > 50_000:
        return (0.45, "high_order_value")
    return (0.0, None)


def many_lines_rule(order: Order, account: Account) -> tuple[float, str | None]:
    if len(order.lines) >= 4:
        return (0.20, "high_line_count")
    return (0.0, None)


def new_standard_tier_rule(order: Order, account: Account) -> tuple[float, str | None]:
    if account.tier_discount_rate() == 0.0 and order.grand_total().cents > 20_000:
        return (0.25, "standard_tier_large_order")
    return (0.0, None)


def international_region_rule(order: Order, account: Account) -> tuple[float, str | None]:
    if not account.region.startswith("eu"):
        return (0.15, "non_eu_region")
    return (0.0, None)


class FraudPlugin:
    """Evaluates risk scorers against orders and publishes fraud alerts on the bus."""

    def __init__(self, threshold: float, bus: EventBus) -> None:
        self.threshold = threshold
        self.bus = bus
        self._scorers: list[Callable[[Order, Account], tuple[float, str | None]]] = [
            high_value_rule,
            many_lines_rule,
            new_standard_tier_rule,
            international_region_rule,
        ]
        self.assessments: dict[str, RiskAssessment] = {}

    def add_scorer(self, fn: Callable[[Order, Account], tuple[float, str | None]]) -> None:
        self._scorers.append(fn)

    def evaluate(self, order: Order, account: Account) -> RiskAssessment:
        total_score = 0.0
        reasons: list[str] = []
        for scorer in self._scorers:
            delta, reason = scorer(order, account)
            total_score += delta
            if reason is not None:
                reasons.append(reason)
        score = min(1.0, total_score)
        flagged = score >= self.threshold
        result = RiskAssessment(order_id=order.entity_id, score=score, reasons=reasons, flagged=flagged)
        self.assessments[order.entity_id] = result
        if flagged:
            self.bus.publish(
                "fraud.flagged",
                {"order_id": order.entity_id, "score": score, "reasons": reasons},
                source="fraud",
            )
        return result
