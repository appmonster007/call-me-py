"""Metrics collection, rollups, anomaly detection, and analytical report building."""
from __future__ import annotations

import itertools
import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from ..pipeline.runner import Pipeline
from ..pipeline.stages import AggregateStage, FilterStage, MapStage


@dataclass
class MetricPoint:
    """Single numeric observation with name and dimensions."""

    name: str
    value: float
    region: str = "eu-west"


class MetricCollector:
    """Collects counter and gauge metric points with optional listener callbacks."""

    def __init__(self) -> None:
        self.points: list[MetricPoint] = []
        self._listeners: list[Callable[[MetricPoint], None]] = []

    def add_listener(self, fn: Callable[[MetricPoint], None]) -> None:
        self._listeners.append(fn)

    def record(self, name: str, value: float, region: str = "eu-west") -> MetricPoint:
        pt = MetricPoint(name=name, value=float(value), region=region)
        self.points.append(pt)
        for listener in self._listeners:
            listener(pt)
        return pt


class AnomalyDetector:
    """Detects outlier metric series via pluggable scoring predicates."""

    def __init__(self, threshold: float = 2.0) -> None:
        self.threshold = threshold

    def mean_std(self, values: list[float]) -> tuple[float, float]:
        if not values:
            return (0.0, 0.0)
        mean = sum(values) / len(values)
        var = sum((v - mean) ** 2 for v in values) / len(values)
        return (mean, math.sqrt(var))

    def detect(self, points: list[MetricPoint]) -> list[MetricPoint]:
        vals = [p.value for p in points]
        mean, std = self.mean_std(vals)
        if std == 0.0:
            return []
        return [p for p in points if abs(p.value - mean) > self.threshold * std]


class RollupEngine:
    """Aggregates MetricPoint lists by name using a Pipeline of stages."""

    def __init__(self) -> None:
        self.pipeline = Pipeline(
            "metrics-rollup",
            [
                FilterStage("positive", lambda p: p.value >= 0.0),
                AggregateStage("summarize", lambda p: p.name.lower(), self._summarize_group),
            ],
        )

    def _summarize_group(self, name: str, group: list[MetricPoint]) -> dict[str, Any]:
        vals = [p.value for p in group]
        running = list(itertools.accumulate(vals))
        return {
            "metric": name,
            "count": len(vals),
            "sum": running[-1] if running else 0.0,
            "avg": (running[-1] / len(vals)) if vals else 0.0,
            "max": max(vals) if vals else 0.0,
        }

    def rollup(self, points: list[MetricPoint]) -> list[dict[str, Any]]:
        return self.pipeline.run(points)


class ReportBuilder:
    """Combines rollups, anomaly checks, and custom formatters into a final report."""

    def __init__(self, rollup_engine: RollupEngine, detector: AnomalyDetector) -> None:
        self.rollup_engine = rollup_engine
        self.detector = detector
        self._sections: list[tuple[str, Callable[[list[MetricPoint]], Any]]] = []

    def add_section(self, title: str, builder: Callable[[list[MetricPoint]], Any]) -> None:
        self._sections.append((title, builder))

    def build(self, collector: MetricCollector) -> dict[str, Any]:
        pts = collector.points
        report: dict[str, Any] = {
            "total_points": len(pts),
            "rollups": self.rollup_engine.rollup(pts),
            "anomalies": len(self.detector.detect(pts)),
        }
        for title, fn in self._sections:
            report[title] = fn(pts)
        return report
