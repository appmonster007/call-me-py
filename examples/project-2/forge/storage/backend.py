"""Pluggable storage backends with indexing and hash partitioning."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any


class StorageBackend:
    """Base key-value storage backend interface."""

    def put(self, key: str, value: Any) -> None:
        raise NotImplementedError

    def get(self, key: str) -> Any:
        raise NotImplementedError

    def delete(self, key: str) -> bool:
        raise NotImplementedError

    def scan(self, predicate: Callable[[Any], bool] | None = None) -> list[Any]:
        raise NotImplementedError

    def count(self) -> int:
        return len(self.scan())


class MemoryBackend(StorageBackend):
    """In-memory dictionary storage backend."""

    def __init__(self) -> None:
        self._records: dict[str, Any] = {}

    def put(self, key: str, value: Any) -> None:
        self._records[key] = value

    def get(self, key: str) -> Any:
        return self._records.get(key)

    def delete(self, key: str) -> bool:
        return self._records.pop(key, None) is not None

    def scan(self, predicate: Callable[[Any], bool] | None = None) -> list[Any]:
        values = list(self._records.values())
        if predicate is None:
            return values
        return [v for v in values if predicate(v)]

    def snapshot(self) -> dict[str, Any]:
        return dict(self._records)

    def restore(self, data: dict[str, Any]) -> None:
        self._records = dict(data)


class IndexedBackend(MemoryBackend):
    """MemoryBackend maintaining secondary indexes via key extractor functions."""

    def __init__(self) -> None:
        super().__init__()
        self._extractors: dict[str, Callable[[Any], Any]] = {}
        self._indexes: dict[str, dict[Any, list[str]]] = {}

    def add_index(self, name: str, extractor: Callable[[Any], Any]) -> None:
        self._extractors[name] = extractor
        self._indexes[name] = {}
        for key, value in self._records.items():
            idx_val = extractor(value)
            self._indexes[name].setdefault(idx_val, []).append(key)

    def put(self, key: str, value: Any) -> None:
        super().put(key, value)
        for name, extractor in self._extractors.items():
            idx_val = extractor(value)
            bucket = self._indexes[name].setdefault(idx_val, [])
            if key not in bucket:
                bucket.append(key)

    def query_index(self, name: str, target: Any) -> list[Any]:
        keys = self._indexes.get(name, {}).get(target, [])
        return [self._records[k] for k in keys if k in self._records]


class PartitionedBackend(StorageBackend):
    """Routes keys across N child StorageBackend shards using a partition function."""

    def __init__(self, shards: list[StorageBackend], router: Callable[[str, int], int] | None = None) -> None:
        self._shards = shards
        self._router = router or (lambda key, n: sum(ord(ch) for ch in key) % n)

    def _shard_for(self, key: str) -> StorageBackend:
        idx = self._router(key, len(self._shards))
        return self._shards[idx]

    def put(self, key: str, value: Any) -> None:
        self._shard_for(key).put(key, value)

    def get(self, key: str) -> Any:
        return self._shard_for(key).get(key)

    def delete(self, key: str) -> bool:
        return self._shard_for(key).delete(key)

    def scan(self, predicate: Callable[[Any], bool] | None = None) -> list[Any]:
        out: list[Any] = []
        for shard in self._shards:
            out.extend(shard.scan(predicate))
        return out
