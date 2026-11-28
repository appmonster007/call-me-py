"""Generic callable and plugin registries with decorator registration."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any


class Registry:
    """Key-value registry storing factories, handlers, or strategies."""

    def __init__(self, name: str) -> None:
        self.name = name
        self._items: dict[str, Any] = {}
        self._hooks: list[Callable[[str, Any], None]] = []

    def on_register(self, hook: Callable[[str, Any], None]) -> None:
        self._hooks.append(hook)

    def register(self, key: str, value: Any) -> Any:
        self._items[key] = value
        for hook in self._hooks:
            hook(key, value)
        return value

    def bind(self, key: str) -> Callable[[Any], Any]:
        """Decorator that registers the decorated function or class under `key`."""

        def decorator(target: Any) -> Any:
            return self.register(key, target)

        return decorator

    def get(self, key: str, default: Any = None) -> Any:
        return self._items.get(key, default)

    def resolve(self, key: str) -> Any:
        if key not in self._items:
            raise KeyError(f"{self.name}: unknown key {key!r}")
        return self._items[key]

    def dispatch(self, key: str, *args: Any, **kwargs: Any) -> Any:
        handler = self.resolve(key)
        return handler(*args, **kwargs)

    def keys(self) -> list[str]:
        return list(self._items.keys())

    def items(self) -> list[tuple[str, Any]]:
        return list(self._items.items())

    def __contains__(self, key: str) -> bool:
        return key in self._items

    def __len__(self) -> int:
        return len(self._items)


class NamedRegistry(Registry):
    """Registry that prefixes keys with a namespace and supports fallback lookup."""

    def __init__(self, name: str, namespace: str, fallback: Registry | None = None) -> None:
        super().__init__(name)
        self.namespace = namespace
        self._fallback = fallback

    def qualify(self, key: str) -> str:
        prefix = f"{self.namespace}."
        return key if key.startswith(prefix) else f"{prefix}{key}"

    def register(self, key: str, value: Any) -> Any:
        return super().register(self.qualify(key), value)

    def resolve(self, key: str) -> Any:
        qkey = self.qualify(key)
        if qkey in self:
            return super().resolve(qkey)
        if self._fallback is not None and key in self._fallback:
            return self._fallback.resolve(key)
        return super().resolve(qkey)
