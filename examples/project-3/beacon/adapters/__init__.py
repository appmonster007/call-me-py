"""Device calibration: one adapter per device model, selected by the model name a device registers with.

The ``vendors`` modules hold the catalogue: about seven and a half thousand small adapters. They
come in five forms, a ``pipe`` chain, a closure from ``linear``, a ``functools.partial``, a
``Calibrator`` instance and a ``@calibrate`` decorator, so the analyzer meets each kind of callable
and the contexts split by receiver, argument and decorator. The size is deliberate (the dispatch
in ``adapt`` joins every adapter), so keep the catalogue's size when editing this example.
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
