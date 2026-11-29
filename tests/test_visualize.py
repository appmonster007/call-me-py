"""The solver tracer in visualize/ records what `solve` really does, and the page renders it.

For every example and both solvers, a traced run must reach the same state as an untraced
`solve`. Its round phases must visit exactly the nodes known when they start, and replaying
the recorded queue must pop each node the worklist visited, in order. The Rust port's trace
(`--rust`) must pass the same checks and end with the Python solvers' graph.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

import pytest

import callme.analysis.solver as solver_mod
import callme.analysis.worklist as worklist_mod
from callme.analysis import State, solve
from callme.frontend import build_program, parse_file
from visualize import Tables, build_rust, record, render_page, trace_program, trace_rust
from visualize.__main__ import main as cli
from visualize.rust import BINARY

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"
ENTRIES = sorted([*EXAMPLES.glob("*.py"), EXAMPLES / "project-1" / "main.py",
                  *(EXAMPLES / "cases").glob("*/*.py"), *(EXAMPLES / "cases").glob("*/*/main.py")])
MODES: dict[str, dict[str, Any]] = {
    "flow": {}, "fi-unreachable": {"flow_sensitive": False, "include_unreachable": True}}
FROM_QUEUE = {"queue", "decorators"}
UNRESOLVED_DECORATOR = """
import nowhere
def g(): pass
@nowhere.deco
def f():
    g()
f()
"""


def _id(p: Path) -> str:
    """Return the test id of entry `p`: its path under examples/, without the suffix."""
    return str(p.relative_to(EXAMPLES).with_suffix(""))


@pytest.fixture(scope="module")
def rust_bin() -> Path:
    """Return the Rust port's `callme-dump`, built with cargo; skip if neither is there."""
    if shutil.which("cargo") is None:
        if not BINARY.exists():
            pytest.skip("cargo is not installed and callme-rs is not built")
        return BINARY
    return build_rust()


def _check_run(run: dict[str, Any]) -> None:
    """Check one solver's JSON trace for consistency: phases, round sizes and the queue."""
    visits, phases = run["visits"], run["phases"]
    assert phases and phases[0]["start"] == 0
    assert [p["start"] for p in phases] == sorted(p["start"] for p in phases)
    known = len(run["roots"])
    pending: set[int] = set()
    ends = [p["start"] for p in phases[1:]] + [len(visits)]
    if run["name"] == "worklist":
        assert all(p["run"] == 1 and p["kind"] in FROM_QUEUE for p in phases)
    for k, (p, end) in enumerate(zip(phases, ends)):
        if p["kind"] == "round":  # a full round visits every node known at its start
            assert sum(not visits[i][7] for i in range(p["start"], end)) == known, (k, p)
        for i in range(p["start"], end):
            v = visits[i]
            assert v[1] == k
            assert v[7] <= (visits[i - 1][7] + 1 if i else 0), "a nested visit follows its parent"
            if i == p["start"]:
                for x in p["queued"]:
                    assert x not in pending, f"phase {k} queued node {x} twice"
                    pending.add(x)
            if v[7]:
                assert not v[6], "a nested visit queues nothing itself"
            elif p["kind"] in FROM_QUEUE:
                assert v[0] in pending, f"visit {i} popped node {v[0]} that was not queued"
                pending.remove(v[0])
            for x in v[6]:
                assert x not in pending, f"visit {i} queued node {x} twice"
                pending.add(x)
            known += len(v[4])
            assert bool(v[2]) == bool(v[3] or v[5]), "a visit changed something iff something grew"
    assert not pending, "the replayed worklist was not drained"
    assert known == run["final"]["nodes"]


@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("path", ENTRIES, ids=_id)
def test_trace_is_what_solve_does(path: Path, mode: str) -> None:
    prog = parse_file(path)
    trace = trace_program(prog, _id(path), timing=False, **MODES[mode])
    doc = trace.to_dict()
    for r, run in zip(trace.runs, doc["solvers"], strict=True):
        assert r.state.same_result(solve(prog, solver=r.solver, **MODES[mode]))
        _check_run(run)
    assert doc["compare"]["function_edges"]
    json.dumps(doc)


