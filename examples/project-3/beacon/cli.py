"""Command-line front end: ``python -m beacon`` simulates a fleet, lists the rules or prints a report."""
from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Callable, Sequence

from . import __version__
from .config import load_settings
from .errors import BeaconError
from .services import render
from .simulation import run_simulation


def _settings_from(args: argparse.Namespace) -> argparse.Namespace:
    """Return ``args`` after applying the environment, so ``BEACON_*`` variables take effect."""
    args.settings = load_settings({"environment": args.environment})
    return args


def cmd_simulate(args: argparse.Namespace) -> int:
    """Run a simulation and print its summary as JSON."""
    _settings_from(args)
    result = run_simulation(args.settings, hours=args.hours, devices_per_site=args.devices, seed=args.seed)
    print(json.dumps(result.summary, indent=2, sort_keys=True))
    return 0


def cmd_rules(args: argparse.Namespace) -> int:
    """Print the built-in rules, most severe first."""
    _settings_from(args)
    result = run_simulation(args.settings, hours=1, devices_per_site=1, seed=args.seed)
    for rule in result.application.rules.ordered():
        print(f"{rule.severity.name:<9} {rule.name:<22} {rule.summary}")
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    """Simulate, then print the site report in the requested format."""
    _settings_from(args)
    result = run_simulation(args.settings, hours=args.hours, devices_per_site=args.devices, seed=args.seed)
    app = result.application
    data = {"sites": app.reports.site_rollup(), "alerts": app.reports.alert_counts()}
    print(render(data, args.format))
    return 0


COMMANDS: dict[str, Callable[[argparse.Namespace], int]] = {
    "simulate": cmd_simulate,
    "rules": cmd_rules,
    "report": cmd_report,
}


def build_parser() -> argparse.ArgumentParser:
    """Return the argument parser with one sub-command per entry of :data:`COMMANDS`."""
    parser = argparse.ArgumentParser(prog="beacon", description="Telemetry ingestion, rules and alerting.")
    parser.add_argument("--version", action="version", version=f"beacon {__version__}")
    parser.add_argument("--environment", default="dev", help="environment name recorded in the summary")
    sub = parser.add_subparsers(dest="command", required=True)

    for name in ("simulate", "report"):
        child = sub.add_parser(name, help=f"{name} a simulated fleet")
        child.add_argument("--hours", type=int, default=6)
        child.add_argument("--devices", type=int, default=4, help="sensors per site")
        child.add_argument("--seed", type=int, default=7)
        if name == "report":
            child.add_argument("--format", choices=("text", "json"), default="text")

    rules = sub.add_parser("rules", help="list the built-in rules")
    rules.add_argument("--seed", type=int, default=7)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse ``argv`` and run the chosen command. Beacon errors print to stderr and exit with 2."""
    args = build_parser().parse_args(argv)
    try:
        return COMMANDS[args.command](args)
    except BeaconError as exc:
        print(f"beacon: {exc}", file=sys.stderr)
        return 2
