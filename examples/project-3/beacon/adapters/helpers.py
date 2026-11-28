"""Building blocks for calibration adapters. Each takes a reading and returns a new reading."""
from __future__ import annotations

from collections.abc import Callable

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
