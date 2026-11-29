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


def test_staged_growth_matches_rounds_and_flushes() -> None:
    """Widened entries, promoted heap/attrs/extern/writes, and local accumulators stay exact."""
    n = 20
    lines = [
        "def pipe(*fns):",
        "    for fn in fns:",
        "        fn()",
        "class BoxObj: pass",
        "obj = BoxObj()",
        "reg_list = []",
        "reg_dict = {}",
        "G = None",
    ]
    for i in range(n):
        lines.append(f"def f{i}(): return f{i}")
        lines.append(f"def w{i}():\n    global G\n    G = f{i}")
    lines.append("def multi_ret(k):")
    for i in range(n):
        lines.append(f"    if k == {i}: return f{i}")
    lines.append("def run():")
    lines.append("    try:")
    lines.append("        x = None")
    for i in range(n):
        lines.append(f"        x = f{i}")
        lines.append(f"        reg_list.append(f{i})")
        lines.append(f"        reg_dict[f{i}] = f{i}")
        lines.append(f"        obj.cb = f{i}")
        lines.append(f"        BoxObj.cb = f{i}")
        lines.append(f"        w{i}()")
        lines.append(f"        pipe(f{i}, lambda: f{i}())")
    lines.append("    except Exception:")
    lines.append("        x()")
    lines.append("    G()")
    lines.append("    obj.cb()")
    lines.append("    BoxObj.cb()")
    lines.append("    for fn in reg_list: fn()")
    lines.append("    for k in reg_dict: k()")
    lines.append("    reg_dict[0]()")
    lines.append("    multi_ret(0)()")
    lines.append("big_dict = {" + ", ".join(f"'k{i}': f{i}" for i in range(n)) + "}")
    lines.append("big_dict['k0']()")
    lines.append("run()")
    prog = build_program("\n".join(lines) + "\n", "staged.py")
    for flow in (True, False):
        wl = solve(prog, max_contexts=2, flow_sensitive=flow, solver="worklist")
        rd = solve(prog, max_contexts=2, flow_sensitive=flow, solver="rounds")
        assert not step(prog, wl.copy()).changed
        assert {
            (e.caller.func.name, e.callee.func.name) for e in wl.edges
        } == {
            (e.caller.func.name, e.callee.func.name) for e in rd.edges
        }
        # Every f0..f{n-1} is reached via pipe, reg_list, reg_dict, obj.cb, BoxObj.cb, G, x, multi_ret
        callees = {e.callee.func.name for e in wl.edges}
        for i in range(n):
            assert f"f{i}" in callees


def test_unflushed_staged_state_flushes_on_copy_compare_and_persist() -> None:
    """Direct State writes past promotion flush transparently on copy, same_result and persist."""
    from callme.model import Alloc, Box, Builtin, Instance
    from callme.output import state_from_dict, state_to_dict

    prog = build_program("class C: pass\ndef f(x): pass\n", "t.py")
    fid = next(fid for fid in prog.funcs if fid.name == "f")
    cid = next(iter(prog.classes))
    box = Box("list", Alloc(prog.module, 1, 0))
    inst = Instance(cid, Alloc(prog.module, 1, 0))
    mod_node = next(iter(solve(prog).order))

    s1 = State(max_ctx=1, program=prog.fingerprint)
    s2 = State(max_ctx=1, program=prog.fingerprint)
    for i in range(15):
        tok = frozenset([Builtin(f"<t{i}>")])
        s1.resolve(fid, (("x", tok),), None)
        s1.add_heap(box, tok)
        s1.add_inst_attr(inst, "a", tok)
        s1.add_class_attr(cid, "a", tok)
        s1.add_extern(prog.module, "g", tok)
        s1.add_write(mod_node, prog.module, "g", tok)
    for i in reversed(range(15)):
        tok = frozenset([Builtin(f"<t{i}>")])
        s2.resolve(fid, (("x", tok),), None)
        s2.add_heap(box, tok)
        s2.add_inst_attr(inst, "a", tok)
        s2.add_class_attr(cid, "a", tok)
        s2.add_extern(prog.module, "g", tok)
        s2.add_write(mod_node, prog.module, "g", tok)

    # Check copy, same_result and persist before any explicit flush
    c1 = s1.copy()
    assert len(c1.heap[box]) == 15
    assert len(c1.inst_attrs[inst]["a"]) == 15
    assert len(c1.class_attrs[cid]["a"]) == 15
    assert len(c1.extern[prog.module]["g"]) == 15
    assert len(c1.writes[mod_node][prog.module]["g"]) == 15
    doc = state_to_dict(s2)
    loaded = state_from_dict(prog, doc)
    assert loaded.heap == c1.heap
    assert loaded.inst_attrs == c1.inst_attrs
    assert loaded.class_attrs == c1.class_attrs
    assert loaded.extern == c1.extern
    assert loaded.writes == c1.writes
    # Entry on merged node holds all non-first calls (14 tokens)
    merged = next(n for n in s1.entry if n.ctx.merged)
    assert len(c1.entry[merged]["x"]) == 14
    assert c1.same_result(s1)
    assert loaded.same_result(s2)


