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

from ..model import Box, ClassId, Closure, FuncId, Instance, Node, Vals
from .staging import Env

if TYPE_CHECKING:
    from .deps import DepKey

SPARSE_MIN_STMTS = 8  # minimum top-level statement count to enable sparse statement caching

_EMPTY_EFFECTS: dict[str, Vals | None] = {}

StmtSub = tuple["NodePlan", int]
SubSlot = StmtSub | set[StmtSub]


def _add_flat[K](table: dict[K, SubSlot], key: K, sub: StmtSub) -> None:
    """Record `sub` as a subscriber of `key` in a single-level table."""
    slot = table.get(key)
    if slot is None:
        table[key] = sub
    elif slot is sub:
        return
    elif type(slot) is set:
        slot.add(sub)
    else:
        table[key] = {slot, sub}


def _add_named[K](table: dict[K, dict[str, SubSlot]], key: K, name: str, sub: StmtSub) -> None:
    """Record `sub` as a subscriber of `(key, name)` in a two-level table."""
    by_name = table.get(key)
    if by_name is None:
        table[key] = {name: sub}
        return
    slot = by_name.get(name)
    if slot is None:
        by_name[name] = sub
    elif slot is sub:
        return
    elif type(slot) is set:
        slot.add(sub)
    else:
        by_name[name] = {slot, sub}


def _mark_dirty(slot: SubSlot | None) -> None:
    """Add every subscribed statement in `slot` to its plan's `dirty_stmts`."""
    if slot is None:
        return
    if type(slot) is set:
        for plan, idx in slot:
            plan.dirty_stmts.add(idx)
    else:
        slot[0].dirty_stmts.add(slot[1])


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
        self.effects = _EMPTY_EFFECTS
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


