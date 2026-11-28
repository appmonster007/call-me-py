"""Render a trace as one self-contained HTML page (`template.html` with the trace inlined)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .trace import Trace

TEMPLATE = Path(__file__).with_name("template.html")
PLACEHOLDER = "__TRACE_JSON__"


def render_page(trace: Trace | dict[str, Any]) -> str:
    """Return the HTML page that draws `trace`: charts, visit maps and a replay of both solvers.

    The page needs no network access or server: the trace is inlined as JSON, with `<`
    escaped so that no label can close the script element it sits in.

    trace  a Python `Trace`, or a trace already in its JSON form (`Trace.to_dict`, or the
           Rust port's from `trace_rust`)
    """
    doc = trace if isinstance(trace, dict) else trace.to_dict()
    data = json.dumps(doc, separators=(",", ":")).replace("<", "\\u003c")
    return TEMPLATE.read_text(encoding="utf-8").replace(PLACEHOLDER, data, 1)
