"""Statement-level sparse incremental re-evaluation for flow-sensitive worklist visits.

When the worklist solver revisits a flow-sensitive function or module body because one of its
inputs grew, most top-level statements often depend neither on the `State` keys that grew nor
on any local variable whose value changed earlier in the body. This module tracks, per
statement of eligible bodies (`len(body) >= SPARSE_MIN_STMTS`):

  - which `State` dependency keys the statement read (via reverse subscriber tables mirroring
    `deps.Deps`, pushed into `NodePlan.dirty_stmts` on `State.grew`),
  - which local environment keys (including `inexact_key` markers) the statement read or
    weakly/conditionally modified (`StmtRec.dep_locals`),
  - the exact final values (or deletions) the statement wrote to `Interp.env`
    (`StmtRec.effects`), plus whether control stayed live (`StmtRec.ended_live`).

Clean statements skip re-execution and replay their cached `effects` into `Interp.env` in
O(|effects|) time, relying on `State` monotonicity for previously emitted edges, returns,
summary bindings and heap/attribute writes. Statements with unresolved decorators
(`always_dirty`) always re-execute so `pending_decos` stays accurate.

`SparseCache` is transient per `solve_worklist` run (owned by `Deps`); it is never copied,
saved or compared.
"""
from __future__ import annotations

from typing import TYPE_CHECKING

from ..model import Node, Vals
from .readers import KeyTables
from .staging import Env

if TYPE_CHECKING:
    from .readers import DepKey

SPARSE_MIN_STMTS = 8  # minimum top-level statement count to enable sparse statement caching

EMPTY_EFFECTS: dict[str, Vals | None] = {}  # shared `StmtRec.effects` until a statement writes

StmtSub = tuple["NodePlan", int]


class StmtRec:
    """Cached local dependencies and environment effects of one top-level statement.

    sub           pre-allocated `(plan, index)` subscriber handle used in `SparseCache` tables
    dep_locals    local env keys (including `inexact_key`) read or weakly/conditionally updated
    effects       env keys written or popped by the last execution (`None` means popped)
    ended_live    value of `Interp.live` immediately after the statement finished
    always_dirty  True while the statement has unresolved decorators (`empty_decos`)
    """

    __slots__ = ("sub", "dep_locals", "effects", "ended_live", "always_dirty")

    sub: StmtSub
    dep_locals: set[str]
    effects: dict[str, Vals | None]
    ended_live: bool
    always_dirty: bool

    def __init__(self, plan: NodePlan, idx: int) -> None:
        """Create an empty record for statement `idx` of `plan`."""
        self.sub = (plan, idx)
        self.dep_locals = set()
        self.effects = EMPTY_EFFECTS
        self.ended_live = True
        self.always_dirty = False


class NodePlan:
    """Per-node statement cache and dirty set for sparse incremental re-evaluation.

    entry_env           initial `Interp.env` from the last visit (used only for widened nodes)
    stmts               one `StmtRec` per top-level statement in `FuncInfo.body`
    dirty_stmts         indices of statements whose subscribed `State` keys grew
    always_dirty_count  number of statements with `always_dirty` set
    initialized         True after the node's first full pass has populated `stmts`
    """

    __slots__ = ("entry_env", "stmts", "dirty_stmts", "always_dirty_count", "initialized")

    entry_env: Env
    stmts: list[StmtRec]
    dirty_stmts: set[int]
    always_dirty_count: int
    initialized: bool

    def __init__(self, n_stmts: int) -> None:
        """Create an uninitialised plan for a body with `n_stmts` top-level statements."""
        self.entry_env = {}
        self.stmts = [StmtRec(self, i) for i in range(n_stmts)]
        self.dirty_stmts = set()
        self.always_dirty_count = 0
        self.initialized = False


class SparseCache(KeyTables[StmtSub]):
    """Per-solve reverse dependency tables mapping `DepKey`s to subscribed statements.

    `deps.Deps` records each read in these tables too while a statement of a sparse body runs.
    Subscriptions are append-only across revisits, so a statement whose reads were skipped by
    the `DispatchCache` stays subscribed to them.

    plans  the `NodePlan` of every node whose body is evaluated sparsely
    """

    __slots__ = ("plans",)

    plans: dict[Node, NodePlan]

    def __init__(self) -> None:
        """Create an empty sparse statement cache."""
        super().__init__()
        self.plans = {}

    def get_or_create(self, node: Node, n_stmts: int) -> NodePlan:
        """Return the `NodePlan` for `node`, allocating one with `n_stmts` records if absent."""
        plan = self.plans.get(node)
        if plan is None:
            plan = self.plans[node] = NodePlan(n_stmts)
        return plan

    def mark_grew(self, key: DepKey) -> None:
        """Mark every statement subscribed to `key` dirty in its `NodePlan`."""
        slot = self.find(key)
        if slot is None:
            return
        if isinstance(slot, dict):
            for plan, idx in slot:
                plan.dirty_stmts.add(idx)
        else:
            slot[0].dirty_stmts.add(slot[1])
