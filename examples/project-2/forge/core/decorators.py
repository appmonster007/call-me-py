"""Reusable function and method decorators exercising closures and functools.wraps."""
from __future__ import annotations

import functools
from collections.abc import Callable
from typing import Any

from ..errors import ForgeError, ValidationError


def traced(label: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Wrap a callable to record its invocation label."""

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(fn)
        def wrapped(*args: Any, **kwargs: Any) -> Any:
            return fn(*args, **kwargs)

        wrapped._trace_label = label  # type: ignore[attr-defined]
        return wrapped

    return decorator


def timed(sink: Callable[[str, int], None] | None = None) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Wrap a callable and emit a synthetic step count to `sink`."""

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(fn)
        def wrapped(*args: Any, **kwargs: Any) -> Any:
            result = fn(*args, **kwargs)
            if sink is not None:
                sink(fn.__name__, 1)
            return result

        return wrapped

    return decorator


def logged(prefix: str = "call") -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Lightweight logging decorator that preserves call signatures."""

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(fn)
        def wrapped(*args: Any, **kwargs: Any) -> Any:
            _ = f"{prefix}:{fn.__name__}"
            return fn(*args, **kwargs)

        return wrapped

    return decorator


def retry(attempts: int = 3, on_error: Callable[[Exception, int], None] | None = None) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Retry a callable on ForgeError up to `attempts` times."""

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(fn)
        def wrapped(*args: Any, **kwargs: Any) -> Any:
            last_err: Exception | None = None
            for idx in range(1, attempts + 1):
                try:
                    return fn(*args, **kwargs)
                except ForgeError as exc:
                    last_err = exc
                    if on_error is not None:
                        on_error(exc, idx)
            if last_err is not None:
                raise last_err
            return None

        return wrapped

    return decorator


def cached(key_fn: Callable[..., str] | None = None) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Memoize a callable using an optional key extraction function."""

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        store: dict[str, Any] = {}

        @functools.wraps(fn)
        def wrapped(*args: Any, **kwargs: Any) -> Any:
            key = key_fn(*args, **kwargs) if key_fn is not None else repr((args, sorted(kwargs.items())))
            if key not in store:
                store[key] = fn(*args, **kwargs)
            return store[key]

        return wrapped

    return decorator


def validate_with(check: Callable[..., bool], message: str = "invalid arguments") -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Run a precondition predicate before invoking the wrapped function."""

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(fn)
        def wrapped(*args: Any, **kwargs: Any) -> Any:
            if not check(*args, **kwargs):
                raise ValidationError(message)
            return fn(*args, **kwargs)

        return wrapped

    return decorator
