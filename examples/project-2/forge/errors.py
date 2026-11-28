"""Domain error hierarchy and composable error recovery helpers."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any


class ForgeError(Exception):
    """Base exception for all Forge domain failures."""

    code: str = "FORGE_ERROR"

    def __init__(self, message: str, *, detail: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.detail = detail or {}

    def to_record(self) -> dict[str, Any]:
        return {"code": self.code, "message": self.message, "detail": dict(self.detail)}


class ValidationError(ForgeError):
    """Raised when an input record or domain object fails schema validation."""

    code = "VALIDATION_ERROR"


class NotFoundError(ForgeError):
    """Raised when a requested entity is missing from storage."""

    code = "NOT_FOUND"


class InventoryError(ForgeError):
    """Raised when stock cannot be reserved or allocated."""

    code = "INVENTORY_ERROR"


class PaymentError(ForgeError):
    """Raised when a payment gateway rejects or fails a charge."""

    code = "PAYMENT_ERROR"


class PipelineError(ForgeError):
    """Raised when a processing stage fails unrecoverably."""

    code = "PIPELINE_ERROR"


class PermissionError_(ForgeError):
    """Raised when an actor lacks authorization for an action."""

    code = "PERMISSION_DENIED"


def safe_call(fn: Callable[..., Any], fallback: Callable[[Exception], Any], *args: Any, **kwargs: Any) -> Any:
    """Invoke `fn(*args, **kwargs)`, routing domain exceptions to `fallback`."""
    try:
        return fn(*args, **kwargs)
    except ForgeError as exc:
        return fallback(exc)


def format_error(exc: Exception) -> dict[str, Any]:
    """Convert any exception into a structured error dictionary."""
    if isinstance(exc, ForgeError):
        return exc.to_record()
    return {"code": type(exc).__name__, "message": str(exc), "detail": {}}


def make_recovery(default_value: Any, hook: Callable[[dict[str, Any]], None] | None = None) -> Callable[[Exception], Any]:
    """Return a recovery callback that optionally reports the error and returns a default."""

    def recover(exc: Exception) -> Any:
        record = format_error(exc)
        if hook is not None:
            hook(record)
        return default_value

    return recover
