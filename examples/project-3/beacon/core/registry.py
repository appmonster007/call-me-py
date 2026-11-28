"""Named registries for plugins: decoders, detectors and notifier types."""
from __future__ import annotations

from collections.abc import Callable, Iterator
from typing import Generic, TypeVar

from ..errors import ConfigError

T = TypeVar("T")


class Registry(Generic[T]):
    """Map names to objects. A decorator fills the registry when the defining module is imported.

    ``kind`` says what the registry holds; it only appears in error messages.
    """

    def __init__(self, kind: str) -> None:
        self.kind = kind
        self._items: dict[str, T] = {}

    def register(self, name: str | None = None) -> Callable[[T], T]:
        """Return a decorator storing the object under ``name``, or under its ``__name__`` by default."""

        def decorator(obj: T) -> T:
            key = name or getattr(obj, "__name__", None) or repr(obj)
            if key in self._items:
                raise ConfigError(f"duplicate {self.kind} {key!r}")
            self._items[key] = obj
            return obj

        return decorator

    def get(self, name: str) -> T:
        """Return the object registered as ``name``; an unknown name raises ``ConfigError``."""
        try:
            return self._items[name]
        except KeyError:
            known = ", ".join(self.names()) or "none"
            raise ConfigError(f"unknown {self.kind} {name!r} (known: {known})") from None

    def names(self) -> list[str]:
        """Return the registered names, sorted."""
        return sorted(self._items)

    def __contains__(self, name: object) -> bool:
        return name in self._items

    def __iter__(self) -> Iterator[str]:
        return iter(self.names())

    def __len__(self) -> int:
        return len(self._items)
