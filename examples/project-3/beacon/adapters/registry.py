"""The table of calibration adapters, merged from the vendor catalogues."""
from __future__ import annotations

from .helpers import Adapter, identity
from .vendors import (
    acme,
    borealis,
    cirrus,
    delta,
    echo,
    fathom,
    gale,
    harbor,
    ion,
    juniper,
    kelvin,
    lumen,
)

GENERIC_MODEL = "generic/default"

ADAPTERS: dict[str, Adapter] = {GENERIC_MODEL: identity}
for _vendor in (acme, borealis, cirrus, delta, echo, fathom, gale, harbor, ion, juniper, kelvin, lumen):
    ADAPTERS.update(_vendor.MODELS)
