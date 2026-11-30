"""Semi-naive (`delta`) call-dispatch cache for `ApplyLayer.apply`.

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

from ..model import EMPTY, ClassId, Closure, FuncId, Node, Site, Token, Vals
from .readers import Slot, add_flat
from .staging import Env, Writes, WritesJoin


def _alive[K](table: dict[K, Slot[DispatchEntry]], key: K) -> Sequence[DispatchEntry]:
    """Return the alive entries subscribed to `key`, unsubscribing the dead ones from `table`."""
    slot = table.get(key)
    if slot is None:
        return ()
    if not isinstance(slot, dict):
        if slot.alive:
            return (slot,)
        del table[key]
        return ()
    alive = [e for e in slot if e.alive]
    if len(alive) < len(slot):
        if alive:
            table[key] = dict.fromkeys(alive)
        else:
            del table[key]
    return alive


def _kill[K](table: dict[K, Slot[DispatchEntry]], key: K) -> None:
    """Mark every entry subscribed to `key` dead, and drop the subscriptions of `key`."""
    slot = table.pop(key, None)
    if slot is None:
        return
    if isinstance(slot, dict):
        for e in slot:
            e.alive = False
    else:
        slot.alive = False


def _push_dirty(dirty: list[Node] | None, target: Node) -> list[Node]:
    """Return the dirty list `dirty` with `target` appended unless it is already last."""
    if dirty is None:
        return [target]
    if not dirty or dirty[-1] != target:
        dirty.append(target)
    return dirty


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
    writes: WritesJoin | None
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

    def delta(self, callee: Vals, pos: Sequence[Vals], star: Vals | None,
              kws: Mapping[str, Vals], kwstar: Vals | None, need_value: bool, can_kill: bool,
              defaults_ver: int) -> Vals | None:
        """Return the tokens of `callee` this entry has not dispatched, or None if it cannot serve.

        The entry serves a call with the same arguments (`matches`) whose callee is the callee
        set it dispatched last, or a superset of it. For a superset, `callee` becomes the last
        callee set.
        """
        if not self.matches(pos, star, kws, kwstar, need_value, can_kill, defaults_ver):
            return None
        last = self.last_callee
        if callee is last or callee == last:
            return EMPTY
        if len(last) < len(callee) and last <= callee:
            self.last_callee = callee
            return callee - last
        return None

    def is_clean(self) -> bool:
        """Return True if replaying the cached result is all a matching call needs to do.

        That is when no token must run on every call and no target is still fresh or has a
        result or writes that grew since they were cached.
        """
        return not (self.dynamic or self.dirty_ret or self.dirty_writes or self.fresh_pending)

    def note_kinds(self, delta: Vals) -> None:
        """Clear `all_closures`, and the kills that rely on it, if `delta` has a non-closure."""
        if self.all_closures:
            for t in delta:
                if type(t) is not Closure:
                    self.all_closures = False
                    self.kills = None
                    return

    def add_writes(self, tw: Mapping[FuncId, Env]) -> None:
        """Join callee side-effect writes `tw` into this entry's accumulated writes."""
        ws = self.writes
        if ws is None:
            ws = self.writes = WritesJoin()
        if ws.join(tw):
            self.writes_cache = None

    def finished_writes(self) -> Writes:
        """Return the materialized accumulated writes, caching until they grow again."""
        cached = self.writes_cache
        if cached is None:
            ws = self.writes
            cached = {} if ws is None else ws.finish()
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
    ret_subs: dict[Node, Slot[DispatchEntry]]
    writes_subs: dict[Node, Slot[DispatchEntry]]
    call_subs: dict[ClassId, Slot[DispatchEntry]]
    init_subs: dict[ClassId, Slot[DispatchEntry]]
    hier_subs: dict[ClassId, Slot[DispatchEntry]]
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
        add_flat(self.ret_subs, target, entry)

    def sub_writes(self, target: Node, entry: DispatchEntry) -> None:
        """Subscribe `entry` to growth of `State.writes[target]`."""
        add_flat(self.writes_subs, target, entry)

    def sub_call(self, mro: tuple[ClassId, ...], entry: DispatchEntry) -> None:
        """Subscribe `entry` to `__call__` and hierarchy changes on every class in `mro`."""
        call_subs = self.call_subs
        hier_subs = self.hier_subs
        for c in mro:
            add_flat(call_subs, c, entry)
            add_flat(hier_subs, c, entry)

    def sub_init(self, mro: tuple[ClassId, ...], entry: DispatchEntry) -> None:
        """Subscribe `entry` to `__new__`, `__init__` and hierarchy changes on every class in
        `mro`."""
        init_subs = self.init_subs
        hier_subs = self.hier_subs
        for c in mro:
            add_flat(init_subs, c, entry)
            add_flat(hier_subs, c, entry)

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
        """Clear the uncommitted edge targets of `node`, once `solver.visit` has added them to
        `State.edges`."""
        entries = self.pending_by_node.pop(node, None)
        if entries is not None:
            for e in entries:
                e.pending_targets = None

    def on_ret_grew(self, target: Node) -> None:
        """Notify every alive entry subscribed to `target`'s return value."""
        for e in _alive(self.ret_subs, target):
            e.dirty_ret = _push_dirty(e.dirty_ret, target)

    def on_writes_grew(self, target: Node) -> None:
        """Notify every alive entry subscribed to `target`'s side-effect writes."""
        for e in _alive(self.writes_subs, target):
            e.dirty_writes = _push_dirty(e.dirty_writes, target)

    def on_defaults_grew(self) -> None:
        """Bump the defaults version so entries that read closure defaults rebuild."""
        self.defaults_ver += 1

    def invalidate_call(self, cls: ClassId) -> None:
        """Invalidate every entry whose cached `Instance` dispatch depended on `cls.__call__`."""
        _kill(self.call_subs, cls)

    def invalidate_init(self, cls: ClassId) -> None:
        """Invalidate every entry whose cached `ClassObj` dispatch depended on `cls.__new__` or
        `cls.__init__`."""
        _kill(self.init_subs, cls)

    def invalidate_hier(self, cls: ClassId) -> None:
        """Invalidate every entry whose cached class or instance dispatch depended on `cls`'s
        hierarchy."""
        _kill(self.hier_subs, cls)
