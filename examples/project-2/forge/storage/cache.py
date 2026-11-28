"""Caching layers with eviction hooks and read-through loader callbacks."""
from __future__ import annotations

from collections import OrderedDict
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


@dataclass
class CachePolicy:
    """Configuration and optional eviction listener for caches."""

    capacity: int = 32
    on_evict: Callable[[str, Any], None] | None = None


class LRUCache:
    """Least-recently-used in-memory cache with get-or-load support."""

    def __init__(self, policy: CachePolicy | None = None) -> None:
        self.policy = policy or CachePolicy()
        self._data: OrderedDict[str, Any] = OrderedDict()
        self.hits = 0
        self.misses = 0

    def get(self, key: str) -> Any:
        if key not in self._data:
            self.misses += 1
            return None
        self.hits += 1
        self._data.move_to_end(key)
        return self._data[key]

    def set(self, key: str, value: Any) -> None:
        if key in self._data:
            self._data.move_to_end(key)
        self._data[key] = value
        if len(self._data) > self.policy.capacity:
            evicted_key, evicted_val = self._data.popitem(last=False)
            if self.policy.on_evict is not None:
                self.policy.on_evict(evicted_key, evicted_val)

    def get_or_load(self, key: str, loader: Callable[[str], Any]) -> Any:
        found = self.get(key)
        if found is not None:
            return found
        loaded = loader(key)
        if loaded is not None:
            self.set(key, loaded)
        return loaded

    def invalidate(self, key: str) -> None:
        self._data.pop(key, None)


class TieredCache:
    """Two-level cache pairing a small L1 cache with a larger L2 cache."""

    def __init__(self, l1: LRUCache, l2: LRUCache) -> None:
        self.l1 = l1
        self.l2 = l2

    def get(self, key: str) -> Any:
        val = self.l1.get(key)
        if val is not None:
            return val
        val = self.l2.get(key)
        if val is not None:
            self.l1.set(key, val)
        return val

    def set(self, key: str, value: Any) -> None:
        self.l1.set(key, value)
        self.l2.set(key, value)

    def get_or_load(self, key: str, loader: Callable[[str], Any]) -> Any:
        val = self.get(key)
        if val is not None:
            return val
        loaded = loader(key)
        if loaded is not None:
            self.set(key, loaded)
        return loaded

    def invalidate(self, key: str) -> None:
        self.l1.invalidate(key)
        self.l2.invalidate(key)