class SparseCache:
    """Per-solve reverse dependency tables mapping `DepKey`s to subscribed statements.

    Mirrors the specialized table layout of `deps.Deps` so `Deps.read_*` and `Deps.mark_grew`
    can forward statement-level reads and invalidations with minimal overhead. Subscriptions
    are append-only across revisits, keeping skipped `DispatchCache` reads subscribed.
    """

    __slots__ = (
        "plans",
        "ret",
        "env",
        "env_var",
        "entry",
        "writes",
        "contexts",
        "func_env",
        "extern",
        "extern_var",
        "defaults",
        "cls_all",
        "class_attr",
        "hierarchy",
        "builtin_bases",
        "inst_all",
        "inst_attr",
        "heap",
    )

    plans: dict[Node, NodePlan]
    ret: dict[Node, SubSlot]
    env: dict[Node, SubSlot]
    env_var: dict[Node, dict[str, SubSlot]]
    entry: dict[Node, SubSlot]
    writes: dict[Node, SubSlot]
    contexts: dict[FuncId, SubSlot]
    func_env: dict[FuncId, dict[str, SubSlot]]
    extern: dict[FuncId, SubSlot]
    extern_var: dict[FuncId, dict[str, SubSlot]]
    defaults: dict[Closure, SubSlot]
    cls_all: dict[ClassId, SubSlot]
    class_attr: dict[ClassId, dict[str, SubSlot]]
    hierarchy: dict[ClassId, SubSlot]
    builtin_bases: SubSlot | None
    inst_all: dict[Instance, SubSlot]
    inst_attr: dict[Instance, dict[str, SubSlot]]
    heap: dict[Box, SubSlot]

    def __init__(self) -> None:
        """Create an empty sparse statement cache."""
        self.plans = {}
        self.ret = {}
        self.env = {}
        self.env_var = {}
        self.entry = {}
        self.writes = {}
        self.contexts = {}
        self.func_env = {}
        self.extern = {}
        self.extern_var = {}
        self.defaults = {}
        self.cls_all = {}
        self.class_attr = {}
        self.hierarchy = {}
        self.builtin_bases = None
        self.inst_all = {}
        self.inst_attr = {}
        self.heap = {}

    def get_or_create(self, node: Node, n_stmts: int) -> NodePlan:
        """Return the `NodePlan` for `node`, allocating one with `n_stmts` records if absent."""
        plan = self.plans.get(node)
        if plan is None:
            plan = self.plans[node] = NodePlan(n_stmts)
        return plan

    def read_ret(self, node: Node, sub: StmtSub) -> None:
        """Record that statement `sub` reads `ret[node]`."""
        slot = self.ret.get(node)
        if slot is None:
            self.ret[node] = sub
        elif slot is sub:
            return
        elif type(slot) is set:
            slot.add(sub)
        else:
            self.ret[node] = {slot, sub}

    def read_env(self, node: Node, sub: StmtSub) -> None:
        """Record that statement `sub` reads the full summary environment of `node`."""
        _add_flat(self.env, node, sub)

    def read_env_var(self, node: Node, name: str, sub: StmtSub) -> None:
        """Record that statement `sub` reads variable `name` in `envs[node]`."""
        by_name = self.env_var.get(node)
        if by_name is None:
            self.env_var[node] = {name: sub}
            return
        slot = by_name.get(name)
        if slot is None:
            by_name[name] = sub
        elif slot is sub:
            return
        elif type(slot) is set:
            slot.add(sub)
        else:
            by_name[name] = {slot, sub}

    def read_entry(self, node: Node, sub: StmtSub) -> None:
        """Record that statement `sub` reads the widened entry state of `node`."""
        _add_flat(self.entry, node, sub)

    def read_writes(self, node: Node, sub: StmtSub) -> None:
        """Record that statement `sub` reads the side-effect writes of `node`."""
        slot = self.writes.get(node)
        if slot is None:
            self.writes[node] = sub
        elif slot is sub:
            return
        elif type(slot) is set:
            slot.add(sub)
        else:
            self.writes[node] = {slot, sub}

    def read_contexts(self, func: FuncId, sub: StmtSub) -> None:
        """Record that statement `sub` reads the context set of `func`."""
        _add_flat(self.contexts, func, sub)

    def read_func_env(self, func: FuncId, name: str, sub: StmtSub) -> None:
        """Record that statement `sub` reads variable `name` across every context of `func`."""
        _add_named(self.func_env, func, name, sub)

    def read_extern(self, func: FuncId, sub: StmtSub) -> None:
        """Record that statement `sub` reads all cross-scope writes targeting `func`."""
        _add_flat(self.extern, func, sub)

    def read_extern_var(self, func: FuncId, name: str, sub: StmtSub) -> None:
        """Record that statement `sub` reads cross-scope writes targeting `(func, name)`."""
        _add_named(self.extern_var, func, name, sub)

    def read_defaults(self, tok: Closure, sub: StmtSub) -> None:
        """Record that statement `sub` reads the default values of closure `tok`."""
        _add_flat(self.defaults, tok, sub)

    def read_class(self, cls: ClassId, sub: StmtSub) -> None:
        """Record that statement `sub` reads the attribute name set of class `cls`."""
        _add_flat(self.cls_all, cls, sub)

    def read_class_attr(self, cls: ClassId, name: str, sub: StmtSub) -> None:
        """Record that statement `sub` reads attribute `name` of class `cls`."""
        by_name = self.class_attr.get(cls)
        if by_name is None:
            self.class_attr[cls] = {name: sub}
            return
        slot = by_name.get(name)
        if slot is None:
            by_name[name] = sub
        elif slot is sub:
            return
        elif type(slot) is set:
            slot.add(sub)
        else:
            by_name[name] = {slot, sub}

    def read_hierarchy(self, cls: ClassId, sub: StmtSub) -> None:
        """Record that statement `sub` reads the hierarchy relations of class `cls`."""
        _add_flat(self.hierarchy, cls, sub)

    def read_mro(self, merged: tuple[ClassId, ...], sub: StmtSub) -> None:
        """Record that statement `sub` read the merged MRO classes `merged`."""
        table = self.hierarchy
        for c in merged:
            slot = table.get(c)
            if slot is None:
                table[c] = sub
            elif slot is sub:
                continue
            elif type(slot) is set:
                slot.add(sub)
            else:
                table[c] = {slot, sub}

    def read_builtin_bases(self, sub: StmtSub) -> None:
        """Record that statement `sub` observed whether any class has a builtin container base."""
        slot = self.builtin_bases
        if slot is None:
            self.builtin_bases = sub
        elif slot is sub:
            return
        elif type(slot) is set:
            slot.add(sub)
        else:
            self.builtin_bases = {slot, sub}

    def read_inst(self, inst: Instance, sub: StmtSub) -> None:
        """Record that statement `sub` reads the attribute name set of `inst`."""
        _add_flat(self.inst_all, inst, sub)

    def read_inst_attr(self, inst: Instance, name: str, sub: StmtSub) -> None:
        """Record that statement `sub` reads attribute `name` of `inst`."""
        by_name = self.inst_attr.get(inst)
        if by_name is None:
            self.inst_attr[inst] = {name: sub}
            return
        slot = by_name.get(name)
        if slot is None:
            by_name[name] = sub
        elif slot is sub:
            return
        elif type(slot) is set:
            slot.add(sub)
        else:
            by_name[name] = {slot, sub}

    def read_heap(self, box: Box, sub: StmtSub) -> None:
        """Record that statement `sub` reads container `box`."""
        slot = self.heap.get(box)
        if slot is None:
            self.heap[box] = sub
        elif slot is sub:
            return
        elif type(slot) is set:
            slot.add(sub)
        else:
            self.heap[box] = {slot, sub}

    def merge_heap(self, old: Box, rep: Box) -> None:
        """Move all statement subscribers of collapsed container `old` onto representative `rep`."""
        slot = self.heap.pop(old, None)
        if slot is None:
            return
        dst = self.heap.get(rep)
        if dst is None:
            self.heap[rep] = slot
        elif type(slot) is set:
            if type(dst) is set:
                dst.update(slot)
            else:
                slot.add(dst)
                self.heap[rep] = slot
        elif dst is not slot:
            if type(dst) is set:
                dst.add(slot)
            else:
                self.heap[rep] = {dst, slot}

    def read_key(self, key: DepKey, sub: StmtSub) -> None:
        """Record that statement `sub` reads `key` (generic tuple dispatch)."""
        if key[0] == "class_attr":
            _add_named(self.class_attr, key[1], key[2], sub)
        elif key[0] == "hierarchy":
            _add_flat(self.hierarchy, key[1], sub)
        elif key[0] == "heap":
            _add_flat(self.heap, key[1], sub)
        elif key[0] == "inst_attr":
            _add_named(self.inst_attr, key[1], key[2], sub)
        elif key[0] == "ret":
            _add_flat(self.ret, key[1], sub)
        elif key[0] == "writes":
            _add_flat(self.writes, key[1], sub)
        elif key[0] == "env_var":
            _add_named(self.env_var, key[1], key[2], sub)
        elif key[0] == "func_env":
            _add_named(self.func_env, key[1], key[2], sub)
        elif key[0] == "extern_var":
            _add_named(self.extern_var, key[1], key[2], sub)
        elif key[0] == "extern":
            _add_flat(self.extern, key[1], sub)
        elif key[0] == "env":
            _add_flat(self.env, key[1], sub)
        elif key[0] == "entry":
            _add_flat(self.entry, key[1], sub)
        elif key[0] == "contexts":
            _add_flat(self.contexts, key[1], sub)
        elif key[0] == "defaults":
            _add_flat(self.defaults, key[1], sub)
        elif key[0] == "class":
            _add_flat(self.cls_all, key[1], sub)
        elif key[0] == "inst":
            _add_flat(self.inst_all, key[1], sub)
        elif key[0] == "builtin_bases":
            self.read_builtin_bases(sub)

    def mark_grew(self, key: DepKey) -> None:
        """Mark every statement subscribed to `key` dirty in its `NodePlan`."""
        if key[0] == "env_var":
            by_name = self.env_var.get(key[1])
            if by_name is not None:
                _mark_dirty(by_name.get(key[2]))
        elif key[0] == "func_env":
            by_name = self.func_env.get(key[1])
            if by_name is not None:
                _mark_dirty(by_name.get(key[2]))
        elif key[0] == "inst_attr":
            by_name = self.inst_attr.get(key[1])
            if by_name is not None:
                _mark_dirty(by_name.get(key[2]))
        elif key[0] == "class_attr":
            by_name = self.class_attr.get(key[1])
            if by_name is not None:
                _mark_dirty(by_name.get(key[2]))
        elif key[0] == "extern_var":
            by_name = self.extern_var.get(key[1])
            if by_name is not None:
                _mark_dirty(by_name.get(key[2]))
        elif key[0] == "ret":
            _mark_dirty(self.ret.get(key[1]))
        elif key[0] == "heap":
            _mark_dirty(self.heap.get(key[1]))
        elif key[0] == "entry":
            _mark_dirty(self.entry.get(key[1]))
        elif key[0] == "writes":
            _mark_dirty(self.writes.get(key[1]))
        elif key[0] == "contexts":
            _mark_dirty(self.contexts.get(key[1]))
        elif key[0] == "env":
            _mark_dirty(self.env.get(key[1]))
        elif key[0] == "extern":
            _mark_dirty(self.extern.get(key[1]))
        elif key[0] == "hierarchy":
            _mark_dirty(self.hierarchy.get(key[1]))
        elif key[0] == "class":
            _mark_dirty(self.cls_all.get(key[1]))
        elif key[0] == "inst":
            _mark_dirty(self.inst_all.get(key[1]))
        elif key[0] == "defaults":
            _mark_dirty(self.defaults.get(key[1]))
        elif key[0] == "builtin_bases":
            _mark_dirty(self.builtin_bases)
