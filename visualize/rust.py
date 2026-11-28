"""Trace the Rust port's solvers instead of the Python ones (`python -m visualize --rust`).

A compiled solver cannot be wrapped the way `trace.record` wraps the Python one, so the Rust
solvers record their visits themselves (`callme-rs/src/analysis/trace.rs`), and
`callme-dump visits` prints both solvers' traces as JSON. That JSON has the layout of
`Trace.to_dict`, with `"implementation": "rust"`, so `render_page` draws it unchanged.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from .trace import TraceError

CRATE = Path(__file__).resolve().parent.parent / "callme-rs"
BINARY = CRATE / "target" / "release" / "callme-dump"


def build_rust() -> Path:
    """Build `callme-dump` in release mode with cargo; return the path of the binary.

    Cargo rebuilds only what changed, so this takes about a second when the binary is up to
    date, and it keeps a stale binary from being traced. Raises `TraceError` if cargo is
    missing or the build fails.
    """
    cargo = shutil.which("cargo")
    if cargo is None:
        raise TraceError(f"cargo is not installed: build {BINARY} yourself, or pass --rust-bin")
    r = subprocess.run([cargo, "build", "--release", "--quiet", "--bin", "callme-dump"],
                       cwd=CRATE, capture_output=True, text=True)
    if r.returncode:
        raise TraceError(f"cargo build failed:\n{r.stderr.strip()}")
    return BINARY


def trace_rust(files: Sequence[str | Path], title: str, *, search_path: Sequence[str | Path] = (),
               include_unreachable: bool = False, max_contexts: int | None = None,
               flow_sensitive: bool | None = None, timing: bool = True,
               binary: str | Path | None = None) -> dict[str, Any]:
    """Trace both Rust solvers on the entry `files`; return the trace as a JSON-ready dict.

    Runs `callme-dump visits` with the options of `trace_program`, which mean the same there.
    The files are read by the Rust frontend, relative to the current directory. Raises
    `TraceError` with the binary's error output if it fails.

    title        what was analysed, shown as the page heading
    search_path  extra directories to look for imported modules in (`--path`)
    binary       the `callme-dump` to run; None builds the one in callme-rs/ first (`build_rust`)
    """
    exe = Path(binary) if binary is not None else build_rust()
    cmd = [str(exe), "visits", *map(str, files), "--title", title]
    for d in search_path:
        cmd += ["--path", str(d)]
    if include_unreachable:
        cmd.append("--include-unreachable")
    if max_contexts is not None:
        cmd += ["--max-contexts", str(max_contexts)]
    if flow_sensitive is False:
        cmd.append("--flow-insensitive")
    if not timing:
        cmd.append("--no-timing")
    try:
        r = subprocess.run(cmd, capture_output=True, text=True)
    except OSError as e:
        raise TraceError(f"cannot run {exe}: {e}") from e
    if r.returncode:
        raise TraceError(f"{exe.name} visits failed:\n{r.stderr.strip()}")
    return json.loads(r.stdout)
