"""Call graph pass: global fixpoint over (function, context) nodes.

`solve` maps a State to a State, so passes can be chained:

    s = solve(prog)                                   # reachable code
    s = solve(prog, s, include_unreachable=True)      # extend with dead code
    assert solve(prog, s).same_result(s)              # already a fixpoint

Every pass only joins (never overwrites), so results grow monotonically and
re-running a pass on its own output changes nothing. To combine this analysis
with others, use `CallGraphPass` with `pipeline.run_passes`. `solver="worklist"`
reaches the same kind of fixpoint with `worklist.solve_worklist`, which
re-analyses only the nodes whose inputs changed.
"""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal, get_args

from ..frontend import Program
from ..model import Ctx, Edge, Node
from .dispatch import DispatchCache
from .interp import analyze
from .pipeline import Facts, PassState, run_passes
from .state import State

DEFAULT_MAX_CONTEXTS = 16
MAX_NEST = 16  # fresh callees analysed nested inside one another, at most (see `visit`)
SolverKind = Literal["rounds", "worklist"]  # the fixpoint algorithm of `solve`


def init_state(prog: Program, state: State | None = None, *,
               include_unreachable: bool = False, max_contexts: int | None = None,
               flow_sensitive: bool | None = None) -> State:
    """Return a state for `prog` with its root nodes registered, creating it if `state` is None.

    The entry module bodies (`Program.entries`) are always roots; other modules become
    reachable when they are imported. With `include_unreachable`, every module body and every
    function is a root too, analysed with no known arguments, so code that is never called or
    imported is also covered. Calling it again on its own result changes nothing.

    max_contexts    context budget of a new state (default 16)
    flow_sensitive  flow mode of a new state (default True)

    For an existing state both must be None or match its own value; any conflict, or a
    state made for another program, raises `ValueError`.
    """
    if state is None:
        state = State(DEFAULT_MAX_CONTEXTS if max_contexts is None else max_contexts,
                      prog.fingerprint, True if flow_sensitive is None else flow_sensitive)
    else:
        if state.program is not None and state.program != prog.fingerprint:
            raise ValueError(
                "state was produced for a different program (or another version of it)")
        if max_contexts is not None and max_contexts != state.max_ctx:
            raise ValueError(
                f"max_contexts={max_contexts} conflicts with state.max_ctx={state.max_ctx}")
        if flow_sensitive is not None and flow_sensitive != state.flow:
            raise ValueError(
                f"flow_sensitive={flow_sensitive} conflicts with state.flow={state.flow}")
        state.program = prog.fingerprint
    for entry in prog.entries or (prog.module,):
        state.register(Node(entry, Ctx()))
    if include_unreachable:  # also analyse never-called functions (static-only edges)
        for fid, info in prog.funcs.items():
            if info.kind == "module":
                state.register(Node(fid, Ctx()))
                continue
            in_module = info.parent is not None and prog.funcs[info.parent].kind == "module"
            parent = Node(info.parent, Ctx()) if in_module and info.parent else None
            state.register(Node(fid, Ctx((), parent)))
    return state


def visit(prog: Program, state: State, node: Node, depth: int = 0) -> bool:
    """Analyse `node` once and join its environment, return value and call edges into `state`.

    Returns True if any of the three grew, and then also sets `state.changed`. What `analyze`
    writes directly (contexts, attribute tables, the heap, ...) sets `state.changed` but does
    not count here. A grown environment or return value is reported to the worklist solver
    through `State.grew`, and the reads are recorded for `node` (`Deps.current`).

    A callee that is still `fresh` when the analysis reaches its call is visited at once,
    nested in this visit, so its return value is known at the call. Its caller would otherwise
    go on with partial values, and the contexts it makes from them stay for good. At most
    `MAX_NEST` visits are nested inside one another; deeper fresh callees wait for the solver.

    depth  how many visits this one is nested in
    """
    state.fresh.discard(node)
    deps = state.deps
    if deps is not None:
        outer = deps.set_current(node)
        outer_sub = deps.stmt_sub
        deps.stmt_sub = None
    else:
        outer = None
        outer_sub = None

    def nest(callee: Node) -> None:
        """Visit fresh `callee` nested in this visit."""
        visit(prog, state, callee, depth + 1)

    env, ret, calls = analyze(node, state, prog, nest=nest if depth < MAX_NEST else None)
    if deps is not None:
        deps.mark_post(node)
        deps.set_current(outer)
        deps.stmt_sub = outer_sub
    changed = False
    if state.join_env(node, env):
        changed = True
    if state.join_ret(node, ret):
        state.grew(("ret", node))
        changed = True
    for site, callee in calls:
        edge = Edge(node, site, callee)
        if edge not in state.edges:
            state.edges.add(edge)
            changed = True
    if not state.flow and state.dispatch is not None:
        state.dispatch.commit_node(node)
    if changed:
        state.changed = True
    return changed


