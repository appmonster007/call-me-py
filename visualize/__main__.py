"""Command-line interface: `python -m visualize FILE [FILE ...] [-o OUT.html]`.

Analyses the entry FILEs with both fixpoint solvers, recording every node visit, and writes
one HTML page that compares them (open it in a browser; it needs no server). The options
are those of `python -m callme`, and they apply to both runs.

Usage:
  python -m visualize FILE [FILE ...] [-o OUT.html] [--json OUT.json] [--path DIR]
                      [--include-unreachable] [--max-contexts N] [--flow-insensitive]
                      [--no-timing]
"""
from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from callme.frontend import parse_files

from .page import render_page
from .trace import trace_program

OUT_DIR = Path(__file__).resolve().parent / "out"


def main(argv: Sequence[str] | None = None) -> int:
    """Parse the arguments, trace both solvers on the files, and write the page; return 0.

    Prints the path of each file it wrote.

    argv  argument list to parse (defaults to `sys.argv[1:]` when None)
    """
    ap = argparse.ArgumentParser(prog="python -m visualize", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", metavar="FILE", help="entry file(s) to analyse")
    ap.add_argument("-o", "--output", metavar="OUT",
                    help="the HTML page to write (default: visualize/out/<first FILE's name>.html)")
    ap.add_argument("--json", metavar="OUT", help="also write the raw trace as JSON")
    ap.add_argument("--path", action="append", default=[], metavar="DIR",
                    help="extra directory to look for imported modules in (repeatable)")
    ap.add_argument("--include-unreachable", action="store_true",
                    help="also analyse functions that are never called")
    ap.add_argument("--max-contexts", type=int, default=None,
                    help="contexts per function before calls are widened (default 16)")
    ap.add_argument("--flow-insensitive", dest="flow_sensitive", action="store_const",
                    const=False, default=None, help="one union per local instead of flow-sensitive locals")
    ap.add_argument("--no-timing", dest="timing", action="store_false",
                    help="skip the untraced runs that measure each solver's wall time")
    a = ap.parse_args(argv)
    prog = parse_files(a.files, search_path=a.path)
    title = " ".join(a.files)
    trace = trace_program(prog, title, include_unreachable=a.include_unreachable,
                          max_contexts=a.max_contexts, flow_sensitive=a.flow_sensitive,
                          timing=a.timing)
    out = Path(a.output) if a.output else OUT_DIR / f"{Path(a.files[0]).stem}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_page(trace), encoding="utf-8")
    print(out)
    if a.json:
        Path(a.json).write_text(json.dumps(trace.to_dict(), indent=1), encoding="utf-8")
        print(a.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
