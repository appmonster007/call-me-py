"""Middleware wraps a batch handler with cross-cutting behaviour: timing and error isolation."""
from __future__ import annotations

import functools
import logging
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field

from ..errors import BeaconError
from ..models import Reading

Handler = Callable[[list[Reading]], list[Reading]]
Middleware = Callable[[Handler], Handler]

log = logging.getLogger("beacon.pipeline")


@dataclass
class Timings:
    """Accumulated wall time and call counts per stage name."""

    seconds: dict[str, float] = field(default_factory=dict)
    calls: dict[str, int] = field(default_factory=dict)

    def record(self, name: str, elapsed: float) -> None:
        """Add one call of ``name`` that took ``elapsed`` seconds."""
        self.seconds[name] = self.seconds.get(name, 0.0) + elapsed
        self.calls[name] = self.calls.get(name, 0) + 1

    def slowest(self) -> str | None:
        """Return the name of the stage with the largest total time, if any."""
        return max(self.seconds, key=self.seconds.__getitem__, default=None)


def timed(name: str, timings: Timings, clock: Callable[[], float] = time.perf_counter) -> Middleware:
    """Middleware recording how long the wrapped handler takes, under ``name``."""

    def middleware(next_handler: Handler) -> Handler:
        def handle(batch: list[Reading]) -> list[Reading]:
            start = clock()
            out = next_handler(batch)
            timings.record(name, clock() - start)
            return out

        return handle

    return middleware


def guarded(on_error: Callable[[BeaconError, list[Reading]], None]) -> Middleware:
    """Middleware turning a ``BeaconError`` from the handler into an empty batch plus a call to ``on_error``."""

    def middleware(next_handler: Handler) -> Handler:
        def handle(batch: list[Reading]) -> list[Reading]:
            try:
                return next_handler(batch)
            except BeaconError as exc:
                log.warning("dropping batch of %d readings: %s", len(batch), exc)
                on_error(exc, batch)
                return []

        return handle

    return middleware


def chain(handler: Handler, middlewares: Sequence[Middleware]) -> Handler:
    """Wrap ``handler`` in ``middlewares``. The first middleware is the outermost one."""
    return functools.reduce(lambda inner, mw: mw(inner), reversed(middlewares), handler)
