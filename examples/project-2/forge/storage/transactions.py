"""Unit-of-work transaction coordinator and snapshot rollback manager."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any

from .backend import MemoryBackend


class SnapshotManager:
    """Captures and restores snapshots of registered MemoryBackend instances."""

    def __init__(self, backends: list[MemoryBackend]) -> None:
        self._backends = backends
        self._saved: list[dict[str, Any]] = []

    def capture(self) -> None:
        self._saved = [b.snapshot() for b in self._backends]

    def rollback(self) -> None:
        for backend, data in zip(self._backends, self._saved):
            backend.restore(data)


class UnitOfWork:
    """Context manager coordinating atomic commits, rollbacks, and post-commit hooks."""

    def __init__(self, snapshots: SnapshotManager) -> None:
        self._snapshots = snapshots
        self._after_commit: list[Callable[[], None]] = []
        self._on_rollback: list[Callable[[Exception], None]] = []
        self.committed = False

    def after_commit(self, callback: Callable[[], None]) -> None:
        self._after_commit.append(callback)

    def on_rollback(self, callback: Callable[[Exception], None]) -> None:
        self._on_rollback.append(callback)

    def __enter__(self) -> UnitOfWork:
        self._snapshots.capture()
        self.committed = False
        return self

    def commit(self) -> None:
        self.committed = True
        for cb in self._after_commit:
            cb()

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> bool:
        if exc is not None or not self.committed:
            self._snapshots.rollback()
            if exc is not None:
                for cb in self._on_rollback:
                    cb(exc)
        return False
