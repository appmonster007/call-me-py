"""Alerting: notification channels and routing, de-duplication, and the alert lifecycle."""
from __future__ import annotations

from .dedupe import Deduper
from .escalation import TRANSITIONS, EscalationPolicy, EscalationStep, transition
from .notifiers import Dispatcher, LogNotifier, Notifier, PagerNotifier, RecordingTransport, WebhookNotifier

__all__ = [
    "TRANSITIONS",
    "Deduper",
    "Dispatcher",
    "EscalationPolicy",
    "EscalationStep",
    "LogNotifier",
    "Notifier",
    "PagerNotifier",
    "RecordingTransport",
    "WebhookNotifier",
    "transition",
]