def test_granular_deps_avoid_unrelated_revisits() -> None:
    """Field, variable, class-attr and per-class hierarchy keys do not wake unrelated readers."""
    from visualize import Tables, record

    src = """
def f1(): pass
def f2(): pass

class A:
    def m(self): return f1

class B:
    pass

class Holder:
    def __init__(self):
        self.a = f1
        self.b = f2

h = Holder()
G_A = f1
G_B = f2
DynBase = None

class Unrelated(DynBase):
    pass

def read_inst_b():
    return h.b()

def read_cls_b():
    return A.m

def read_global_b():
    return G_B()

def read_mro_a():
    return A().m()()

read_inst_b()
read_cls_b()
read_global_b()
read_mro_a()

def mutate():
    global G_A, DynBase
    h.a = f2
    A.other = f2
    G_A = f2
    DynBase = B

mutate()
"""
    prog = build_program(src, "granular.py")
    tables = Tables()
    tr = record(prog, "worklist", tables)
    assert not step(prog, tr.state.copy()).changed
    assert tr.state.same_result(solve(prog))
    visits_by_func: dict[str, int] = {}
    for v in tr.visits:
        fn = tables.nodes[v.node].func.name
        visits_by_func[fn] = visits_by_func.get(fn, 0) + 1
    for fn in ("read_inst_b", "read_cls_b", "read_global_b", "read_mro_a"):
        assert visits_by_func[fn] == 1, f"{fn} was spuriously revisited: {visits_by_func}"


def test_granular_deps_sound_on_wildcards_and_dynamic_container_bases() -> None:
    """Wildcard attr inspection, object.__setattr__ and late container bases stay sound."""
    src = """
def f1(): pass
def f2(): pass
def f3(): pass

class AlreadyList(list):
    pass

class Mid:
    pass

class Sub(Mid):
    pass

Base = None
class LateBase(Base):
    pass

class Target:
    pass

t = Target()
sub = Sub()

def read_all(obj):
    match obj:
        case Target():
            pass
    object.__setattr__(obj, "x", f2)

def use_sub(xs):
    for x in xs:
        x()

read_all(t)
use_sub(sub)

def dead():
    global Base
    Base = list
    Target.p = property(f1, f3)
    t.late = f1
    sub.append(f2)
"""
    prog = build_program(src, "wildcard.py")
    for flow in (True, False):
        wl = solve(prog, include_unreachable=True, flow_sensitive=flow, solver="worklist")
        rd = solve(prog, include_unreachable=True, flow_sensitive=flow, solver="rounds")
        assert not step(prog, wl.copy()).changed
        assert {(e.caller.func.name, e.callee.func.name) for e in wl.edges} == {
            (e.caller.func.name, e.callee.func.name) for e in rd.edges
        }


