"""Beacon: ingestion, rules and alerting for telemetry from sensor fleets.

:func:`build_application` wires the services together from a :class:`Settings`; the
returned :class:`Application` exposes them. :mod:`beacon.cli` is the command-line front end.
"""
from __future__ import annotations

__version__ = "0.4.2"

from .app import Application, build_application  # noqa: E402
from .config import Settings, load_settings  # noqa: E402
from .errors import BeaconError, ConfigError, DecodeError, NotFoundError, RuleError, TransitionError  # noqa: E402

__all__ = [
    "Application",
    "BeaconError",
    "ConfigError",
    "DecodeError",
    "NotFoundError",
    "RuleError",
    "Settings",
    "TransitionError",
    "build_application",
    "load_settings",
]
