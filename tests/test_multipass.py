"""Multi-pass solving: solve/step/analyze outputs can be fed back as inputs."""
from __future__ import annotations

import json
from collections.abc import Iterable
from pathlib import Path

import pytest

from callme.analysis import analyze, solve, step
from callme.frontend import build_program, parse_file

CASES = sorted((Path(__file__).resolve().parent.parent / "examples" / "cases").glob("*/*.py"))  # single-file cases of every family


@pytest.mark.parametrize("path", CASES, ids=lambda p: p.stem)
def test_solve_is_idempotent(path: Path) -> None:
    prog = parse_file(path)
    s1 = solve(prog)
    s2 = solve(prog, s1)
    assert s2.same_result(s1)
    assert not step(prog, s1.copy()).changed  # s1 is already a fixpoint


@pytest.mark.parametrize("path", CASES, ids=lambda p: p.stem)
def test_chained_passes_match_single_pass(path: Path) -> None:
    prog = parse_file(path)
    chained = solve(prog, solve(prog), include_unreachable=True)
    direct = solve(prog, include_unreachable=True)
    assert chained.same_result(direct)


@pytest.mark.parametrize("path", CASES, ids=lambda p: p.stem)
def test_analyze_output_refeeds_stably(path: Path) -> None:
    prog = parse_file(path)
    state = solve(prog)
    for node in list(state.order):
        env, ret, calls = analyze(node, state.copy(), prog)
        env2, ret2, calls2 = analyze(node, state.copy(), prog, env)
        assert (env2, ret2, set(calls2)) == (env, ret, set(calls))


def test_input_state_not_mutated_unless_inplace() -> None:
    prog = build_program("def f(): pass\nf()\n", "t.py")
    s1 = solve(prog)
    snap = s1.copy()
    solve(prog, s1, include_unreachable=True)
    assert s1.same_result(snap)
    s3 = solve(prog, s1, inplace=True)
    assert s3 is s1


def test_state_from_other_program_rejected() -> None:
    a = build_program("def f(): pass\n", "a.py")
    b = build_program("def g(): pass\n", "b.py")
    with pytest.raises(ValueError):
        solve(b, solve(a))


def test_conflicting_max_contexts_rejected() -> None:
    prog = build_program("def f(): pass\n", "t.py")
    with pytest.raises(ValueError):
        solve(prog, solve(prog, max_contexts=4), max_contexts=8)


def test_conflicting_flow_sensitivity_rejected() -> None:
    prog = build_program("def f(): pass\n", "t.py")
    fi = solve(prog, flow_sensitive=False)
    assert not solve(prog, fi).flow  # a resumed state keeps its mode
    with pytest.raises(ValueError):
        solve(prog, fi, flow_sensitive=True)


# ------------------------------------------------------------ program identity
from callme import CallGraphPass, analyze_file, run_passes
from callme.__main__ import main as cli
import callme.analysis.solver as solver_mod
from callme.analysis import Facts, PassState, State, init_state
from callme.frontend import Program
from callme.model import Closure, FuncId
from callme.output import (build_callgraph, facts_from_dict, facts_to_dict, icfg_from_state,
                           load_state, save_state, state_from_dict, state_to_dict)

SRC = "def f(): pass\nf()\n"


def test_reparsed_unchanged_program_is_accepted() -> None:
    s = solve(build_program(SRC, "t.py"))
    again = solve(build_program(SRC, "t.py"), s)
    assert again.same_result(s)


@pytest.mark.parametrize("src, name", [("def g(): pass\ng()\n", "t.py"), (SRC, "other.py")])
def test_edited_or_renamed_program_is_rejected(src: str, name: str) -> None:
    s = solve(build_program(SRC, "t.py"))
    with pytest.raises(ValueError, match="different program"):
        solve(build_program(src, name), s)


def test_callgraph_keeps_state_for_chaining(tmp_path: Path) -> None:
    path = tmp_path / "m.py"
    path.write_text("def f(): pass\ndef dead(): f()\nf()\n")
    cg1 = analyze_file(path, id_style="short")
    cg2 = analyze_file(path, id_style="short", state=cg1.state, include_unreachable=True)
    assert ("dead", "f") in cg2.function_edges() and ("dead", "f") not in cg1.function_edges()
    direct = analyze_file(path, id_style="short", include_unreachable=True)
    assert cg2.state.same_result(direct.state)
    path.write_text("def f(): pass\n")
    with pytest.raises(ValueError):
        analyze_file(path, state=cg1.state)


