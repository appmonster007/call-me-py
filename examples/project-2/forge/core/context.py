"""Execution context, scoped tracing spans, and resource budgets."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Budget:
    """Tracks remaining work units for a request or batch execution."""

    limit: int
    used: int = 0

    def consume(self, amount: int = 1) -> bool:
        if self.used + amount > self.limit:
            return False
        self.used += amount
        return True

    def remaining(self) -> int:
        return max(0, self.limit - self.used)

    def __bool__(self) -> bool:
        return self.remaining() > 0


class Span:
    """Context manager representing one named execution span."""

    def __init__(self, ctx: ExecutionContext, name: str, metadata: dict[str, Any] | None = None) -> None:
        self.ctx = ctx
        self.name = name
        self.metadata = metadata or {}
        self.closed = False

    def __enter__(self) -> Span:
        self.ctx.enter_span(self)
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> bool:
        self.closed = True
        self.ctx.exit_span(self, exc)
        return False


@dataclass
class ExecutionContext:
    """Per-operation context threaded through handlers, services, and repositories."""

    request_id: str
    actor_id: str
    budget: Budget = field(default_factory=lambda: Budget(100))
    attributes: dict[str, Any] = field(default_factory=dict)
    spans: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    _active: list[Span] = field(default_factory=list)

    def span(self, name: str, metadata: dict[str, Any] | None = None) -> Span:
        return Span(self, name, metadata)

    def enter_span(self, span: Span) -> None:
        self._active.append(span)
        self.spans.append(span.name)
        self.budget.consume(1)

    def exit_span(self, span: Span, exc: Exception | None = None) -> None:
        if self._active and self._active[-1] is span:
            self._active.pop()
        if exc is not None:
            self.errors.append(str(exc))

    def set_attr(self, key: str, value: Any) -> None:
        self.attributes[key] = value

    def get_attr(self, key: str, default: Any = None) -> Any:
        return self.attributes.get(key, default)

    def child(self, suffix: str) -> ExecutionContext:
        return ExecutionContext(
            request_id=f"{self.request_id}.{suffix}",
            actor_id=self.actor_id,
            budget=Budget(self.budget.remaining()),
            attributes=dict(self.attributes),
        )


def with_context(ctx: ExecutionContext, span_name: str, fn: Callable[[ExecutionContext], Any]) -> Any:
    """Execute `fn(ctx)` inside a named Span."""
    with ctx.span(span_name):
        return fn(ctx)
