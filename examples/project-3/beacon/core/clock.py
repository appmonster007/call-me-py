"""Clocks: the source of "now" for the services, so that simulations can run on a manual clock."""
from __future__ import annotations

import time
from typing import Protocol


class Clock(Protocol):
    """Anything callable without arguments that returns Unix time in seconds."""

    def __call__(self) -> float:
        """Return the current time."""


class SystemClock:
    """Wall-clock time."""

    def __call__(self) -> float:
        """Return ``time.time()``."""
        return time.time()


class ManualClock:
    """A clock that moves only when :meth:`advance` is called. Used by simulations and tests."""

    def __init__(self, start: float = 0.0) -> None:
        self._now = start

    def __call__(self) -> float:
        """Return the current simulated time."""
        return self._now

    def advance(self, seconds: float) -> float:
        """Move the clock forward by ``seconds`` and return the new time; negative steps are refused."""
        if seconds < 0:
            raise ValueError("a clock cannot go backwards")
        self._now += seconds
        return self._now
