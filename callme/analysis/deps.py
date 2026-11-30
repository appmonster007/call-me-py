"""Dependency tracking for the worklist solver: which nodes read which `DepKey`s of the `State`.

The keys and the tables that hold their readers are in `readers`. `Deps` records the node being
analysed as a reader of everything it reads, and when a key grows it moves the key's readers
into `stale`, from where `worklist.solve_worklist` queues them. While a statement of a sparse
body runs (`stmt_sub`), every read is recorded for that statement in `sparse` as well.
"""
from __future__ import annotations

from ..model import Box, ClassId, Closure, FuncId, Instance, Node, Vals
from .readers import DepKey, KeyTables, add_flat, add_named, merge_into
from .sparse import SparseCache, StmtSub


class Deps(KeyTables[Node]):
    """What the worklist solver tracks while it runs: who read which key, what grew, and DFS order.

    Each `read_*` method records `current` as a reader of one kind of key, without building the
    `DepKey` tuple; `read_key` takes any key. Reads made while `current` is None (outside the
    solver's visits) are not recorded. The tables only grow during a solve, except that
    `merge_heap` moves the readers of merged containers.

    current     the node being analysed, whose reads are recorded (set by `solver.visit`)
    stale       readers of keys that grew since the solver last looked, snapshotted when the
                key grew so a caller that reads a fresh callee's result afterwards is not queued
    registered  nodes registered since the solver last looked
    post_order  first-finish DFS postorder rank per node (callees before callers)
    seen_mro    classes whose MRO `current` has already been recorded as reading, this visit
    seen_deref  `Vals` whose memoised `deref` reads have been replayed for `current`, this visit
    sparse      the statement-level tables of a flow-sensitive worklist solve, else None
    stmt_sub    the statement of a sparse body that is running, whose reads `sparse` records
    """

    __slots__ = (
        "current",
        "stale",
        "registered",
        "post_order",
        "next_post",
        "seen_mro",
        "seen_deref",
        "sparse",
        "stmt_sub",
        "builtin_bases_last",
    )

    current: Node | None
    stale: dict[Node, None]
    registered: list[Node]
    post_order: dict[Node, int]
    next_post: int
    seen_mro: set[ClassId]
    seen_deref: set[Vals]
    sparse: SparseCache | None
    stmt_sub: StmtSub | None
    builtin_bases_last: Node | None

    def __init__(self, sparse: SparseCache | None = None) -> None:
        """Create empty dependency tables, optionally attaching statement-level `sparse`."""
        super().__init__()
        self.current = None
        self.stale = {}
        self.registered = []
        self.post_order = {}
        self.next_post = 0
        self.seen_mro = set()
        self.seen_deref = set()
        self.sparse = sparse
        self.stmt_sub = None
        self.builtin_bases_last = None

    def set_current(self, node: Node | None) -> Node | None:
        """Switch `current` to `node`, clearing per-visit caches, and return the previous node."""
        prev = self.current
        self.current = node
        self._clear_seen()
        return prev

    def set_stmt(self, sub: StmtSub | None) -> None:
        """Switch the active statement subscriber, resetting per-statement deduplication caches."""
        self.stmt_sub = sub
        if sub is not None:
            self._clear_seen()

    def _clear_seen(self) -> None:
        """Forget which reads were deduplicated, so that the next ones are recorded again."""
        if self.seen_mro:
            self.seen_mro.clear()
        if self.seen_deref:
            self.seen_deref.clear()
        self.builtin_bases_last = None

    def mark_post(self, node: Node) -> None:
        """Assign `node` its DFS finish postorder rank on its first completed visit."""
        if node not in self.post_order:
            self.post_order[node] = self.next_post
            self.next_post += 1

    def _read_flat(self, kind: str, key: object) -> None:
        """Record that `current`, and the running statement, read `(kind, key)` of a flat kind."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                add_flat(self.sparse.tables[kind], key, sub)
            add_flat(self.tables[kind], key, cur)

    def _read_named(self, kind: str, key: object, name: str) -> None:
        """Record that `current`, and the running statement, read `(kind, key, name)`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                add_named(self.sparse.tables[kind], key, name, sub)
            add_named(self.tables[kind], key, name, cur)

    def read_ret(self, node: Node) -> None:
        """Record that `current` reads `ret[node]`."""
        self._read_flat("ret", node)

    def read_env(self, node: Node) -> None:
        """Record that `current` reads the full summary environment of `node`."""
        self._read_flat("env", node)

    def read_env_var(self, node: Node, name: str) -> None:
        """Record that `current` reads variable `name` in `envs[node]`."""
        self._read_named("env_var", node, name)

    def read_entry(self, node: Node) -> None:
        """Record that `current` reads the widened entry state of `node`."""
        self._read_flat("entry", node)

    def read_writes(self, node: Node) -> None:
        """Record that `current` reads the side-effect writes of `node`."""
        self._read_flat("writes", node)

    def read_contexts(self, func: FuncId) -> None:
        """Record that `current` reads the context set of `func`."""
        self._read_flat("contexts", func)

    def read_func_env(self, func: FuncId, name: str) -> None:
        """Record that `current` reads variable `name` across every context of `func`."""
        self._read_named("func_env", func, name)

    def read_extern(self, func: FuncId) -> None:
        """Record that `current` reads all cross-scope writes targeting `func`."""
        self._read_flat("extern", func)

    def read_extern_var(self, func: FuncId, name: str) -> None:
        """Record that `current` reads cross-scope writes targeting `(func, name)`."""
        self._read_named("extern_var", func, name)

    def read_defaults(self, tok: Closure) -> None:
        """Record that `current` reads the default values of closure `tok`."""
        self._read_flat("defaults", tok)

    def read_class(self, cls: ClassId) -> None:
        """Record that `current` reads the attribute name set of class `cls`."""
        self._read_flat("class", cls)

    def read_class_attr(self, cls: ClassId, name: str) -> None:
        """Record that `current` reads attribute `name` (and must-binding) of class `cls`.

        This is the most frequent read, so `_read_named` and `add_named` are inlined.
        """
        cur = self.current
        if cur is None:
            return
        sub = self.stmt_sub
        if sub is not None:
            assert self.sparse is not None
            add_named(self.sparse.class_attr, cls, name, sub)
        by_name = self.class_attr.get(cls)
        if by_name is None:
            self.class_attr[cls] = {name: cur}
            return
        slot = by_name.get(name)
        if slot is None:
            by_name[name] = cur
        elif slot is cur:
            return
        elif isinstance(slot, dict):
            slot[cur] = None
        else:
            by_name[name] = {slot: None, cur: None}

    def read_hierarchy(self, cls: ClassId) -> None:
        """Record that `current` reads the hierarchy relations of class `cls`."""
        self._read_flat("hierarchy", cls)

    def read_mro(self, cls: ClassId, merged: tuple[ClassId, ...]) -> None:
        """Record that `current` read the MRO of `cls`, deduplicated per visit (or statement).

        merged  every class that some MRO of `cls` may contain; each one's hierarchy is read
        """
        cur = self.current
        if cur is None or cls in self.seen_mro:
            return
        self.seen_mro.add(cls)
        sub = self.stmt_sub
        if sub is not None:
            assert self.sparse is not None
            table = self.sparse.hierarchy
            for c in merged:
                add_flat(table, c, sub)
        table = self.hierarchy
        for c in merged:  # `add_flat`, inlined: this loop is the hottest reader path
            slot = table.get(c)
            if slot is None:
                table[c] = cur
            elif slot is cur:
                continue
            elif isinstance(slot, dict):
                slot[cur] = None
            else:
                table[c] = {slot: None, cur: None}

    def read_builtin_bases(self) -> None:
        """Record that `current` observed whether any class has a builtin container base."""
        cur = self.current
        if cur is not None and cur is not self.builtin_bases_last:
            self.builtin_bases_last = cur
            self._read_flat("builtin_bases", None)

    def read_inst(self, inst: Instance) -> None:
        """Record that `current` reads the attribute name set of `inst`."""
        self._read_flat("inst", inst)

    def read_inst_attr(self, inst: Instance, name: str) -> None:
        """Record that `current` reads attribute `name` of `inst` (a frequent read, so it calls
        `add_named` directly)."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                add_named(self.sparse.inst_attr, inst, name, sub)
            add_named(self.inst_attr, inst, name, cur)

    def read_heap(self, box: Box) -> None:
        """Record that `current` reads container `box` (a frequent read, so it calls `add_flat`
        directly)."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                add_flat(self.sparse.heap, box, sub)
            add_flat(self.heap, box, cur)

    def read_key(self, key: DepKey) -> None:
        """Record that `current`, and the running statement, read `key`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                self.sparse.record(key, sub)
            self.record(key, cur)

    def merge_heap(self, old: Box, rep: Box) -> None:
        """Move all recorded readers of collapsed container `old` onto representative `rep`."""
        if self.sparse is not None:
            merge_into(self.sparse.heap, old, rep)
        merge_into(self.heap, old, rep)

    def mark_grew(self, key: DepKey) -> None:
        """Snapshot every current reader of `key` into `stale` and dirty subscribed statements.

        Every statement that `sparse` records as reading `key` also made its node a reader of
        `key` here, so `sparse` is only consulted when `key` has readers.
        """
        slot = self.find(key)
        if slot is None:
            return
        if isinstance(slot, dict):
            self.stale.update(slot)
        else:
            self.stale[slot] = None
        if self.sparse is not None:
            self.sparse.mark_grew(key)