def test_targeted_deref_cache_eviction() -> None:
    """Growing one box or class hierarchy evicts only the `_deref_cache` entries that read it."""
    from callme.model import Alloc, Box, Builtin, Instance

    prog = build_program("class A: pass\nclass B: pass\nclass L(list): pass\n", "deref.py")
    by_name = {cid.name: cid for cid in prog.classes}
    st = State(program=prog.fingerprint)
    b1 = Box("list", Alloc(prog.module, 1, 0))
    b2 = Box("list", Alloc(prog.module, 2, 0))
    v1, v2 = frozenset([b1]), frozenset([b2])
    tok1, tok2 = frozenset([Builtin("<t1>")]), frozenset([Builtin("<t2>")])

    assert st.deref(v1) == v1
    assert st.deref(v2) == v2
    assert v1 in st._deref_cache and v2 in st._deref_cache

    st.add_heap(b1, tok1)
    assert v1 not in st._deref_cache
    assert v2 in st._deref_cache  # unrelated box stays cached
    assert st.deref(v1) == (v1 | tok1)

    # Instance deref cached while builtin_bases is empty is evicted when builtin_bases becomes non-empty
    ia = frozenset([Instance(by_name["A"], Alloc(prog.module, 3, 0))])
    ib = frozenset([Instance(by_name["B"], Alloc(prog.module, 4, 0))])
    assert st.deref(ia) == ia
    assert st.deref(ib) == ib
    st.add_builtin_bases(by_name["L"], ["list"])
    assert ia not in st._deref_cache and ib not in st._deref_cache
    assert v2 in st._deref_cache  # box-only entry unaffected

    # Now with builtin_bases non-empty, add_bases(A, ...) evicts ia but keeps ib
    assert st.deref(ia) == ia
    assert st.deref(ib) == ib
    st.add_bases(by_name["A"], [(by_name["L"],)])
    assert ia not in st._deref_cache
    assert ib in st._deref_cache
    st.add_heap(Box("list", Alloc(prog.module, 3, 0)), tok2)
    assert tok2 <= st.deref(ia)


def test_wto_priority_converges_nested_scc_and_chain() -> None:
    """Nested mutual recursion feeding an outer call chain converges cleanly under WTO priority."""
    lines = ["def f0(): pass", "def f1(): pass", "def f2(): pass",
             "x = f0", "y = None",
             "def s0(k):",
             "    global y",
             "    y = x",
             "    return s1(k) if k else y",
             "def s1(k):",
             "    r = s0(0)",
             "    return f1 if k else (r or f2)"]
    for i in range(15):
        if i == 0:
            lines.append("def ch0(): return s0(1)")
        else:
            lines.append(f"def ch{i}(): return ch{i - 1}()")
    lines += ["res = ch14()", "res()"]
    prog = build_program("\n".join(lines) + "\n", "wto.py")
    wl = solve(prog, max_contexts=1, solver="worklist")
    rd = solve(prog, max_contexts=1, solver="rounds")
    assert not step(prog, wl.copy()).changed
    assert {(e.caller.func.name, e.callee.func.name) for e in wl.edges} == {
        (e.caller.func.name, e.callee.func.name) for e in rd.edges
    }
    callees = {e.callee.func.name for e in wl.edges}
    assert {"f0", "f1", "f2"} <= callees


def test_need_value_elision_skips_ret_revisits_and_preserves_side_effects() -> None:
    """Discarded call sites do not revisit when callee returns grow, yet keep edges and writes."""
    from visualize.trace import Tables, record

    src = """
def f1(): pass
def f2(): pass
def f3(): pass
def f4(): pass

G = f1
SIDE = None
D = {}

def producer():
    global SIDE
    SIDE = f3
    return G

class C:
    def __init__(self, x):
        self.x = x
        return G

def bare_caller():
    producer()
    if producer():
        pass
    C(f4)
    D.setdefault("k", f4)

bare_caller()
SIDE()

def grow_g():
    global G
    G = f2

grow_g()
D["k"]()
"""
    prog = build_program(src, "discard.py")
    tables = Tables()
    tr = record(prog, "worklist", tables)
    assert not step(prog, tr.state.copy()).changed
    assert tr.state.same_result(solve(prog))
    visits_by_func: dict[str, int] = {}
    for v in tr.visits:
        fn = tables.nodes[v.node].func.name
        visits_by_func[fn] = visits_by_func.get(fn, 0) + 1
    assert visits_by_func["producer"] >= 2, f"producer should revisit when G grows: {visits_by_func}"
    assert visits_by_func["bare_caller"] == 1, f"bare_caller revisited: {visits_by_func}"
    edges = {(e.caller.func.name, e.callee.func.name) for e in tr.state.edges}
    assert {("bare_caller", "producer"), ("bare_caller", "__init__"),
            ("<module>", "f3"), ("<module>", "f4")} <= edges


