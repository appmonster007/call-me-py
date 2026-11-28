"""A simulated fleet, and the scenario that runs it through the application.

The telemetry is synthetic but shaped like the real thing: a daily temperature cycle,
humidity that moves against temperature, slowly draining batteries, gusts and the odd sensor
fault. Each site speaks one wire format, and some devices report in non-canonical units.
"""
from __future__ import annotations

import csv
import io
import json
import math
import random
from collections import Counter
from dataclasses import dataclass
from typing import Any

from .adapters import GENERIC_MODEL, known_models
from .alerts.notifiers import RecordingTransport
from .api import Request, Response
from .app import Application, build_application
from .config import Settings
from .core import ManualClock
from .ingest.decoders import encode_frames
from .models import DeviceKind, Reading, Unit
from .services import IngestReport

T0 = 1_750_000_000.0
STEP_S = 60.0
EVALUATE_EVERY = 15  # minutes between rule evaluations


@dataclass(frozen=True)
class SiteSpec:
    """One site: its name, region, the wire format its gateway speaks, and a climate offset."""

    name: str
    region: str
    wire_format: str
    climate_offset: float


SITES: tuple[SiteSpec, ...] = (
    SiteSpec("fra-1", "eu-central", "json", 0.0),
    SiteSpec("ams-2", "eu-west", "csv", -1.5),
    SiteSpec("iad-1", "us-east", "frame", 2.5),
    SiteSpec("sin-1", "ap-south", "json", 4.0),
)

SENSOR_SIGNALS = ("temperature", "humidity", "battery_voltage", "wind_speed")
CALIBRATED_MODELS = tuple(m for m in known_models() if m != GENERIC_MODEL)


@dataclass
class Sensor:
    """A simulated sensor. ``bias`` is a fixed offset that makes each unit a little different."""

    device_id: str
    site: SiteSpec
    signals: tuple[str, ...]
    bias: float


def build_fleet(app: Application, devices_per_site: int, rng: random.Random) -> list[Sensor]:
    """Register the sensors of every site, plus one valve actuator, and return the sensors."""
    sensors: list[Sensor] = []
    channels = 0
    for site in SITES:
        for index in range(devices_per_site):
            if site.wire_format == "frame":
                device_id = f"gw-{channels}"  # the frame decoder names devices by channel number
                channels += 1
            else:
                device_id = f"{site.name}-s{index}"
            signals = SENSOR_SIGNALS + (("pressure",) if index % 2 == 0 else ())
            model = rng.choice(CALIBRATED_MODELS)
            app.devices.register(device_id, DeviceKind.SENSOR, site.name, signals, {"region": site.region}, model=model)
            sensors.append(Sensor(device_id, site, signals, rng.uniform(-0.8, 0.8)))
    app.devices.register("fra-1-valve", DeviceKind.ACTUATOR, "fra-1", ("valve_position",), model=GENERIC_MODEL)
    return sensors


def inject_fault(reading: Reading, site: SiteSpec, rng: random.Random) -> Reading:
    """Occasionally corrupt a reading the way real hardware does: sentinels, NaN and site-specific units."""
    roll = rng.random()
    if roll < 0.004:
        return reading.with_value(-999.0, reading.unit)
    if roll < 0.006:
        return reading.with_value(math.nan, reading.unit)
    if site.name == "fra-1" and reading.signal == "temperature" and roll < 0.35:
        return reading.with_value(reading.value * 9 / 5 + 32, Unit.FAHRENHEIT)
    if site.name == "ams-2" and reading.signal == "battery_voltage":
        return reading.with_value(reading.value * 1000, Unit.MILLIVOLT)
    if site.name == "sin-1" and reading.signal == "pressure":
        return reading.with_value(reading.value * 100, Unit.PASCAL)
    return reading


def sample(sensor: Sensor, ts: float, minute: int, rng: random.Random) -> list[Reading]:
    """Return one reading per signal the sensor reports, taken at simulated time ``ts``."""
    site = sensor.site
    daily = math.sin(2 * math.pi * minute / 1440)
    temperature = 18.0 + 6.0 * daily + site.climate_offset + sensor.bias + rng.gauss(0.0, 0.3)
    humidity = 55.0 - 1.2 * (temperature - 18.0) + rng.gauss(0.0, 1.5)
    values: dict[str, tuple[float, Unit]] = {
        "temperature": (temperature, Unit.CELSIUS),
        "humidity": (min(100.0, max(0.0, humidity)), Unit.PERCENT),
        "pressure": (1013.0 + 4.0 * math.sin(2 * math.pi * minute / 2880) + rng.gauss(0.0, 0.2), Unit.HECTOPASCAL),
        "battery_voltage": (3.9 - 0.0004 * minute + rng.gauss(0.0, 0.01), Unit.VOLT),
        "wind_speed": (abs(rng.gauss(8.0, 4.0)) + (35.0 if rng.random() < 0.02 else 0.0), Unit.METERS_PER_SECOND),
    }
    readings: list[Reading] = []
    for signal in sensor.signals:
        value, unit = values[signal]
        reading = Reading(ts, sensor.device_id, signal, value, unit)
        readings.append(inject_fault(reading, site, rng))
    return readings


