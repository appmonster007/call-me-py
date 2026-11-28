"""Alerting: build each device's signal context, evaluate the rules, and manage the alerts they raise."""
from __future__ import annotations

import itertools
from collections.abc import Iterable

from ..alerts import Deduper, Dispatcher, EscalationPolicy, transition
from ..core import EventBus
from ..models import Alert, AlertState
from ..rules import RuleEngine, SignalContext
from ..store import Repository, SeriesStore


class AlertService:
    """Raise, route, acknowledge and escalate alerts. Alerts live in :attr:`alerts`."""

    def __init__(
        self,
        *,
        engine: RuleEngine,
        dispatcher: Dispatcher,
        policy: EscalationPolicy,
        deduper: Deduper,
        series: SeriesStore,
        bus: EventBus,
        history_samples: int,
    ) -> None:
        self.engine = engine
        self.dispatcher = dispatcher
        self.policy = policy
        self.deduper = deduper
        self.series = series
        self.bus = bus
        self.history_samples = history_samples
        self.alerts: Repository[str, Alert] = Repository("alert", key=lambda a: a.alert_id)
        self._ids = itertools.count(1)

    def context_for(self, device_id: str, now: float) -> SignalContext:
        """Build the rule context of a device from the newest samples of each of its signals."""
        ctx = SignalContext(device_id=device_id, now=now)
        for _, signal in self.series.keys_for(device_id):
            values = self.series.values(device_id, signal)
            if not values:
                continue
            ctx.history[signal] = values[-self.history_samples:]
            ctx.latest[signal] = values[-1]
            ctx.last_seen[signal] = self.series.last_timestamp(device_id, signal) or now
        return ctx

    def evaluate(self, device_ids: Iterable[str], now: float) -> list[Alert]:
        """Evaluate the rules for each device and return the alerts that were newly raised."""
        raised: list[Alert] = []
        for device_id in device_ids:
            if not self.series.keys_for(device_id):
                continue  # actuators and silent devices have no signals to judge
            ctx = self.context_for(device_id, now)
            for firing in self.engine.evaluate(ctx):
                if not self.deduper.allow(firing.rule, firing.device_id, now):
                    continue
                alert = Alert(
                    alert_id=f"A{next(self._ids):05d}",
                    rule=firing.rule,
                    device_id=firing.device_id,
                    severity=firing.severity,
                    message=firing.message,
                    raised_at=now,
                )
                self.alerts.save(alert)
                delivered = self.dispatcher.dispatch(alert)
                status = ",".join(f"{name}={'ok' if ok else 'failed'}" for name, ok in sorted(delivered.items()))
                alert.history.append(f"{now:.0f} routed {status or 'nowhere'}")
                raised.append(alert)
                self.bus.publish("alert.raised", alert)
        return raised

    def acknowledge(self, alert_id: str, who: str, now: float) -> Alert:
        """Mark an open or escalated alert as acknowledged by ``who``."""
        alert = transition(self.alerts.get(alert_id), AlertState.ACKNOWLEDGED, at=now, reason=f"by {who}")
        return self.alerts.save(alert)

    def resolve(self, alert_id: str, who: str, now: float) -> Alert:
        """Close an alert. Resolving an already resolved alert raises ``TransitionError``."""
        alert = transition(self.alerts.get(alert_id), AlertState.RESOLVED, at=now, reason=f"by {who}")
        return self.alerts.save(alert)

    def escalate_due(self, now: float) -> list[str]:
        """Take every escalation step that is due on unacknowledged alerts; return the ids that moved."""
        moved: list[str] = []
        pending = (
            self.alerts.query()
            .where(lambda a: a.state in (AlertState.OPEN, AlertState.ESCALATED))
            .order_by(lambda a: a.alert_id)
            .execute()
        )
        for alert in pending:
            steps = self.policy.advance(alert, now)
            if not steps:
                continue
            for step in steps:
                if alert.state is AlertState.OPEN:
                    transition(alert, AlertState.ESCALATED, at=now, reason=f"step {step.after_s:.0f}s")
                alert.severity = max(alert.severity, step.severity)
                delivered = self.dispatcher.send_to(alert, step.channels)
                alert.history.append(f"{now:.0f} escalated to {step.severity.name}: {delivered}")
            self.alerts.save(alert)
            moved.append(alert.alert_id)
        return moved

    def open_count(self) -> int:
        """Return how many alerts are still active."""
        return sum(1 for a in self.alerts.query().execute() if a.state.is_active)
