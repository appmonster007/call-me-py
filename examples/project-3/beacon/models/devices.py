"""Devices in the fleet, and the sites they are installed at."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class DeviceKind(Enum):
    """What a device does: measures, relays or acts."""

    SENSOR = "sensor"
    GATEWAY = "gateway"
    ACTUATOR = "actuator"


@dataclass
class Device:
    """A registered device. An empty ``signals`` tuple means the device may report any signal."""

    device_id: str
    kind: DeviceKind
    site: str
    signals: tuple[str, ...] = ()
    labels: dict[str, str] = field(default_factory=dict)
    last_seen: float | None = None
    model: str = "generic/default"

    def accepts(self, signal: str) -> bool:
        """Return whether this device may report ``signal``."""
        return not self.signals or signal in self.signals

    def touch(self, ts: float) -> None:
        """Record a message timestamped ``ts``. ``last_seen`` only moves forward."""
        if self.last_seen is None or ts > self.last_seen:
            self.last_seen = ts

    def is_stale(self, now: float, timeout: float) -> bool:
        """Return whether nothing has been heard for more than ``timeout`` seconds (or ever)."""
        return self.last_seen is None or now - self.last_seen > timeout
