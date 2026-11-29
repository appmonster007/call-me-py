"""Record how `solve` progresses, one node visit at a time, for both fixpoint algorithms.

`record(prog, solver, tables)` runs `callme.analysis.solve` unchanged and watches the real
solver while it works. During the call it wraps `solver.visit`, `solver.step`,
`worklist.solve_worklist`, `worklist.step` and `State.grew`, and afterwards it puts them
back. The solvers are not re-implemented here, so a trace shows exactly what `solve` does,
including the last pipeline round, which only confirms the fixpoint.

The worklist's queue is a local variable of `solve_worklist`. At each visit the tracer reads
it from the solver's frame and works out which nodes the previous visit queued. It checks that
the queue only lost its front node in between, and raises `TraceError` otherwise. So a change
to `worklist.py` that the tracer does not understand fails loudly instead of drawing nonsense.

`visit` analyses a fresh callee at once, nested in the visit that found it. A nested visit is
recorded as a visit of its own, right after the one it is nested in, with its depth; each
visit counts only what it did itself.
"""
from __future__ import annotations

import inspect
import time
from collections import deque
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from types import FrameType
from typing import Any, Literal, cast

import callme.analysis.solver as solver_mod
import callme.analysis.worklist as worklist_mod
from callme.analysis import DepKey, SolverKind, State, solve
from callme.frontend import Program
from callme.model import Box, Closure, Instance, Node, token_label
from callme.output import node_label

PhaseKind = Literal["round", "queue", "decorators", "confirm", "requeue"]
SOLVERS: tuple[SolverKind, ...] = ("rounds", "worklist")

# the originals, captured before anything is wrapped
_VISIT = solver_mod.visit
_STEP = solver_mod.step
_SOLVE_WORKLIST = worklist_mod.solve_worklist
_GREW = State.grew


class TraceError(RuntimeError):
    """The solver did something the tracer cannot account for (see the module docstring)."""


@dataclass
class Visit:
    """One call of `visit`: which node, in which phase, and what it changed.

    `changed`, `grew`, `new` and `edges` leave out what the visits nested in this one did.

    node     index of the node in `Tables.nodes`
    phase    index of the phase in `SolverTrace.phases`
    changed  True if the visit grew anything, a new call edge included
    grew     indices in `Tables.keys` of the state parts that grew, in order, without repeats
    new      nodes registered during the visit
    edges    number of new call edges
    queued   nodes the worklist appended to its queue after this visit
    depth    how many visits this one is nested in; 0 for a visit the solver made
    """

    node: int
    phase: int
    changed: bool
    grew: list[int]
    new: list[int]
    edges: int
    queued: list[int] = field(default_factory=list[int])
    depth: int = 0


@dataclass
class _Open:
    """A visit in progress, and what it has done itself so far.

    mark            len(state.order) when this visit last became the innermost one
    edges           len(state.edges) when it started
    outer           state.changed when it started
    nested_edges    new call edges made by the visits nested in it
    nested_changed  True if a visit nested in it changed something
    """

    visit: Visit
    keys: list[DepKey]
    mark: int
    edges: int
    outer: bool
    nested_edges: int = 0
    nested_changed: bool = False


@dataclass
class Phase:
    """A run of consecutive visits that the solver spends on one job.

    kind    "round": one `step` of the round solver. "queue": one `solve_worklist` call
            draining its queue. "decorators": the queue ran empty and unresolved decorator
            sites were confirmed. "confirm": the worklist's confirming round. "requeue": the
            confirming round changed something, so every node is queued again.
    run     the pipeline round (`run_passes`) the phase belongs to, from 1
    start   index of the phase's first visit
    queued  nodes appended to the worklist's queue when the phase starts
    decos   decorator sites confirmed unresolved (at the end of a round, or to start a
            "decorators" phase)
    """

    kind: PhaseKind
    run: int
    start: int
    queued: list[int] = field(default_factory=list[int])
    decos: int = 0


@dataclass
class SolverTrace:
    """Everything one solver did: its visits, grouped into phases, and the state it reached.

    roots    nodes known before the first visit (registered by `init_state`)
    seconds  wall time of the same `solve` without tracing, or None if it was not measured
    """

    solver: SolverKind
    roots: list[int]
    visits: list[Visit]
    phases: list[Phase]
    state: State
    seconds: float | None = None


