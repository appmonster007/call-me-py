"""Compare the round and worklist solvers on a program, visit by visit (`python -m visualize`).

`trace_program` runs `callme.analysis.solve` once with each solver, recording every node
visit (`trace.record`). `trace_rust` gets the same trace from the Rust port's solvers.
`render_page` turns the two traces into one HTML page: the work each solver did, how much of
the call graph is known after each visit, a map of which node each visit analysed, and a
replay of both solvers side by side. See visualize/README.md.
"""
from __future__ import annotations

from .page import render_page
from .rust import build_rust, trace_rust
from .trace import SOLVERS, Phase, SolverTrace, Tables, Trace, TraceError, Visit, record, trace_program

__all__ = ["render_page", "build_rust", "trace_rust", "SOLVERS", "Phase", "SolverTrace", "Tables",
           "Trace", "TraceError", "Visit", "record", "trace_program"]
