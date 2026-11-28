"""Linear pipeline executor, DAG runner, and retry policies."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ..core.context import ExecutionContext
from ..errors import PipelineError
from .stages import RecordBatch, Stage


class RetryStrategy:
    """Executes a stage callable with configurable retries and error hook."""

    def __init__(self, max_attempts: int = 2, on_retry: Callable[[str, int, Exception], None] | None = None) -> None:
        self.max_attempts = max(1, max_attempts)
        self.on_retry = on_retry

    def run(self, name: str, fn: Callable[[RecordBatch], RecordBatch], batch: RecordBatch) -> RecordBatch:
        last_exc: Exception | None = None
        for attempt in range(1, self.max_attempts + 1):
            try:
                return fn(batch)
            except Exception as exc:
                last_exc = exc
                if self.on_retry is not None:
                    self.on_retry(name, attempt, exc)
        raise PipelineError(f"stage {name} failed: {last_exc}")


class Pipeline:
    """Runs an ordered sequence of Stage instances with optional observers."""

    def __init__(self, name: str, stages: list[Stage] | None = None, retry: RetryStrategy | None = None) -> None:
        self.name = name
        self.stages: list[Stage] = list(stages or [])
        self.retry = retry or RetryStrategy(1)
        self._observers: list[Callable[[str, int], None]] = []

    def add(self, stage: Stage) -> Pipeline:
        self.stages.append(stage)
        return self

    def observe(self, callback: Callable[[str, int], None]) -> None:
        self._observers.append(callback)

    def run(self, records: list[Any], ctx: ExecutionContext | None = None) -> list[Any]:
        batch = RecordBatch()
        batch.records = list(records)
        for stage in self.stages:
            if ctx is not None:
                with ctx.span(f"stage:{stage.name}"):
                    batch = self.retry.run(stage.name, stage, batch)
            else:
                batch = self.retry.run(stage.name, stage, batch)
            for obs in self._observers:
                obs(stage.name, len(batch.records))
        return batch.records


class DagRunner:
    """Executes named pipeline nodes respecting dependency order and merge functions."""

    def __init__(self) -> None:
        self._nodes: dict[str, tuple[list[str], Stage]] = {}
        self._mergers: dict[str, Callable[[list[list[Any]]], list[Any]]] = {}

    def add_node(
        self,
        node_id: str,
        stage: Stage,
        deps: list[str] | None = None,
        merger: Callable[[list[list[Any]]], list[Any]] | None = None,
    ) -> None:
        self._nodes[node_id] = (list(deps or []), stage)
        if merger is not None:
            self._mergers[node_id] = merger

    def _default_merge(self, inputs: list[list[Any]]) -> list[Any]:
        merged: list[Any] = []
        for batch in inputs:
            merged.extend(batch)
        return merged

    def execute(self, seed: list[Any], ctx: ExecutionContext | None = None) -> dict[str, list[Any]]:
        results: dict[str, list[Any]] = {}
        pending = list(self._nodes.keys())
        while pending:
            progressed = False
            for node_id in list(pending):
                deps, stage = self._nodes[node_id]
                if all(d in results for d in deps):
                    inp = RecordBatch()
                    if not deps:
                        inp.records = list(seed)
                    else:
                        merger = self._mergers.get(node_id, self._default_merge)
                        inp.records = merger([results[d] for d in deps])
                    if ctx is not None:
                        with ctx.span(f"dag:{node_id}"):
                            results[node_id] = stage(inp).records
                    else:
                        results[node_id] = stage(inp).records
                    pending.remove(node_id)
                    progressed = True
            if not progressed:
                raise PipelineError("cycle detected in DAG")
        return results
