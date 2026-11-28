"""Reducers: functions from a sequence of values to one number, and the table of named ones."""
from __future__ import annotations

import math
from collections.abc import Callable, Iterable, Mapping, Sequence

Reducer = Callable[[Sequence[float]], float]


def mean(values: Sequence[float]) -> float:
    """Return the arithmetic mean, or 0.0 for an empty sequence."""
    return sum(values) / len(values) if values else 0.0


def stddev(values: Sequence[float]) -> float:
    """Return the population standard deviation, or 0.0 for fewer than two values."""
    if len(values) < 2:
        return 0.0
    mu = mean(values)
    return math.sqrt(sum((v - mu) ** 2 for v in values) / len(values))


def value_range(values: Sequence[float]) -> float:
    """Return ``max - min``, or 0.0 for an empty sequence."""
    return max(values) - min(values) if values else 0.0


def percentile(p: float) -> Reducer:
    """Return a reducer giving the nearest-rank ``p``-th percentile, where ``0 < p <= 1``."""
    if not 0 < p <= 1:
        raise ValueError(f"percentile must be in (0, 1], got {p}")

    def reduce(values: Sequence[float]) -> float:
        if not values:
            return 0.0
        ordered = sorted(values)
        rank = max(0, math.ceil(p * len(ordered)) - 1)
        return ordered[rank]

    return reduce


def ewma(alpha: float) -> Reducer:
    """Return a reducer for the exponentially weighted moving average of values given oldest first."""

    def reduce(values: Sequence[float]) -> float:
        if not values:
            return 0.0
        acc = values[0]
        for value in values[1:]:
            acc = alpha * value + (1 - alpha) * acc
        return acc

    return reduce


REDUCERS: dict[str, Reducer] = {
    "mean": mean,
    "min": min,
    "max": max,
    "p95": percentile(0.95),
    "ewma": ewma(0.3),
    "stddev": stddev,
    "range": value_range,
}


def reducer_table(names: Iterable[str]) -> dict[str, Reducer]:
    """Return the reducers called ``names``. An unknown name raises ``KeyError``."""
    return {name: REDUCERS[name] for name in names}


def summarize(values: Sequence[float], names: Iterable[str] | None = None) -> dict[str, float]:
    """Apply the named reducers (all of them by default) to ``values``."""
    chosen = tuple(REDUCERS) if names is None else tuple(names)
    return {name: REDUCERS[name](values) for name in chosen}


def rollup_summary(groups: Mapping[str, Sequence[float]], names: Iterable[str]) -> dict[str, dict[str, float]]:
    """Summarize each group of values with the named reducers, keyed by group."""
    wanted = tuple(names)
    return {key: summarize(values, wanted) for key, values in sorted(groups.items())}