def test_bind_args_fast_path_and_callgraph_caches_and_gc() -> None:
    """Positional fast path, vararg overflow, CallGraph.targets cache and GC restoration."""
    import gc
    from callme.output import build_callgraph, to_dict

    src = """
def f1(): pass
def f2(): pass
def f3(): pass

def p0(): return f1()
def p1(z): return z()
def p2(z, a): return z(), a()
def p3(z, m, a): return z(), m(), a()
def pv(z, a, *m):
    for g in m:
        g()
    return z(), a()
def pdef(z, a=f1): return z(), a()
def pkw(z, *, k=f3): return z(), k()

p0()
p1(f1)
p2(f1, f2)
p3(f1, f2, f3)
pv(f1, f2, f3)
pv(f1, f2, f1, f3)
pv(f1, f2)
pdef(f2, f3)
pkw(f1)
"""
    prog = build_program(src, "fast_bind.py")
    assert gc.isenabled()
    wl = solve(prog, solver="worklist")
    assert gc.isenabled()
    rd = solve(prog, solver="rounds")
    assert gc.isenabled()
    assert wl.same_result(rd)

    # Respect pre-disabled GC
    gc.disable()
    try:
        solve(prog, solver="worklist")
        assert not gc.isenabled()
    finally:
        gc.enable()

    cg = build_callgraph(prog, wl, style="short")
    for s in cg.sites:
        assert cg.targets(s) == cg.targets(s)
    doc = to_dict(cg)
    site_targets = {s["text"]: s["targets"] for s in doc["sites"]}  # type: ignore[index]
    assert site_targets["p2(f1, f2)"] == ["p2"]
    assert site_targets["pv(f1, f2, f1, f3)"] == ["pv"]
    edges = cg.function_edges()
    assert {("p0", "f1"), ("p1", "f1"), ("p2", "f1"), ("p2", "f2"),
            ("p3", "f1"), ("p3", "f2"), ("p3", "f3"),
            ("pv", "f1"), ("pv", "f2"), ("pv", "f3"),
            ("pdef", "f2"), ("pdef", "f3"),
            ("pkw", "f1"), ("pkw", "f3")} <= edges
    assert ("pdef", "f1") not in edges


