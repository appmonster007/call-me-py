"""Entry point: simulate six hours of a four-site sensor fleet and summarize what Beacon did."""
from __future__ import annotations

from typing import Any

from beacon import load_settings
from beacon.simulation import run_simulation


def main() -> dict[str, Any]:
    """Run the demo scenario with the demo configuration and return its summary."""
    settings = load_settings(
        {
            "environment": "demo",
            "batch_size": 48,
            "rule_overrides": {"overheat": 68.0, "battery_critical": 2.6},
        },
        environ={},
    )
    result = run_simulation(settings, hours=6, devices_per_site=4, seed=11)
    return result.summary


if __name__ == "__main__":
    print(main())
