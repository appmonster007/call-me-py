"""Semi-naive (`delta`) call-dispatch cache for `CallLayer.apply`.

During a fixpoint solve (`worklist.solve_worklist` or `solver.CallGraphPass`), many call sites
are re-executed on node revisits and loop fixpoint checks with identical arguments and an
identical or monotonically growing callee set. `DispatchCache` records one `DispatchEntry` per
`(caller_node, site)` holding the already-dispatched callee tokens, accumulated return value,
accumulated side-effect writes and strong kills, so a matching call only dispatches newly
arrived tokens (`callee - last_callee`), dynamic uncacheable tokens (such as `Builtin` stubs),
and targets whose `ret` or `writes` actually grew since the last visit.

Entries are invalidated automatically when `State` grows `defaults`, `class_attrs` (`__call__`,
`__new__`, `__init__`), or class `hierarchy` (`bases`, `metaclasses`, `builtin_bases`) on any
class in a cached entry's MROs. The cache is transient per solve run: it is never copied by
`State.copy`, persisted or compared by `State.same_result`.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import final

from ..model import EMPTY, ClassId, FuncId, Node, Site, Token, Vals
from .staging import Env, LocalEnv, Writes

SubSlot = "DispatchEntry | set[DispatchEntry]"


def _sub_add[K](table: dict[K, DispatchEntry | set[DispatchEntry]], key: K,
                entry: DispatchEntry) -> None:
    """Subscribe `entry` to invalidations or dirty notifications on `key`."""
    slot = table.get(key)
    if slot is None:
        table[key] = entry
    elif slot is entry:
        return
    elif type(slot) is set:
        slot.add(entry)
    else:
        table[key] = {slot, entry}


@final
class DispatchEntry:
    """Cached semi-naive dispatch state for one `(node, site)` under fixed call arguments.

    Tracks the last dispatched `callee` set, the subset of `dynamic` uncacheable tokens that
    must still run on every call, the accumulated return value and side-effect writes of the
    cached tokens, and pending dirty notifications for targets whose `ret` or `writes` grew.
    """

    __slots__ = (
        "alive",
        "pos",
        "star",
        "kws",
        "kwstar",
        "need_value",
        "can_kill",
        "last_callee",
        "dynamic",
        "all_closures",
        "ret",
        "writes",
        "writes_cache",
        "kills",
        "fresh_pending",
        "pending_targets",
        "dirty_ret",
        "dirty_writes",
        "uses_defaults",
        "defaults_ver",
    )

    alive: bool
    pos: tuple[Vals, ...]
    star: Vals | None
    kws: tuple[tuple[str, Vals], ...]
    kwstar: Vals | None
    need_value: bool
    can_kill: bool
    last_callee: Vals
    dynamic: list[Token]
    all_closures: bool
    ret: Vals
    writes: dict[FuncId, LocalEnv] | None
    writes_cache: Writes | None
    kills: frozenset[str] | None
    fresh_pending: list[Node] | None
    pending_targets: list[Node] | None
    dirty_ret: list[Node] | None
    dirty_writes: list[Node] | None
    uses_defaults: bool
    defaults_ver: int

    def __init__(self, pos: Sequence[Vals], star: Vals | None, kws: Mapping[str, Vals],
                 kwstar: Vals | None, need_value: bool, can_kill: bool, callee: Vals,
                 defaults_ver: int) -> None:
        """Create a fresh entry for `(pos, star, kws, kwstar, need_value, can_kill)`."""
        self.alive = True
        self.pos = tuple(pos)
        self.star = star
        self.kws = tuple(sorted(kws.items())) if kws else ()
        self.kwstar = kwstar
        self.need_value = need_value
        self.can_kill = can_kill
        self.last_callee = callee
        self.dynamic = []
        self.all_closures = True
        self.ret = EMPTY
        self.writes = None
        self.writes_cache = None
        self.kills = None
        self.fresh_pending = None
        self.pending_targets = None
        self.dirty_ret = None
        self.dirty_writes = None
        self.uses_defaults = False
        self.defaults_ver = defaults_ver

    def matches(self, pos: Sequence[Vals], star: Vals | None, kws: Mapping[str, Vals],
                kwstar: Vals | None, need_value: bool, can_kill: bool,
                defaults_ver: int) -> bool:
        """Return True if this entry is still valid and matches the given call arguments."""
        if (not self.alive or self.need_value != need_value or self.can_kill != can_kill
                or self.star != star or self.kwstar != kwstar):
            return False
        if self.uses_defaults and self.defaults_ver != defaults_ver:
            return False
        epos = self.pos
        n = len(epos)
        if len(pos) != n:
            return False
        if n == 1:
            if epos[0] != pos[0]:
                return False
        elif n == 2:
            if epos[0] != pos[0] or epos[1] != pos[1]:
                return False
        elif n > 2:
            for i in range(n):
                if epos[i] != pos[i]:
                    return False
        ekws = self.kws
        if not ekws:
            return not kws
        if len(kws) != len(ekws):
            return False
        for k, v in ekws:
            if k not in kws or kws[k] != v:
                return False
        return True

    def add_writes(self, tw: Mapping[FuncId, Env]) -> None:
        """Join callee side-effect writes `tw` into this entry's accumulated writes."""
        ws = self.writes
        if ws is None:
            ws = self.writes = {}
        changed = False
        for owner, env in tw.items():
            dst = ws.get(owner)
            if dst is None:
                dst = LocalEnv()
                ws[owner] = dst
            for name, vals in env.items():
                if dst.join(name, vals):
                    changed = True
        if changed:
            self.writes_cache = None

    def finished_writes(self) -> Writes:
        """Return the materialized accumulated writes, caching until they grow again."""
        cached = self.writes_cache
        if cached is None:
            ws = self.writes
            cached = {} if ws is None else {owner: acc.finish() for owner, acc in ws.items()}
            self.writes_cache = cached
        return cached


