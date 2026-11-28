"""Exception hierarchy. Every error Beacon raises on purpose derives from :class:`BeaconError`."""
from __future__ import annotations


class BeaconError(Exception):
    """Base class of every error Beacon raises on purpose."""


class ConfigError(BeaconError):
    """A configuration value is missing, unknown or has the wrong type."""


class DecodeError(BeaconError):
    """A raw payload could not be decoded into readings."""

    def __init__(self, message: str, *, source: str = "") -> None:
        super().__init__(message)
        self.source = source


class RuleError(BeaconError):
    """A rule is malformed or was registered twice."""


class NotFoundError(BeaconError):
    """A repository lookup found no entity for the given key."""

    def __init__(self, kind: str, key: object) -> None:
        super().__init__(f"{kind} {key!r} not found")
        self.kind = kind
        self.key = key


class TransitionError(BeaconError):
    """An alert was asked to move along a transition its state machine does not allow."""