def confirm_decorators(state: State) -> bool:
    """Confirm the decorator sites that are still unresolved as the identity.

    Moves every site of `state.pending_decos` that is not yet in `state.unknown_decos` there,
    and clears `pending_decos`. Call it after a round that changed nothing else. Returns True
    if any site is new.
    """
    new_unknown = ({(n, s) for n, sites in state.pending_decos.items() for s in sites}
                   - state.unknown_decos)
    state.pending_decos.clear()
    if not new_unknown:
        return False
    state.unknown_decos |= new_unknown
    return True


def step(prog: Program, state: State) -> State:
    """Analyse every known node once and join the results into `state`, in place.

    Each node's environment, return value and call edges are joined into the state (`visit`).
    `state.changed` is True afterwards if anything grew, including the contexts and tables
    that `analyze` writes directly. When a round makes no other changes, any decorator sites
    that still evaluated to `EMPTY` are confirmed unresolved in `state.unknown_decos` (so the
    next round treats them as the identity) and `state.changed` is set to True. Return `state`.
    """
    state.changed = False
    state.pending_decos.clear()
    for node in list(state.order):
        if visit(prog, state, node):
            state.changed = True
    if not state.changed and confirm_decorators(state):
        state.changed = True
    state.pending_decos.clear()
    state.flush()
    return state


@dataclass
class CallGraphPass:
    """The call graph analysis as a pipeline pass, whose state is a `State`.

    The fields except `solver` and `name` are passed to `init_state`; None for
    `max_contexts` or `flow_sensitive` means the default for a new state, or the value of a
    state being resumed.

    solver  "rounds" steps every node once per pipeline round (`step`); "worklist" runs the
            pass to its fixpoint in each step (`worklist.solve_worklist`)
    """

    include_unreachable: bool = False
    max_contexts: int | None = None
    flow_sensitive: bool | None = None  # None: True for a fresh state, else the state's own
    solver: SolverKind = "rounds"
    name: str = "callgraph"

    def init(self, prog: Program, _facts: Facts, state: PassState | None) -> State:
        """Return the pass state from `init_state`.

        Raises `ValueError` for an unknown `solver` and `TypeError` for a non-`State` state.
        """
        if self.solver not in get_args(SolverKind):
            raise ValueError(f"unknown solver {self.solver!r}: expected 'rounds' or 'worklist'")
        if state is not None and not isinstance(state, State):
            raise TypeError(f"{self.name} state must be a State, not a {type(state).__name__}")
        return init_state(prog, state, include_unreachable=self.include_unreachable,
                          max_contexts=self.max_contexts, flow_sensitive=self.flow_sensitive)

    @property
    def self_fixpoint(self) -> bool:
        """Return True when one `step` already runs this pass to its own fixpoint."""
        return self.solver == "worklist"

    def step(self, prog: Program, facts: Facts) -> bool:
        """Run one solver round (or, with the worklist, the whole fixpoint); return True if it
        changed."""
        state = facts.get(self.name, State)
        if self.solver == "worklist":
            from .worklist import solve_worklist  # worklist imports this module
            return solve_worklist(prog, state).changed
        if state.dispatch is None:
            state.dispatch = DispatchCache()
        return step(prog, state).changed

    def finish(self, facts: Facts) -> None:
        """Release transient solver caches on the call graph state after `run_passes`."""
        state = facts.states.get(self.name)
        if isinstance(state, State):
            state.dispatch = None


def solve(prog: Program, state: State | None = None, *, include_unreachable: bool = False,
          max_contexts: int | None = None, flow_sensitive: bool | None = None,
          max_rounds: int = 10_000, inplace: bool = False, solver: SolverKind = "rounds",
          on_round: Callable[[int, State], None] | None = None) -> State:
    """Run the call graph pass to a fixpoint, starting from `state` or from an empty state.

    The input state is copied unless `inplace` is set. `max_contexts` defaults to 16 and
    `flow_sensitive` to True for a new state; for a given state they default to its own
    values, and a different value raises `ValueError`.

    flow_sensitive  False treats each local as the union of all its bindings, which is
                    cheaper but less precise (see `analysis.interp`)
    max_rounds      maximum number of rounds before raising `RuntimeError`
    solver          "rounds" (default) analyses every node in every round; "worklist"
                    re-analyses only the nodes whose inputs changed (see
                    `worklist.solve_worklist`)
    on_round        called as `on_round(round, state)` after each round, e.g. to record a trace
    """
    p = CallGraphPass(include_unreachable, max_contexts, flow_sensitive, solver)
    facts = Facts(prog.fingerprint, {p.name: state} if state is not None else None)
    hook: Callable[[int, Facts], None] | None = None if on_round is None else (
        lambda rnd, f: on_round(rnd, f.get(p.name, State)))
    return run_passes(prog, [p], facts, max_rounds=max_rounds, inplace=inplace,
                      on_round=hook).get(p.name, State)