# ------------------------------------------------------------ widening
# With one context per function, merging order also shows up at function level here:
# the direct run keeps a spurious edge (P.from_str -> Q.__init__, via_field -> g)
# that the chained run avoids. Same cause as ORDER_DEPENDENT.
WIDEN_ORDER_DEPENDENT = {(1, "16_constructors"), (1, "48_heap_mutation")}


@pytest.mark.parametrize("path, k", [
    pytest.param(p, k, id=f"{k}-{p.stem}",
                 marks=[pytest.mark.xfail(strict=True, reason="order-dependent widening")]
                 if (k, p.stem) in WIDEN_ORDER_DEPENDENT else [])
    for k in (1, 2) for p in CASES])
def test_widened_states_refeed_and_chain(path: Path, k: int) -> None:
    prog = parse_file(path)
    s1 = solve(prog, max_contexts=k)
    assert solve(prog, s1).same_result(s1)
    # which contexts get merged depends on pass order; function-level edges do not
    chained = build_callgraph(prog, solve(prog, s1, include_unreachable=True)).function_edges()
    direct = build_callgraph(prog, solve(prog, include_unreachable=True, max_contexts=k)).function_edges()
    assert chained == direct


# ------------------------------------------------------------ step / analyze
@pytest.mark.parametrize("path", CASES[:10], ids=lambda p: p.stem)
def test_manual_step_loop_equals_solve(path: Path) -> None:
    prog = parse_file(path)
    s = init_state(prog)
    for _ in range(1000):
        if not step(prog, s).changed:
            break
    assert s.same_result(solve(prog))


def test_analyze_joins_explicit_env() -> None:
    """Flow-insensitive: a seeded env is part of the starting union, so every read sees it."""
    prog = build_program("def a(): pass\ndef b(): pass\nx = a\nx()\n", "t.py")
    s = solve(prog, flow_sensitive=False)
    mod = s.order[0]
    a_tok = next(iter(s.envs[mod]["x"]))
    b_tok = next(iter(s.envs[mod]["b"]))
    default = analyze(mod, s.copy(), prog)
    assert analyze(mod, s.copy(), prog, s.envs[mod]) == default
    env, _, calls = analyze(mod, s.copy(), prog, {"x": frozenset([b_tok])})
    assert env["x"] >= {a_tok, b_tok}  # seeded value is joined, not replaced
    assert {callee.func.qualname for _, callee in calls} == {"a", "b"}


def test_flow_analyze_joins_explicit_env_into_summary_only() -> None:
    """Flow-sensitive: a seeded env joins the returned summary, but `x = a` still
    replaces x before the call, so the seed cannot add a callee."""
    prog = build_program("def a(): pass\ndef b(): pass\nx = a\nx()\n", "t.py")
    s = solve(prog)
    mod = s.order[0]
    a_tok = next(iter(s.envs[mod]["x"]))
    b_tok = next(iter(s.envs[mod]["b"]))
    default = analyze(mod, s.copy(), prog)
    assert analyze(mod, s.copy(), prog, s.envs[mod]) == default
    env, _, calls = analyze(mod, s.copy(), prog, {"x": frozenset([b_tok])})
    assert env["x"] >= {a_tok, b_tok}
    assert {callee.func.qualname for _, callee in calls} == {"a"}


def test_analyze_only_registers_contexts() -> None:
    prog = build_program("def f(g): g()\ndef h(): pass\nf(h)\n", "t.py")
    s = init_state(prog)
    analyze(s.order[0], s, prog)
    assert len(s.order) == 2  # f[g={h}] registered ...
    assert not s.envs and not s.ret and not s.edges  # ... but nothing written back


# ------------------------------------------------------------ nested first visits
STALE = "def make():\n    return g\ndef g(): pass\ndef use(cb):\n    cb()\nuse(make())\n"


