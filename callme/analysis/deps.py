"""Dependency tracking for the worklist solver: the keys of the state a node's analysis reads,
and who read them.

A `DepKey` is a tagged tuple naming one part of the `State`:

    ("ret", node)               the return value of a node
    ("env", node)               the full summary environment of a node (flow-insensitive mode)
    ("env_var", node, name)     one variable in the summary environment of a node
    ("entry", node)             the entry state of a widened node
    ("writes", node)            the side-effect writes of a node
    ("contexts", func)          the set of contexts (nodes) of a function
    ("func_env", func, name)    one variable across every context of a function
    ("extern", func)            all writes from other scopes into a function
    ("extern_var", func, name)  writes from other scopes into one variable of a function
    ("defaults", closure)       the default values of a closure
    ("class", cls)              the set of attribute names defined on a class itself
    ("class_attr", cls, name)   one attribute (and must-binding) defined on a class itself
    ("hierarchy", cls)          bases, metaclasses and builtin container bases of a class
    ("builtin_bases", None)     whether any class in the program has a builtin container base
    ("inst", instance)          the set of attribute names stored on an instance token
    ("inst_attr", instance, name) one attribute stored on an instance token
    ("heap", box)               the contents (or dict keys) of a container token
"""
from __future__ import annotations

from typing import Literal

from ..model import Box, ClassId, Closure, FuncId, Instance, Node, Vals
from .sparse import SparseCache, StmtSub, _mark_dirty

DepKey = (tuple[Literal["ret", "env", "entry", "writes"], Node]
          | tuple[Literal["env_var"], Node, str]
          | tuple[Literal["contexts", "extern"], FuncId]
          | tuple[Literal["func_env", "extern_var"], FuncId, str]
          | tuple[Literal["defaults"], Closure]
          | tuple[Literal["class", "hierarchy"], ClassId]
          | tuple[Literal["class_attr"], ClassId, str]
          | tuple[Literal["builtin_bases"], None]
          | tuple[Literal["inst"], Instance]
          | tuple[Literal["inst_attr"], Instance, str]
          | tuple[Literal["heap"], Box])

# A single reader is stored inline (no inner dict allocated) and promoted to an
# insertion-ordered dict only when a second distinct reader arrives.
ReaderSlot = Node | dict[Node, None]


def _add_flat[K](table: dict[K, ReaderSlot], key: K, cur: Node) -> None:
    """Record `cur` as a reader of `key` in a single-level reader table."""
    slot = table.get(key)
    if slot is None:
        table[key] = cur
    elif slot is cur:
        return
    elif type(slot) is dict:
        slot[cur] = None
    else:
        table[key] = {slot: None, cur: None}


def _add_named[K](table: dict[K, dict[str, ReaderSlot]], key: K, name: str, cur: Node) -> None:
    """Record `cur` as a reader of `(key, name)` in a two-level reader table."""
    by_name = table.get(key)
    if by_name is None:
        table[key] = {name: cur}
        return
    slot = by_name.get(name)
    if slot is None:
        by_name[name] = cur
    elif slot is cur:
        return
    elif type(slot) is dict:
        slot[cur] = None
    else:
        by_name[name] = {slot: None, cur: None}


def _wake(stale: dict[Node, None], slot: ReaderSlot | None) -> None:
    """Add every node in `slot` to `stale`, preserving insertion order."""
    if slot is None:
        return
    if type(slot) is dict:
        stale.update(slot)
    else:
        stale[slot] = None


