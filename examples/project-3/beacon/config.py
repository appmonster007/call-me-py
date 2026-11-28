"""Deployment settings, read from defaults, the environment and explicit overrides."""
from __future__ import annotations

import os
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

from .errors import ConfigError

ENV_PREFIX = "BEACON_"


def _split_csv(raw: str) -> tuple[str, ...]:
    """Split a comma-separated value into stripped, non-empty items."""
    return tuple(part.strip() for part in raw.split(",") if part.strip())


def _parse_bool(raw: str) -> bool:
    """Parse ``1``/``yes``/``on`` and ``0``/``no``/``off`` (any case)."""
    lowered = raw.strip().lower()
    if lowered in {"1", "true", "yes", "on"}:
        return True
    if lowered in {"0", "false", "no", "off"}:
        return False
    raise ValueError(raw)


@dataclass(frozen=True)
class Settings:
    """Runtime settings. Build one with :func:`load_settings`, which calls ``__post_init__`` checks."""

    environment: str = "dev"
    batch_size: int = 64
    window_seconds: int = 60
    history_samples: int = 32
    cache_capacity: int = 256
    retry_attempts: int = 3
    alert_cooldown_s: int = 300
    stale_after_s: float = 900.0
    notify_channels: tuple[str, ...] = ("log", "webhook", "pager")
    strict_validation: bool = False
    rule_overrides: Mapping[str, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        """Reject values the services cannot work with."""
        for name in ("batch_size", "window_seconds", "history_samples", "cache_capacity", "retry_attempts"):
            value = getattr(self, name)
            if value <= 0:
                raise ConfigError(f"{name} must be positive, got {value}")
        if self.alert_cooldown_s < 0:
            raise ConfigError("alert_cooldown_s must not be negative")

    def describe(self) -> dict[str, Any]:
        """Return the settings as a plain dictionary, for logs and the status endpoint."""
        return {
            "environment": self.environment,
            "batch_size": self.batch_size,
            "window_seconds": self.window_seconds,
            "history_samples": self.history_samples,
            "cache_capacity": self.cache_capacity,
            "retry_attempts": self.retry_attempts,
            "alert_cooldown_s": self.alert_cooldown_s,
            "stale_after_s": self.stale_after_s,
            "notify_channels": list(self.notify_channels),
            "strict_validation": self.strict_validation,
            "rule_overrides": dict(self.rule_overrides),
        }


_PARSERS: dict[str, Callable[[str], Any]] = {
    "environment": str,
    "batch_size": int,
    "window_seconds": int,
    "history_samples": int,
    "cache_capacity": int,
    "retry_attempts": int,
    "alert_cooldown_s": int,
    "stale_after_s": float,
    "notify_channels": _split_csv,
    "strict_validation": _parse_bool,
}


def _parse_env_value(name: str, parse: Callable[[str], Any], raw: str) -> Any:
    """Parse one environment value, turning parse failures into ``ConfigError``."""
    try:
        return parse(raw)
    except ValueError as exc:
        raise ConfigError(f"{ENV_PREFIX}{name.upper()}={raw!r} is not valid") from exc


def load_settings(overrides: Mapping[str, Any] | None = None, *, environ: Mapping[str, str] | None = None) -> Settings:
    """Build :class:`Settings` from the defaults, then the environment, then ``overrides``.

    Environment variables are ``BEACON_<FIELD>`` in upper case. ``overrides`` win over the
    environment. An unknown key raises ``ConfigError``.

    Parameters
    ----------
    overrides : mapping, optional
        Explicit values, for example from a configuration file.
    environ : mapping, optional
        Replaces ``os.environ``; tests pass a plain dict.
    """
    env = os.environ if environ is None else environ
    values: dict[str, Any] = {}
    for name, parse in _PARSERS.items():
        raw = env.get(ENV_PREFIX + name.upper())
        if raw is not None:
            values[name] = _parse_env_value(name, parse, raw)
    for key, value in (overrides or {}).items():
        if key not in _PARSERS and key != "rule_overrides":
            raise ConfigError(f"unknown setting {key!r}")
        values[key] = value
    try:
        return Settings(**values)
    except TypeError as exc:
        raise ConfigError(str(exc)) from exc
