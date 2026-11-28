"""Higher-order helpers shared by the services: composition, memoization, retries and branching."""
from __future__ import annotations

import functools
import logging
import time
from collections.abc import Callable, Iterable
from typing import Any, TypeVar

T = TypeVar("T")
Fn = Callable[[Any], Any]

log = logging.getLogger("beacon.combinators")


def identity(value: T) -> T:
    """Return ``value`` unchanged; the neutral element of :func:`compose`."""
    return value


def compose(*funcs: Fn) -> Fn:
    """Return a function applying ``funcs`` from right to left: ``compose(f, g)(x)`` is ``f(g(x))``.

    With no arguments the result is :func:`identity`.
    """
    if not funcs:
        return identity
    return functools.reduce(lambda outer, inner: lambda x: outer(inner(x)), funcs)


def pipe(value: Any, *funcs: Fn) -> Any:
    """Pass ``value`` through ``funcs`` from left to right and return the final result."""
    for func in funcs:
        value = func(value)
    return value


def curry(fn: Callable[[Any, Any], T]) -> Callable[[Any], Callable[[Any], T]]:
    """Turn a two-argument function into the form ``f(a)(b)``."""
    return lambda first: lambda second: fn(first, second)


def partial_right(fn: Callable[..., T], *tail: Any) -> Callable[..., T]:
    """Bind trailing positional arguments: ``partial_right(f, y)(x)`` is ``f(x, y)``."""
    return lambda *head: fn(*head, *tail)


def branch(predicate: Callable[[Any], bool], if_true: Fn, if_false: Fn) -> Fn:
    """Return a function calling ``if_true`` when ``predicate`` holds, otherwise ``if_false``."""

    def chosen(value: Any) -> Any:
        return if_true(value) if predicate(value) else if_false(value)

    return chosen


def fanout(*funcs: Fn) -> Callable[[Any], tuple[Any, ...]]:
    """Return a function calling every ``func`` on one input and returning the tuple of results."""

    def run(value: Any) -> tuple[Any, ...]:
        return tuple(func(value) for func in funcs)

    return run


def apply_all(funcs: Iterable[Callable[[T], Any]], value: T) -> list[Any]:
    """Call each function on ``value`` and return the results in order."""
    return [func(value) for func in funcs]


def memoize(fn: Callable[..., T], maxsize: int = 128) -> Callable[..., T]:
    """Cache the results of ``fn`` by positional arguments. The cache is cleared at ``maxsize`` entries."""
    cache: dict[tuple[Any, ...], T] = {}

    @functools.wraps(fn)
    def wrapper(*args: Any) -> T:
        if args not in cache:
            if len(cache) >= maxsize:
                cache.clear()
            cache[args] = fn(*args)
        return cache[args]

    return wrapper


def retry(
    attempts: int,
    *,
    on: tuple[type[BaseException], ...] = (Exception,),
    backoff: float = 0.0,
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    """Decorator: call the function up to ``attempts`` times and re-raise the last error.

    Only exceptions in ``on`` are retried. Between tries, ``backoff * attempt`` seconds pass.

    Parameters
    ----------
    attempts : int
        Total number of calls, at least 1.
    on : tuple of exception types
        The exceptions that trigger another attempt.
    backoff : float
        Base sleep in seconds; 0 retries immediately.
    """
    if attempts < 1:
        raise ValueError("attempts must be at least 1")

    def decorator(fn: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(fn)
        def wrapper(*args: Any, **kwargs: Any) -> T:
            last: BaseException | None = None
            for attempt in range(1, attempts + 1):
                try:
                    return fn(*args, **kwargs)
                except on as exc:
                    last = exc
                    log.warning("%s failed on attempt %d/%d: %s", fn.__name__, attempt, attempts, exc)
                    if backoff and attempt < attempts:
                        time.sleep(backoff * attempt)
            assert last is not None
            raise last

        return wrapper

    return decorator