@final
class DispatchCache:
    """Per-solve semi-naive call-dispatch cache with targeted invalidation from `State`.

    Maps each caller `Node` to its per-`Site` `DispatchEntry`, and maintains reverse subscriber
    tables so `State` mutations mark only affected entries dirty or dead in O(1) amortized time.
    """

    __slots__ = (
        "by_node",
        "ret_subs",
        "writes_subs",
        "call_subs",
        "init_subs",
        "hier_subs",
        "pending_by_node",
        "defaults_ver",
    )

    by_node: dict[Node, dict[Site, DispatchEntry]]
    ret_subs: dict[Node, DispatchEntry | set[DispatchEntry]]
    writes_subs: dict[Node, DispatchEntry | set[DispatchEntry]]
    call_subs: dict[ClassId, DispatchEntry | set[DispatchEntry]]
    init_subs: dict[ClassId, DispatchEntry | set[DispatchEntry]]
    hier_subs: dict[ClassId, DispatchEntry | set[DispatchEntry]]
    pending_by_node: dict[Node, list[DispatchEntry]]
    defaults_ver: int

    def __init__(self) -> None:
        """Create an empty dispatch cache for one solver run."""
        self.by_node = {}
        self.ret_subs = {}
        self.writes_subs = {}
        self.call_subs = {}
        self.init_subs = {}
        self.hier_subs = {}
        self.pending_by_node = {}
        self.defaults_ver = 0

    def for_node(self, node: Node) -> dict[Site, DispatchEntry]:
        """Return the per-site entry table for caller `node`, creating it if absent."""
        sites = self.by_node.get(node)
        if sites is None:
            sites = self.by_node[node] = {}
        return sites

    def sub_ret(self, target: Node, entry: DispatchEntry) -> None:
        """Subscribe `entry` to growth of `State.ret[target]`."""
        _sub_add(self.ret_subs, target, entry)

    def sub_writes(self, target: Node, entry: DispatchEntry) -> None:
        """Subscribe `entry` to growth of `State.writes[target]`."""
        _sub_add(self.writes_subs, target, entry)

    def sub_call(self, mro: tuple[ClassId, ...], entry: DispatchEntry) -> None:
        """Subscribe `entry` to `__call__` and hierarchy changes on every class in `mro`."""
        call_subs = self.call_subs
        hier_subs = self.hier_subs
        for c in mro:
            _sub_add(call_subs, c, entry)
            _sub_add(hier_subs, c, entry)

    def sub_init(self, mro: tuple[ClassId, ...], entry: DispatchEntry) -> None:
        """Subscribe `entry` to `__new__`, `__init__` and hierarchy changes on every class in `mro`."""
        init_subs = self.init_subs
        hier_subs = self.hier_subs
        for c in mro:
            _sub_add(init_subs, c, entry)
            _sub_add(hier_subs, c, entry)

    def add_pending(self, node: Node, entry: DispatchEntry, target: Node) -> None:
        """Record an uncommitted edge target for flow-insensitive local fixpoint retries."""
        pt = entry.pending_targets
        if pt is None:
            entry.pending_targets = [target]
            entries = self.pending_by_node.get(node)
            if entries is None:
                self.pending_by_node[node] = [entry]
            else:
                entries.append(entry)
        else:
            pt.append(target)

    def commit_node(self, node: Node) -> None:
        """Clear uncommitted edge targets for `node` once `solver.visit` adds them to `State.edges`."""
        entries = self.pending_by_node.pop(node, None)
        if entries is not None:
            for e in entries:
                e.pending_targets = None

    def on_ret_grew(self, target: Node) -> None:
        """Notify every alive entry subscribed to `target`'s return value."""
        slot = self.ret_subs.get(target)
        if slot is None:
            return
        if type(slot) is set:
            dead: list[DispatchEntry] | None = None
            for e in slot:
                if e.alive:
                    dr = e.dirty_ret
                    if dr is None:
                        e.dirty_ret = [target]
                    elif not dr or dr[-1] != target:
                        dr.append(target)
                else:
                    if dead is None:
                        dead = [e]
                    else:
                        dead.append(e)
            if dead is not None:
                for e in dead:
                    slot.discard(e)
                if not slot:
                    self.ret_subs.pop(target, None)
        elif slot.alive:
            dr = slot.dirty_ret
            if dr is None:
                slot.dirty_ret = [target]
            elif not dr or dr[-1] != target:
                dr.append(target)
        else:
            self.ret_subs.pop(target, None)

    def on_writes_grew(self, target: Node) -> None:
        """Notify every alive entry subscribed to `target`'s side-effect writes."""
        slot = self.writes_subs.get(target)
        if slot is None:
            return
        if type(slot) is set:
            dead: list[DispatchEntry] | None = None
            for e in slot:
                if e.alive:
                    dw = e.dirty_writes
                    if dw is None:
                        e.dirty_writes = [target]
                    elif not dw or dw[-1] != target:
                        dw.append(target)
                else:
                    if dead is None:
                        dead = [e]
                    else:
                        dead.append(e)
            if dead is not None:
                for e in dead:
                    slot.discard(e)
                if not slot:
                    self.writes_subs.pop(target, None)
        elif slot.alive:
            dw = slot.dirty_writes
            if dw is None:
                slot.dirty_writes = [target]
            elif not dw or dw[-1] != target:
                dw.append(target)
        else:
            self.writes_subs.pop(target, None)

    def on_defaults_grew(self) -> None:
        """Bump the defaults version so entries that read closure defaults rebuild."""
        self.defaults_ver += 1

    def invalidate_call(self, cls: ClassId) -> None:
        """Invalidate every entry whose cached `Instance` dispatch depended on `cls.__call__`."""
        slot = self.call_subs.pop(cls, None)
        if slot is None:
            return
        if type(slot) is set:
            for e in slot:
                e.alive = False
        else:
            slot.alive = False

    def invalidate_init(self, cls: ClassId) -> None:
        """Invalidate every entry whose cached `ClassObj` dispatch depended on `cls.__new__`/`__init__`."""
        slot = self.init_subs.pop(cls, None)
        if slot is None:
            return
        if type(slot) is set:
            for e in slot:
                e.alive = False
        else:
            slot.alive = False

    def invalidate_hier(self, cls: ClassId) -> None:
        """Invalidate every entry whose cached class/instance dispatch depended on `cls`'s hierarchy."""
        slot = self.hier_subs.pop(cls, None)
        if slot is None:
            return
        if type(slot) is set:
            for e in slot:
                e.alive = False
        else:
            slot.alive = False
