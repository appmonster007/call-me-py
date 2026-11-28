"""Analytics: reducers over value sequences and the anomaly detectors built on them."""
from __future__ import annotations

from .anomaly import DETECTORS, Detector, build_detector, run_detectors
from .stats import REDUCERS, Reducer, ewma, mean, percentile, reducer_table, rollup_summary, stddev, summarize

__all__ = [
    "DETECTORS",
    "REDUCERS",
    "Detector",
    "Reducer",
    "build_detector",
    "ewma",
    "mean",
    "percentile",
    "reducer_table",
    "rollup_summary",
    "run_detectors",
    "stddev",
    "summarize",
]
