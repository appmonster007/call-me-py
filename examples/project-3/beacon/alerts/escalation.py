"""Alert lifecycle: the allowed state transitions, and the escalation schedule."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from ..errors import TransitionError
from ..models import Alert, AlertState, Severity

TRANSITIONS: Mapping[AlertState, frozenset[AlertState]] = {
    AlertState.OPEN: frozenset({AlertState.ACKNOWLEDGED, AlertState.ESCALATED, AlertState.RESOLVED}),
    AlertState.ACKNOWLEDGED: frozenset({AlertState.ESCALATED, AlertState.RESOLVED}),
    AlertState.ESCALATED: frozenset({AlertState.ACKNOWLEDGED, AlertState.RESOLVED}),
    AlertState.RESOLVED: frozenset(),
}


def transition(alert: Alert, target: AlertState, *, at: float, reason: str) -> Alert:
    """Move ``alert`` to ``target`` and append the change to its history.

    Raises ``TransitionError`` if the state machine has no edge from the current state.
    """
    if target not in TRANSITIONS[alert.state]:
        raise TransitionError(f"{alert.alert_id}: {alert.state.value} -> {target.value} is not allowed")
    alert.history.append(f"{at:.0f} {alert.state.value}->{target.value}: {reason}")
    alert.state = target
    return alert


@dataclass(frozen=True)
class EscalationStep:
    """After ``after_s`` seconds from being raised, the alert is raised to ``severity`` and sent to ``channels``."""

    after_s: float
    severity: Severity
    channels: tuple[str, ...]


class EscalationPolicy:
    """An ordered list of escalation steps. Each alert remembers how many steps it has taken."""

    def __init__(self, steps: Sequence[EscalationStep]) -> None:
        self.steps: tuple[EscalationStep, ...] = tuple(sorted(steps, key=lambda s: s.after_s))

    def due(self, alert: Alert, now: float) -> list[EscalationStep]:
        """Return the steps that the alert has reached by ``now`` and has not taken yet."""
        age = now - alert.raised_at
        pending = self.steps[alert.escalation_level:]
        return [step for step in pending if age >= step.after_s]

    def advance(self, alert: Alert, now: float) -> list[EscalationStep]:
        """Take every due step: bump the alert's level and return the steps taken."""
        taken = self.due(alert, now)
        alert.escalation_level += len(taken)
        return taken
