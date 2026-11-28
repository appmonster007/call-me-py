"""In-process publish/subscribe bus. Services announce what happened; other services react."""
from __future__ import annotations

from collections import defaultdict, deque
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

Handler = Callable[[Any], None]


@dataclass(frozen=True)
class Subscription:
    """One handler registered for a topic. Higher ``priority`` values run first."""

    topic: str
    handler: Handler
    priority: int = 0


class EventBus:
    """Deliver payloads to the handlers subscribed to a topic.

    The bus keeps the last ``history`` messages for diagnostics. A handler that raises stops
    the delivery and the error propagates to the publisher.
    """

    def __init__(self, history: int = 200) -> None:
        self._subscriptions: dict[str, list[Subscription]] = defaultdict(list)
        self._history: deque[tuple[str, Any]] = deque(maxlen=history)

    def subscribe(self, topic: str, handler: Handler, *, priority: int = 0) -> Subscription:
        """Register ``handler`` for ``topic`` and return the subscription."""
        sub = Subscription(topic, handler, priority)
        bucket = self._subscriptions[topic]
        bucket.append(sub)
        bucket.sort(key=lambda s: -s.priority)
        return sub

    def on(self, topic: str, *, priority: int = 0) -> Callable[[Handler], Handler]:
        """Decorator form of :meth:`subscribe`; the decorated function is returned unchanged."""

        def decorator(handler: Handler) -> Handler:
            self.subscribe(topic, handler, priority=priority)
            return handler

        return decorator

    def publish(self, topic: str, payload: Any) -> int:
        """Deliver ``payload`` to every subscriber of ``topic`` and return how many handlers ran."""
        self._history.append((topic, payload))
        delivered = 0
        for sub in list(self._subscriptions.get(topic, ())):
            sub.handler(payload)
            delivered += 1
        return delivered

    def recent(self, topic: str | None = None) -> list[tuple[str, Any]]:
        """Return the retained messages, optionally only those published on ``topic``."""
        return [item for item in self._history if topic is None or item[0] == topic]
