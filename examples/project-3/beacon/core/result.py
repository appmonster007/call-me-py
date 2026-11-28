"""A small Result type: either a value (``Ok``) or an error message (``Err``), with map and and_then."""
from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import Any, Generic, TypeVar, Union

T = TypeVar("T")
U = TypeVar("U")


@dataclass(frozen=True)
class Ok(Generic[T]):
    """A successful result holding ``value``."""

    value: T

    @property
    def is_ok(self) -> bool:
        """Always True for ``Ok``."""
        return True

    def map(self, fn: Callable[[T], U]) -> Ok[U]:
        """Apply ``fn`` to the value and wrap the answer."""
        return Ok(fn(self.value))

    def and_then(self, fn: Callable[[T], Any]) -> Any:
        """Continue with ``fn``, which returns the next result."""
        return fn(self.value)

    def unwrap_or(self, default: Any) -> Any:
        """Return the value; ``default`` is ignored."""
        return self.value


@dataclass(frozen=True)
class Err:
    """A failed result carrying a human-readable error."""

    error: str

    @property
    def is_ok(self) -> bool:
        """Always False for ``Err``."""
        return False

    def map(self, fn: Callable[..., Any]) -> Err:
        """Return the error unchanged; ``fn`` is never called."""
        return self

    def and_then(self, fn: Callable[..., Any]) -> Err:
        """Return the error unchanged; ``fn`` is never called."""
        return self

    def unwrap_or(self, default: Any) -> Any:
        """Return ``default``."""
        return default


Result = Union[Ok[T], Err]


def try_call(fn: Callable[..., T], *args: object) -> Result[T]:
    """Call ``fn`` and return ``Ok`` with its value, or ``Err`` with the message of a data error."""
    try:
        return Ok(fn(*args))
    except (ValueError, KeyError, TypeError, ArithmeticError) as exc:
        return Err(str(exc))


def collect(results: Iterable[Result[T]]) -> Result[list[T]]:
    """Return ``Ok`` with every value in order, or the first ``Err`` encountered."""
    values: list[T] = []
    for result in results:
        if isinstance(result, Err):
            return result
        values.append(result.value)
    return Ok(values)
