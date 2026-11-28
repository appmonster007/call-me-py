"""Application wiring: builds every service from :class:`Settings` and connects them through the bus."""
from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from typing import Any

from . import __version__
from .alerts import Deduper, Dispatcher, EscalationPolicy, EscalationStep, LogNotifier, PagerNotifier, WebhookNotifier
from .alerts.notifiers import Notifier, Transport
from .api import Handler, Request, Response, Router, access_log, error_mapping, install_routes, rate_limit, require_token, wrap
from .config import Settings
from .core import Clock, Err, EventBus, Ok
from .errors import ConfigError
from .ingest import default_validators
from .ingest.validate import Validator
from .models import Alert, Reading, Severity
from .pipeline import FilterStage, MapStage, Pipeline, SmoothStage, Stage, Timings, guarded
from .rules import RuleEngine, build_rules
from .services import AlertService, DeviceService, IngestionService, IngestReport, ReportService
from .store import SeriesStore

API_TOKENS = frozenset({"ops", "admin", "sim"})
KNOWN_SIGNALS = frozenset({"temperature", "humidity", "pressure", "battery_voltage", "wind_speed"})

# Which channels hear about an alert of each severity, lowest first.
ROUTES: dict[Severity, tuple[str, ...]] = {
    Severity.INFO: ("log",),
    Severity.WARNING: ("log", "webhook"),
    Severity.CRITICAL: ("log", "webhook"),
    Severity.PAGE: ("log", "webhook", "pager"),
}

ESCALATION_STEPS = (
    EscalationStep(after_s=900.0, severity=Severity.CRITICAL, channels=("webhook",)),
    EscalationStep(after_s=1800.0, severity=Severity.PAGE, channels=("webhook", "pager")),
)


def _known_signal(reading: Reading) -> bool:
    """Return whether the signal is one the fleet is known to report."""
    return reading.signal in KNOWN_SIGNALS


def _round(reading: Reading) -> Reading:
    """Round values to three decimals before they are stored."""
    return reading.with_value(round(reading.value, 3), reading.unit)


def _registered_only(devices: DeviceService) -> Validator:
    """Build a validator that rejects readings from devices nobody registered (strict mode)."""

    def check(reading: Reading) -> Ok[Reading] | Err:
        if reading.device_id in devices.repo:
            return Ok(reading)
        return Err(f"unregistered device {reading.device_id}")

    return check


def build_pipeline(bus: EventBus, timings: Timings) -> Pipeline:
    """Return the processing pipeline: keep known signals, smooth each series, round the output."""

    def on_error(exc: Exception, batch: list[Reading]) -> None:
        bus.publish("pipeline.failed", (str(exc), len(batch)))

    stages: list[Stage] = [
        FilterStage(_known_signal, name="known-signals"),
        SmoothStage(alpha=0.4),
        MapStage(_round, name="round"),
    ]
    return Pipeline(stages, middlewares=[guarded(on_error)], timings=timings)


def build_notifiers(channels: Sequence[str], transport: Transport) -> list[Notifier]:
    """Create the notifiers named in ``channels``. An unknown name raises ``ConfigError``."""
    factories: dict[str, Callable[[], Notifier]] = {
        "log": LogNotifier,
        "webhook": lambda: WebhookNotifier("https://hooks.example.internal/beacon", transport),
        "pager": lambda: PagerNotifier(rota="fleet-oncall"),
    }
    notifiers: list[Notifier] = []
    for name in channels:
        factory = factories.get(name)
        if factory is None:
            raise ConfigError(f"unknown notify channel {name!r}")
        notifiers.append(factory())
    return notifiers


@dataclass
class Counters:
    """Running totals, kept up to date by subscribers on the event bus."""

    values: dict[str, int] = field(default_factory=dict)

    def bump(self, name: str, by: int = 1) -> None:
        """Add ``by`` to the counter ``name``."""
        self.values[name] = self.values.get(name, 0) + by


