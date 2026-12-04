"""Run callme on a project's entry file, find every call path from an entry point to a target
function, and render it as a highlighted DOT graph.

Usage:
    python3 tools/vuln_trace.py FILE.py --target FUNC_ID_SUBSTRING
    python3 tools/vuln_trace.py FILE.py --target FUNC_ID_SUBSTRING --out trace.dot
    python3 tools/vuln_trace.py FILE.py --target FUNC_ID_SUBSTRING --out trace.dot --siblings
    python3 tools/vuln_trace.py FILE.py --target FUNC_ID_SUBSTRING --out trace.dot --contexts
    python3 tools/vuln_trace.py FILE.py --target FUNC_ID_SUBSTRING --out prefix --compare --disable flow-sensitivity

`--target` matches a function id exactly (`--exact`) or as a substring (default). An entry
point is a function (or context node) with no incoming edges, such as a module's `<module>`
node. Paths are simple (no repeated node); recursive cycles are cut rather than explored
forever.

`--compare` runs callme twice: once with its default (precise) analysis, and once with
`--disable` turned off (`flow-sensitivity` -> `--flow-insensitive`, `context-sensitivity` ->
`--max-contexts 0`). With `--out PREFIX[.dot]`, it then writes three files: `PREFIX_precise.dot`
and `PREFIX_imprecise.dot` (one trace each), and `PREFIX_overlay.dot` (the two overlaid in one
graph: edges both agree on in red, edges only the imprecise run has in amber, edges only the
precise run has, if any, dashed blue).

`--siblings` adds, in gray, a few of each path node's other callees, to show what else it does
besides lead to the target. `--contexts` traces over callme's `context_edges` (one node per
(function, context), e.g. `f[x={square}]`) instead of its plain function-level `edges`.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DISABLE_FLAGS = {
    "flow-sensitivity": ["--flow-insensitive"],
    "context-sensitivity": ["--max-contexts", "0"],
}


def run_callme(source: str, id_style: str, extra_args: list[str]) -> str:
    """Run `python -m callme SOURCE ... -o TMP.json` and return TMP.json's path. Caller
    deletes it once done."""
    fd, out_path = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    cmd = [sys.executable, "-m", "callme", os.path.abspath(source),
           "--id-style", id_style, "-o", out_path, *extra_args]
    result = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True)
    if result.returncode != 0:
        os.unlink(out_path)
        raise SystemExit(f"callme failed on {source} with {extra_args}:\n{result.stderr}")
    return out_path


def load_graph(path: str, use_contexts: bool) -> tuple[dict[str, set[str]], dict[str, set[str]], dict[str, str]]:
    """Return callees_of, callers_of, and id_to_function: for a plain graph every node maps
    to itself; for --contexts, a context node (e.g. `f[x={square}]`) maps to its own function
    id (`f`), so --target can match the function a context belongs to instead of the whole
    context string (which embeds every widened token and is both unwieldy and liable to a
    stray substring match inside that dump)."""
    with open(path) as f:
        data = json.load(f)
    edges = data["context_edges"] if use_contexts else data["edges"]
    callees_of: dict[str, set[str]] = {}
    callers_of: dict[str, set[str]] = {}
    for e in edges:
        callees_of.setdefault(e["caller"], set()).add(e["callee"])
        callers_of.setdefault(e["callee"], set()).add(e["caller"])
    if use_contexts:
        id_to_function = {c["id"]: c["function"] for c in data["contexts"]}
    else:
        all_nodes = set(callees_of) | set(callers_of)
        id_to_function = {n: n for n in all_nodes}
    return callees_of, callers_of, id_to_function


def all_paths_to(target: str, callers_of: dict[str, set[str]], max_paths: int) -> list[list[str]]:
    """Every simple call path from an entry point down to `target`, capped at `max_paths`."""
    paths: list[list[str]] = []

    def walk(node: str, trail: list[str]) -> None:
        if len(paths) >= max_paths:
            return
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


def find_paths(graph: str, target: str, exact: bool, use_contexts: bool,
                max_paths: int) -> tuple[dict[str, set[str]], list[list[str]]]:
    """Load GRAPH, resolve `target` (exact or substring) against its node ids, and return
    its callees map together with every simple path found to each match."""
    callees_of, callers_of, id_to_function = load_graph(graph, use_contexts)
    all_nodes = set(callees_of) | set(callers_of)
    if exact:
        matches = sorted(n for n in all_nodes if id_to_function.get(n, n) == target)
        if not matches:
            raise SystemExit(f"no function id in {graph} equals {target!r}")
    else:
        matches = sorted(n for n in all_nodes if target in id_to_function.get(n, n))
        if not matches:
            raise SystemExit(f"no function id in {graph} contains {target!r}")

    all_paths: list[list[str]] = []
    for one_target in matches:
        paths = all_paths_to(one_target, callers_of, max_paths)
        capped = " (capped)" if len(paths) >= max_paths else ""
        print(f"{one_target}: {len(paths)} path(s){capped}")
        for path in paths:
            print("  " + " -> ".join(path))
        all_paths.extend(paths)
    return callees_of, all_paths


def emit_dot(paths: list[list[str]], callees_of: dict[str, set[str]], out_path: str,
             siblings: bool, plain_labels: bool = False, sibling_limit: int = 4) -> None:
    """Write the union of `paths` to `out_path` as one DOT graph, path nodes and edges in red.

    With `siblings`, each path node also gets up to `sibling_limit` of its other callees, drawn
    in gray with dashed edges.

    callees_of    caller -> callees map of the whole graph, used only for `siblings`
    plain_labels  label each node with its function id (`stub`) instead of its full id
    """
    nodes ={n for path in paths for n in path}
    edges = {(a, b) for path in paths for a, b in zip(path, path[1:])}

    lines = ["digraph trace {", '  rankdir=TB; fontname="Helvetica";',
             '  node [shape=box, fontname="Helvetica", style=filled, fillcolor="#ffe0b3", color="#b42318", penwidth=2];']
    for n in sorted(nodes):
        label = stub(n) if plain_labels else n
        lines.append(f'  "{n}" [label="{label}"];')
    for a, b in sorted(edges):
        lines.append(f'  "{a}" -> "{b}" [color="#b42318", penwidth=2];')

    if siblings:
        seen_siblings: set[str] = set()
        for n in sorted(nodes):
            others = sorted(c for c in callees_of.get(n, ()) if c not in nodes)[:sibling_limit]
            for other in others:
                if other not in seen_siblings:
                    lines.append(f'  "{other}" [fillcolor="#eeeeee", color="#8a929c", penwidth=1];')
                    seen_siblings.add(other)
                lines.append(f'  "{n}" -> "{other}" [color="#8a929c", style=dashed];')

    lines.append("}")
    with open(out_path, "w") as f:
        f.write("\n".join(lines) + "\n")


def stub(node: str) -> str:
    """The plain function id a (possibly context-qualified) node belongs to: text before its
    first `[`, or the node itself when it is not context-qualified."""
    return node.split("[", 1)[0]


def emit_diff_dot(imprecise_paths: list[list[str]], precise_paths: list[list[str]], out_path: str) -> None:
    """Overlay `imprecise_paths` on `precise_paths` in one DOT: edges in both are red, edges
    only in `imprecise_paths` are amber, edges only in `precise_paths` are dashed blue (would
    mean the imprecise run lost a real edge -- should not happen for a sound analysis).

    Node ids stay full (context-qualified, if the traces were) so edges stay correct, but a
    node's drawn label is stubbed back to its plain function id when another node shares that
    stub -- the overlay is a which-edges-differ picture, not a context inspector, so distinct
    contexts of the same function are left to look alike here, same as before --contexts
    existed; the standalone precise/imprecise traces still show full context detail."""
    imp_edges = {(a, b) for path in imprecise_paths for a, b in zip(path, path[1:])}
    prec_edges = {(a, b) for path in precise_paths for a, b in zip(path, path[1:])}
    common = imp_edges & prec_edges
    only_imprecise = imp_edges - prec_edges
    only_precise = prec_edges - imp_edges
    nodes = {n for path in imprecise_paths + precise_paths for n in path}

    stub_counts: dict[str, int] = {}
    for n in nodes:
        stub_counts[stub(n)] = stub_counts.get(stub(n), 0) + 1

    lines = ["digraph diff {", '  rankdir=TB; fontname="Helvetica";',
             '  node [shape=box, fontname="Helvetica", style=filled, fillcolor="#eeeeee", color="#333333"];']
    for n in sorted(nodes):
        label = stub(n) if stub_counts[stub(n)] > 1 else n
        lines.append(f'  "{n}" [label="{label}"];')
    for a, b in sorted(common):
        lines.append(f'  "{a}" -> "{b}" [color="#b42318", penwidth=2];')
    for a, b in sorted(only_imprecise):
        lines.append(f'  "{a}" -> "{b}" [color="#d97706", penwidth=2, style=dotted];')
    for a, b in sorted(only_precise):
        lines.append(f'  "{a}" -> "{b}" [color="#2563eb", penwidth=2, style=dotted];')

    lines.append("}")
    with open(out_path, "w") as f:
        f.write("\n".join(lines) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", help="entry .py file callme analyses (its own entry, like python -m callme FILE)")
    ap.add_argument("--target", required=True, help="function id, or a substring of one")
    ap.add_argument("--exact", action="store_true", help="match --target exactly instead of as a substring")
    ap.add_argument("--out", help="DOT path (plain run), or file-name prefix (--compare: writes _precise/_imprecise/_overlay.dot)")
    ap.add_argument("--siblings", action="store_true",
                     help="also draw, in gray, a few of each path node's other callees")
    ap.add_argument("--contexts", action="store_true",
                     help="trace over context_edges (one node per function+context) instead of edges")
    ap.add_argument("--plain-labels", action="store_true",
                     help="with --contexts, draw every node's plain function id instead of its full context "
                          "string (how the DOT looked before --contexts existed); --compare's overlay "
                          "always does this already, for nodes that would otherwise look identical")
    ap.add_argument("--compare", action="store_true",
                     help="also run callme with --disable turned off and overlay the two traces")
    ap.add_argument("--disable", choices=sorted(DISABLE_FLAGS), default="flow-sensitivity",
                     help="with --compare, which callme precision feature the second run turns off (default flow-sensitivity)")
    ap.add_argument("--id-style", default="module", help="id style callme uses (default module)")
    ap.add_argument("--max-paths", type=int, default=500,
                     help="stop enumerating paths to one target after this many (default 500)")
    args = ap.parse_args()

    precise_json = run_callme(args.source, args.id_style, [])
    try:
        print("--- precise (callme default) ---\n")
        callees_of, precise_paths = find_paths(precise_json, args.target, args.exact, args.contexts, args.max_paths)

        if not args.compare:
            if args.out:
                emit_dot(precise_paths, callees_of, args.out, siblings=args.siblings, plain_labels=args.plain_labels)
                print(f"\nwrote {args.out}")
            return

        imprecise_json = run_callme(args.source, args.id_style, DISABLE_FLAGS[args.disable])
        try:
            print(f"\n--- {args.disable} disabled ---\n")
            imp_callees_of, imprecise_paths = find_paths(
                imprecise_json, args.target, args.exact, args.contexts, args.max_paths)
        finally:
            os.unlink(imprecise_json)

        if args.out:
            prefix = args.out[:-4] if args.out.endswith(".dot") else args.out
            emit_dot(precise_paths, callees_of, f"{prefix}_precise.dot", siblings=args.siblings, plain_labels=args.plain_labels)
            emit_dot(imprecise_paths, imp_callees_of, f"{prefix}_imprecise.dot", siblings=args.siblings, plain_labels=args.plain_labels)
            emit_diff_dot(imprecise_paths, precise_paths, f"{prefix}_overlay.dot")
            print(f"\nwrote {prefix}_precise.dot, {prefix}_imprecise.dot, {prefix}_overlay.dot")
    finally:
        os.unlink(precise_json)


if __name__ == "__main__":
    main()
