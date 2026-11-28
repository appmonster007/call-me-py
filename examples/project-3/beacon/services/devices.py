"""Device registry: registration, heartbeats and staleness."""
from __future__ import annotations

from collections.abc import Iterable, Mapping

from ..errors import ConfigError
from ..models import Device, DeviceKind
from ..store import Repository


class DeviceService:
    """Keep the fleet's devices and the time each one was last heard from."""

    def __init__(self, stale_after_s: float = 900.0) -> None:
        self.repo: Repository[str, Device] = Repository("device", key=lambda d: d.device_id)
        self.stale_after_s = stale_after_s

    def register(
        self,
        device_id: str,
        kind: DeviceKind,
        site: str,
        signals: Iterable[str] = (),
        labels: Mapping[str, str] | None = None,
        model: str = "generic/default",
    ) -> Device:
        """Add a device under calibration ``model``. Registering the same id twice raises ``ConfigError``."""
        if device_id in self.repo:
            raise ConfigError(f"device {device_id!r} is already registered")
        device = Device(device_id, kind, site, tuple(signals), dict(labels or {}), model=model)
        return self.repo.save(device)

    def model_of(self, device_id: str) -> str:
        """Return the calibration model of ``device_id``; unknown devices get the generic model."""
        device = self.repo.find(device_id)
        return device.model if device is not None else "generic/default"

    def heartbeat(self, device_id: str, ts: float) -> None:
        """Note a message from ``device_id`` at ``ts``. Messages from unknown devices are ignored."""
        device = self.repo.find(device_id)
        if device is not None:
            device.touch(ts)

    def stale(self, now: float) -> list[Device]:
        """Return the devices silent for longer than ``stale_after_s``, sorted by id."""
        return (
            self.repo.query()
            .where(lambda d: d.is_stale(now, self.stale_after_s))
            .order_by(lambda d: d.device_id)
            .execute()
        )

    def by_site(self) -> dict[str, list[Device]]:
        """Group devices by site; sites and devices are in sorted order."""
        groups: dict[str, list[Device]] = {}
        for device in self.repo.query().order_by(lambda d: (d.site, d.device_id)).execute():
            groups.setdefault(device.site, []).append(device)
        return groups

    def ids(self) -> list[str]:
        """Return every device id, sorted."""
        return [d.device_id for d in self.repo.query().order_by(lambda d: d.device_id).execute()]
