"""Rule predicates: a small expression tree over one device's recent signal values.

Predicates combine with ``&``, ``|`` and ``~``. Calling one with a :class:`SignalContext`
returns whether its condition holds.
"""
from __future__ import annotations

import functools
import operator
from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass, field

from ..errors import RuleError

OPERATORS: dict[str, Callable[[float, float], bool]] = {
    ">": operator.gt,
    ">=": operator.ge,
    "<": operator.lt,
    "<=": operator.le,
    "==": operator.eq,
}


@dataclass
class SignalContext:
    """What a rule may look at for one device at one moment."""

    device_id: str
    now: float
    latest: dict[str, float] = field(default_factory=dict)
    history: dict[str, list[float]] = field(default_factory=dict)
    last_seen: dict[str, float] = field(default_factory=dict)

    def value(self, signal: str) -> float | None:
        """Return the newest value of ``signal``, or None if it never reported."""
        return self.latest.get(signal)

    def change(self, signal: str, window: int) -> float | None:
        """Return the newest value minus the value ``window`` samples earlier, or None without enough history."""
        values = self.history.get(signal, [])
        if len(values) <= window:
            return None
        return values[-1] - values[-1 - window]

    def age(self, signal: str) -> float | None:
        """Return seconds since ``signal`` last reported, or None if it never did."""
        ts = self.last_seen.get(signal)
        return None if ts is None else self.now - ts


class Predicate(ABC):
    """Base class of rule predicates. Subclasses implement :meth:`__call__`."""

    @abstractmethod
    def __call__(self, ctx: SignalContext) -> bool:
        """Return whether the condition holds in ``ctx``."""

    def __and__(self, other: Predicate) -> Predicate:
        return AllOf((self, other))

    def __or__(self, other: Predicate) -> Predicate:
        return AnyOf((self, other))

    def __invert__(self) -> Predicate:
        return Not(self)


class Compare(Predicate):
    """The newest value of ``signal`` compares with ``threshold`` under ``op``. A missing value is False."""

    def __init__(self, signal: str, op: str, threshold: float) -> None:
        if op not in OPERATORS:
            raise RuleError(f"unknown operator {op!r}")
        self.signal = signal
        self.op = op
        self.threshold = threshold

    def __call__(self, ctx: SignalContext) -> bool:
        current = ctx.value(self.signal)
        return current is not None and OPERATORS[self.op](current, self.threshold)


class Rising(Predicate):
    """``signal`` went up by at least ``delta`` over the last ``window`` samples."""

    def __init__(self, signal: str, window: int, delta: float) -> None:
        self.signal = signal
        self.window = window
        self.delta = delta

    def __call__(self, ctx: SignalContext) -> bool:
        change = ctx.change(self.signal, self.window)
        return change is not None and change >= self.delta


class Falling(Predicate):
    """``signal`` went down by at least ``delta`` over the last ``window`` samples."""

    def __init__(self, signal: str, window: int, delta: float) -> None:
        self.signal = signal
        self.window = window
        self.delta = delta

    def __call__(self, ctx: SignalContext) -> bool:
        change = ctx.change(self.signal, self.window)
        return change is not None and change <= -self.delta


class Stale(Predicate):
    """``signal`` has not reported for more than ``seconds``, or has never reported."""

    def __init__(self, signal: str, seconds: float) -> None:
        self.signal = signal
        self.seconds = seconds

    def __call__(self, ctx: SignalContext) -> bool:
        age = ctx.age(self.signal)
        return age is None or age > self.seconds


class Flat(Predicate):
    """The last ``window`` samples of ``signal`` vary by less than ``tolerance``: a stuck sensor."""

    def __init__(self, signal: str, window: int, tolerance: float) -> None:
        self.signal = signal
        self.window = window
        self.tolerance = tolerance

    def __call__(self, ctx: SignalContext) -> bool:
        values = ctx.history.get(self.signal, [])
        if len(values) < self.window:
            return False
        recent = values[-self.window:]
        return max(recent) - min(recent) < self.tolerance


class AllOf(Predicate):
    """True when every part is true."""

    def __init__(self, parts: tuple[Predicate, ...]) -> None:
        self.parts = parts

    def __call__(self, ctx: SignalContext) -> bool:
        return all(part(ctx) for part in self.parts)


class AnyOf(Predicate):
    """True when at least one part is true."""

    def __init__(self, parts: tuple[Predicate, ...]) -> None:
        self.parts = parts

    def __call__(self, ctx: SignalContext) -> bool:
        return any(part(ctx) for part in self.parts)


class Not(Predicate):
    """Negation of ``inner``."""

    def __init__(self, inner: Predicate) -> None:
        self.inner = inner

    def __call__(self, ctx: SignalContext) -> bool:
        return not self.inner(ctx)


@functools.singledispatch
def describe(pred: Predicate) -> str:
    """Return a short human-readable form of ``pred`` for alert messages."""
    return type(pred).__name__.lower()


@describe.register
def _(pred: Compare) -> str:
    return f"{pred.signal} {pred.op} {pred.threshold:g}"


@describe.register
def _(pred: Rising) -> str:
    return f"{pred.signal} rose by {pred.delta:g} in {pred.window} samples"


@describe.register
def _(pred: Falling) -> str:
    return f"{pred.signal} fell by {pred.delta:g} in {pred.window} samples"


@describe.register
def _(pred: Stale) -> str:
    return f"{pred.signal} silent for {pred.seconds:g}s"


@describe.register
def _(pred: Flat) -> str:
    return f"{pred.signal} flat over {pred.window} samples"


@describe.register
def _(pred: AllOf) -> str:
    return " and ".join(f"({describe(part)})" for part in pred.parts)


@describe.register
def _(pred: AnyOf) -> str:
    return " or ".join(f"({describe(part)})" for part in pred.parts)


@describe.register
def _(pred: Not) -> str:
    return f"not ({describe(pred.inner)})"