class Tables:
    """The nodes and state parts that traces refer to by index, shared by the traces of a program.

    Nodes are numbered in the order the traces first meet them, so recording the round solver
    first numbers them in its discovery order.
    """

    nodes: list[Node]
    keys: list[DepKey]

    def __init__(self) -> None:
        """Create empty tables."""
        self.nodes, self.keys = [], []
        self._node_ix: dict[Node, int] = {}
        self._key_ix: dict[DepKey, int] = {}

    def node(self, n: Node) -> int:
        """Return the index of node `n`, numbering it if it is new."""
        ix = self._node_ix.get(n)
        if ix is None:
            ix = self._node_ix[n] = len(self.nodes)
            self.nodes.append(n)
        return ix

    def key(self, k: DepKey) -> int:
        """Return the index of state part `k`, numbering it if it is new."""
        ix = self._key_ix.get(k)
        if ix is None:
            ix = self._key_ix[k] = len(self.keys)
            self.keys.append(k)
        return ix


class _Recorder:
    """The wrappers that `record` installs, and what they have seen so far."""

    def __init__(self, solver: SolverKind, tables: Tables) -> None:
        """Start an empty recording of `solver`, numbering nodes and keys in `tables`."""
        self.solver = solver
        self.t = tables
        self.visits: list[Visit] = []
        self.phases: list[Phase] = []
        self.roots: list[int] | None = None
        self.run = 0  # pipeline rounds so far
        self.open: list[_Open] = []  # the visits in progress, innermost last
        self.known = 0  # len(state.order) after the last visit
        self.decos = 0  # len(state.unknown_decos) when last looked
        self.frame: FrameType | None = None  # frame of the running solve_worklist
        self.queue: deque[Node] | None = None  # its queue
        self.rest: list[Node] = []  # the queue right after the last pop
        self.sink: list[int] = []  # where the nodes appended to the queue next are recorded
        self.requeued = False  # the confirming round just changed something

    def _phase(self, kind: PhaseKind) -> Phase:
        """Start a phase of `kind` at the next visit and return it."""
        p = Phase(kind, self.run, len(self.visits))
        self.phases.append(p)
        return p

    def _begin(self, state: State) -> None:
        """Record the roots on the first call, and start a new pipeline round."""
        if self.roots is None:
            self.roots = [self.t.node(n) for n in state.order]
            self.known = len(state.order)
        self.run += 1
        self.decos = len(state.unknown_decos)

    def grew(self, state: State, key: DepKey) -> None:
        """`State.grew`, which also notes `key` for the innermost visit in progress."""
        if self.open:
            self.open[-1].keys.append(key)
        _GREW(state, key)

    def visit(self, prog: Program, state: State, node: Node, depth: int = 0) -> bool:
        """`solver.visit`, recording what the visit changed.

        A visit the solver makes is recorded after the previous one. A nested visit, made from
        `solver.visit`'s `nest` while another is in progress, is recorded right after the
        visit it is nested in and any nested before it. `state.changed` is cleared before
        each visit, so that its own changes show, and set back afterwards; after a solver's
        visit it holds what the solver would see without tracing.
        """
        here = inspect.currentframe()
        caller = here.f_back if here is not None else None
        if caller is None:
            raise TraceError("cannot see who called visit")
        parent = self.open[-1] if self.open else None
        from_queue = False
        if parent is not None:
            if caller.f_code.co_name != "nest" or caller.f_code.co_filename != _VISIT.__code__.co_filename:
                raise TraceError(f"nested visit called from {caller.f_code.co_name}, not solver.visit")
            parent.visit.new.extend(self.t.node(n) for n in state.order[parent.mark:])
        else:
            from_queue = caller.f_code is _SOLVE_WORKLIST.__code__
            if from_queue:
                self._popped(state, node, caller)
            elif caller.f_code is not _STEP.__code__:
                raise TraceError(f"visit called from {caller.f_code.co_name}, not step or solve_worklist")
            if len(state.order) != self.known:
                raise TraceError("nodes were registered outside a visit")
        v = Visit(self.t.node(node), len(self.phases) - 1, False, [], [], 0, depth=len(self.open))
        self.visits.append(v)
        o = _Open(v, [], len(state.order), len(state.edges), state.changed)
        state.changed = False
        self.open.append(o)
        try:
            grew = _VISIT(prog, state, node, depth)
        finally:
            self.open.pop()
        total = len(state.edges) - o.edges
        v.changed = grew or state.changed
        v.grew = [self.t.key(k) for k in dict.fromkeys(o.keys)]
        v.new.extend(self.t.node(n) for n in state.order[o.mark:])
        v.edges = total - o.nested_edges
        if parent is not None:
            parent.nested_edges += total
            parent.nested_changed = parent.nested_changed or v.changed or o.nested_changed
            parent.mark = len(state.order)
            state.changed = o.outer
        else:
            state.changed = o.outer or v.changed or o.nested_changed
            self.known = len(state.order)
            if from_queue:
                self.sink = v.queued
        return grew

    def _popped(self, state: State, node: Node, caller: FrameType) -> None:
        """Account for the queue as `solve_worklist` pops `node` from it.

        Whatever was appended since the last pop goes to `self.sink`, or, when the queue ran
        empty in between, to a new "decorators" or "requeue" phase.
        """
        if caller is not self.frame:
            self.frame = caller
            self.queue = cast(deque[Node], caller.f_locals["queue"])
        assert self.queue is not None
        full = [node, *self.queue]
        if full[:len(self.rest)] != self.rest:
            raise TraceError("the worklist queue changed other than by popping its front")
        added = full[len(self.rest):]
        decos = len(state.unknown_decos) - self.decos
        if self.requeued:
            self.sink = self._phase("requeue").queued
            self.requeued = False
        elif decos:
            if self.rest:
                raise TraceError("decorators were confirmed while the queue was not empty")
            p = self._phase("decorators")
            p.decos, self.sink = decos, p.queued
        self.decos = len(state.unknown_decos)
        self.sink.extend(self.t.node(n) for n in added)
        self.rest = full[1:]

    def round(self, prog: Program, state: State) -> State:
        """`solver.step` as the round solver's pipeline step: one "round" phase."""
        self._begin(state)
        p = self._phase("round")
        out = _STEP(prog, state)
        p.decos = len(state.unknown_decos) - self.decos
        return out

    def solve_worklist(self, prog: Program, state: State) -> State:
        """`worklist.solve_worklist`: one "queue" phase, plus the phases that follow it."""
        self._begin(state)
        self.sink = self._phase("queue").queued
        self.frame, self.queue, self.rest, self.requeued = None, None, [], False
        try:
            return _SOLVE_WORKLIST(prog, state)
        finally:
            self.frame = self.queue = None

    def confirm(self, prog: Program, state: State) -> State:
        """`step` as the worklist's confirming round: one "confirm" phase."""
        if self.rest or self.queue:
            raise TraceError("the confirming round started with nodes still queued")
        p = self._phase("confirm")
        before = len(state.unknown_decos)
        out = _STEP(prog, state)
        p.decos = len(state.unknown_decos) - before
        self.decos = len(state.unknown_decos)
        self.requeued = state.changed
        return out