def test_box_graph_cycle_collapse_suppression_and_binop() -> None:
    """BoxGraph collapses cycles, suppresses redundant wakeups, handles widen boxes and BinOp."""
    from callme.analysis.deps import Deps
    from callme.model import Alloc, Box, Builtin, Ctx, Node
    from callme.output import state_from_dict, state_to_dict

    prog = build_program("def f1(): pass\ndef f2(): pass\n", "bg.py")
    st = State(program=prog.fingerprint)
    deps = Deps()
    st.deps = deps

    a = Box("list", Alloc(prog.module, 1, 0))
    b = Box("list", Alloc(prog.module, 2, 0))
    c = Box("list", Alloc(prog.module, 3, 0))
    w = Box("widen:partial", Alloc(prog.module, 4, 0))
    t1 = Builtin("<t1>")
    t2 = Builtin("<t2>")
    t3 = Builtin("<t3>")
    n_a = Node(prog.module, Ctx((("k", frozenset([t1])),), None))
    n_b = Node(prog.module, Ctx((("k", frozenset([t2])),), None))

    # Build a -> b -> c and populate c with t1; b with t2
    st.add_heap(c, frozenset([t1]))
    st.add_heap(b, frozenset([c, t2]))
    st.add_heap(a, frozenset([b]))
    assert st.deref(frozenset([a])) == frozenset([a, b, c, t1, t2])

    # Subscribe readers to a and b
    deps.set_current(n_a)
    assert st.deref(frozenset([a])) == frozenset([a, b, c, t1, t2])
    deps.set_current(n_b)
    assert st.deref(frozenset([b])) == frozenset([b, c, t1, t2])
    deps.stale.clear()

    # Redundant add: storing t1 directly into a does NOT grow closure(a) -> no eviction or wakeup
    st.add_heap(a, frozenset([t1]))
    assert not deps.stale
    assert frozenset([a]) in st._deref_cache

    # Close cycle c -> a (a -> b -> c -> a): all three collapse to one rep
    st.add_heap(c, frozenset([a]))
    assert st._box_graph.find(a) == st._box_graph.find(b) == st._box_graph.find(c)
    assert st.deref(frozenset([a])) == st.deref(frozenset([b])) == st.deref(frozenset([c]))
    assert {a, b, c, t1, t2} == st.deref(frozenset([c]))
    # b gained `a` during collapse, so n_b woke up; a already had {b, c, t1, t2} and gained `a`
    assert n_b in deps.stale
    deps.stale.clear()

    # Future growth on c wakes BOTH n_a and n_b (readers merged onto shared rep)
    st.add_heap(c, frozenset([t3]))
    assert n_a in deps.stale and n_b in deps.stale

    # Widen box contents propagate upward while widen box itself is stripped
    st.add_heap(a, frozenset([w]))
    st.add_heap(w, frozenset([Builtin("<w>")]))
    res = st.deref(frozenset([b]))
    assert Builtin("<w>") in res and w not in res

    # Persist round-trip rebuilds box graph cleanly
    st.deps = None
    loaded = state_from_dict(prog, state_to_dict(st))
    assert loaded.deref(frozenset([b])) == st.deref(frozenset([b]))

    # End-to-end cyclic container + BinOp parity with rounds
    src = """
def f1(): pass
def f2(): pass

a = []
b = []
a.append(b)
b.append(a)
a.append(f1)

def concat():
    c = a + []
    for x in c:
        if callable(x):
            x()
    return c

res = concat()

def mutate():
    a.append(a)
    b.append(f2)

mutate()
for x in res:
    if callable(x):
        x()
"""
    prog2 = build_program(src, "cycle_binop.py")
    wl = solve(prog2, solver="worklist")
    rd = solve(prog2, solver="rounds")
    assert not step(prog2, wl.copy()).changed
    assert wl.same_result(rd)
    assert {("concat", "f1"), ("concat", "f2")} <= {(e.caller.func.name, e.callee.func.name) for e in wl.edges}


def test_semi_naive_dispatch_delta_invalidation_writes_and_kills() -> None:
    """Semi-naive dispatch handles delta growth, dirty ret/writes, defaults, class meta and kills."""
    src = """
from functools import partial

def r1(): pass
def r2(): pass
def r3(): pass
def r4(): pass
def r5(): pass
def r6(): pass

G_RET = r1
G_WR = None
G_DEF = r1

def late_ret(x):
    return G_RET

def late_write(x):
    global G_WR
    G_WR = r2
    return x

def make_defaulted():
    def with_default(x, cb=G_DEF):
        cb()
        return x
    return with_default

class CallableObj:
    pass

class LateInit:
    pass

c_inst = CallableObj()

def late_call(self, x):
    return r3

def late_init(self, x):
    x()

def p_target(a, b):
    a()
    return b

fns = [late_ret, late_write, make_defaulted(), c_inst, LateInit, partial(p_target, r4)]

def dispatch_all(arg):
    out = None
    for f in fns:
        out = f(arg)
    return out

def kill_test(flag):
    x = r1
    if flag:
        def k():
            nonlocal x
            x = r2
    else:
        def k():
            nonlocal x
            x = r3
    k()
    x()

res = dispatch_all(r5)
res()
kill_test(True)

def mutate():
    global G_RET, G_DEF
    G_RET = r6
    G_DEF = r6
    make_defaulted()  # grows defaults of the same Closure token
    CallableObj.__call__ = late_call
    LateInit.__init__ = late_init
    fns.append(lambda x: r6)

mutate()
if G_WR:
    G_WR()
"""
    prog = build_program(src, "semi_naive.py")
    for flow in (True, False):
        wl = solve(prog, flow_sensitive=flow, solver="worklist")
        rd = solve(prog, flow_sensitive=flow, solver="rounds")
        assert wl.dispatch is None and rd.dispatch is None
        assert not step(prog, wl.copy()).changed
        assert not step(prog, rd.copy()).changed
        assert wl.same_result(rd)
        edges = {(e.caller.func.name, e.callee.func.name) for e in wl.edges}
        assert {
            ("dispatch_all", "late_ret"),
            ("dispatch_all", "late_write"),
            ("dispatch_all", "with_default"),
            ("dispatch_all", "late_call"),
            ("dispatch_all", "late_init"),
            ("dispatch_all", "p_target"),
            ("p_target", "r4"),
            ("with_default", "r1"),
            ("with_default", "r6"),
            ("late_init", "r5"),
            ("<module>", "r1"),
            ("<module>", "r2"),
            ("<module>", "r3"),
            ("<module>", "r5"),
            ("<module>", "r6"),
        } <= edges
        if flow:
            assert ("kill_test", "r1") not in edges
            assert {("kill_test", "r2"), ("kill_test", "r3")} <= edges


