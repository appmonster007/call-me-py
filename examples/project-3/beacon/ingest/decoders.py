"""Decoders for the wire formats gateways send: JSON, CSV and packed binary frames."""
from __future__ import annotations

import csv
import io
import json
import struct
from collections.abc import Callable, Mapping
from typing import Any

from ..core import Registry
from ..errors import DecodeError
from ..models import Reading, Unit

Decoder = Callable[[bytes], list[Reading]]
DECODERS: Registry[Decoder] = Registry("decoder")

# timestamp (double), gateway channel index (uint16), signal code (uint8), value (float)
FRAME = struct.Struct("<dHBf")
SIGNAL_UNITS: dict[str, Unit] = {
    "temperature": Unit.CELSIUS,
    "humidity": Unit.PERCENT,
    "pressure": Unit.HECTOPASCAL,
    "battery_voltage": Unit.VOLT,
    "wind_speed": Unit.METERS_PER_SECOND,
}
SIGNAL_CODES: dict[int, str] = {
    0: "temperature",
    1: "humidity",
    2: "pressure",
    3: "battery_voltage",
    4: "wind_speed",
}


def _reading_from_mapping(item: Mapping[str, Any]) -> Reading:
    """Build a reading from one JSON object or one CSV row. A missing unit means a plain count."""
    try:
        return Reading(
            ts=float(item["ts"]),
            device_id=str(item["device"]),
            signal=str(item["signal"]),
            value=float(item["value"]),
            unit=Unit.parse(str(item.get("unit") or "")),
        )
    except KeyError as exc:
        raise DecodeError(f"missing field {exc.args[0]!r}") from exc


@DECODERS.register("json")
def decode_json(payload: bytes) -> list[Reading]:
    """Decode one JSON object, or a JSON list of objects, into readings."""
    data = json.loads(payload)
    items = [data] if isinstance(data, dict) else list(data)
    return [_reading_from_mapping(item) for item in items]


@DECODERS.register("csv")
def decode_csv(payload: bytes) -> list[Reading]:
    """Decode CSV with a header row of ``ts,device,signal,value,unit``."""
    reader = csv.DictReader(io.StringIO(payload.decode("utf-8")))
    return [_reading_from_mapping(row) for row in reader]


@DECODERS.register("frame")
def decode_frame(payload: bytes) -> list[Reading]:
    """Decode packed binary frames. Channel ``n`` becomes device ``gw-<n>``."""
    if len(payload) % FRAME.size:
        raise DecodeError(f"frame payload of {len(payload)} bytes is not a multiple of {FRAME.size}")
    out: list[Reading] = []
    for ts, channel, code, value in FRAME.iter_unpack(payload):
        signal = SIGNAL_CODES.get(code)
        if signal is None:
            raise DecodeError(f"unknown signal code {code}")
        out.append(Reading(ts=ts, device_id=f"gw-{channel}", signal=signal, value=value, unit=SIGNAL_UNITS[signal]))
    return out


def encode_frames(readings: list[Reading], channels: Mapping[str, int]) -> bytes:
    """Pack readings into frames, the inverse of :func:`decode_frame` for known channels."""
    code_of = {name: code for code, name in SIGNAL_CODES.items()}
    chunks = [
        FRAME.pack(r.ts, channels[r.device_id], code_of[r.signal], r.value)
        for r in readings
        if r.device_id in channels and r.signal in code_of
    ]
    return b"".join(chunks)


def decode(fmt: str, payload: bytes, source: str = "") -> list[Reading]:
    """Decode ``payload`` with the decoder registered as ``fmt``.

    Malformed input of any kind is raised as ``DecodeError`` carrying ``source``, so callers
    only have to handle one exception type. An unknown ``fmt`` raises ``ConfigError``.
    """
    decoder = DECODERS.get(fmt)
    try:
        return decoder(payload)
    except DecodeError as exc:
        exc.source = source
        raise
    except (ValueError, UnicodeDecodeError, struct.error) as exc:
        raise DecodeError(str(exc), source=source) from exc