@contextmanager
def _installed(rec: _Recorder) -> Iterator[None]:
    """Wrap the solver functions with `rec`'s for the duration of the `with` block."""

    def grew(state: State, key: DepKey) -> None:
        """A plain function (not a bound method), so that `State` instances bind to it."""
        rec.grew(state, key)

    patches: list[tuple[object, str, Callable[..., Any]]] = [
        (solver_mod, "visit", rec.visit), (worklist_mod, "visit", rec.visit),
        (State, "grew", grew)]
    if rec.solver == "rounds":
        patches.append((solver_mod, "step", rec.round))
    else:
        patches += [(worklist_mod, "step", rec.confirm),
                    (worklist_mod, "solve_worklist", rec.solve_worklist)]
    saved = [(obj, name, getattr(obj, name)) for obj, name, _ in patches]
    try:
        for obj, name, fn in patches:
            setattr(obj, name, fn)
        yield
    finally:
        for obj, name, fn in saved:
            setattr(obj, name, fn)


def record(prog: Program, solver: SolverKind, tables: Tables, *,
           include_unreachable: bool = False, max_contexts: int | None = None,
           flow_sensitive: bool | None = None) -> SolverTrace:
    """Run `solve(prog, solver=solver, ...)` while recording every node visit; return the trace.

    The result is the same state that an untraced `solve` returns. Nodes and state parts are
    numbered in `tables`. Raises `TraceError` if the solver does something the tracer cannot
    account for.

    The keyword arguments are passed to `solve`.
    """
    rec = _Recorder(solver, tables)
    with _installed(rec):
        state = solve(prog, include_unreachable=include_unreachable, max_contexts=max_contexts,
                      flow_sensitive=flow_sensitive, solver=solver)
    return SolverTrace(solver, rec.roots or [], rec.visits, rec.phases, state)


