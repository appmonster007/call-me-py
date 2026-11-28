"""Anomaly detectors: functions from a series to the indices of its suspicious samples.

Each detector is registered under a name, so the configuration can choose one by name.
"""
from __future__ import annotations

from collections.abc import Callable, Sequence

from ..core import Registry
from ..errors import ConfigError
from .stats import mean, percentile, stddev

Detector = Callable[[Sequence[float]], list[int]]
DETECTORS: Registry[Callable[..., Detector]] = Registry("detector")


@DETECTORS.register("zscore")
def zscore(threshold: float = 3.0) -> Detector:
    """Flag samples more than ``threshold`` standard deviations away from the mean."""

    def detect(series: Sequence[float]) -> list[int]:
        mu, sd = mean(series), stddev(series)
        if sd == 0.0:
            return []
        return [i for i, x in enumerate(series) if abs(x - mu) / sd > threshold]

    return detect


@DETECTORS.register("iqr")
def iqr(factor: float = 1.5) -> Detector:
    """Flag samples beyond the quartiles, each widened by ``factor`` times the interquartile range."""

    def detect(series: Sequence[float]) -> list[int]:
        if len(series) < 4:
            return []
        ordered = sorted(series)
        n = len(ordered)
        q1, q3 = ordered[n // 4], ordered[(3 * n) // 4]
        spread = factor * (q3 - q1)
        return [i for i, x in enumerate(series) if x < q1 - spread or x > q3 + spread]

    return detect


@DETECTORS.register("step")
def step_change(min_step: float = 5.0) -> Detector:
    """Flag samples that differ from their predecessor by at least ``min_step``."""

    def detect(series: Sequence[float]) -> list[int]:
        return [i for i in range(1, len(series)) if abs(series[i] - series[i - 1]) >= min_step]

    return detect


@DETECTORS.register("percentile_gate")
def percentile_gate(p: float = 0.99, margin: float = 1.1) -> Detector:
    """Flag samples above ``margin`` times the ``p``-th percentile of the series."""
    gate = percentile(p)

    def detect(series: Sequence[float]) -> list[int]:
        limit = gate(series) * margin
        return [i for i, x in enumerate(series) if x > limit]

    return detect


def build_detector(name: str, **params: float) -> Detector:
    """Return the detector registered as ``name``, built with ``params``.

    A parameter the factory does not take raises ``ConfigError``.
    """
    factory = DETECTORS.get(name)
    try:
        return factory(**params)
    except TypeError as exc:
        raise ConfigError(f"bad parameters for detector {name!r}: {exc}") from exc


def run_detectors(series: Sequence[float], names: Sequence[str]) -> dict[str, list[int]]:
    """Run each named detector with its default parameters and return the flagged indices."""
    return {name: build_detector(name)(series) for name in names}
