"""Alerts raised by rules, and the states they move through."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, IntEnum


class Severity(IntEnum):
    """Ordered so that ``max`` and sorting pick the most urgent value."""

    INFO = 10
    WARNING = 20
    CRITICAL = 30
    PAGE = 40


class AlertState(Enum):
    """Lifecycle of an alert. The allowed moves are in ``escalation.TRANSITIONS``."""

    OPEN = "open"
    ACKNOWLEDGED = "acknowledged"
    ESCALATED = "escalated"
    RESOLVED = "resolved"

    @property
    def is_active(self) -> bool:
        """Return whether the alert still needs somebody's attention."""
        return self is not AlertState.RESOLVED


@dataclass
class Alert:
    """A raised alert. ``history`` has one line per change, oldest first."""

    alert_id: str
    rule: str
    device_id: str
    severity: Severity
    message: str
    raised_at: float
    state: AlertState = AlertState.OPEN
    escalation_level: int = 0
    history: list[str] = field(default_factory=list)