@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("path", ENTRIES, ids=_id)
def test_the_rust_trace_is_consistent(path: Path, mode: str, rust_bin: Path) -> None:
    doc = trace_rust([path], _id(path), binary=rust_bin, timing=False, **MODES[mode])
    assert doc["implementation"] == "rust" and doc["compare"]["function_edges"]
    prog = parse_file(path)
    for run in doc["solvers"]:
        _check_run(run)
        s = solve(prog, solver=run["name"], **MODES[mode])
        funcs = {(e.caller.func, e.callee.func) for e in s.edges}
        assert run["final"] == {"nodes": len(s.order), "edges": len(s.edges),
                                "function_edges": len(funcs)}


def test_the_solver_functions_are_put_back() -> None:
    before = (solver_mod.visit, solver_mod.step, worklist_mod.visit,
              worklist_mod.solve_worklist, State.grew)
    prog = build_program("def f(): pass\nf()\n", "t.py")
    record(prog, "rounds", Tables())
    record(prog, "worklist", Tables())
    with pytest.raises(ValueError, match="unknown solver"):  # raised inside the traced solve
        record(prog, "bogus", Tables())  # pyright: ignore[reportArgumentType]
    after = (solver_mod.visit, solver_mod.step, worklist_mod.visit,
             worklist_mod.solve_worklist, State.grew)
    assert before == after


def test_a_decorator_phase_queues_the_decorated_nodes() -> None:
    prog = build_program(UNRESOLVED_DECORATOR, "t.py")
    doc = trace_program(prog, "t", timing=False).to_dict()
    rounds, worklist = doc["solvers"]
    assert sum(p["decos"] for p in rounds["phases"]) == 1
    deco = [p for p in worklist["phases"] if p["kind"] == "decorators"]
    assert len(deco) == 1 and deco[0]["decos"] == 1
    assert [doc["nodes"][n][0] for n in deco[0]["queued"]] == ["<module>"]
    _check_run(worklist)


def test_the_page_inlines_the_trace() -> None:
    prog = build_program("def f(): pass\nf()\n", "t.py")
    trace = trace_program(prog, "</script><b>", timing=False)
    page = render_page(trace)
    assert render_page(trace.to_dict()) == page
    assert "__TRACE_JSON__" not in page and "</script><b>" not in page
    m = re.search(r'<script id="trace" type="application/json">(.*?)</script>', page, re.S)
    assert m is not None and json.loads(m.group(1))["title"] == "</script><b>"


@pytest.mark.skipif(shutil.which("node") is None, reason="node is not installed")
def test_the_page_script_parses(tmp_path: Path) -> None:
    page = (Path(__file__).resolve().parent.parent / "visualize" / "template.html").read_text()
    scripts = re.findall(r"<script>(.*?)</script>", page, re.S)
    assert len(scripts) == 1
    js = tmp_path / "page.js"
    js.write_text(scripts[0])
    subprocess.run(["node", "--check", str(js)], check=True)


def test_cli_writes_the_page_and_the_trace(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    out, raw = tmp_path / "p.html", tmp_path / "p.json"
    entry = str(EXAMPLES / "project-1" / "main.py")
    assert cli([entry, "-o", str(out), "--json", str(raw), "--no-timing"]) == 0
    assert capsys.readouterr().out.split() == [str(out), str(raw)]
    doc = json.loads(raw.read_text())
    assert [s["name"] for s in doc["solvers"]] == ["rounds", "worklist"]
    assert all(s["seconds"] is None for s in doc["solvers"])
    assert doc["nodes"][0][0] == "main.<module>"  # module-qualified names: several modules
    assert doc["implementation"] == "python"
    assert out.read_text().startswith("<!doctype html>")


def test_cli_traces_the_rust_port(tmp_path: Path, capsys: pytest.CaptureFixture[str],
                                  rust_bin: Path) -> None:
    out, raw = tmp_path / "p.html", tmp_path / "p.json"
    entry = str(EXAMPLES / "project-1" / "main.py")
    assert cli([entry, "-o", str(out), "--json", str(raw), "--rust", "--rust-bin", str(rust_bin)]) == 0
    doc = json.loads(raw.read_text())
    assert doc["implementation"] == "rust"
    assert [s["name"] for s in doc["solvers"]] == ["rounds", "worklist"]
    assert all(s["seconds"] is not None for s in doc["solvers"])
    assert doc["nodes"][0][0] == "main.<module>"
    assert out.read_text().startswith("<!doctype html>")
    capsys.readouterr()
    assert cli([entry, "-o", str(out), "--rust", "--rust-bin", str(tmp_path / "missing")]) == 1
    assert "cannot run" in capsys.readouterr().err
