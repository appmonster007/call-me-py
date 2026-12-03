"""Serialization codecs with decorator envelopes and registry dispatch."""
from __future__ import annotations

import base64
import json
import pickle
from typing import Any

from ..core.registry import Registry


class Codec:
    """Base encoder/decoder interface for records and API responses."""

    media_type: str = "application/octet-stream"

    def encode(self, data: Any) -> str:
        raise NotImplementedError

    def decode(self, payload: str) -> Any:
        raise NotImplementedError


class JsonCodec(Codec):
    """Standard JSON codec."""

    media_type = "application/json"

    def __init__(self, *, sort_keys: bool = True) -> None:
        self.sort_keys = sort_keys

    def encode(self, data: Any) -> str:
        return json.dumps(data, sort_keys=self.sort_keys, default=str)

    def decode(self, payload: str) -> Any:
        return json.loads(payload)


class CompactCodec(JsonCodec):
    """Compact JSON codec omitting unnecessary whitespace."""

    def encode(self, data: Any) -> str:
        return json.dumps(data, separators=(",", ":"), sort_keys=self.sort_keys, default=str)


class CsvCodec(Codec):
    """Flat CSV serializer for lists of uniform dictionaries."""

    media_type = "text/csv"

    def __init__(self, delimiter: str = ",") -> None:
        self.delimiter = delimiter

    def encode(self, data: Any) -> str:
        rows = data if isinstance(data, list) else [data]
        if not rows:
            return ""
        headers = sorted(rows[0].keys())
        lines = [self.delimiter.join(headers)]
        for row in rows:
            lines.append(self.delimiter.join(str(row.get(h, "")) for h in headers))
        return "\n".join(lines)

    def decode(self, payload: str) -> Any:
        lines = [ln for ln in payload.splitlines() if ln.strip()]
        if not lines:
            return []
        headers = lines[0].split(self.delimiter)
        return [dict(zip(headers, ln.split(self.delimiter))) for ln in lines[1:]]


class PickleCodec(Codec):
    """Legacy binary codec kept for older clients that still send pickled batches."""

    media_type = "application/x-python-pickle"

    def encode(self, data: Any) -> str:
        return base64.b64encode(pickle.dumps(data)).decode("ascii")

    def decode(self, payload: str) -> Any:
        return pickle.loads(base64.b64decode(payload))


class EnvelopeCodec(Codec):
    """Wraps an inner Codec inside a versioned metadata envelope."""

    media_type = "application/vnd.forge+json"

    def __init__(self, inner: Codec, version: str = "v1") -> None:
        self.inner = inner
        self.version = version

    def encode(self, data: Any) -> str:
        body = self.inner.encode(data)
        return json.dumps({"version": self.version, "type": self.inner.media_type, "body": body})

    def decode(self, payload: str) -> Any:
        wrapper = json.loads(payload)
        return self.inner.decode(wrapper["body"])


def build_codec_registry() -> Registry:
    """Create and populate the default codec registry."""
    reg = Registry("codecs")
    reg.register("json", JsonCodec)
    reg.register("compact", CompactCodec)
    reg.register("csv", CsvCodec)
    reg.register("pickle", PickleCodec)
    reg.register("envelope", lambda: EnvelopeCodec(CompactCodec()))
    return reg
