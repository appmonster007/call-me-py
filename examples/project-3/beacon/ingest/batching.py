"""Batching and fixed time windows for readings."""
from __future__ import annotations

import itertools
from collections.abc import Iterable, Iterator
from typing import TypeVar

from ..models import Reading

T = TypeVar("T")


def batched(items: Iterable[T], size: int) -> Iterator[list[T]]:
    """Yield lists of at most ``size`` items, in order. Only the last list may be shorter."""
    batch: list[T] = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


def windows(readings: Iterable[Reading], seconds: int) -> Iterator[tuple[float, list[Reading]]]:
    """Group readings into fixed windows of ``seconds`` by timestamp, oldest window first."""

    def bucket(reading: Reading) -> float:
        return (reading.ts // seconds) * seconds

    ordered = sorted(readings, key=lambda r: r.ts)
    for start, group in itertools.groupby(ordered, key=bucket):
        yield start, list(group)
