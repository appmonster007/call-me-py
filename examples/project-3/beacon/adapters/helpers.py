"""Building blocks for calibration adapters. Each takes a reading and returns a new reading."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from ..models import Reading

Adapter = Callable[[Reading], Reading]


def scaled(reading: Reading, gain: float) -> Reading:
    """Multiply the value by ``gain``, keeping the unit."""
    return reading.with_value(reading.value * gain, reading.unit)


def shifted(reading: Reading, offset: float) -> Reading:
    """Add ``offset`` to the value, keeping the unit."""
    return reading.with_value(reading.value + offset, reading.unit)


def bounded(reading: Reading, low: float, high: float) -> Reading:
    """Clamp the value into ``[low, high]``."""
    return reading.with_value(min(high, max(low, reading.value)), reading.unit)


def identity(reading: Reading) -> Reading:
    """Return the reading unchanged: the adapter of devices without a calibration."""
    return reading


def scale_shift_clamp(gain: float, offset: float, low: float, high: float, reading: Reading) -> Reading:
    """Apply the gain, the offset and the clamp, in that order, as one plain function."""
    return bounded(shifted(scaled(reading, gain), offset), low, high)


def linear(gain: float, offset: float, low: float, high: float) -> Adapter:
    """Return an adapter that closes over the four numbers and applies them to a reading."""

    def adapt(reading: Reading) -> Reading:
        return bounded(shifted(scaled(reading, gain), offset), low, high)

    return adapt


@dataclass(frozen=True)
class Calibrator:
    """A calibration held as a value: calling it applies the gain, the offset and the clamp."""

    gain: float
    offset: float
    low: float
    high: float

    def __call__(self, reading: Reading) -> Reading:
        """Apply this calibration to ``reading``."""
        return bounded(shifted(scaled(reading, self.gain), self.offset), self.low, self.high)


def calibrate(table: dict[str, Adapter], key: str) -> Callable[[Adapter], Adapter]:
    """Return a decorator that files the decorated adapter under ``key`` in ``table``.

    The decorated function is returned unchanged, so the decorator only registers it.
    """

    def register(fn: Adapter) -> Adapter:
        table[key] = fn
        return fn

    return register
