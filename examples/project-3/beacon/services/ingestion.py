"""Ingestion: decode a payload, canonicalize and validate it, run the pipeline, and store what survives."""
from __future__ import annotations

import logging
from dataclasses import dataclass, field

from ..adapters import adapt
from ..core import EventBus
from ..errors import DecodeError
from ..ingest import Validator, batched, canonicalize, decode, validate_all
from ..pipeline import Pipeline
from ..store import SeriesStore
from .devices import DeviceService

log = logging.getLogger("beacon.ingest")


@dataclass
class IngestReport:
    """What happened to one payload."""

    source: str
    received: int = 0
    accepted: int = 0
    errors: list[str] = field(default_factory=list)

    @property
    def rejected(self) -> int:
        """Number of readings that failed validation."""
        return self.received - self.accepted

    def as_dict(self) -> dict[str, object]:
        """Return the report as plain data, with at most ten error messages."""
        return {
            "source": self.source,
            "received": self.received,
            "accepted": self.accepted,
            "rejected": self.rejected,
            "errors": self.errors[:10],
        }


class IngestionService:
    """Turn raw payloads into stored readings. Publishes ``ingest.done`` or ``ingest.failed``."""

    def __init__(
        self,
        *,
        batch_size: int,
        pipeline: Pipeline,
        series: SeriesStore,
        devices: DeviceService,
        validators: list[Validator],
        bus: EventBus,
    ) -> None:
        self.batch_size = batch_size
        self.pipeline = pipeline
        self.series = series
        self.devices = devices
        self.validators = validators
        self.bus = bus

    def ingest(self, fmt: str, payload: bytes, source: str = "") -> IngestReport:
        """Ingest one payload in format ``fmt`` and return what happened to it.

        A payload that cannot be decoded produces a report with one error and no readings;
        it does not raise.
        """
        report = IngestReport(source=source)
        try:
            raw = decode(fmt, payload, source)
        except DecodeError as exc:
            report.errors.append(str(exc))
            log.warning("payload %s rejected: %s", source or fmt, exc)
            self.bus.publish("ingest.failed", report)
            return report
        report.received = len(raw)
        canonical = canonicalize(raw)
        calibrated = [adapt(self.devices.model_of(r.device_id), r) for r in canonical]
        accepted, rejected = validate_all(calibrated, self.validators)
        report.errors.extend(rejected)
        report.accepted = len(accepted)
        for batch in batched(accepted, self.batch_size):
            for reading in self.pipeline.run(batch):
                self.series.append(reading)
                self.devices.heartbeat(reading.device_id, reading.ts)
        self.bus.publish("ingest.done", report)
        return report
