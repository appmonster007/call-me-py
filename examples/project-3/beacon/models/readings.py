"""A sensor reading: one value of one signal from one device, with a unit."""
from __future__ import annotations

from dataclasses import dataclass, replace
from enum import Enum

from ..errors import DecodeError


class Unit(Enum):
    """Units a reading can be expressed in. The value is the symbol used on the wire."""

    CELSIUS = "degC"
    FAHRENHEIT = "degF"
    KELVIN = "K"
    PERCENT = "%"
    VOLT = "V"
    MILLIVOLT = "mV"
    PASCAL = "Pa"
    HECTOPASCAL = "hPa"
    METERS_PER_SECOND = "m/s"
    COUNT = "1"

    @classmethod
    def parse(cls, symbol: str) -> Unit:
        """Return the unit with this symbol; an empty symbol means :attr:`COUNT`.

        Raises ``DecodeError`` when no unit has the symbol.
        """
        text = symbol.strip() or "1"
        for unit in cls:
            if unit.value == text:
                return unit
        raise DecodeError(f"unknown unit {symbol!r}")


@dataclass(frozen=True)
class Reading:
    """One measurement. ``ts`` is Unix time in seconds."""

    ts: float
    device_id: str
    signal: str
    value: float
    unit: Unit = Unit.COUNT

    def with_value(self, value: float, unit: Unit) -> Reading:
        """Return a copy holding ``value`` expressed in ``unit``."""
        return replace(self, value=value, unit=unit)

    def renamed(self, signal: str) -> Reading:
        """Return a copy of this reading under another signal name."""
        return replace(self, signal=signal)
