"""Validators: checks that return ``Ok`` or ``Err``, chained so that the first failure wins."""
from __future__ import annotations

import math
from collections.abc import Callable, Iterable, Mapping, Sequence
from typing import Any

from ..core import Err, Ok, Result
from ..models import Reading

Validator = Callable[[Reading], Result[Reading]]

PLAUSIBLE_RANGES: dict[str, tuple[float, float]] = {
    "temperature": (-60.0, 85.0),
    "humidity": (0.0, 100.0),
    "pressure": (300.0, 1100.0),
    "battery_voltage": (2.0, 5.5),
    "wind_speed": (0.0, 120.0),
}


def finite() -> Validator:
    """Reject NaN and infinite values, which some gateways send after a sensor fault."""

    def check(reading: Reading) -> Result[Reading]:
        if math.isfinite(reading.value):
            return Ok(reading)
        return Err(f"{reading.signal} is not finite")

    return check


def not_in_future(now: Callable[[], float], slack: float = 5.0) -> Validator:
    """Reject readings stamped more than ``slack`` seconds after ``now()``."""

    def check(reading: Reading) -> Result[Reading]:
        if reading.ts <= now() + slack:
            return Ok(reading)
        return Err(f"timestamp {reading.ts:.0f} is in the future")

    return check


def in_range(low: float, high: float) -> Validator:
    """Reject values outside the closed interval ``[low, high]``."""

    def check(reading: Reading) -> Result[Reading]:
        if low <= reading.value <= high:
            return Ok(reading)
        return Err(f"{reading.signal}={reading.value} outside [{low}, {high}]")

    return check


def by_signal(ranges: Mapping[str, tuple[float, float]]) -> Validator:
    """Apply the range registered for each signal. Signals without a range pass."""
    checks: dict[str, Validator] = {name: in_range(low, high) for name, (low, high) in ranges.items()}

    def check(reading: Reading) -> Result[Reading]:
        fn = checks.get(reading.signal)
        return Ok(reading) if fn is None else fn(reading)

    return check


def known_device(device_ids: Iterable[str]) -> Validator:
    """Reject readings from devices that are not in ``device_ids``."""
    known = frozenset(device_ids)

    def check(reading: Reading) -> Result[Reading]:
        if reading.device_id in known:
            return Ok(reading)
        return Err(f"unknown device {reading.device_id}")

    return check


def default_validators(now: Callable[[], float], known_devices: Iterable[str] | None = None) -> list[Validator]:
    """Return the standard chain: finiteness, timestamp, plausible ranges and, if given, registration."""
    chain: list[Validator] = [finite(), not_in_future(now), by_signal(PLAUSIBLE_RANGES)]
    if known_devices is not None:
        chain.append(known_device(known_devices))
    return chain


def run_validators(reading: Reading, validators: Sequence[Validator]) -> Result[Reading]:
    """Run ``validators`` in order on one reading and return the first ``Err``, or ``Ok`` of the reading."""
    result: Any = Ok(reading)
    for validator in validators:
        result = result.and_then(validator)
    return result


def validate_all(readings: Sequence[Reading], validators: Sequence[Validator]) -> tuple[list[Reading], list[str]]:
    """Split ``readings`` into the accepted ones and the messages describing the rejected ones."""
    accepted: list[Reading] = []
    rejected: list[str] = []
    for reading in readings:
        outcome = run_validators(reading, validators)
        if isinstance(outcome, Ok):
            accepted.append(outcome.value)
        else:
            rejected.append(f"{reading.device_id}: {outcome.error}")
    return accepted, rejected
