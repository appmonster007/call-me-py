"""Compliance audit plugin with field redaction and event stream recording."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ..core.events import Event, EventBus


class Redactor:
    """Redacts sensitive keys in dictionaries using configurable masker callbacks."""

    def __init__(self, sensitive_keys: set[str], masker: Callable[[Any], str] | None = None) -> None:
        self.sensitive_keys = set(sensitive_keys)
        self.masker = masker or (lambda val: "***")

    def scrub(self, payload: dict[str, Any]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for k, v in payload.items():
            if k in self.sensitive_keys:
                out[k] = self.masker(v)
            elif isinstance(v, dict):
                out[k] = self.scrub(v)
            else:
                out[k] = v
        return out


class AuditPlugin:
    """Subscribes to all events on the EventBus and appends redacted audit entries."""

    def __init__(self, redactor: Redactor, formatter: Callable[[Event, dict[str, Any]], str] | None = None) -> None:
        self.redactor = redactor
        self.formatter = formatter or (lambda ev, p: f"[{ev.source}] {ev.topic}: {p}")
        self.entries: list[str] = []

    def record(self, event: Event) -> str:
        clean = self.redactor.scrub(event.payload)
        line = self.formatter(event, clean)
        self.entries.append(line)
        return line

    def attach(self, bus: EventBus) -> None:
        bus.subscribe("*", self.record, priority=-10)
