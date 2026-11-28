"""Publish-subscribe event bus with middleware, filtering, and wildcard topics."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Event:
    """Domain event dispatched across loosely coupled Forge plugins and services."""

    topic: str
    payload: dict[str, Any]
    source: str = "system"
    correlation_id: str = ""
    tags: list[str] = field(default_factory=list)

    def with_tag(self, tag: str) -> Event:
        return Event(
            topic=self.topic,
            payload=dict(self.payload),
            source=self.source,
            correlation_id=self.correlation_id,
            tags=[*self.tags, tag],
        )


@dataclass
class Subscription:
    """Single subscriber entry on an EventBus."""

    topic: str
    handler: Callable[[Event], Any]
    predicate: Callable[[Event], bool] | None = None
    priority: int = 0

    def matches(self, event: Event) -> bool:
        if self.topic != "*" and self.topic != event.topic:
            if not (self.topic.endswith(".*") and event.topic.startswith(self.topic[:-1])):
                return False
        if self.predicate is not None:
            return bool(self.predicate(event))
        return True

    def deliver(self, event: Event) -> Any:
        return self.handler(event)


class EventBus:
    """Synchronous event bus supporting middleware chains and topic subscriptions."""

    def __init__(self) -> None:
        self._subs: list[Subscription] = []
        self._middleware: list[Callable[[Event, Callable[[Event], list[Any]]], list[Any]]] = []
        self.history: list[Event] = []

    def use(self, mw: Callable[[Event, Callable[[Event], list[Any]]], list[Any]]) -> None:
        self._middleware.append(mw)

    def subscribe(
        self,
        topic: str,
        handler: Callable[[Event], Any],
        *,
        predicate: Callable[[Event], bool] | None = None,
        priority: int = 0,
    ) -> Subscription:
        sub = Subscription(topic=topic, handler=handler, predicate=predicate, priority=priority)
        self._subs.append(sub)
        return sub

    def on(self, topic: str, *, priority: int = 0) -> Callable[[Callable[[Event], Any]], Callable[[Event], Any]]:
        """Decorator to subscribe a handler to `topic`."""

        def register(fn: Callable[[Event], Any]) -> Callable[[Event], Any]:
            self.subscribe(topic, fn, priority=priority)
            return fn

        return register

    def _deliver_all(self, event: Event) -> list[Any]:
        self.history.append(event)
        ordered = sorted(self._subs, key=lambda s: s.priority, reverse=True)
        results: list[Any] = []
        for sub in ordered:
            if sub.matches(event):
                results.append(sub.deliver(event))
        return results

    def emit(self, event: Event) -> list[Any]:
        runner: Callable[[Event], list[Any]] = self._deliver_all
        for mw in reversed(self._middleware):
            prev = runner

            def step(ev: Event, m: Any = mw, nxt: Any = prev) -> list[Any]:
                return m(ev, nxt)

            runner = step
        return runner(event)

    def publish(self, topic: str, payload: dict[str, Any], *, source: str = "system") -> list[Any]:
        return self.emit(Event(topic=topic, payload=payload, source=source))


def tag_middleware(tag: str) -> Callable[[Event, Callable[[Event], list[Any]]], list[Any]]:
    """Build a middleware that tags every event passing through the bus."""

    def apply(event: Event, nxt: Callable[[Event], list[Any]]) -> list[Any]:
        return nxt(event.with_tag(tag))

    return apply


def filter_middleware(allow: Callable[[Event], bool]) -> Callable[[Event, Callable[[Event], list[Any]]], list[Any]]:
    """Build a middleware that drops events rejected by `allow`."""

    def apply(event: Event, nxt: Callable[[Event], list[Any]]) -> list[Any]:
        if not allow(event):
            return []
        return nxt(event)

    return apply
