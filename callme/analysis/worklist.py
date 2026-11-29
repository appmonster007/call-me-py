"""Worklist solver: re-analyse only the nodes whose inputs changed.

The round solver (`solver.step`) analyses every node in every round, so a program whose
graph settled long ago still pays for all its nodes each time one value grows. This solver
keeps a queue instead. While a node is analysed, the `State` records which parts of the
state it reads (`deps.DepKey`: return values, summaries, class and instance attributes, the
heap, ...). When a join grows one of those parts, the nodes that read it are queued again,
and newly registered nodes are queued too, unless `solver.visit` already analysed them
nested (their reads are recorded like any other's).

When the queue is empty, the decorator sites that are still unresolved are confirmed as the
identity (as `solver.step` does after a quiet round), which queues their nodes. Solving stops
once the queue is empty with no new unresolved decorator sites.

Results equal the round solver's whenever no function runs out of contexts: the visiting
order only matters for which contexts are created before a function's budget is used up.
"""
from __future__ import annotations

from collections import deque

from ..frontend import Program
from ..model import Node
from .deps import Deps
from .solver import visit
from .state import State


def solve_worklist(prog: Program, state: State) -> State:
    """Run `state` to its fixpoint in place, visiting only nodes whose inputs changed; return it.

    `state.changed` is True afterwards if anything grew, a new call edge included. A second
    call on the result changes nothing. Dependency tracking (`state.deps`) is on only during
    the call.
    """
    any_change = False
    deps = state.deps = Deps()
    state.pending_decos.clear()
    queue: deque[Node] = deque()
    queued: set[Node] = set()

    def enqueue(n: Node) -> None:
        """Queue `n` unless it is queued already."""
        if n not in queued:
            queued.add(n)
            queue.append(n)

    for n in state.order:
        enqueue(n)
    while True:
        while queue:
            n = queue.popleft()
            queued.discard(n)
            # only the decorator sites of the node's latest run are pending
            state.pending_decos.pop(n, None)
            state.changed = False
            grew = visit(prog, state, n)
            any_change = any_change or grew or state.changed
            for r in deps.stale:
                enqueue(r)
            deps.stale.clear()
            for r in deps.registered:
                if r in state.fresh:  # not analysed nested yet
                    enqueue(r)
            deps.registered.clear()
        # the queue is empty: confirm the decorator sites that are still unresolved
        new = {(m, s) for m, sites in state.pending_decos.items() for s in sites
               if (m, s) not in state.unknown_decos}
        if not new:
            break
        nodes = {m for m, _ in new}
        for m in state.order:
            if m in nodes:
                enqueue(m)
        state.unknown_decos |= new
        any_change = True
    state.deps = None
    state.pending_decos.clear()
    state.flush(clear=True)
    state.changed = any_change
    return state
