"""Pipelines: stages run in order, each wrapped in the same middleware, one batch at a time."""
from __future__ import annotations

from collections.abc import Iterable, Iterator, Sequence

from ..models import Reading
from .middleware import Handler, Middleware, Timings, chain, timed
from .stages import Stage


class Pipeline:
    """Run batches through ``stages``.

    Every stage is wrapped in ``middlewares`` separately, and a :func:`timed` middleware
    records its time under the stage name in ``timings``. A batch that comes out empty
    stops the run early.
    """

    def __init__(
        self,
        stages: Sequence[Stage],
        middlewares: Sequence[Middleware] = (),
        timings: Timings | None = None,
    ) -> None:
        self.timings = timings if timings is not None else Timings()
        self._handlers: list[tuple[str, Handler]] = []
        for stage in stages:
            wrapped = chain(stage, [timed(stage.name, self.timings), *middlewares])
            self._handlers.append((stage.name, wrapped))

    def describe(self) -> list[str]:
        """Return the stage names in run order."""
        return [name for name, _ in self._handlers]

    def run(self, batch: list[Reading]) -> list[Reading]:
        """Pass ``batch`` through every stage and return what the last one produced."""
        for _, handler in self._handlers:
            batch = handler(batch)
            if not batch:
                break
        return batch

    def run_all(self, batches: Iterable[list[Reading]]) -> Iterator[list[Reading]]:
        """Lazily run each batch and yield the results in order."""
        for batch in batches:
            yield self.run(batch)
