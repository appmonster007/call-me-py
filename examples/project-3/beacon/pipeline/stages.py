"""Pipeline stages. A stage takes a batch of readings and returns the batch it passes on."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable

from ..models import Reading


class Stage(ABC):
    """One step of a pipeline. Subclasses implement :meth:`process`; calling a stage calls it."""

    name: str = "stage"

    @abstractmethod
    def process(self, batch: list[Reading]) -> list[Reading]:
        """Return the readings this stage passes on."""

    def __call__(self, batch: list[Reading]) -> list[Reading]:
        return self.process(batch)


class FilterStage(Stage):
    """Keep the readings for which ``predicate`` returns True."""

    def __init__(self, predicate: Callable[[Reading], bool], name: str = "filter") -> None:
        self.predicate = predicate
        self.name = name

    def process(self, batch: list[Reading]) -> list[Reading]:
        return [r for r in batch if self.predicate(r)]


class MapStage(Stage):
    """Replace every reading by ``fn(reading)``."""

    def __init__(self, fn: Callable[[Reading], Reading], name: str = "map") -> None:
        self.fn = fn
        self.name = name

    def process(self, batch: list[Reading]) -> list[Reading]:
        return [self.fn(r) for r in batch]


class SmoothStage(Stage):
    """Exponentially smooth values per (device, signal). The first value of a series passes unchanged."""

    name = "smooth"

    def __init__(self, alpha: float = 0.3) -> None:
        self.alpha = alpha
        self._state: dict[tuple[str, str], float] = {}

    def process(self, batch: list[Reading]) -> list[Reading]:
        out: list[Reading] = []
        for r in batch:
            key = (r.device_id, r.signal)
            previous = self._state.get(key)
            if previous is None:
                value = r.value
            else:
                value = self.alpha * r.value + (1 - self.alpha) * previous
            self._state[key] = value
            out.append(r.with_value(value, r.unit))
        return out
