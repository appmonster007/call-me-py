"""Stateless record and text transformations composed with core.functional."""
from __future__ import annotations

import hashlib
import math
import re
from collections.abc import Callable
from typing import Any

from ..core.functional import compose, pipe


def strip_whitespace(text: str) -> str:
    return text.strip()


def collapse_spaces(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def lowercase(text: str) -> str:
    return text.lower()


def slugify_text(text: str) -> str:
    cleaned = pipe(text, strip_whitespace, lowercase, collapse_spaces)
    return re.sub(r"[^a-z0-9]+", "-", cleaned).strip("-")


def standard_text_pipeline() -> Callable[[str], str]:
    """Return a composed normalizer for display strings."""
    return compose(collapse_spaces, strip_whitespace)


def clamp_number(value: float, lo: float = 0.0, hi: float = 1_000_000.0) -> float:
    return max(lo, min(hi, float(value)))


def round_currency(value: float) -> float:
    return round(clamp_number(value), 2)


def log_scale(value: float) -> float:
    return math.log1p(max(0.0, value))


def fingerprint_record(record: dict[str, Any]) -> str:
    payload = "|".join(f"{k}={record[k]}" for k in sorted(record.keys()))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def normalize_record(record: dict[str, Any]) -> dict[str, Any]:
    """Normalize string and numeric fields of a raw payload dictionary."""
    norm_text = standard_text_pipeline()
    out: dict[str, Any] = {}
    for key, val in record.items():
        clean_key = slugify_text(key).replace("-", "_")
        if isinstance(val, str):
            out[clean_key] = norm_text(val)
        elif isinstance(val, float):
            out[clean_key] = round_currency(val)
        else:
            out[clean_key] = val
    out["fingerprint"] = fingerprint_record(out)
    return out


def make_field_mapper(field_name: str, transform: Callable[[Any], Any]) -> Callable[[dict[str, Any]], dict[str, Any]]:
    """Build a record transformer that updates one field in place on a shallow copy."""

    def apply(rec: dict[str, Any]) -> dict[str, Any]:
        updated = dict(rec)
        if field_name in updated:
            updated[field_name] = transform(updated[field_name])
        return updated

    return apply