def encode(site: SiteSpec, readings: list[Reading], channels: dict[str, int]) -> bytes:
    """Serialize a site's readings in the site's wire format."""
    if site.wire_format == "json":
        records = [
            {"ts": r.ts, "device": r.device_id, "signal": r.signal, "value": r.value, "unit": r.unit.value}
            for r in readings
        ]
        return json.dumps(records).encode("utf-8")
    if site.wire_format == "csv":
        buffer = io.StringIO()
        writer = csv.writer(buffer)
        writer.writerow(["ts", "device", "signal", "value", "unit"])
        for r in readings:
            writer.writerow([r.ts, r.device_id, r.signal, r.value, r.unit.value])
        return buffer.getvalue().encode("utf-8")
    return encode_frames(readings, channels)


class SimulationResult:
    """The summary of a run, and the application it ran on, for further inspection."""

    def __init__(self, summary: dict[str, Any], application: Application) -> None:
        self.summary = summary
        self.application = application


def run_simulation(settings: Settings, *, hours: int = 6, devices_per_site: int = 4, seed: int = 7) -> SimulationResult:
    """Run the fleet for ``hours`` of simulated time, then exercise the API, and summarize the run."""
    rng = random.Random(seed)
    clock = ManualClock(T0)
    transport = RecordingTransport(failures=2)
    app = build_application(settings, clock=clock, transport=transport)
    sensors = build_fleet(app, devices_per_site, rng)
    frame_sensors = [s for s in sensors if s.site.wire_format == "frame"]
    channels = {s.device_id: index for index, s in enumerate(frame_sensors)}

    totals: Counter[str] = Counter()
    per_format: Counter[str] = Counter()
    escalated: list[str] = []
    for minute in range(hours * 60):
        ts = clock()
        for site in SITES:
            batch = [r for s in sensors if s.site == site for r in sample(s, ts, minute, rng)]
            report: IngestReport = app.ingestion.ingest(site.wire_format, encode(site, batch, channels), site.name)
            totals["received"] += report.received
            totals["accepted"] += report.accepted
            per_format[site.wire_format] += report.received
        clock.advance(STEP_S)
        if minute % EVALUATE_EVERY == EVALUATE_EVERY - 1:
            app.alerts.evaluate(app.devices.ids(), clock())
        escalated.extend(app.alerts.escalate_due(clock()))

    responses: list[tuple[str, int]] = []

    def call(method: str, path: str, actor: str = "ops", body: Any = None, query: dict[str, str] | None = None) -> Response:
        response = app.handle(Request(method, path, actor=actor, body=body, query=query or {}))
        responses.append((f"{method} {path}", response.status))
        return response

    open_alerts = call("GET", "/alerts", query={"state": "open", "limit": "3"}).payload
    for alert in open_alerts[:2]:
        call("POST", f"/alerts/{alert['id']}/ack", actor="admin")
    call("POST", "/ingest/json", actor="sim", body='[{"ts": 1, "device": "x", "signal": "t", "value": 1}]')
    call("POST", "/ingest/csv", actor="sim", body="ts,device\n1,2\n", query={"source": "replay"})
    call("GET", "/devices", query={"site": "fra-1"})
    call("GET", "/devices/fra-1-s0/series/temperature", query={"limit": "5"})
    call("GET", "/rules")
    call("GET", "/reports/text")
    call("GET", "/reports/json")
    call("GET", "/status", actor="intruder")
    call("GET", "/nowhere")

    rule_counts = Counter(alert.rule for alert in app.alerts.alerts.query().execute())
    summary: dict[str, Any] = {
        "environment": settings.environment,
        "devices": app.devices.ids(),
        "readings": {"received": totals["received"], "accepted": totals["accepted"], "by_format": dict(per_format)},
        "alerts": {
            "by_severity": app.reports.alert_counts(),
            "top_rules": dict(rule_counts.most_common(5)),
            "suppressed": app.alerts.deduper.suppressed,
            "escalated": len(escalated),
            "open": app.alerts.open_count(),
        },
        "notifications": {"webhook_posts": len(transport.requests), "webhook_retries_left": transport.failures},
        "counters": dict(app.counters.values),
        "stage_calls": dict(app.timings.calls),
        "api": responses,
        "access_log_lines": len(app.access_log),
    }
    return SimulationResult(summary=summary, application=app)
