"""The built-in rules for a sensor fleet. Threshold rules come from a table; the rest are composed."""
from __future__ import annotations

from collections.abc import Mapping
from ..models import Severity
from .predicates import Compare, Falling, Flat, Predicate, Rising, Stale


class Rule:
    """A named condition and the severity and summary of the alert it raises."""

    def __init__(self, name: str, predicate: Predicate, severity: Severity, summary: str) -> None:
        self.name = name
        self.predicate = predicate
        self.severity = severity
        self.summary = summary


# name, signal, operator, default limit, severity, summary
THRESHOLD_RULES: tuple[tuple[str, str, str, float, Severity, str], ...] = (
    ("overheat", "temperature", ">", 70.0, Severity.CRITICAL, "temperature above limit"),
    ("freezing", "temperature", "<", -20.0, Severity.WARNING, "temperature below limit"),
    ("humidity_high", "humidity", ">", 90.0, Severity.WARNING, "humidity above limit"),
    ("humidity_low", "humidity", "<", 8.0, Severity.INFO, "humidity below limit"),
    ("pressure_low", "pressure", "<", 960.0, Severity.INFO, "pressure below limit"),
    ("pressure_high", "pressure", ">", 1060.0, Severity.INFO, "pressure above limit"),
    ("battery_low", "battery_voltage", "<", 3.1, Severity.WARNING, "battery running low"),
    ("battery_critical", "battery_voltage", "<", 2.5, Severity.PAGE, "battery nearly empty"),
    ("gust", "wind_speed", ">", 90.0, Severity.CRITICAL, "wind gust above limit"),
    ("breeze", "wind_speed", ">", 40.0, Severity.INFO, "wind above breeze limit"),
)


def threshold_rule(
    name: str,
    signal: str,
    op: str,
    default: float,
    severity: Severity,
    summary: str,
    overrides: Mapping[str, float],
) -> Rule:
    """Build a rule comparing ``signal`` with a limit, using ``overrides[name]`` when it is set."""
    limit = overrides.get(name, default)
    return Rule(name, Compare(signal, op, limit), severity, f"{summary} ({signal} {op} {limit:g})")


def composite_rules() -> list[Rule]:
    """Return the rules that combine several signals or look at the recent history."""
    return [
        Rule(
            "heat_stress",
            Compare("temperature", ">", 35.0) & Compare("humidity", ">", 70.0),
            Severity.CRITICAL,
            "hot and humid",
        ),
        Rule(
            "pressure_storm",
            Falling("pressure", 4, 12.0) & ~Stale("wind_speed", 600.0),
            Severity.WARNING,
            "pressure falling fast",
        ),
        Rule("stuck_temperature", Flat("temperature", 12, 0.05), Severity.WARNING, "temperature flat-lined"),
        Rule("stuck_humidity", Flat("humidity", 12, 0.05), Severity.WARNING, "humidity flat-lined"),
        Rule("link_lost", Stale("temperature", 900.0), Severity.WARNING, "no temperature reports"),
        Rule("battery_drain", Falling("battery_voltage", 10, 0.2), Severity.INFO, "battery draining quickly"),
        Rule(
            "frost_risk",
            Compare("temperature", "<", 2.0) & Falling("temperature", 3, 1.5),
            Severity.WARNING,
            "temperature dropping towards freezing",
        ),
        Rule(
            "gust_building",
            Rising("wind_speed", 3, 25.0) & Compare("wind_speed", ">", 50.0),
            Severity.WARNING,
            "wind building into a gust",
        ),
    ]


def build_rules(overrides: Mapping[str, float]) -> list[Rule]:
    """Return every built-in rule, with thresholds replaced where ``overrides`` names the rule."""
    rules = [threshold_rule(*row, overrides=overrides) for row in THRESHOLD_RULES]
    rules.extend(composite_rules())
    return rules
