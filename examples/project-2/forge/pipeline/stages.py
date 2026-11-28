"""Composable pipeline stages operating over streams of records."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any


class RecordBatch:
    """Mutable envelope carrying records through pipeline stages."""

    def __init__(self) -> None:
        self.records: list[Any] = []
        self.steps_run = 0


class Stage:
    """Abstract base stage with lifecycle hooks and callable invocation."""

    def __init__(self, name: str) -> None:
        self.name = name

    def prepare(self) -> None:
        pass

    def process(self, batch: RecordBatch) -> list[Any]:
        raise NotImplementedError

    def finalize(self, batch: RecordBatch) -> RecordBatch:
        return batch

    def __call__(self, batch: RecordBatch) -> RecordBatch:
        self.prepare()
        batch.records = self.process(batch)
        batch.steps_run += 1
        return self.finalize(batch)


class MapStage(Stage):
    """Applies a unary transform function to every record."""

    def __init__(self, name: str, fn: Callable[[Any], Any]) -> None:
        super().__init__(name)
        self.fn = fn

    def process(self, batch: RecordBatch) -> list[Any]:
        return [self.fn(r) for r in batch.records]


class FilterStage(Stage):
    """Keeps only records satisfying a predicate."""

    def __init__(self, name: str, predicate: Callable[[Any], bool]) -> None:
        super().__init__(name)
        self.predicate = predicate

    def process(self, batch: RecordBatch) -> list[Any]:
        return [r for r in batch.records if self.predicate(r)]


class EnrichStage(Stage):
    """Merges derived fields produced by an enricher callback into dict records."""

    def __init__(self, name: str, enricher: Callable[[dict[str, Any]], dict[str, Any]]) -> None:
        super().__init__(name)
        self.enricher = enricher

    def process(self, batch: RecordBatch) -> list[Any]:
        out: list[Any] = []
        for rec in batch.records:
            extra = self.enricher(rec)
            merged = dict(rec)
            merged.update(extra)
            out.append(merged)
        return out


class BatchStage(Stage):
    """Chunks records into fixed-size batches and passes each chunk to a batch handler."""

    def __init__(self, name: str, size: int, handler: Callable[[list[Any]], list[Any]]) -> None:
        super().__init__(name)
        self.size = max(1, size)
        self.handler = handler

    def process(self, batch: RecordBatch) -> list[Any]:
        records = batch.records
        out: list[Any] = []
        for i in range(0, len(records), self.size):
            chunk = records[i : i + self.size]
            out.extend(self.handler(chunk))
        return out


class BranchStage(Stage):
    """Routes each record to either the left or right sub-stage based on a predicate."""

    def __init__(self, name: str, predicate: Callable[[Any], bool], left: Stage, right: Stage) -> None:
        super().__init__(name)
        self.predicate = predicate
        self.left = left
        self.right = right

    def process(self, batch: RecordBatch) -> list[Any]:
        yes = RecordBatch()
        yes.records = [r for r in batch.records if self.predicate(r)]
        no = RecordBatch()
        no.records = [r for r in batch.records if not self.predicate(r)]
        return self.left(yes).records + self.right(no).records


class AggregateStage(Stage):
    """Groups records by a key function and reduces each group."""

    def __init__(
        self,
        name: str,
        key_fn: Callable[[Any], Any],
        reducer: Callable[[Any, list[Any]], Any],
    ) -> None:
        super().__init__(name)
        self.key_fn = key_fn
        self.reducer = reducer

    def process(self, batch: RecordBatch) -> list[Any]:
        groups: dict[Any, list[Any]] = {}
        for rec in batch.records:
            groups.setdefault(self.key_fn(rec), []).append(rec)
        return [self.reducer(k, items) for k, items in groups.items()]
