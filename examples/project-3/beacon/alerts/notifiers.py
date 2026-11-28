"""Notification channels, and the dispatcher that routes alerts to them by severity."""
from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from collections.abc import Callable, Iterable, Mapping
from typing import Any

from ..core import retry
from ..errors import BeaconError
from ..models import Alert, Severity

log = logging.getLogger("beacon.alerts")

Transport = Callable[[str, dict[str, Any]], None]


class Notifier(ABC):
    """A way of telling somebody about an alert. ``channel`` is the name used in routes."""

    channel: str = "abstract"

    @abstractmethod
    def deliver(self, alert: Alert) -> None:
        """Send ``alert``. Raise ``BeaconError`` if it could not be sent."""

    def accepts(self, alert: Alert) -> bool:
        """Return whether this channel wants ``alert`` at all. Channels accept everything by default."""
        return True

    def send(self, alert: Alert) -> bool:
        """Deliver ``alert`` and return whether it went out. Failures are logged, not raised."""
        try:
            self.deliver(alert)
            return True
        except BeaconError as exc:
            log.error("%s channel failed for %s: %s", self.channel, alert.alert_id, exc)
            return False


class LogNotifier(Notifier):
    """Write alerts to the application log."""

    channel = "log"

    def deliver(self, alert: Alert) -> None:
        """Log the alert at INFO level."""
        log.info("[%s] %s %s: %s", alert.severity.name, alert.alert_id, alert.device_id, alert.message)


class RecordingTransport:
    """A transport for tests and demos: keeps every request, and fails the first ``failures`` calls."""

    def __init__(self, failures: int = 0) -> None:
        self.failures = failures
        self.requests: list[tuple[str, dict[str, Any]]] = []

    def __call__(self, url: str, payload: dict[str, Any]) -> None:
        """Record the request, or raise ``BeaconError`` while failures remain."""
        if self.failures > 0:
            self.failures -= 1
            raise BeaconError(f"transport unavailable for {url}")
        self.requests.append((url, payload))


class WebhookNotifier(Notifier):
    """POST alerts as JSON to ``url`` through ``transport``, retrying transient failures."""

    channel = "webhook"

    def __init__(self, url: str, transport: Transport) -> None:
        self.url = url
        self.transport = transport
        self.sent = 0

    def deliver(self, alert: Alert) -> None:
        """Post the alert's payload; retried a few times before giving up."""
        self._post(self._payload(alert))
        self.sent += 1

    @retry(3, on=(BeaconError,))
    def _post(self, payload: dict[str, Any]) -> None:
        self.transport(self.url, payload)

    @staticmethod
    def _payload(alert: Alert) -> dict[str, Any]:
        return {
            "id": alert.alert_id,
            "rule": alert.rule,
            "device": alert.device_id,
            "severity": alert.severity.name,
            "message": alert.message,
        }


class PagerNotifier(Notifier):
    """Page the on-call rota, but only for alerts at or above ``min_severity``."""

    channel = "pager"

    def __init__(self, rota: str, min_severity: Severity = Severity.PAGE) -> None:
        self.rota = rota
        self.min_severity = min_severity
        self.pages: list[str] = []

    def accepts(self, alert: Alert) -> bool:
        """Accept alerts at or above the paging threshold."""
        return alert.severity >= self.min_severity

    def deliver(self, alert: Alert) -> None:
        """Record a page for the rota."""
        self.pages.append(f"{self.rota}:{alert.alert_id}")


class Dispatcher:
    """Route alerts to channels. ``routes`` maps a severity to the channels that hear about it.

    An alert reaches the channels of every route whose severity it meets or exceeds.
    """

    def __init__(self, notifiers: Iterable[Notifier], routes: Mapping[Severity, tuple[str, ...]]) -> None:
        self._by_channel: dict[str, Notifier] = {n.channel: n for n in notifiers}
        self._routes: dict[Severity, tuple[str, ...]] = dict(routes)

    def channels_for(self, severity: Severity) -> list[str]:
        """Return the channels for ``severity`` in route order, without duplicates."""
        wanted: list[str] = []
        for level, channels in sorted(self._routes.items()):
            if level <= severity:
                wanted.extend(channels)
        return list(dict.fromkeys(wanted))

    def send_to(self, alert: Alert, channels: Iterable[str]) -> dict[str, bool]:
        """Send ``alert`` to the named channels and return ``{channel: delivered}``.

        A channel that does not accept the alert is skipped. An unknown channel counts as failed.
        """
        results: dict[str, bool] = {}
        for name in channels:
            notifier = self._by_channel.get(name)
            if notifier is None:
                results[name] = False
            elif notifier.accepts(alert):
                results[name] = notifier.send(alert)
        return results

    def dispatch(self, alert: Alert) -> dict[str, bool]:
        """Send ``alert`` to every channel its severity routes to."""
        return self.send_to(alert, self.channels_for(alert.severity))
