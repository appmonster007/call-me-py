"""Generic building blocks: higher-order helpers, results, the event bus, registries and clocks."""
from __future__ import annotations

from .clock import Clock, ManualClock, SystemClock
from .combinators import apply_all, branch, compose, curry, fanout, identity, memoize, partial_right, pipe, retry
from .events import EventBus, Subscription
from .registry import Registry
from .result import Err, Ok, Result, collect, try_call

__all__ = [
    "Clock",
    "Err",
    "EventBus",
    "ManualClock",
    "Ok",
    "Registry",
    "Result",
    "Subscription",
    "SystemClock",
    "apply_all",
    "branch",
    "collect",
    "compose",
    "curry",
    "fanout",
    "identity",
    "memoize",
    "partial_right",
    "pipe",
    "retry",
    "try_call",
]
