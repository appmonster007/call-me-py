"""Find every call path from an entry point to a given function in a call-me-py JSON call
graph, and optionally render them as a small highlighted DOT graph.

Usage:
    python -m callme FILE --id-style module -o GRAPH.json   # produce the graph first
    python3 tools/vuln_trace.py GRAPH.json --target FUNC_ID_SUBSTRING
    python3 tools/vuln_trace.py GRAPH.json --target FUNC_ID_SUBSTRING --out trace.dot

An entry point is a function that is never itself a callee (no incoming edges), such as a
module's `<module>` node. Paths are simple (no repeated function), so recursive cycles are
cut rather than explored forever.
"""
from __future__ import annotations

import argparse
import json


def load_graph(path: str) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    data = json.load(open(path))
    callees_of: dict[str, set[str]] = {}
    callers_of: dict[str, set[str]] = {}
    for e in data["edges"]:
        callees_of.setdefault(e["caller"], set()).add(e["callee"])
        callers_of.setdefault(e["callee"], set()).add(e["caller"])
    return callees_of, callers_of


def roots(callees_of: dict[str, set[str]], callers_of: dict[str, set[str]]) -> set[str]:
    """Functions with no callers: likely entry points (<module>, CLI mains, ...)."""
    all_nodes = set(callees_of) | set(callers_of)
    return {n for n in all_nodes if n not in callers_of}


def all_paths_to(target: str, callers_of: dict[str, set[str]]) -> list[list[str]]:
    """Every simple call path from an entry point down to `target`."""
    paths: list[list[str]] = []

    def walk(node: str, trail: list[str]) -> None:
        callers = callers_of.get(node, ())
        if not callers:
            paths.append(list(reversed(trail)))
            return
        for caller in callers:
            if caller in trail:
                continue  # cuts recursive cycles; path stays simple
            walk(caller, trail + [caller])

    walk(target, [target])
    return paths


def emit_dot(paths: list[list[str]], out_path: str) -> None:
    nodes = {n for path in paths for n in path}
    edges = {(a, b) for path in paths for a, b in zip(path, path[1:])}

    lines = ["digraph trace {", '  rankdir=TB; fontname="Helvetica";',
             '  node [shape=box, fontname="Helvetica", style=filled, fillcolor="#ffe0b3", color="#b42318", penwidth=2];']
    for n in sorted(nodes):
        lines.append(f'  "{n}";')
    for a, b in sorted(edges):
        lines.append(f'  "{a}" -> "{b}" [color="#b42318", penwidth=2];')
    lines.append("}")
    with open(out_path, "w") as f:
        f.write("\n".join(lines) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("graph", help="call-me-py JSON output (python -m callme FILE -o GRAPH.json)")
    ap.add_argument("--target", required=True, help="function id, or a substring of one")
    ap.add_argument("--out", help="write all discovered paths as a highlighted DOT graph here")
    args = ap.parse_args()

    callees_of, callers_of = load_graph(args.graph)
    all_nodes = set(callees_of) | set(callers_of)
    matches = sorted(n for n in all_nodes if args.target in n)
    if not matches:
        raise SystemExit(f"no function id contains {args.target!r}")

    all_paths: list[list[str]] = []
    for target in matches:
        paths = all_paths_to(target, callers_of)
        print(f"{target}: {len(paths)} path(s)")
        for path in paths:
            print("  " + " -> ".join(path))
        all_paths.extend(paths)

    if args.out:
        emit_dot(all_paths, args.out)
        print(f"\nwrote {args.out}")


if __name__ == "__main__":
    main()
