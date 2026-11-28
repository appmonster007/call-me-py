"""A generic in-memory repository with change listeners, and a small lazy query builder."""
from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import Any, Generic, TypeVar

from ..errors import NotFoundError

K = TypeVar("K")
V = TypeVar("V")
Listener = Callable[[str, Any], None]
Step = Callable[[list[Any]], list[Any]]


class Query(Generic[V]):
    """A filter, sort and limit over a repository's items. Each method returns a new query.

    Nothing is read until :meth:`execute` runs, so a query can be built once and reused.
    """

    def __init__(self, source: Callable[[], Iterable[V]], steps: tuple[Step, ...] = ()) -> None:
        self._source = source
        self._steps = steps

    def _then(self, step: Step) -> Query[V]:
        return Query(self._source, (*self._steps, step))

    def where(self, predicate: Callable[[V], bool]) -> Query[V]:
        """Keep the items for which ``predicate`` is true."""
        return self._then(lambda items: [item for item in items if predicate(item)])

    def order_by(self, key: Callable[[V], Any], *, reverse: bool = False) -> Query[V]:
        """Sort by ``key``."""
        return self._then(lambda items: sorted(items, key=key, reverse=reverse))

    def limit(self, n: int) -> Query[V]:
        """Keep the first ``n`` items."""
        return self._then(lambda items: items[:n])

    def execute(self) -> list[V]:
        """Run the query and return the matching items."""
        items: list[Any] = list(self._source())
        for step in self._steps:
            items = step(items)
        return items

    def first(self) -> V | None:
        """Return the first matching item, or None."""
        found = self.limit(1).execute()
        return found[0] if found else None


class Repository(Generic[K, V]):
    """Keyed storage for one kind of entity. ``key`` extracts an item's key.

    Listeners are called with ``("saved", item)`` or ``("deleted", item)`` after each change.
    """

    def __init__(self, kind: str, key: Callable[[V], K]) -> None:
        self.kind = kind
        self._key = key
        self._items: dict[K, V] = {}
        self._listeners: list[Listener] = []

    def subscribe(self, listener: Listener) -> None:
        """Register a callback for changes."""
        self._listeners.append(listener)

    def save(self, item: V) -> V:
        """Insert or replace ``item`` and return it."""
        self._items[self._key(item)] = item
        self._notify("saved", item)
        return item

    def get(self, key: K) -> V:
        """Return the item stored under ``key``; a missing key raises ``NotFoundError``."""
        try:
            return self._items[key]
        except KeyError:
            raise NotFoundError(self.kind, key) from None

    def find(self, key: K) -> V | None:
        """Return the item stored under ``key``, or None."""
        return self._items.get(key)

    def delete(self, key: K) -> V:
        """Remove and return the item stored under ``key``."""
        item = self.get(key)
        del self._items[key]
        self._notify("deleted", item)
        return item

    def query(self) -> Query[V]:
        """Return a query over every item."""
        return Query(lambda: list(self._items.values()))

    def __len__(self) -> int:
        return len(self._items)

    def __contains__(self, key: object) -> bool:
        return key in self._items

    def _notify(self, event: str, item: V) -> None:
        for listener in self._listeners:
            listener(event, item)
