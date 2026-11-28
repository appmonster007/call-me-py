"""Alert rules: predicates over signal history, the built-in rule set, and the engine that runs them."""
from __future__ import annotations

from .engine import Firing, RuleEngine
from .library import THRESHOLD_RULES, Rule, build_rules, composite_rules, threshold_rule
from .predicates import (
    AllOf,
    AnyOf,
    Compare,
    Falling,
    Flat,
    Not,
    Predicate,
    Rising,
    SignalContext,
    Stale,
    describe,
)

__all__ = [
    "THRESHOLD_RULES",
    "AllOf",
    "AnyOf",
    "Compare",
    "Falling",
    "Firing",
    "Flat",
    "Not",
    "Predicate",
    "Rising",
    "Rule",
    "RuleEngine",
    "SignalContext",
    "Stale",
    "build_rules",
    "composite_rules",
    "describe",
    "threshold_rule",
]