def test_sparse_statement_incremental_re_eval_corner_cases() -> None:
    """Sparse statement replay preserves strong/weak updates, kills, cycles, widening and decos."""
    src = """
import nowhere

def s1(): pass
def s2(): pass
def s3(): pass
def s4(): pass
def s5(): pass
def s6(): pass
def s7(): pass
def s8(): pass

G_SRC = s1
G_LATE = None
G_EXT = None

def get_src():
    return G_SRC

def weak_writer():
    global G_EXT
    if G_LATE:
        G_EXT = G_LATE

# Box cycle boxes: a <-> b, read before cycle collapses and grows later
box_a = []
box_b = []

def big_body(arg, cond):
    # >= 12 top-level statements so SparseCache always tracks this body, including widened
    u1 = s1
    u2 = s2
    x = get_src()
    if cond:
        x = s3
    x()
    y = arg
    del y
    if cond:
        y = s4
    y()
    z = s5
    def killer():
        nonlocal z
        z = s6
    killer()
    z()
    for item in box_a:
        item()
    @nowhere.missing_deco
    def dec_fn():
        s7()
    dec_fn()
    return x

def trigger_changes():
    global G_SRC, G_LATE
    G_SRC = s2
    G_LATE = s8
    weak_writer()
    box_a.append(box_b)
    box_b.append(box_a)
    box_b.append(s8)

def call_many():
    r1 = big_body(s1, True)
    r2 = big_body(s2, False)
    r3 = big_body(s3, True)
    r4 = big_body(s4, False)
    r1()
    r2()
    r3()
    r4()

# Also test module-level extern_var invalidating holds_its_def after a clean visit
m_val = s1
def m_kill():
    global m_val
    m_val = s2

def corrupt_m_kill():
    global m_kill
    m_kill = s3

call_many()
m_kill()
m_val()
trigger_changes()
corrupt_m_kill()
m_kill()
"""
    prog = build_program(src, "sparse_corners.py")
    # max_contexts=2 forces big_body to widen (`node.ctx.merged = True`) on the 3rd/4th calls
    for max_ctx in (2, 16):
        wl = solve(prog, max_contexts=max_ctx, solver="worklist")
        rd = solve(prog, max_contexts=max_ctx, solver="rounds")
        assert wl.deps is None and not wl.pending_decos
        assert not step(prog, wl.copy()).changed, "sparse replay missed a dependency"
        assert wl.same_result(rd)
        edges = {(e.caller.func.name, e.callee.func.name) for e in wl.edges}
        assert {
            ("big_body", "get_src"),
            ("big_body", "s1"),
            ("big_body", "s2"),   # from G_SRC growing via get_src() -> preserved across `if cond: x = s3`
            ("big_body", "s3"),
            ("big_body", "s4"),
            ("big_body", "s6"),
            ("big_body", "dec_fn"),
            ("big_body", "s8"),   # from box_a <-> box_b cycle collapse + box_b.append(s8)
            ("dec_fn", "s7"),     # unresolved decorator confirmed via always_dirty
            ("<module>", "s1"),   # corrupt_m_kill invalidates holds_its_def("m_kill"), preventing strong kill of m_val=s1
            ("<module>", "s2"),
            ("<module>", "s3"),
        } <= edges
        if max_ctx == 16:
            assert ("big_body", "s5") not in edges  # strong kill by `killer()` stays exact
        else:
            assert ("big_body", "s5") in edges  # widened `big_body[*]` disables strong kills