def _count_events(bus: EventBus, counters: Counters) -> None:
    """Subscribe the counters to the topics the operators look at."""

    @bus.on("ingest.done")
    def on_ingest(report: IngestReport) -> None:
        counters.bump("received", report.received)
        counters.bump("rejected", report.rejected)

    @bus.on("ingest.failed")
    def on_decode_failure(report: IngestReport) -> None:
        counters.bump("decode_failures")

    @bus.on("alert.raised", priority=1)
    def on_alert(alert: Alert) -> None:
        counters.bump(f"alerts.{alert.severity.name.lower()}")

    @bus.on("pipeline.failed")
    def on_pipeline_failure(detail: Any) -> None:
        counters.bump("pipeline_failures")


class Application:
    """Everything the services need, wired together. Build it with :func:`build_application`."""

    def __init__(
        self,
        settings: Settings,
        clock: Clock,
        bus: EventBus,
        devices: DeviceService,
        series: SeriesStore,
        ingestion: IngestionService,
        alerts: AlertService,
        reports: ReportService,
        rules: RuleEngine,
        router: Router,
        serve: Handler,
        timings: Timings,
        counters: Counters,
        access_log: list[str],
    ) -> None:
        self.settings = settings
        self.clock = clock
        self.bus = bus
        self.devices = devices
        self.series = series
        self.ingestion = ingestion
        self.alerts = alerts
        self.reports = reports
        self.rules = rules
        self.router = router
        self.serve = serve
        self.timings = timings
        self.counters = counters
        self.access_log = access_log

    def handle(self, request: Request) -> Response:
        """Serve one request through the middleware chain."""
        return self.serve(request)

    def describe(self) -> dict[str, Any]:
        """Return the configuration and wiring as plain data, for the status page."""
        return {
            "settings": self.settings.describe(),
            "stages": self.ingestion.pipeline.describe(),
            "routes": self.router.routes(),
            "rules": len(self.rules),
            "counters": dict(self.counters.values),
        }


def build_application(settings: Settings, *, clock: Clock, transport: Transport) -> Application:
    """Create and connect every service for ``settings``.

    ``clock`` supplies "now" for validation, staleness and the API; ``transport`` carries
    webhook posts.
    """
    bus = EventBus()
    counters = Counters()
    timings = Timings()
    devices = DeviceService(stale_after_s=settings.stale_after_s)
    series = SeriesStore(bucket_seconds=settings.window_seconds)

    validators = default_validators(clock)
    if settings.strict_validation:
        validators.append(_registered_only(devices))
    ingestion = IngestionService(
        batch_size=settings.batch_size,
        pipeline=build_pipeline(bus, timings),
        series=series,
        devices=devices,
        validators=validators,
        bus=bus,
    )

    rules = RuleEngine(build_rules(settings.rule_overrides))
    dispatcher = Dispatcher(build_notifiers(settings.notify_channels, transport), ROUTES)
    alerts = AlertService(
        engine=rules,
        dispatcher=dispatcher,
        policy=EscalationPolicy(ESCALATION_STEPS),
        deduper=Deduper(settings.alert_cooldown_s),
        series=series,
        bus=bus,
        history_samples=settings.history_samples,
    )
    reports = ReportService(devices=devices, series=series, alerts=alerts.alerts)

    router = Router()
    install_routes(
        router,
        devices=devices,
        series=series,
        ingestion=ingestion,
        alerts=alerts,
        reports=reports,
        rules=rules,
        now=clock,
        version=__version__,
    )
    lines: list[str] = []
    serve = wrap(
        router.handle,
        [access_log(lines), error_mapping(), require_token(API_TOKENS), rate_limit(500)],
    )
    _count_events(bus, counters)
    return Application(
        settings=settings,
        clock=clock,
        bus=bus,
        devices=devices,
        series=series,
        ingestion=ingestion,
        alerts=alerts,
        reports=reports,
        rules=rules,
        router=router,
        serve=serve,
        timings=timings,
        counters=counters,
        access_log=lines,
    )
