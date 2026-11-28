"""Typed repositories, fluent query builder, and cache-backed entity access."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ..errors import NotFoundError
from ..models import Account, BaseEntity, CatalogItem, Order
from .backend import IndexedBackend, StorageBackend
from .cache import LRUCache, TieredCache


class QueryBuilder:
    """Composable filter/sort/limit query over a Repository."""

    def __init__(self, repo: Repository) -> None:
        self._repo = repo
        self._filters: list[Callable[[Any], bool]] = []
        self._sort_key: Callable[[Any], Any] | None = None
        self._reverse = False
        self._limit: int | None = None

    def where(self, predicate: Callable[[Any], bool]) -> QueryBuilder:
        self._filters.append(predicate)
        return self

    def order_by(self, key_fn: Callable[[Any], Any], *, reverse: bool = False) -> QueryBuilder:
        self._sort_key = key_fn
        self._reverse = reverse
        return self

    def limit(self, n: int) -> QueryBuilder:
        self._limit = n
        return self

    def execute(self) -> list[Any]:
        def combined(item: Any) -> bool:
            return all(pred(item) for pred in self._filters)

        rows = self._repo.backend.scan(combined)
        if self._sort_key is not None:
            rows = sorted(rows, key=self._sort_key, reverse=self._reverse)
        if self._limit is not None:
            rows = rows[: self._limit]
        return rows


class Repository:
    """Generic repository wrapping a StorageBackend and optional cache."""

    def __init__(self, backend: StorageBackend, cache: LRUCache | TieredCache | None = None) -> None:
        self.backend = backend
        self.cache = cache
        self._before_save: Callable[[BaseEntity], None] | None = None

    def on_before_save(self, hook: Callable[[BaseEntity], None]) -> None:
        self._before_save = hook

    def save(self, entity: BaseEntity) -> BaseEntity:
        if self._before_save is not None:
            self._before_save(entity)
        entity.ensure_valid()
        self.backend.put(entity.entity_id, entity)
        if self.cache is not None:
            self.cache.set(entity.entity_id, entity)
        return entity

    def get(self, entity_id: str) -> Any:
        if self.cache is not None:
            return self.cache.get_or_load(entity_id, self.backend.get)
        return self.backend.get(entity_id)

    def require(self, entity_id: str) -> Any:
        found = self.get(entity_id)
        if found is None:
            raise NotFoundError(f"missing entity {entity_id}")
        return found

    def delete(self, entity_id: str) -> bool:
        if self.cache is not None:
            self.cache.invalidate(entity_id)
        return self.backend.delete(entity_id)

    def query(self) -> QueryBuilder:
        return QueryBuilder(self)

    def all(self) -> list[Any]:
        return self.backend.scan()


class OrderRepository(Repository):
    """Repository for Order aggregates with customer and status lookup helpers."""

    def __init__(self, backend: IndexedBackend, cache: LRUCache | TieredCache | None = None) -> None:
        super().__init__(backend, cache)
        self._indexed = backend
        self._indexed.add_index("customer", lambda o: o.customer_id)
        self._indexed.add_index("status", lambda o: o.status)

    def by_customer(self, customer_id: str) -> list[Order]:
        return self._indexed.query_index("customer", customer_id)

    def by_status(self, status: str) -> list[Order]:
        return self._indexed.query_index("status", status)


class CatalogRepository(Repository):
    """Repository for CatalogItem entities with category and SKU lookup."""

    def __init__(self, backend: IndexedBackend, cache: LRUCache | TieredCache | None = None) -> None:
        super().__init__(backend, cache)
        self._indexed = backend
        self._indexed.add_index("category", lambda i: i.category)
        self._indexed.add_index("sku", lambda i: i.sku)

    def by_category(self, category: str) -> list[CatalogItem]:
        return self._indexed.query_index("category", category)

    def find_by_sku(self, sku: str) -> CatalogItem | None:
        matches = self._indexed.query_index("sku", sku)
        return matches[0] if matches else None


class UserRepository(Repository):
    """Repository for Account entities indexed by email and region."""

    def __init__(self, backend: IndexedBackend, cache: LRUCache | TieredCache | None = None) -> None:
        super().__init__(backend, cache)
        self._indexed = backend
        self._indexed.add_index("email", lambda u: u.email)
        self._indexed.add_index("region", lambda u: u.region)

    def by_email(self, email: str) -> Account | None:
        matches = self._indexed.query_index("email", email)
        return matches[0] if matches else None

    def by_region(self, region: str) -> list[Account]:
        return self._indexed.query_index("region", region)