def _cb_contexts(prog: Program, flow: bool) -> set[frozenset[str]]:
    """Return, per context of `use` after solving, the functions its `cb` holds."""
    s = solve(prog, flow_sensitive=flow)
    return {frozenset(t.func.qualname for t in dict(n.ctx.params).get("cb", ()) if isinstance(t, Closure))
            for n in s.order if n.func.qualname == "use"}


@pytest.mark.parametrize("flow", [True, False], ids=["flow", "fi"])
def test_fresh_callee_is_analysed_before_its_caller_goes_on(flow: bool, monkeypatch: pytest.MonkeyPatch) -> None:
    """`make()` is visited nested, so `use` is entered once, with `cb={g}`, and not first with nothing."""
    prog = build_program(STALE, "t.py")
    assert _cb_contexts(prog, flow) == {frozenset({"g"})}
    monkeypatch.setattr(solver_mod, "MAX_NEST", 0)  # without nesting the stale context stays
    assert _cb_contexts(prog, flow) == {frozenset(), frozenset({"g"})}


@pytest.mark.parametrize("path", CASES, ids=lambda p: p.stem)
def test_function_edges_do_not_depend_on_the_nesting_cap(path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Stale contexts are extra contexts, not extra function edges, on the cases: a difference
    means a nested visit lost or invented a call."""
    prog = parse_file(path)

    def edges() -> set[tuple[FuncId, FuncId]]:
        return {(e.caller.func, e.callee.func) for e in solve(prog, include_unreachable=True).edges}

    nested = edges()
    for cap in (0, 1):
        monkeypatch.setattr(solver_mod, "MAX_NEST", cap)
        assert edges() == nested, cap


def test_fresh_holds_the_nodes_not_analysed_yet(tmp_path: Path) -> None:
    prog = build_program(STALE, "t.py")
    s = init_state(prog, include_unreachable=True)
    assert s.fresh == set(s.order) and s.copy().fresh == s.fresh
    solved = solve(prog, s)
    assert not solved.fresh
    analyze(s.order[0], s, prog)  # analyze alone visits nothing, so what it registers stays fresh
    assert s.fresh == set(s.order)
    assert not state_from_dict(prog, json.loads(json.dumps(state_to_dict(solved)))).fresh


# ------------------------------------------------------------ pipeline
class ReachPass:
    """Toy second analysis: functions reachable in the call graph (reads its facts)."""

    name: str = "reach"

    class S:
        funcs: set[FuncId]

        def __init__(self, funcs: Iterable[FuncId] = ()) -> None:
            self.funcs = set(funcs)

        def copy(self) -> ReachPass.S:
            return ReachPass.S(self.funcs)

        def same_result(self, other: ReachPass.S) -> bool:
            return self.funcs == other.funcs

    def init(self, _prog: Program, _facts: Facts, state: PassState | None) -> ReachPass.S:
        return state if isinstance(state, ReachPass.S) else ReachPass.S()

    def step(self, _prog: Program, facts: Facts) -> bool:
        st, cg = facts.get(self.name, ReachPass.S), facts.get("callgraph", State)
        new = {n.func for n in cg.order} - st.funcs
        st.funcs |= new
        return bool(new)


def test_pipeline_matches_solve_and_is_idempotent() -> None:
    prog = parse_file(CASES[7])
    facts = run_passes(prog, [CallGraphPass(), ReachPass()])
    assert facts["callgraph"].same_result(solve(prog))
    reach, cg = facts.get("reach", ReachPass.S), facts.get("callgraph", State)
    assert reach.funcs == {n.func for n in cg.order}
    assert run_passes(prog, [CallGraphPass(), ReachPass()], facts).same_result(facts)


def test_pipeline_keeps_unlisted_states_and_alternates() -> None:
    prog = build_program("def f(): pass\ndef dead(): pass\nf()\n", "t.py")
    facts = run_passes(prog, [CallGraphPass(), ReachPass()])
    later = run_passes(prog, [CallGraphPass(include_unreachable=True)], facts)
    assert later["reach"].same_result(facts["reach"])  # not run, kept
    both = run_passes(prog, [CallGraphPass(include_unreachable=True), ReachPass()], facts)
    assert "dead" in {f.qualname for f in both.get("reach", ReachPass.S).funcs}
    before = facts.get("reach", ReachPass.S)
    assert "dead" not in {f.qualname for f in before.funcs}  # input not mutated


def test_pipeline_rejects_other_program_and_non_convergence() -> None:
    a, b = build_program(SRC, "a.py"), build_program(SRC, "b.py")
    with pytest.raises(ValueError):
        run_passes(b, [CallGraphPass()], run_passes(a, [CallGraphPass()]))

    class Never:
        name: str = "never"

        def init(self, _prog: Program, _facts: Facts, _state: PassState | None) -> ReachPass.S:
            return ReachPass.S()

        def step(self, _prog: Program, _facts: Facts) -> bool:
            return True

    with pytest.raises(RuntimeError, match="never"):
        run_passes(a, [Never()], max_rounds=3)


def test_icfg_from_state_matches_callgraph_icfg() -> None:
    prog = parse_file(CASES[7])
    s = solve(prog)
    assert set(icfg_from_state(prog, s).edges()) == set(build_callgraph(prog, s).icfg().edges())


# ------------------------------------------------------------ persistence
@pytest.mark.parametrize("path", CASES, ids=lambda p: p.stem)
def test_state_roundtrip(path: Path) -> None:
    prog = parse_file(path)
    for s in (solve(prog), solve(prog, include_unreachable=True), solve(prog, max_contexts=1),
              solve(prog, flow_sensitive=False)):
        d = json.loads(json.dumps(state_to_dict(s)))
        back = state_from_dict(parse_file(path), d)
        assert back.same_result(s) and back.max_ctx == s.max_ctx and back.flow == s.flow
        assert solve(prog, back).same_result(s)  # resumable


def test_load_rejects_other_program(tmp_path: Path) -> None:
    save_state(solve(build_program(SRC, "t.py")), tmp_path / "s.json")
    with pytest.raises(ValueError):
        load_state(build_program(SRC + "\n", "t.py"), tmp_path / "s.json")


def test_facts_roundtrip_and_missing_codec() -> None:
    prog = parse_file(CASES[7])
    facts = run_passes(prog, [CallGraphPass()])
    assert facts_from_dict(prog, facts_to_dict(facts)).same_result(facts)
    with pytest.raises(ValueError, match="no codec"):
        facts_to_dict(run_passes(prog, [CallGraphPass(), ReachPass()]))


def test_cli_save_then_resume_equals_single_run(tmp_path: Path) -> None:
    case = str(CASES[3])
    cli([case, "--save-state", str(tmp_path / "s.json")])
    cli([case, "--load-state", str(tmp_path / "s.json"), "--include-unreachable",
         "-o", str(tmp_path / "chained.json")])
    cli([case, "--include-unreachable", "-o", str(tmp_path / "direct.json")])
    chained, direct = (json.loads((tmp_path / f).read_text()) for f in ("chained.json", "direct.json"))
    assert chained["edges"] == direct["edges"] and chained["sites"] == direct["sites"]


def test_persistence_roundtrip_all_value_rows() -> None:
    import textwrap

    src = textwrap.dedent("""\
        import functools
        from thirdparty import ext_deco

        def a(x, k=0): return x
        def b(): return 1

        class Meta(type):
            def __call__(cls, *args):
                return super().__call__(*args)

        class Base(metaclass=Meta):
            def m(self): return a(1)
            @classmethod
            def cm(cls): return b()
            @staticmethod
            def sm(): return b()
            @property
            def prop(self): return a(1)
            @prop.setter
            def prop(self, v): b()
            @prop.deleter
            def prop(self): b()

        class Sub(Base):
            def m(self):
                s = super()
                return s.m()

        @ext_deco
        def decorated():
            return 1

        def use(x):
            return x

        def setter():
            global g
            g = b

        g = a
        setter()
        p = functools.partial(a, k=b)
        xs = [Sub()]
        xs.append(p)
        use(Sub().m)
        use(Sub.cm)
        use(Sub.sm)
        use(Base.prop)
        use(p)
        Sub().m()
        decorated()
    """)
    prog = build_program(src, "all_rows.py")
    for s in (solve(prog), solve(prog, max_contexts=1)):
        doc = json.loads(json.dumps(state_to_dict(s)))
        tags = {row[0] for row in doc["values"]}
        assert {"node", "clo", "builtin", "class", "inst", "box", "bound",
                "classmethod", "staticmethod", "super", "property"} <= tags
        assert doc["unknown_decos"] and doc["writes"] and doc["extern"]
        assert doc["bases"] and doc["metaclasses"]
        back = state_from_dict(prog, doc)
        assert back.same_result(s)
        assert solve(prog, back).same_result(s)


def test_persistence_and_facts_validation_errors() -> None:
    prog = build_program("class C:\n    pass\ndef f(): pass\nf()\n", "t.py")
    base_doc = state_to_dict(solve(prog))

    # Header / non-dict / version errors.
    with pytest.raises(ValueError, match="not a callme-state"):
        state_from_dict(prog, [])
    bad_fmt = {**base_doc, "format": "wrong"}
    with pytest.raises(ValueError, match="not a callme-state"):
        state_from_dict(prog, bad_fmt)
    bad_ver = {**base_doc, "version": 4}
    with pytest.raises(ValueError, match="not a callme-state"):
        state_from_dict(prog, bad_ver)

    # Unknown function, class, module, malformed row, box without alloc, type mismatches.
    for values, match in [
        ([["clo", "no_such_func", None, 0]], "unknown function"),
        ([["class", "no_such_class"]], "unknown class"),
        ([["module", "no_such_module"]], "unknown module"),
        ([["class"]], "malformed value row"),
        ([["bogus", "x"]], "malformed value row"),
        ([["box", "list", None]], "without an allocation site"),
        ([["node", prog.module.uid, [], None, False], ["classmethod", 0]], "expected a token"),
        ([["class", next(iter(prog.classes)).uid],
          ["bound", 0, 0],
          ["node", prog.module.uid, [], 0, False]], "expected a Node"),
        ([["clo", prog.module.uid, None, 0], ["bound", 0, 0]], "expected a receiver"),
    ]:
        doc = {**base_doc, "values": values, "order": [], "envs": [], "ret": [],
               "entry": [], "edges": [], "inst_attrs": [], "heap": [], "writes": [],
               "unknown_decos": []}
        with pytest.raises(ValueError, match=match):
            state_from_dict(prog, doc)

    # Facts validation & codec type error.
    facts = run_passes(prog, [CallGraphPass()])
    fdoc = facts_to_dict(facts)
    with pytest.raises(ValueError, match="not a callme-facts"):
        facts_from_dict(prog, "bad")
    with pytest.raises(ValueError, match="not a callme-facts"):
        facts_from_dict(prog, {**fdoc, "format": "other"})
    with pytest.raises(ValueError, match="not a callme-facts"):
        facts_from_dict(prog, {**fdoc, "program": "wrong"})
    bad_facts = Facts(prog.fingerprint, {"callgraph": ReachPass.S()})
    with pytest.raises(TypeError, match="must be a State"):
        facts_to_dict(bad_facts)


def test_pipeline_and_solver_callbacks_inplace_and_errors() -> None:
    prog = build_program("def a(): return b\ndef b(): return 1\na()()\n", "t.py")

    rounds: list[int] = []
    s = solve(prog, on_round=lambda r, _st: rounds.append(r))
    assert rounds == list(range(len(rounds))) and len(rounds) >= 2

    with pytest.raises(RuntimeError, match="did not converge"):
        solve(prog, max_rounds=1)

    facts = Facts(prog.fingerprint)
    pass_rounds: list[int] = []
    out = run_passes(prog, [CallGraphPass(), ReachPass()], facts, inplace=True,
                     on_round=lambda r, _f: pass_rounds.append(r))
    assert out is facts
    assert "callgraph" in facts and "reach" in facts and "missing" not in facts
    assert pass_rounds == list(range(len(pass_rounds))) and len(pass_rounds) >= 2
    assert facts.get("callgraph", State).same_result(s)

    with pytest.raises(TypeError, match="state of pass"):
        facts.get("reach", State)
    with pytest.raises(TypeError, match="must be a State"):
        CallGraphPass().init(prog, facts, ReachPass.S())
