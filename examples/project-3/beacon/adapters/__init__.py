"""Device calibration: one adapter per device model, selected by the model name a device registers with.

The ``vendors`` modules hold the catalogue: thousands of small adapters, each built from ``pipe``
with inline lambdas. That is deliberately heavy for the static analyzer (every adapter's
``pipe`` call reaches every lambda), so keep the catalogue when editing this example.
"""
from __future__ import annotations

from ..models import Reading
from .helpers import identity
from .registry import ADAPTERS, GENERIC_MODEL

CALIBRATED_SIGNAL = "temperature"  # the probes these catalogues describe; other signals pass through


def adapt(model: str, reading: Reading) -> Reading:
    """Apply the calibration of ``model`` to a temperature reading.

    Readings of other signals, and devices with an unknown model, pass through unchanged. The
    reading must already be in canonical units.
    """
    if reading.signal != CALIBRATED_SIGNAL:
        return reading
    return ADAPTERS.get(model, identity)(reading)


def known_models() -> list[str]:
    """Return every model name that has a calibration, sorted."""
    return sorted(ADAPTERS)


__all__ = ["ADAPTERS", "CALIBRATED_SIGNAL", "GENERIC_MODEL", "adapt", "known_models"]
