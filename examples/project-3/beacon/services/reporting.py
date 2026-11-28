"""Reports: per-site rollups of the stored series and alert counts, rendered as text or JSON."""
from __future__ import annotations

import itertools
import json
from collections.abc import Callable, Mapping, Sequence
from typing import Any

from ..analytics import rollup_summary
from ..errors import ConfigError
from ..models import Alert
from ..store import Repository, SeriesStore
from .devices import DeviceService

Renderer = Callable[[Mapping[str, Any]], str]

REPORTED_SIGNALS: tuple[str, ...] = ("temperature", "humidity", "battery_voltage")


class ReportService:
    """Summarize what the fleet has reported so far."""

    def __init__(
        self,
        *,
        devices: DeviceService,
        series: SeriesStore,
        alerts: Repository[str, Alert],
        reducers: Sequence[str] = ("mean", "max", "p95"),
    ) -> None:
        self.devices = devices
        self.series = series
        self.alerts = alerts
        self.reducers = tuple(reducers)

    def site_rollup(self) -> dict[str, dict[str, dict[str, float]]]:
        """Return ``{site: {signal: {reducer: value}}}`` over every device of each site."""
        report: dict[str, dict[str, dict[str, float]]] = {}
        for site, devices in self.devices.by_site().items():
            groups: dict[str, list[float]] = {}
            for device in devices:
                for signal in REPORTED_SIGNALS:
                    values = self.series.values(device.device_id, signal)
                    if values:
                        groups.setdefault(signal, []).extend(values)
            report[site] = rollup_summary(groups, self.reducers)
        return report

    def alert_counts(self) -> dict[str, int]:
        """Return the number of alerts per severity name, in severity order."""
        alerts = self.alerts.query().order_by(lambda a: a.severity).execute()
        return {
            name: len(list(group))
            for name, group in itertools.groupby(alerts, key=lambda a: a.severity.name)
        }


def render_text(report: Mapping[str, Any]) -> str:
    """Render a report as an indented plain-text table."""
    lines: list[str] = []
    for site, signals in report.get("sites", {}).items():
        lines.append(f"{site}")
        for signal, stats in signals.items():
            cells = "  ".join(f"{name}={value:.2f}" for name, value in stats.items())
            lines.append(f"  {signal:<16} {cells}")
    for name, count in report.get("alerts", {}).items():
        lines.append(f"alerts {name:<9} {count}")
    return "\n".join(lines)


def render_json(report: Mapping[str, Any]) -> str:
    """Render a report as sorted, indented JSON."""
    return json.dumps(report, indent=2, sort_keys=True)


RENDERERS: dict[str, Renderer] = {"text": render_text, "json": render_json}


def render(report: Mapping[str, Any], fmt: str) -> str:
    """Render ``report`` in format ``fmt`` (``text`` or ``json``). An unknown format raises ``ConfigError``."""
    try:
        renderer = RENDERERS[fmt]
    except KeyError:
        raise ConfigError(f"unknown report format {fmt!r}") from None
    return renderer(report)
