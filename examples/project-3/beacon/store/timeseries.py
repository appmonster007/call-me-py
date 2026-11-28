"""Time series kept in fixed-size buckets per (device, signal), with rollups through reducers."""
from __future__ import annotations

from collections import defaultdict

from ..analytics import Reducer
from ..models import Reading

SeriesKey = tuple[str, str]


class SeriesStore:
    """Hold the values of each series, grouped into buckets of ``bucket_seconds``.

    Buckets older than ``retention_seconds`` before the newest reading of their series are
    dropped whenever that series grows.
    """

    def __init__(self, bucket_seconds: int = 60, retention_seconds: float = 86400.0) -> None:
        self.bucket_seconds = bucket_seconds
        self.retention_seconds = retention_seconds
        self._series: dict[SeriesKey, dict[float, list[float]]] = defaultdict(lambda: defaultdict(list))
        self._newest: dict[SeriesKey, float] = {}
        self._last_ts: dict[SeriesKey, float] = {}

    def append(self, reading: Reading) -> None:
        """Add one reading to its series and evict buckets that fell out of retention."""
        key = (reading.device_id, reading.signal)
        start = (reading.ts // self.bucket_seconds) * self.bucket_seconds
        self._series[key][start].append(reading.value)
        self._last_ts[key] = reading.ts
        newest = max(reading.ts, self._newest.get(key, reading.ts))
        self._newest[key] = newest
        self._evict(key, newest)

    def _evict(self, key: SeriesKey, newest: float) -> None:
        buckets = self._series[key]
        cutoff = newest - self.retention_seconds
        for start in [s for s in buckets if s < cutoff]:
            del buckets[start]

    def values(self, device_id: str, signal: str) -> list[float]:
        """Return every retained value of the series, oldest bucket first."""
        buckets = self._series.get((device_id, signal), {})
        return [v for start in sorted(buckets) for v in buckets[start]]

    def last_timestamp(self, device_id: str, signal: str) -> float | None:
        """Return the timestamp of the newest reading of the series, or None."""
        return self._last_ts.get((device_id, signal))

    def rollup(self, device_id: str, signal: str, reducer: Reducer) -> dict[float, float]:
        """Return ``{bucket_start: reducer(values in bucket)}`` in time order."""
        buckets = self._series.get((device_id, signal), {})
        return {start: reducer(buckets[start]) for start in sorted(buckets)}

    def keys_for(self, device_id: str) -> list[SeriesKey]:
        """Return the (device, signal) keys of ``device_id``, sorted by signal."""
        return sorted(key for key in self._series if key[0] == device_id)

    def series_count(self) -> int:
        """Return how many (device, signal) series exist."""
        return len(self._series)
