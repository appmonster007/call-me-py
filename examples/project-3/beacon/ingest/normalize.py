"""Unit conversion to canonical units, and canonical spelling of signal names."""
from __future__ import annotations

from collections.abc import Callable, Iterable

from ..models import Reading, Unit

Converter = Callable[[float], float]

CANONICAL_UNIT: dict[Unit, Unit] = {
    Unit.FAHRENHEIT: Unit.CELSIUS,
    Unit.KELVIN: Unit.CELSIUS,
    Unit.MILLIVOLT: Unit.VOLT,
    Unit.PASCAL: Unit.HECTOPASCAL,
}

CONVERTERS: dict[tuple[Unit, Unit], Converter] = {
    (Unit.FAHRENHEIT, Unit.CELSIUS): lambda v: (v - 32.0) * 5.0 / 9.0,
    (Unit.KELVIN, Unit.CELSIUS): lambda v: v - 273.15,
    (Unit.MILLIVOLT, Unit.VOLT): lambda v: v / 1000.0,
    (Unit.PASCAL, Unit.HECTOPASCAL): lambda v: v / 100.0,
}

SIGNAL_ALIASES: dict[str, str] = {
    "temp": "temperature",
    "t": "temperature",
    "hum": "humidity",
    "rh": "humidity",
    "press": "pressure",
    "batt": "battery_voltage",
    "vbat": "battery_voltage",
    "wind": "wind_speed",
}


def normalize(reading: Reading) -> Reading:
    """Return ``reading`` in its canonical unit. Units without a conversion pass through unchanged."""
    target = CANONICAL_UNIT.get(reading.unit, reading.unit)
    if target is reading.unit:
        return reading
    convert = CONVERTERS[(reading.unit, target)]
    return reading.with_value(convert(reading.value), target)


def canonical_signal(name: str) -> str:
    """Return the canonical spelling of a signal name: lower case, words joined by ``_``, aliases resolved."""
    words = "_".join(name.strip().lower().replace("-", " ").split())
    return SIGNAL_ALIASES.get(words, words)


def canonicalize(readings: Iterable[Reading]) -> list[Reading]:
    """Apply :func:`canonical_signal` and :func:`normalize` to every reading."""
    return [normalize(r.renamed(canonical_signal(r.signal))) for r in readings]
