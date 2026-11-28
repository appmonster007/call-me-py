"""HTTP handlers for devices, ingestion, alerts, rules, reports and status."""
from __future__ import annotations

from typing import Any

from ..models import Alert, AlertState, Device, DeviceKind
from ..rules import Rule, RuleEngine
from ..services import AlertService, DeviceService, IngestionService, ReportService, render
from ..store import SeriesStore
from .router import Request, Response, Router


def device_view(device: Device, now: float, timeout: float) -> dict[str, Any]:
    """Return the public fields of a device."""
    return {
        "id": device.device_id,
        "kind": device.kind.value,
        "site": device.site,
        "signals": list(device.signals),
        "last_seen": device.last_seen,
        "stale": device.is_stale(now, timeout),
    }


def alert_view(alert: Alert) -> dict[str, Any]:
    """Return the public fields of an alert."""
    return {
        "id": alert.alert_id,
        "rule": alert.rule,
        "device": alert.device_id,
        "severity": alert.severity.name,
        "state": alert.state.value,
        "escalation_level": alert.escalation_level,
        "message": alert.message,
        "history": list(alert.history),
    }


def rule_view(rule: Rule) -> dict[str, Any]:
    """Return the public fields of a rule."""
    return {"name": rule.name, "severity": rule.severity.name, "summary": rule.summary}


def install_routes(
    router: Router,
    *,
    devices: DeviceService,
    series: SeriesStore,
    ingestion: IngestionService,
    alerts: AlertService,
    reports: ReportService,
    rules: RuleEngine,
    now: Any,
    version: str,
) -> None:
    """Register every endpoint on ``router``. The handlers close over the services they need."""

    @router.route("GET", "/devices")
    def list_devices(request: Request) -> Response:
        site = request.query.get("site")
        found = devices.repo.query().order_by(lambda d: d.device_id)
        if site:
            found = found.where(lambda d: d.site == site)
        timeout = devices.stale_after_s
        return Response.ok([device_view(d, now(), timeout) for d in found.execute()])

    @router.route("POST", "/devices")
    def register_device(request: Request) -> Response:
        body = request.body or {}
        kind = DeviceKind(body.get("kind", "sensor"))
        device = devices.register(body["id"], kind, body["site"], body.get("signals", ()), body.get("labels"))
        return Response.created({"id": device.device_id})

    @router.route("GET", "/devices/{device_id}")
    def get_device(request: Request) -> Response:
        device = devices.repo.get(request.params["device_id"])
        return Response.ok(device_view(device, now(), devices.stale_after_s))

    @router.route("GET", "/devices/{device_id}/series/{signal}")
    def get_series(request: Request) -> Response:
        device_id = request.params["device_id"]
        signal = request.params["signal"]
        limit = int(request.query.get("limit", "50"))
        values = series.values(device_id, signal)
        return Response.ok({"device": device_id, "signal": signal, "values": values[-limit:]})

    @router.route("POST", "/ingest/{fmt}")
    def ingest(request: Request) -> Response:
        payload = request.body.encode("utf-8") if isinstance(request.body, str) else request.body
        report = ingestion.ingest(request.params["fmt"], payload, source=request.query.get("source", "http"))
        return Response.ok(report.as_dict())

    @router.route("GET", "/alerts")
    def list_alerts(request: Request) -> Response:
        query = alerts.alerts.query().order_by(lambda a: (-a.severity, a.alert_id))
        state = request.query.get("state")
        if state:
            wanted = AlertState(state)
            query = query.where(lambda a: a.state is wanted)
        limit = int(request.query.get("limit", "20"))
        return Response.ok([alert_view(a) for a in query.limit(limit).execute()])

    @router.route("POST", "/alerts/{alert_id}/ack")
    def acknowledge(request: Request) -> Response:
        alert = alerts.acknowledge(request.params["alert_id"], request.actor, now())
        return Response.ok(alert_view(alert))

    @router.route("POST", "/alerts/{alert_id}/resolve")
    def resolve(request: Request) -> Response:
        alert = alerts.resolve(request.params["alert_id"], request.actor, now())
        return Response.ok(alert_view(alert))

    @router.route("GET", "/rules")
    def list_rules(request: Request) -> Response:
        return Response.ok([rule_view(rule) for rule in rules.ordered()])

    @router.route("GET", "/reports/{fmt}")
    def report(request: Request) -> Response:
        fmt = request.params["fmt"]
        data = {"sites": reports.site_rollup(), "alerts": reports.alert_counts()}
        return Response.ok({"format": fmt, "body": render(data, fmt)})

    @router.route("GET", "/status")
    def status(request: Request) -> Response:
        return Response.ok(
            {
                "version": version,
                "devices": len(devices.repo),
                "series": series.series_count(),
                "alerts_open": alerts.open_count(),
                "rules": len(rules),
            }
        )