class Deps:
    """What the worklist solver tracks while it runs: who read which key, what grew, and DFS order.

    Readers are split by key kind into specialized tables (avoiding tuple allocations on reads)
    and store a single reader inline before promoting to an insertion-ordered dict, so queue
    order does not depend on the hash seed.

    current     the node being analysed, whose reads are recorded (set by `solver.visit`)
    stale       readers of keys that grew since the solver last looked, snapshotted when the
                key grew so a caller that reads a fresh callee's result afterwards is not queued
    registered  nodes registered since the solver last looked
    post_order  first-finish DFS postorder rank per node (callees before callers)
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
        "builtin_bases_last",
        "inst_all",
        "inst_attr",
        "heap",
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
    ret: dict[Node, ReaderSlot]
    env: dict[Node, ReaderSlot]
    env_var: dict[Node, dict[str, ReaderSlot]]
    entry: dict[Node, ReaderSlot]
    writes: dict[Node, ReaderSlot]
    contexts: dict[FuncId, ReaderSlot]
    func_env: dict[FuncId, dict[str, ReaderSlot]]
    extern: dict[FuncId, ReaderSlot]
    extern_var: dict[FuncId, dict[str, ReaderSlot]]
    defaults: dict[Closure, ReaderSlot]
    cls_all: dict[ClassId, ReaderSlot]
    class_attr: dict[ClassId, dict[str, ReaderSlot]]
    hierarchy: dict[ClassId, ReaderSlot]
    builtin_bases: ReaderSlot | None
    builtin_bases_last: Node | None
    inst_all: dict[Instance, ReaderSlot]
    inst_attr: dict[Instance, dict[str, ReaderSlot]]
    heap: dict[Box, ReaderSlot]

    def __init__(self, sparse: SparseCache | None = None) -> None:
        """Create empty dependency tables, optionally attaching statement-level `sparse`."""
        self.current = None
        self.stale = {}
        self.registered = []
        self.post_order = {}
        self.next_post = 0
        self.seen_mro = set()
        self.seen_deref = set()
        self.sparse = sparse
        self.stmt_sub = None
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
        self.builtin_bases_last = None
        self.inst_all = {}
        self.inst_attr = {}
        self.heap = {}

    def set_current(self, node: Node | None) -> Node | None:
        """Switch `current` to `node`, clearing per-visit caches, and return the previous node."""
        prev = self.current
        self.current = node
        if self.seen_mro:
            self.seen_mro.clear()
        if self.seen_deref:
            self.seen_deref.clear()
        self.builtin_bases_last = None
        return prev

    def set_stmt(self, sub: StmtSub | None) -> None:
        """Switch the active statement subscriber, resetting per-statement deduplication caches."""
        self.stmt_sub = sub
        if sub is not None:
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

    def read_ret(self, node: Node) -> None:
        """Record that `current` reads `ret[node]`."""
        cur = self.current
        if cur is None:
            return
        sub = self.stmt_sub
        if sub is not None:
            assert self.sparse is not None
            self.sparse.read_ret(node, sub)
        slot = self.ret.get(node)
        if slot is None:
            self.ret[node] = cur
        elif slot is cur:
            return
        elif type(slot) is dict:
            slot[cur] = None
        else:
            self.ret[node] = {slot: None, cur: None}

    def read_env(self, node: Node) -> None:
        """Record that `current` reads the full summary environment of `node`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                self.sparse.read_env(node, sub)
            _add_flat(self.env, node, cur)

    def read_env_var(self, node: Node, name: str) -> None:
        """Record that `current` reads variable `name` in `envs[node]`."""
        cur = self.current
        if cur is None:
            return
        sub = self.stmt_sub
        if sub is not None:
            assert self.sparse is not None
            self.sparse.read_env_var(node, name, sub)
        by_name = self.env_var.get(node)
        if by_name is None:
            self.env_var[node] = {name: cur}
            return
        slot = by_name.get(name)
        if slot is None:
            by_name[name] = cur
        elif slot is cur:
            return
        elif type(slot) is dict:
            slot[cur] = None
        else:
            by_name[name] = {slot: None, cur: None}

    def read_entry(self, node: Node) -> None:
        """Record that `current` reads the widened entry state of `node`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                self.sparse.read_entry(node, sub)
            _add_flat(self.entry, node, cur)

    def read_writes(self, node: Node) -> None:
        """Record that `current` reads the side-effect writes of `node`."""
        cur = self.current
        if cur is None:
            return
        sub = self.stmt_sub
        if sub is not None:
            assert self.sparse is not None
            self.sparse.read_writes(node, sub)
        slot = self.writes.get(node)
        if slot is None:
            self.writes[node] = cur
        elif slot is cur:
            return
        elif type(slot) is dict:
            slot[cur] = None
        else:
            self.writes[node] = {slot: None, cur: None}

    def read_contexts(self, func: FuncId) -> None:
        """Record that `current` reads the context set of `func`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                self.sparse.read_contexts(func, sub)
            _add_flat(self.contexts, func, cur)

    def read_func_env(self, func: FuncId, name: str) -> None:
        """Record that `current` reads variable `name` across every context of `func`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                self.sparse.read_func_env(func, name, sub)
            _add_named(self.func_env, func, name, cur)

    def read_extern(self, func: FuncId) -> None:
        """Record that `current` reads all cross-scope writes targeting `func`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                self.sparse.read_extern(func, sub)
            _add_flat(self.extern, func, cur)

    def read_extern_var(self, func: FuncId, name: str) -> None:
        """Record that `current` reads cross-scope writes targeting `(func, name)`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                self.sparse.read_extern_var(func, name, sub)
            _add_named(self.extern_var, func, name, cur)

    def read_defaults(self, tok: Closure) -> None:
        """Record that `current` reads the default values of closure `tok`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                self.sparse.read_defaults(tok, sub)
            _add_flat(self.defaults, tok, cur)

    def read_class(self, cls: ClassId) -> None:
        """Record that `current` reads the attribute name set of class `cls`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                self.sparse.read_class(cls, sub)
            _add_flat(self.cls_all, cls, cur)

    def read_class_attr(self, cls: ClassId, name: str) -> None:
        """Record that `current` reads attribute `name` (and must-binding) of class `cls`."""
        cur = self.current
        if cur is None:
            return
        sub = self.stmt_sub
        if sub is not None:
            assert self.sparse is not None
            self.sparse.read_class_attr(cls, name, sub)
        by_name = self.class_attr.get(cls)
        if by_name is None:
            self.class_attr[cls] = {name: cur}
            return
        slot = by_name.get(name)
        if slot is None:
            by_name[name] = cur
        elif slot is cur:
            return
        elif type(slot) is dict:
            slot[cur] = None
        else:
            by_name[name] = {slot: None, cur: None}

    def read_hierarchy(self, cls: ClassId) -> None:
        """Record that `current` reads the hierarchy relations of class `cls`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                self.sparse.read_hierarchy(cls, sub)
            _add_flat(self.hierarchy, cls, cur)

    def read_mro(self, cls: ClassId, merged: tuple[ClassId, ...]) -> None:
        """Record that `current` read the MRO of `cls`, deduplicated per visit (or statement)."""
        cur = self.current
        if cur is None or cls in self.seen_mro:
            return
        self.seen_mro.add(cls)
        sub = self.stmt_sub
        if sub is not None:
            assert self.sparse is not None
            self.sparse.read_mro(merged, sub)
        table = self.hierarchy
        for c in merged:
            slot = table.get(c)
            if slot is None:
                table[c] = cur
            elif slot is cur:
                continue
            elif type(slot) is dict:
                slot[cur] = None
            else:
                table[c] = {slot: None, cur: None}

    def read_builtin_bases(self) -> None:
        """Record that `current` observed whether any class has a builtin container base."""
        cur = self.current
        if cur is None or cur is self.builtin_bases_last:
            return
        self.builtin_bases_last = cur
        sub = self.stmt_sub
        if sub is not None:
            assert self.sparse is not None
            self.sparse.read_builtin_bases(sub)
        slot = self.builtin_bases
        if slot is None:
            self.builtin_bases = cur
        elif slot is cur:
            return
        elif type(slot) is dict:
            slot[cur] = None
        else:
            self.builtin_bases = {slot: None, cur: None}

    def read_inst(self, inst: Instance) -> None:
        """Record that `current` reads the attribute name set of `inst`."""
        cur = self.current
        if cur is not None:
            sub = self.stmt_sub
            if sub is not None:
                assert self.sparse is not None
                self.sparse.read_inst(inst, sub)
            _add_flat(self.inst_all, inst, cur)

    def read_inst_attr(self, inst: Instance, name: str) -> None:
        """Record that `current` reads attribute `name` of `inst`."""
        cur = self.current
        if cur is None:
            return
        sub = self.stmt_sub
        if sub is not None:
            assert self.sparse is not None
            self.sparse.read_inst_attr(inst, name, sub)
        by_name = self.inst_attr.get(inst)
        if by_name is None:
            self.inst_attr[inst] = {name: cur}
            return
        slot = by_name.get(name)
        if slot is None:
            by_name[name] = cur
        elif slot is cur:
            return
        elif type(slot) is dict:
            slot[cur] = None
        else:
            by_name[name] = {slot: None, cur: None}

    def read_heap(self, box: Box) -> None:
        """Record that `current` reads container `box`."""
        cur = self.current
        if cur is None:
            return
        sub = self.stmt_sub
        if sub is not None:
            assert self.sparse is not None
            self.sparse.read_heap(box, sub)
        slot = self.heap.get(box)
        if slot is None:
            self.heap[box] = cur
        elif slot is cur:
            return
        elif type(slot) is dict:
            slot[cur] = None
        else:
            self.heap[box] = {slot: None, cur: None}

    def merge_heap(self, old: Box, rep: Box) -> None:
        """Move all recorded readers of collapsed container `old` onto representative `rep`."""
        if self.sparse is not None:
            self.sparse.merge_heap(old, rep)
        slot = self.heap.pop(old, None)
        if slot is None:
            return
        dst = self.heap.get(rep)
        if dst is None:
            self.heap[rep] = slot
        elif type(slot) is dict:
            if type(dst) is dict:
                dst.update(slot)
            else:
                merged: dict[Node, None] = {dst: None}
                merged.update(slot)
                self.heap[rep] = merged
        elif dst is not slot:
            if type(dst) is dict:
                dst[slot] = None
            else:
                self.heap[rep] = {dst: None, slot: None}

    def read_key(self, key: DepKey) -> None:
        """Record that `current` reads `key` (generic tuple dispatch)."""
        cur = self.current
        if cur is None:
            return
        sub = self.stmt_sub
        if sub is not None:
            assert self.sparse is not None
            self.sparse.read_key(key, sub)
        if key[0] == "class_attr":
            _add_named(self.class_attr, key[1], key[2], cur)
        elif key[0] == "hierarchy":
            _add_flat(self.hierarchy, key[1], cur)
        elif key[0] == "heap":
            _add_flat(self.heap, key[1], cur)
        elif key[0] == "inst_attr":
            _add_named(self.inst_attr, key[1], key[2], cur)
        elif key[0] == "ret":
            _add_flat(self.ret, key[1], cur)
        elif key[0] == "writes":
            _add_flat(self.writes, key[1], cur)
        elif key[0] == "env_var":
            _add_named(self.env_var, key[1], key[2], cur)
        elif key[0] == "func_env":
            _add_named(self.func_env, key[1], key[2], cur)
        elif key[0] == "extern_var":
            _add_named(self.extern_var, key[1], key[2], cur)
        elif key[0] == "extern":
            _add_flat(self.extern, key[1], cur)
        elif key[0] == "env":
            _add_flat(self.env, key[1], cur)
        elif key[0] == "entry":
            _add_flat(self.entry, key[1], cur)
        elif key[0] == "contexts":
            _add_flat(self.contexts, key[1], cur)
        elif key[0] == "defaults":
            _add_flat(self.defaults, key[1], cur)
        elif key[0] == "class":
            _add_flat(self.cls_all, key[1], cur)
        elif key[0] == "inst":
            _add_flat(self.inst_all, key[1], cur)
        elif key[0] == "builtin_bases":
            self.read_builtin_bases()

    def mark_grew(self, key: DepKey) -> None:
        """Snapshot every current reader of `key` into `stale` and dirty subscribed statements.

        Because every statement subscribed to `key` in `sparse` also recorded its enclosing node
        as a reader of `key` in `self`, `sparse` only needs to be queried when `self` actually
        has a reader for `key`.
        """
        sp = self.sparse
        k0 = key[0]
        if k0 == "env_var":
            by_name = self.env_var.get(key[1])
            if by_name is not None:
                slot = by_name.get(key[2])
                if slot is not None:
                    _wake(self.stale, slot)
                    if sp is not None and sp.env_var:
                        s_by = sp.env_var.get(key[1])
                        if s_by is not None:
                            _mark_dirty(s_by.get(key[2]))
        elif k0 == "func_env":
            by_name = self.func_env.get(key[1])
            if by_name is not None:
                slot = by_name.get(key[2])
                if slot is not None:
                    _wake(self.stale, slot)
                    if sp is not None and sp.func_env:
                        s_by = sp.func_env.get(key[1])
                        if s_by is not None:
                            _mark_dirty(s_by.get(key[2]))
        elif k0 == "inst_attr":
            by_name = self.inst_attr.get(key[1])
            if by_name is not None:
                slot = by_name.get(key[2])
                if slot is not None:
                    _wake(self.stale, slot)
                    if sp is not None and sp.inst_attr:
                        s_by = sp.inst_attr.get(key[1])
                        if s_by is not None:
                            _mark_dirty(s_by.get(key[2]))
        elif k0 == "class_attr":
            by_name = self.class_attr.get(key[1])
            if by_name is not None:
                slot = by_name.get(key[2])
                if slot is not None:
                    _wake(self.stale, slot)
                    if sp is not None and sp.class_attr:
                        s_by = sp.class_attr.get(key[1])
                        if s_by is not None:
                            _mark_dirty(s_by.get(key[2]))
        elif k0 == "extern_var":
            by_name = self.extern_var.get(key[1])
            if by_name is not None:
                slot = by_name.get(key[2])
                if slot is not None:
                    _wake(self.stale, slot)
                    if sp is not None and sp.extern_var:
                        s_by = sp.extern_var.get(key[1])
                        if s_by is not None:
                            _mark_dirty(s_by.get(key[2]))
        elif k0 == "ret":
            slot = self.ret.get(key[1])
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None and sp.ret:
                    _mark_dirty(sp.ret.get(key[1]))
        elif k0 == "heap":
            slot = self.heap.get(key[1])
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None and sp.heap:
                    _mark_dirty(sp.heap.get(key[1]))
        elif k0 == "entry":
            slot = self.entry.get(key[1])
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None and sp.entry:
                    _mark_dirty(sp.entry.get(key[1]))
        elif k0 == "writes":
            slot = self.writes.get(key[1])
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None and sp.writes:
                    _mark_dirty(sp.writes.get(key[1]))
        elif k0 == "contexts":
            slot = self.contexts.get(key[1])
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None and sp.contexts:
                    _mark_dirty(sp.contexts.get(key[1]))
        elif k0 == "env":
            slot = self.env.get(key[1])
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None and sp.env:
                    _mark_dirty(sp.env.get(key[1]))
        elif k0 == "extern":
            slot = self.extern.get(key[1])
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None and sp.extern:
                    _mark_dirty(sp.extern.get(key[1]))
        elif k0 == "hierarchy":
            slot = self.hierarchy.get(key[1])
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None and sp.hierarchy:
                    _mark_dirty(sp.hierarchy.get(key[1]))
        elif k0 == "class":
            slot = self.cls_all.get(key[1])
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None and sp.cls_all:
                    _mark_dirty(sp.cls_all.get(key[1]))
        elif k0 == "inst":
            slot = self.inst_all.get(key[1])
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None and sp.inst_all:
                    _mark_dirty(sp.inst_all.get(key[1]))
        elif k0 == "defaults":
            slot = self.defaults.get(key[1])
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None and sp.defaults:
                    _mark_dirty(sp.defaults.get(key[1]))
        elif k0 == "builtin_bases":
            slot = self.builtin_bases
            if slot is not None:
                _wake(self.stale, slot)
                if sp is not None:
                    _mark_dirty(sp.builtin_bases)
