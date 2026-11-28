"""Multi-channel notification delivery with template rendering and routing."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from ..core.events import Event, EventBus


@dataclass
class Message:
    """Rendered outbound notification."""

    channel: str
    recipient: str
    subject: str
    body: str


class TemplateEngine:
    """Renders named notification templates using formatter callbacks."""

    def __init__(self) -> None:
        self._templates: dict[str, Callable[[dict[str, Any]], tuple[str, str]]] = {}

    def register(self, name: str, renderer: Callable[[dict[str, Any]], tuple[str, str]]) -> None:
        self._templates[name] = renderer

    def render(self, name: str, payload: dict[str, Any]) -> tuple[str, str]:
        renderer = self._templates.get(name)
        if renderer is None:
            return (f"Event: {name}", str(payload))
        return renderer(payload)


class Notifier:
    """Base notification channel."""

    channel: str = "base"

    def __init__(self) -> None:
        self.sent: list[Message] = []

    def format_body(self, body: str) -> str:
        return body

    def send(self, recipient: str, subject: str, body: str) -> Message:
        msg = Message(channel=self.channel, recipient=recipient, subject=subject, body=self.format_body(body))
        self.sent.append(msg)
        return msg


class EmailNotifier(Notifier):
    channel = "email"

    def format_body(self, body: str) -> str:
        return f"[EMAIL]\n{body}\n-- Forge"


class SmsNotifier(Notifier):
    channel = "sms"

    def format_body(self, body: str) -> str:
        return body[:140]


class WebhookNotifier(Notifier):
    channel = "webhook"

    def format_body(self, body: str) -> str:
        return f'{{"text": "{body}"}}'


class DigestNotifier(Notifier):
    """Buffers messages and flushes them as a single digest notification."""

    channel = "digest"

    def __init__(self, downstream: Notifier) -> None:
        super().__init__()
        self.downstream = downstream
        self.buffer: list[str] = []

    def send(self, recipient: str, subject: str, body: str) -> Message:
        self.buffer.append(f"{subject}: {body}")
        return super().send(recipient, subject, body)

    def flush(self, recipient: str) -> Message | None:
        if not self.buffer:
            return None
        combined = "\n".join(self.buffer)
        self.buffer.clear()
        return self.downstream.send(recipient, "Forge Digest", combined)


class NotificationHub:
    """Subscribes to domain events and fans out templated messages to channels."""

    def __init__(self, templates: TemplateEngine, channels: list[Notifier]) -> None:
        self.templates = templates
        self.channels = list(channels)

    def notify(self, template_name: str, recipient: str, payload: dict[str, Any]) -> list[Message]:
        subject, body = self.templates.render(template_name, payload)
        return [ch.send(recipient, subject, body) for ch in self.channels]

    def attach(self, bus: EventBus) -> None:
        def on_captured(ev: Event) -> None:
            self.notify("order_paid", "customer@forge.local", ev.payload)

        def on_dispatched(ev: Event) -> None:
            self.notify("order_shipped", "customer@forge.local", ev.payload)

        bus.subscribe("billing.captured", on_captured)
        bus.subscribe("fulfillment.dispatched", on_dispatched)


def default_templates() -> TemplateEngine:
    """Create a TemplateEngine loaded with standard transactional templates."""
    eng = TemplateEngine()
    eng.register("order_paid", lambda p: (f"Paid {p.get('order_id')}", f"Charged {p.get('total_cents')}c via {p.get('gateway')}"))
    eng.register("order_shipped", lambda p: (f"Shipped {p.get('order_id')}", f"Carrier {p.get('carrier')} tracking {p.get('tracking')}"))
    eng.register("fraud_alert", lambda p: ("Risk Alert", f"Order {p.get('order_id')} flagged with score {p.get('score')}"))
    return eng
