"""Worklist solver: re-analyse only the nodes whose inputs changed.

The round solver (`solver.step`) analyses every node in every round, so a program whose
graph settled long ago still pays for all its nodes each time one value grows. This solver
keeps a priority worklist instead. While a node is analysed, the `State` records which parts
of the state it reads (`deps.DepKey`: return values, variables, class and instance attributes,
per-class hierarchy, the heap, ...). When a join grows one of those parts, the nodes that read
it are queued again, and newly registered nodes are queued too, unless `solver.visit` already
analysed them nested (their reads are recorded like any other's).

Nodes are scheduled in two-wave DFS finish postorder (callees before callers, so bottom-up
propagation crosses a call chain in one wave, while back-edges and widened-callee updates
batch into the next wave). When a non-trivial strongly connected component (SCC) in the
dataflow graph sits strictly below the next outer node in the current wave, its next wave is
promoted first (Bourdoncle WTO inner-component stabilization).

When the worklist is empty, the decorator sites that are still unresolved are confirmed as the
identity (as `solver.step` does after a quiet round), which queues their nodes. Solving stops
once the worklist is empty with no new unresolved decorator sites.

Results equal the round solver's whenever visit order does not change which intermediate
contexts are created or widened.
"""
from __future__ import annotations

import gc
import heapq

from ..frontend import Program
from ..model import Node
from .deps import Deps
from .dispatch import DispatchCache
from .solver import visit
from .sparse import SparseCache
from .state import State

_UNSEEN = 1 << 30  # priority rank for nodes not yet finished by a DFS visit


def _scc_ceilings(state: State, post_order: dict[Node, int]) -> dict[Node, int]:
    """Return `node -> max postorder rank in its SCC` for every non-trivial dataflow SCC.

    The dataflow graph has `callee -> caller` edges (return values and side-effect writes)
    plus `caller -> callee` edges for widened callees (`ctx.merged`, entry-state writes), so
    a widened node shares an SCC with its callers instead of thrashing ahead of them. Uses
    iterative Tarjan SCC so deep call graphs never hit Python's recursion limit.
    """
    adj: dict[Node, list[Node]] = {}
    for e in state.edges:
        adj.setdefault(e.callee, []).append(e.caller)
        if e.callee.ctx.merged:
            adj.setdefault(e.caller, []).append(e.callee)
    index: dict[Node, int] = {}
    low: dict[Node, int] = {}
    on_stack: set[Node] = set()
    stack: list[Node] = []
    ceilings: dict[Node, int] = {}
    cur_idx = 0
    for root in state.order:
        if root in index:
            continue
        frames: list[tuple[Node, list[Node], int]] = [(root, adj.get(root, []), 0)]
        index[root] = low[root] = cur_idx
        cur_idx += 1
        stack.append(root)
        on_stack.add(root)
        while frames:
            v, nbrs, pos = frames[-1]
            if pos < len(nbrs):
                frames[-1] = (v, nbrs, pos + 1)
                w = nbrs[pos]
                if w not in index:
                    index[w] = low[w] = cur_idx
                    cur_idx += 1
                    stack.append(w)
                    on_stack.add(w)
                    frames.append((w, adj.get(w, []), 0))
                elif w in on_stack and index[w] < low[v]:
                    low[v] = index[w]
            else:
                frames.pop()
                if frames:
                    pv = frames[-1][0]
                    if low[v] < low[pv]:
                        low[pv] = low[v]
                if low[v] == index[v]:
                    comp: list[Node] = []
                    while True:
                        w = stack.pop()
                        on_stack.remove(w)
                        comp.append(w)
                        if w == v:
                            break
                    if len(comp) > 1:
                        mx = max(post_order.get(x, _UNSEEN) for x in comp)
                        if mx < _UNSEEN:
                            for x in comp:
                                ceilings[x] = mx
    return ceilings


def solve_worklist(prog: Program, state: State) -> State:
    """Run `state` to its fixpoint in place, visiting only nodes whose inputs changed; return it.

    `state.changed` is True afterwards if anything grew, a new call edge included. A second
    call on the result changes nothing. Dependency tracking (`state.deps`) is on only during
    the call.
    """
    any_change = False
    deps = state.deps = Deps(SparseCache() if state.flow else None)
    state.dispatch = DispatchCache()
    state.pending_decos.clear()
    # `queued` holds the exact pending set in insertion order (also inspected by `visualize.trace`)
    queued: dict[Node, None] = {}
    current: list[tuple[int, int, Node]] = []
    next_wave: list[tuple[int, int, Node]] = []
    post = deps.post_order
    seq = 0
    cur_rank = -1
    scc_ceil: dict[Node, int] = {}
    edge_mark = 0

    def enqueue(n: Node, *, in_wave: bool = True) -> None:
        """Queue `n` unless it is queued already."""
        nonlocal seq
        if n in queued:
            return
        queued[n] = None
        seq += 1
        rk = post.get(n, _UNSEEN)
        if in_wave and rk <= cur_rank:
            heapq.heappush(next_wave, (rk, seq, n))
        else:
            heapq.heappush(current, (rk, seq, n))

    for n in state.order:
        enqueue(n, in_wave=False)
    gc_was_on = gc.isenabled()
    if gc_was_on:
        gc.disable()
    try:
        while True:
            while current or next_wave:
                if current and next_wave:
                    edges_len = len(state.edges)
                    if edges_len > edge_mark and (edge_mark == 0 or edges_len >= edge_mark * 2):
                        scc_ceil = _scc_ceilings(state, post)
                        edge_mark = edges_len
                    ceil = scc_ceil.get(next_wave[0][2])
                    if ceil is not None and ceil < current[0][0]:
                        # Stabilize this inner SCC before visiting outer callers (WTO)
                        while next_wave and next_wave[0][0] <= ceil:
                            heapq.heappush(current, heapq.heappop(next_wave))
                        cur_rank = -1
                if not current:
                    current = [(post.get(m, _UNSEEN), s, m) for _, s, m in next_wave]
                    next_wave.clear()
                    heapq.heapify(current)
                    cur_rank = -1
                rk, _, n = heapq.heappop(current)
                queued.pop(n, None)
                cur_rank = rk
                # only the decorator sites of the node's latest run are pending
                state.pending_decos.pop(n, None)
                state.changed = False
                grew = visit(prog, state, n)
                any_change = any_change or grew or state.changed
                if deps.stale:
                    for r in deps.stale:
                        enqueue(r)
                    deps.stale.clear()
                if deps.registered:
                    for r in deps.registered:
                        if r in state.fresh:  # not analysed nested yet
                            enqueue(r)
                    deps.registered.clear()
            # the worklist is empty: confirm the decorator sites that are still unresolved
            new = {(m, s) for m, sites in state.pending_decos.items() for s in sites
                   if (m, s) not in state.unknown_decos}
            if not new:
                break
            nodes = {m for m, _ in new}
            cur_rank = -1
            for m in state.order:
                if m in nodes:
                    enqueue(m, in_wave=False)
            state.unknown_decos |= new
            any_change = True
    finally:
        if gc_was_on:
            gc.enable()
        state.deps = None
        state.dispatch = None
        state.pending_decos.clear()
    state.flush(clear=True)
    state.changed = any_change
    return state
