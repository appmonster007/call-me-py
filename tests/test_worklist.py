"""The worklist solver reaches the round solver's fixpoint, and tracks every dependency it needs.

Every `test_worklist_matches_rounds` run checks `not step(prog, worklist.copy()).changed`
afterwards, so any `State` read that is not recorded fails the test.
"""
from __future__ import annotations

import ast
import json
from pathlib import Path
from typing import Any

import pytest

from callme import CallGraphPass, run_passes
from callme.__main__ import main as cli
from callme.analysis import Facts, PassState, State, init_state, solve, solve_worklist, step
from callme.frontend import Program, build_program, parse_file

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"
ENTRIES = sorted([*EXAMPLES.glob("*.py"), EXAMPLES / "project-1" / "main.py",
                  *(EXAMPLES / "cases").glob("*/*.py"), *(EXAMPLES / "cases").glob("*/*/main.py")])
MODES = {"flow": {}, "fi-unreachable": {"flow_sensitive": False, "include_unreachable": True}}


def _id(p: Path) -> str:
    """Return the test id of entry `p`: its path under examples/, without the suffix."""
    return str(p.relative_to(EXAMPLES).with_suffix(""))


@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("path", ENTRIES, ids=_id)
def test_worklist_matches_rounds(path: Path, mode: str) -> None:
    prog = parse_file(path)
    rounds = solve(prog, **MODES[mode])
    worklist = solve(prog, solver="worklist", **MODES[mode])
    assert not step(prog, worklist.copy()).changed, "worklist missed a dependency"
    assert worklist.same_result(rounds)
    assert worklist.deps is None and not worklist.pending_decos


@pytest.mark.parametrize("path", ENTRIES[::7], ids=_id)
def test_worklist_fixpoint_is_stable(path: Path) -> None:
    prog = parse_file(path)
    s = solve(prog, solver="worklist")
    again = solve_worklist(prog, init_state(prog, s.copy()))
    assert not again.changed
    assert again.same_result(s)


def test_worklist_converges_in_one_pipeline_round() -> None:
    prog = parse_file(EXAMPLES / "project-1" / "main.py")
    seen: list[int] = []
    s = solve(prog, solver="worklist", max_rounds=1, on_round=lambda r, _st: seen.append(r))
    assert seen == [0]
    assert not step(prog, s.copy()).changed
    assert s.same_result(solve(prog))


def test_flow_worklist_does_not_self_requeue_on_own_env() -> None:
    """In flow mode, growing a node's own summary does not re-queue that node itself."""
    prog = build_program("def f(x):\n    y = x\n    return y\ndef g(): pass\nf(g)\n", "t.py")
    from visualize import Tables, record
    tr = record(prog, "worklist", Tables())
    assert len(tr.visits) == len(tr.state.order)
    assert not step(prog, tr.state.copy()).changed
    assert tr.state.same_result(solve(prog))


def test_program_site_cache_reuses_sites() -> None:
    """`Program.site` returns the same `Site` object for repeated lookups of an AST node."""
    prog = build_program("def f(): pass\nf()\n", "t.py")
    call_stmt = prog.tree.body[1]
    assert isinstance(call_stmt, ast.Expr)
    a = prog.site(prog.module, call_stmt.value)
    b = prog.site(prog.module, call_stmt.value)
    assert a is b


def test_worklist_resumes_a_round_solver_state() -> None:
    prog = build_program("def f(): pass\ndef dead(): f()\nf()\n", "t.py")
    chained = solve(prog, solve(prog), include_unreachable=True, solver="worklist")
    assert not step(prog, chained.copy()).changed
    assert chained.same_result(solve(prog, include_unreachable=True))


def test_worklist_resumes_rounds_state_inplace_with_cached_deref() -> None:
    """A `_deref_cache` entry populated during a rounds run still records hierarchy reads."""
    src = """
def f(): pass
def sink(a=None): pass

other = []
other.append(f)

Base = None
class C(Base):
    pass

def use(x, s):
    s(**x)

c = C()
use([c], sink)

def dead():
    global Base
    Base = list
    c.append(f)
"""
    prog = build_program(src, "t.py")
    s1 = solve(prog, solver="rounds", flow_sensitive=False)
    expected = solve(prog, s1.copy(), include_unreachable=True, solver="rounds")
    s2 = solve(prog, s1, include_unreachable=True, solver="worklist", inplace=True)
    assert not step(prog, s2.copy()).changed
    assert s2.same_result(expected)


def test_a_new_edge_alone_counts_as_a_change() -> None:
    prog = build_program("def f(): pass\nf()\n", "t.py")
    state = solve(prog)
    edge = state.edges.pop()  # everything else is at its fixpoint
    assert solve_worklist(prog, state).changed
    assert edge in state.edges


class _Reach:
    """A second pass that reads the call graph: the functions it has nodes for."""

    name: str = "reach"

    class S:
        funcs: frozenset[Any]

        def __init__(self, funcs: frozenset[Any] = frozenset()) -> None:
            self.funcs = funcs

        def copy(self) -> _Reach.S:
            return _Reach.S(self.funcs)

        def same_result(self, other: _Reach.S) -> bool:
            return self.funcs == other.funcs

    def init(self, _prog: Program, _facts: Facts, state: PassState | None) -> _Reach.S:
        return state if isinstance(state, _Reach.S) else _Reach.S()

    def step(self, _prog: Program, facts: Facts) -> bool:
        st, cg = facts.get(self.name, _Reach.S), facts.get("callgraph", State)
        new = frozenset(n.func for n in cg.order)
        changed = new != st.funcs
        st.funcs = new
        return changed


def test_worklist_pass_in_a_pipeline() -> None:
    prog = parse_file(ENTRIES[0])
    facts = run_passes(prog, [CallGraphPass(solver="worklist"), _Reach()])
    assert facts.get("callgraph", State).same_result(solve(prog))
    assert run_passes(prog, [CallGraphPass(solver="worklist"), _Reach()], facts).same_result(facts)


def test_unknown_solver_is_rejected() -> None:
    prog = build_program("def f(): pass\n", "t.py")
    with pytest.raises(ValueError, match="unknown solver"):
        solve(prog, solver="bogus")  # pyright: ignore[reportArgumentType]


def _canonical(text: str) -> Any:
    """Parse a JSON graph, sorting the lists whose order follows node discovery."""
    doc = json.loads(text)
    for key in ("contexts", "context_edges"):
        doc[key] = sorted(doc[key], key=lambda x: json.dumps(x, sort_keys=True))
    return doc


def test_cli_solver_option(tmp_path: Path) -> None:
    entry = str(EXAMPLES / "project-1" / "main.py")
    a, b = tmp_path / "a.json", tmp_path / "b.json"
    assert cli([entry, "-o", str(a)]) == 0
    assert cli([entry, "--solver", "worklist", "-o", str(b)]) == 0
    assert _canonical(a.read_text()) == _canonical(b.read_text())