@dataclass
class Trace:
    """Traces of both solvers on one program, ready to be drawn.

    title    what was analysed, for the page heading
    options  the `solve` options both runs used
    style    id style of the names on the page: "short", or "module" for a multi-module program
    """

    title: str
    options: dict[str, Any]
    tables: Tables
    runs: list[SolverTrace]
    style: str = "short"

    def to_dict(self) -> dict[str, Any]:
        """Return the trace as a JSON-ready dict, laid out as described in visualize/README.md."""
        t, style = self.tables, self.style
        labels = _unique([node_label(n, style) for n in t.nodes])
        a, b = (r.state for r in self.runs)
        differ = sorted({f.render(style) for f in a.by_func.keys() | b.by_func.keys()
                         if a.by_func.get(f) != b.by_func.get(f)})
        return {
            "title": self.title,
            "implementation": "python",
            "options": self.options,
            "nodes": [[labels[i], n.func.render(style)] for i, n in enumerate(t.nodes)],
            "keys": [_key_row(k, t, labels, style) for k in t.keys],
            "solvers": [_run_dict(r, t) for r in self.runs],
            "compare": {"same": a.same_result(b),
                        "function_edges": _func_edges(a) == _func_edges(b),
                        "contexts_differ": differ},
        }


def _unique(labels: list[str]) -> list[str]:
    """Return `labels` with repeated ones numbered `#1`, `#2`, ... (the first stays as it is)."""
    seen: dict[str, int] = {}
    out: list[str] = []
    for s in labels:
        k = seen[s] = seen.get(s, -1) + 1
        out.append(f"{s}#{k}" if k else s)
    return out


def _key_row(key: DepKey, t: Tables, labels: list[str], style: str) -> list[str | int]:
    """Return `[kind, label, node]` for a state part; node is -1 unless the part belongs to a node.

    labels  the unique labels of `t.nodes`
    style   id style of the label
    """
    kind, target = key
    if isinstance(target, Node):
        ix = t.node(target)
        return [kind, labels[ix] if ix < len(labels) else node_label(target, style), ix]
    if target is None:
        return [kind, "", -1]
    if isinstance(target, (Instance, Box, Closure)):
        return [kind, token_label(target, style), -1]
    return [kind, target.render(style), -1]


def _func_edges(s: State) -> set[tuple[Any, Any]]:
    """Return the call edges of `s` with contexts merged."""
    return {(e.caller.func, e.callee.func) for e in s.edges}


def _run_dict(r: SolverTrace, t: Tables) -> dict[str, Any]:
    """Return the JSON form of one solver's trace."""
    s = r.state
    return {
        "name": r.solver,
        "seconds": r.seconds,
        "roots": r.roots,
        "visits": [[v.node, v.phase, int(v.changed), v.grew, v.new, v.edges, v.queued, v.depth]
                   for v in r.visits],
        "phases": [{"kind": p.kind, "run": p.run, "start": p.start, "queued": p.queued,
                    "decos": p.decos} for p in r.phases],
        "final": {"nodes": len(s.order), "edges": len(s.edges),
                  "function_edges": len(_func_edges(s))},
    }


def trace_program(prog: Program, title: str, *, include_unreachable: bool = False,
                  max_contexts: int | None = None, flow_sensitive: bool | None = None,
                  timing: bool = True) -> Trace:
    """Trace both solvers on `prog` with the same options, and return the traces.

    The round solver is recorded first, so nodes are numbered in its discovery order. With
    `timing`, each solver also runs once without tracing, to measure its real wall time. Names
    are short ids, or module-qualified ones when the program has more than one module.

    title  what was analysed, shown as the page heading
    """
    opts: dict[str, Any] = {"include_unreachable": include_unreachable,
                            "max_contexts": max_contexts, "flow_sensitive": flow_sensitive}
    tables = Tables()
    runs = [record(prog, s, tables, **opts) for s in SOLVERS]
    if timing:
        for r in runs:
            t0 = time.perf_counter()
            solve(prog, solver=r.solver, **opts)
            r.seconds = time.perf_counter() - t0
    shown = {"include_unreachable": include_unreachable,
             "max_contexts": runs[0].state.max_ctx, "flow_sensitive": runs[0].state.flow}
    return Trace(title, shown, tables, runs, "module" if len(prog.modules) > 1 else "short")
