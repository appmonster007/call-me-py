"""Turning raw payloads into validated, canonical readings."""
from __future__ import annotations

from .batching import batched, windows
from .decoders import DECODERS, decode, encode_frames
from .normalize import canonical_signal, canonicalize, normalize
from .validate import Validator, default_validators, run_validators, validate_all

__all__ = [
    "DECODERS",
    "Validator",
    "batched",
    "canonical_signal",
    "canonicalize",
    "decode",
    "default_validators",
    "encode_frames",
    "normalize",
    "run_validators",
    "validate_all",
    "windows",
]
