"""Higher-order function combinators used across pipelines, services, and plugins."""
from __future__ import annotations

import functools
from collections.abc import Callable, Iterable
from typing import Any


def identity(value: Any) -> Any:
    """Return `value` unchanged."""
    return value


def compose(*funcs: Callable[[Any], Any]) -> Callable[[Any], Any]:
    """Compose unary functions right-to-left: compose(f, g)(x) == f(g(x))."""

    def composed(value: Any) -> Any:
        acc = value
        for fn in reversed(funcs):
            acc = fn(acc)
        return acc

    return composed


def pipe(value: Any, *funcs: Callable[[Any], Any]) -> Any:
    """Thread `value` left-to-right through `funcs`."""
    acc = value
    for fn in funcs:
        acc = fn(acc)
    return acc


def curry(fn: Callable[..., Any], *fixed_args: Any, **fixed_kwargs: Any) -> Callable[..., Any]:
    """Bind leading positional and keyword arguments with functools.partial."""
    return functools.partial(fn, *fixed_args, **fixed_kwargs)


def branch(
    predicate: Callable[[Any], bool],
    on_true: Callable[[Any], Any],
    on_false: Callable[[Any], Any],
) -> Callable[[Any], Any]:
    """Return a function that dispatches to `on_true` or `on_false` based on `predicate`."""

    def routed(value: Any) -> Any:
        if predicate(value):
            return on_true(value)
        return on_false(value)

    return routed


def fallback(primary: Callable[[Any], Any], secondary: Callable[[Any], Any]) -> Callable[[Any], Any]:
    """Return a function that calls `secondary` if `primary` returns None."""

    def guarded(value: Any) -> Any:
        res = primary(value)
        if res is None:
            return secondary(value)
        return res

    return guarded


def fanout(*funcs: Callable[[Any], Any]) -> Callable[[Any], list[Any]]:
    """Run each function in `funcs` on the same input and collect all results."""

    def split(value: Any) -> list[Any]:
        return [fn(value) for fn in funcs]

    return split


def memoize(fn: Callable[[Any], Any]) -> Callable[[Any], Any]:
    """Cache unary function results in a closure dictionary."""
    cache: dict[Any, Any] = {}

    def lookup(arg: Any) -> Any:
        if arg not in cache:
            cache[arg] = fn(arg)
        return cache[arg]

    return lookup


def map_and_filter(
    items: Iterable[Any],
    mapper: Callable[[Any], Any],
    predicate: Callable[[Any], bool],
) -> list[Any]:
    """Map each item with `mapper` and keep those matching `predicate`."""
    mapped = map(mapper, items)
    return list(filter(predicate, mapped))


def group_by(items: Iterable[Any], key_fn: Callable[[Any], Any]) -> dict[Any, list[Any]]:
    """Partition `items` into buckets keyed by `key_fn(item)`."""
    buckets: dict[Any, list[Any]] = {}
    for item in items:
        key = key_fn(item)
        buckets.setdefault(key, []).append(item)
    return buckets
