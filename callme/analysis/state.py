"""The global solver state: every table the analysis fills, and the joins that grow them.

`State` holds contexts, environments, return values, call edges, the default values of
closures, the class and instance attribute tables, the heap and the writes to other scopes.
An instance of a class with a builtin container base, such as `class L(list)`, stands for a
container `Box` of that kind allocated with it (`State.container_kinds`).
While the worklist solver runs, it also records which parts of itself each node reads
(`State.read`) and which grew (`State.grew`). `mk_closure` makes the closure token for a `def`
or `lambda`, widening its parent past `MAX_DEPTH` nested contexts.
"""
from __future__ import annotations

from collections.abc import Iterable, Sequence

from ..model import (
    EMPTY,
    Box,
    Builtin,
    ClassId,
    Closure,
    Ctx,
    Edge,
    FuncId,
    Instance,
    Node,
    ParamState,
    Site,
    Token,
    ValAcc,
    Vals,
    keys_box,
)
from ..stubs import DEFAULTDICT_HOOK
from .boxgraph import BoxGraph
from .deps import DepKey, Deps
from .dispatch import DispatchCache
from .mro import Mro, Slot, compute_mro
from .staging import Env, EnvAcc, FlatAcc, Writes, WritesAcc

_NO_NAMES: frozenset[str] = frozenset()
_EMPTY_ENV: Env = {}
MAX_DEPTH = 3  # nesting of captured contexts before widening to "unknown parent"


class State:
    """Global analysis state: contexts, environments, return values, call edges and object tables.

    One `State` holds the result of the whole fixpoint. Every table only grows, because each
    write is a join, and `changed` records whether anything grew since it was last reset.
    `solver.step` resets it once per round. `deps` is set only while the worklist solver runs;
    it is not copied, saved or compared. `fresh` is copied but neither saved nor compared.
    """

    max_ctx: int
    program: str | None  # Program.fingerprint of the source this state describes
    flow: bool  # flow-sensitive locals (strong updates, joins); False = one union per local
    order: list[Node]
    by_func: dict[FuncId, set[Node]]
    envs: dict[Node, Env]
    ret: dict[Node, Vals]  # return value per node
    edges: set[Edge]
    entry: dict[Node, Env]  # entry states of widened contexts
    defaults: dict[Closure, Env]  # default values per closure, evaluated where it was defined
    class_attrs: dict[ClassId, Env]  # class-level attribute table per class
    class_must: dict[ClassId, set[str]]  # attributes a class body binds on every path
    inst_attrs: dict[Instance, Env]  # instance attributes per abstract object
    heap: dict[Box, Vals]  # what was stored into each container after its creation
    extern: dict[FuncId, Env]  # writes from other scopes: global / nonlocal, and `module.attr = v`
    writes: dict[Node, Writes]  # per-node global / nonlocal / module-attr writes (incl. callees)
    bases: dict[ClassId, tuple[Slot, ...]]  # per base expression, the classes it may be
    metaclasses: dict[ClassId, set[ClassId]]  # direct user metaclass(es) per class
    builtin_bases: dict[ClassId, set[str]]  # box kinds of the builtin container bases per class
    unknown_decos: set[tuple[Node, Site]]  # decorator sites confirmed unresolved -> identity
    pending_decos: dict[Node, set[Site]]  # transient: empty decorator sites seen per node
    fresh: set[Node]  # registered nodes not analysed yet (`solver.visit` analyses them nested)
    _mro_cache: dict[ClassId, Mro]
    _kinds_cache: dict[ClassId, frozenset[str]]
    _deref_cache: dict[Vals, tuple[Vals, tuple[Box, ...], bool, tuple[ClassId, ...]]]
    _deref_by_box: dict[Box, set[Vals]]
    _deref_by_hier: dict[ClassId, set[Vals]]
    _deref_has_inst: set[Vals]
    _box_graph: BoxGraph
    _direct_heap_boxes: set[Box]
    _merged: dict[FuncId, Node]  # cached widened `func[*]` node per widened function
    _entry_acc: EnvAcc[Node]
    _envs_acc: EnvAcc[Node]
    _ret_acc: FlatAcc[Node]
    _defaults_acc: EnvAcc[Closure]
    _class_acc: EnvAcc[ClassId]
    _inst_acc: EnvAcc[Instance]
    _heap_acc: FlatAcc[Box]
    _extern_acc: EnvAcc[FuncId]
    _writes_acc: WritesAcc
    changed: bool
    deps: Deps | None  # dependency tracking, while the worklist solver runs
    dispatch: DispatchCache | None  # semi-naive call-dispatch cache, while a solver runs

    def __init__(self, max_ctx: int = 16, program: str | None = None, flow: bool = True) -> None:
        """Create an empty state.

        max_ctx  contexts per function before calls are widened to one shared context
        program  fingerprint of the `Program` the state describes, checked when resuming
        flow     True for flow-sensitive locals; False makes each local the union of its bindings
        """
        self.max_ctx = max_ctx
        self.program = program
        self.flow = flow
        self.order = []
        self.by_func = {}
        self.envs = {}
        self.ret = {}
        self.edges = set()
        self.entry = {}
        self.defaults = {}
        self.class_attrs = {}
        self.class_must = {}
        self.inst_attrs = {}
        self.heap = {}
        self.extern = {}
        self.writes = {}
        self.bases = {}
        self.metaclasses = {}
        self.builtin_bases = {}
        self.unknown_decos = set()
        self.pending_decos = {}
        self.fresh = set()
        self._mro_cache = {}
        self._kinds_cache = {}
        self._deref_cache = {}
        self._deref_by_box = {}
        self._deref_by_hier = {}
        self._deref_has_inst = set()
        self._box_graph = BoxGraph()
        self._direct_heap_boxes = set()
        self._merged = {}
        self._entry_acc = EnvAcc(promote_at=0)  # widened entries grow across many calls
        self._envs_acc = EnvAcc()
        self._ret_acc = FlatAcc()
        self._defaults_acc = EnvAcc()
        self._class_acc = EnvAcc()
        self._inst_acc = EnvAcc()
        self._heap_acc = FlatAcc()
        self._extern_acc = EnvAcc()
        self._writes_acc = WritesAcc()
        self.changed = False
        self.deps = None
        self.dispatch = None

    def flush(self, *, clear: bool = False) -> None:
        """Materialise every staged mutable set back into the public `State` tables.

        clear  when True, also drop the staging sets after flushing to release memory
        """
        self._entry_acc.flush_all(self.entry, clear=clear)
        self._envs_acc.flush_all(self.envs, clear=clear)
        self._ret_acc.flush_all(self.ret, clear=clear)
        self._defaults_acc.flush_all(self.defaults, clear=clear)
        self._class_acc.flush_all(self.class_attrs, clear=clear)
        self._inst_acc.flush_all(self.inst_attrs, clear=clear)
        self._heap_acc.flush_all(self.heap, clear=clear)
        self._extern_acc.flush_all(self.extern, clear=clear)
        self._writes_acc.flush_all(self.writes, clear=clear)

    def copy(self) -> State:
        """Return an independent copy: tables are copied, the immutable values are shared."""
        self.flush()
        new = State(self.max_ctx, self.program, self.flow)
        new.order = list(self.order)
        new.by_func = {f: set(g) for f, g in self.by_func.items()}
        new.envs = {n: dict(e) for n, e in self.envs.items()}
        new.ret = dict(self.ret)
        new.edges = set(self.edges)
        new.entry = {n: dict(e) for n, e in self.entry.items()}
        new.defaults = {t: dict(e) for t, e in self.defaults.items()}
        new.class_attrs = {c: dict(e) for c, e in self.class_attrs.items()}
        new.class_must = {c: set(m) for c, m in self.class_must.items()}
        new.inst_attrs = {i: dict(e) for i, e in self.inst_attrs.items()}
        new.heap = dict(self.heap)
        new.extern = {f: dict(e) for f, e in self.extern.items()}
        new.writes = {n: {f: dict(e) for f, e in ws.items()} for n, ws in self.writes.items()}
        new.bases = dict(self.bases)
        new.metaclasses = {c: set(m) for c, m in self.metaclasses.items()}
        new.builtin_bases = {c: set(k) for c, k in self.builtin_bases.items()}
        new.unknown_decos = set(self.unknown_decos)
        new.fresh = set(self.fresh)
        new._box_graph = self._box_graph.copy()
        new._direct_heap_boxes = set(self._direct_heap_boxes)
        return new

    def same_result(self, other: State) -> bool:
        """Return True if both states hold the same results, ignoring node order and `changed`."""
        self.flush()
        other.flush()
        return (set(self.order) == set(other.order) and self.envs == other.envs
                and self.ret == other.ret and self.edges == other.edges
                and self.entry == other.entry and self.defaults == other.defaults
                and self.class_attrs == other.class_attrs and self.class_must == other.class_must
                and self.inst_attrs == other.inst_attrs and self.heap == other.heap
                and self.extern == other.extern and self.writes == other.writes
                and self.bases == other.bases and self.metaclasses == other.metaclasses
                and self.builtin_bases == other.builtin_bases
                and self.unknown_decos == other.unknown_decos)

    def read(self, key: DepKey) -> None:
        """Record that the node being analysed reads `key` (only while the worklist solver runs)."""
        d = self.deps
        if d is not None:
            d.read_key(key)

    def grew(self, key: DepKey) -> None:
        """Record that `key` grew: set `changed`, and mark its current readers stale."""
        self.changed = True
        d = self.deps
        if d is not None:
            d.mark_grew(key)

    def _evict_deref_box(self, box: Box) -> None:
        """Invalidate only the `_deref_cache` entries that depended on `box`."""
        affected = self._deref_by_box.pop(box, None)
        if affected is not None:
            cache = self._deref_cache
            d = self.deps
            seen = d.seen_deref if d is not None and d.seen_deref else None
            for v in affected:
                cache.pop(v, None)
                if seen is not None:
                    seen.discard(v)

    def _evict_deref_hier(self, cls: ClassId) -> None:
        """Invalidate only the `_deref_cache` entries whose instance MROs included `cls`."""
        affected = self._deref_by_hier.pop(cls, None)
        if affected is not None:
            cache = self._deref_cache
            d = self.deps
            seen = d.seen_deref if d is not None and d.seen_deref else None
            for v in affected:
                cache.pop(v, None)
                if seen is not None:
                    seen.discard(v)

    def _evict_deref_has_inst(self) -> None:
        """Invalidate `_deref_cache` entries with instances cached while `builtin_bases` was empty."""
        if self._deref_has_inst:
            cache = self._deref_cache
            d = self.deps
            seen = d.seen_deref if d is not None and d.seen_deref else None
            for v in self._deref_has_inst:
                cache.pop(v, None)
                if seen is not None:
                    seen.discard(v)
            self._deref_has_inst.clear()

    def add_defaults(self, tok: Closure, env: Env) -> None:
        """Join `env`, default values by parameter name, into those of closure `tok`.

        A def or lambda records the values its default expressions had when it ran; calls that
        leave the parameter open bind them (`Interp.bind_args`). Closures whose parent was
        widened away share one token, so their defaults are joined.
        """
        self.defaults.setdefault(tok, {})
        grown = False
        for name, vals in env.items():
            if self._defaults_acc.join(self.defaults, tok, name, vals):
                grown = True
        if grown:
            if self.dispatch is not None:
                self.dispatch.on_defaults_grew()
            self.grew(("defaults", tok))

    def defaults_of(self, tok: Closure) -> Env:
        """Return the materialized default values of closure `tok`."""
        self._defaults_acc.flush_key(self.defaults, tok)
        return self.defaults.get(tok, _EMPTY_ENV)

    def add_class_attr(self, cls: ClassId, name: str, vals: Vals, must: bool = False) -> None:
        """Join `vals` into attribute `name` of class `cls`, setting `changed` if it grew.

        must  the class body binds `name` on every path through it, or a decorator always
              sets it, so it hides the attribute of the same name on the bases
        """
        existing = self.class_attrs.get(cls)
        is_new = existing is None or name not in existing
        grown = self._class_acc.join(self.class_attrs, cls, name, vals, allow_empty=True)
        if must:
            names = self.class_must.setdefault(cls, set())
            if name not in names:
                names.add(name)
                grown = True
        if grown:
            if self.dispatch is not None:
                if name == "__call__":
                    self.dispatch.invalidate_call(cls)
                elif name == "__init__" or name == "__new__":
                    self.dispatch.invalidate_init(cls)
            self.grew(("class_attr", cls, name))
            if is_new:
                self.grew(("class", cls))

    def add_inst_attr(self, inst: Instance, name: str, vals: Vals) -> None:
        """Join `vals` into attribute `name` of instance `inst`, setting `changed` if it grew."""
        existing = self.inst_attrs.get(inst)
        is_new = existing is None or name not in existing
        if self._inst_acc.join(self.inst_attrs, inst, name, vals, allow_empty=True):
            self.grew(("inst_attr", inst, name))
            if is_new:
                self.grew(("inst", inst))

    def inst_attr(self, inst: Instance, name: str) -> Vals:
        """Return what has been stored into attribute `name` of instance `inst` itself."""
        d = self.deps
        if d is not None:
            d.read_inst_attr(inst, name)
        if self._inst_acc.dirty:
            self._inst_acc.flush_name(self.inst_attrs, inst, name)
        return self.inst_attrs.get(inst, _EMPTY_ENV).get(name, EMPTY)

    def rebuild_box_graph(self) -> None:
        """Rebuild the incremental box-inclusion graph from `self.heap` and clear `deref` caches.

        Called after deserialising `State.heap` directly (e.g. `persist.state_from_dict`).
        """
        self._heap_acc.flush_all(self.heap)
        self._box_graph.rebuild(self.heap)
        self._deref_cache.clear()
        self._deref_by_box.clear()
        self._deref_by_hier.clear()
        self._deref_has_inst.clear()

    def add_heap(self, box: Box, vals: Vals) -> None:
        """Join `vals` into what is stored in container `box`, updating the box-inclusion graph."""
        diff = self._heap_acc.join_diff(self.heap, box, vals)
        if diff is None:
            return
        grown_reps, merges, grown_merged = self._box_graph.add_tokens(box, diff)
        if merges:
            d = self.deps
            by_box = self._deref_by_box
            for old, rep in merges:
                if old in grown_merged:
                    self._evict_deref_box(old)
                    self.grew(("heap", old))
                else:
                    aff = by_box.pop(old, None)
                    if aff is not None:
                        dst = by_box.get(rep)
                        if dst is None:
                            by_box[rep] = aff
                        else:
                            dst.update(aff)
                if d is not None:
                    d.merge_heap(old, rep)
        for rep in grown_reps:
            self._evict_deref_box(rep)
            self.grew(("heap", rep))
        if self._direct_heap_boxes and box in self._direct_heap_boxes:
            rep = self._box_graph.find(box)
            if rep not in grown_reps:
                self.grew(("heap", rep))

    def heap_val(self, box: Box) -> Vals:
        """Return what is stored in container `box`, materialising any staged updates."""
        if self._heap_acc.dirty:
            return self._heap_acc.get(self.heap, box)
        return self.heap.get(box, EMPTY)

    def direct_heap_val(self, box: Box) -> Vals:
        """Return direct contents of `box` and record a direct-heap dependency for `box`."""
        self._direct_heap_boxes.add(box)
        d = self.deps
        if d is not None:
            d.read_heap(self._box_graph.find(box))
        return self.heap_val(box)

    def add_extern(self, func: FuncId, name: str, vals: Vals) -> None:
        """Join `vals` into the writes to variable `name` of `func` made from other scopes.

        These are `global` and `nonlocal` writes, and attribute writes to a module object,
        which `func`, a module body, then holds as a global.
        """
        self.extern.setdefault(func, {})
        if self._extern_acc.join(self.extern, func, name, vals):
            self.grew(("extern_var", func, name))
            self.grew(("extern", func))

    def extern_of(self, func: FuncId) -> Env:
        """Return the materialized cross-scope writes targeting `func`."""
        self._extern_acc.flush_key(self.extern, func)
        return self.extern.get(func, _EMPTY_ENV)

    def extern_val(self, func: FuncId, name: str) -> Vals:
        """Return the materialized cross-scope writes targeting `(func, name)`."""
        self._extern_acc.flush_name(self.extern, func, name)
        return self.extern.get(func, _EMPTY_ENV).get(name, EMPTY)

    def add_write(self, node: Node, func: FuncId, name: str, vals: Vals) -> None:
        """Join `vals` into the side-effect writes of `node` to `(func, name)`.

        Records `global`, `nonlocal` and module-attribute writes performed directly by `node`
        or transitively by its callees, so callers in flow mode can apply them at call sites.
        """
        if self._writes_acc.join(self.writes, node, func, name, vals):
            if self.dispatch is not None:
                self.dispatch.on_writes_grew(node)
            self.grew(("writes", node))

    def writes_of(self, node: Node) -> Writes | None:
        """Return the materialized side-effect writes recorded for `node`, or None."""
        if self._writes_acc.dirty:
            self._writes_acc.flush_node(self.writes, node)
        return self.writes.get(node) if self.writes else None

    def entry_of(self, node: Node) -> Env:
        """Return the materialized widened entry environment of `node`."""
        self._entry_acc.flush_key(self.entry, node)
        return self.entry.get(node, _EMPTY_ENV)

    def env_of(self, node: Node) -> Env:
        """Return the materialized summary environment of `node`."""
        self._envs_acc.flush_key(self.envs, node)
        return self.envs.get(node, _EMPTY_ENV)

    def env_val(self, node: Node, name: str) -> Vals:
        """Return the materialized value of local `name` in `node`'s summary."""
        if self._envs_acc.dirty:
            self._envs_acc.flush_name(self.envs, node, name)
        return self.envs.get(node, _EMPTY_ENV).get(name, EMPTY)

    def join_env_key(self, node: Node, name: str, vals: Vals) -> bool:
        """Join `vals` into `envs[node][name]`; return True if it grew."""
        return self._envs_acc.join(self.envs, node, name, vals)

    def join_env(self, node: Node, env: Env) -> bool:
        """Join every binding of `env` into `envs[node]`, reporting growth; return True if any grew."""
        grown = False
        func = node.func
        for k, v in env.items():
            if self._envs_acc.join(self.envs, node, k, v):
                grown = True
                self.grew(("env_var", node, k))
                self.grew(("func_env", func, k))
        if grown and not self.flow:
            self.grew(("env", node))
        return grown

    def ret_of(self, node: Node) -> Vals:
        """Return the materialized return value of `node`."""
        if self._ret_acc.dirty:
            return self._ret_acc.get(self.ret, node)
        return self.ret.get(node, EMPTY)

    def join_ret(self, node: Node, ret: Vals) -> bool:
        """Join `ret` into `ret[node]`; return True if it grew."""
        if self._ret_acc.join(self.ret, node, ret):
            if self.dispatch is not None:
                self.dispatch.on_ret_grew(node)
            return True
        return False

    def deref(self, vals: Vals) -> Vals:
        """Return `vals` plus everything stored into the containers it holds, transitively.

        Containers found among the stored values are read too, so a list of lists yields the
        elements of both. An instance of a container subclass adds the boxes it stands for
        (`backing_boxes`) and their contents. Internal widening boxes (`is_widen_kind`) are
        expanded and stripped from the result so they do not leak into user values or
        contexts. Each root container's transitive closure is maintained incrementally in
        `_box_graph`, and results are memoised with targeted invalidation by representative box
        and by hierarchy class.
        """
        if not vals:
            return EMPTY
        if len(vals) == 1:
            (t,) = vals
            tt = type(t)
            if tt is not Box:
                if tt is not Instance or t.alloc is None:
                    return vals
                if not self.builtin_bases:
                    d = self.deps
                    if d is not None:
                        d.read_builtin_bases()
                    return vals
        cached = self._deref_cache.get(vals)
        if cached is not None:
            res, boxes, has_inst, hier_classes = cached
            d = self.deps
            if d is not None and (boxes or has_inst) and vals not in d.seen_deref:
                d.seen_deref.add(vals)
                if has_inst:
                    if hier_classes:
                        for c in hier_classes:
                            d.read_hierarchy(c)
                    elif not self.builtin_bases:
                        d.read_builtin_bases()
                parent = self._box_graph.parent
                if not parent:
                    for b in boxes:
                        d.read_heap(b)
                else:
                    find = self._box_graph.find
                    for b in boxes:
                        d.read_heap(find(b) if b in parent else b)
            return res
        todo: list[Box] = []
        has_widen = False
        insts: list[Instance] = []
        for t in vals:
            tt = type(t)
            if tt is Box:
                assert isinstance(t, Box)
                todo.append(t)
                if t.widen:
                    has_widen = True
            elif tt is Instance:
                assert isinstance(t, Instance)
                if t.alloc is not None:
                    insts.append(t)
        has_inst = bool(insts)
        backing: list[Box] = []
        hier_classes: tuple[ClassId, ...] = ()
        if has_inst:
            if self.builtin_bases:
                hc: dict[ClassId, None] = {}
                for inst in insts:
                    m = self._mro(inst.cls)
                    for c in m.merged:
                        hc[c] = None
                    for k in self.container_kinds(inst.cls):
                        assert inst.alloc is not None
                        backing.append(Box(k, inst.alloc))
                hier_classes = tuple(hc)
                todo += backing
            elif self.deps is not None:
                self.deps.read_builtin_bases()
        if not todo:
            self._deref_cache[vals] = (vals, (), has_inst, hier_classes)
            if has_inst:
                if self.deps is not None:
                    self.deps.seen_deref.add(vals)
                if hier_classes:
                    by_hier = self._deref_by_hier
                    for c in hier_classes:
                        s = by_hier.get(c)
                        if s is None:
                            by_hier[c] = {vals}
                        else:
                            s.add(vals)
                else:
                    self._deref_has_inst.add(vals)
            return vals
        bg = self._box_graph
        if len(todo) == 1:
            r = bg.find(todo[0])
            boxes: tuple[Box, ...] = (r,)
            pts_r = bg.pts.get(r)
            if not pts_r:
                if not has_widen and not backing:
                    res = vals
                else:
                    out = ({t for t in vals if not (type(t) is Box and t.widen)}
                           if has_widen else set(vals))
                    if backing:
                        out.update(backing)
                    res = frozenset(out)
            elif len(vals) == 1 and not backing:
                if has_widen or todo[0] in pts_r:
                    res = bg.frozen_of(r)
                else:
                    res = bg.frozen_of(r) | vals
            else:
                out = ({t for t in vals if not (type(t) is Box and t.widen)}
                       if has_widen else set(vals))
                if backing:
                    out.update(backing)
                out.update(pts_r)
                res = frozenset(out)
        else:
            seen_reps: dict[Box, None] = {}
            parent = bg.parent
            if not parent:
                for b in todo:
                    seen_reps[b] = None
            else:
                find = bg.find
                for b in todo:
                    seen_reps[find(b) if b in parent else b] = None
            boxes = tuple(seen_reps)
            pts_map = bg.pts
            any_pts = False
            for r in boxes:
                if r in pts_map:
                    any_pts = True
                    break
            if not any_pts and not has_widen and not backing:
                res = vals
            else:
                out = ({t for t in vals if not (type(t) is Box and t.widen)}
                       if has_widen else set(vals))
                if backing:
                    out.update(backing)
                for r in boxes:
                    p = pts_map.get(r)
                    if p:
                        out.update(p)
                res = frozenset(out)
        d = self.deps
        if d is not None:
            for b in boxes:
                d.read_heap(b)
            d.seen_deref.add(vals)
        self._deref_cache[vals] = (res, boxes, has_inst, hier_classes)
        by_box = self._deref_by_box
        for b in boxes:
            s = by_box.get(b)
            if s is None:
                by_box[b] = {vals}
            else:
                s.add(vals)
        if has_inst:
            if hier_classes:
                by_hier = self._deref_by_hier
                for c in hier_classes:
                    s = by_hier.get(c)
                    if s is None:
                        by_hier[c] = {vals}
                    else:
                        s.add(vals)
            else:
                self._deref_has_inst.add(vals)
        return res

    def dict_keys(self, vals: Vals) -> Vals:
        """Return the keys stored into the dicts in `vals`, as iterating them yields.

        The dicts are its dict boxes and those its instances of dict subclasses stand for
        (`backing_boxes`). Their contents are not looked into: a dict held by a list is an
        element of the list, and iterating the list yields the dict itself. Each keys box looked
        at is recorded as read.
        """
        out = ValAcc()
        d = self.deps
        subclasses = bool(self.builtin_bases) or d is not None
        for t in vals:
            if isinstance(t, Box):
                if t.kind != "dict":
                    continue
                kb = keys_box(t)
            elif (subclasses and isinstance(t, Instance) and t.alloc is not None
                  and "dict" in self.container_kinds(t.cls)):
                kb = Box("dict:keys", t.alloc)  # keys_box of its backing dict box
            else:
                continue
            if d is not None:
                d.read_heap(kb)
            out.add(self.heap_val(kb))
        return out.finish()

    def elements(self, vals: Vals) -> Vals:
        """Return what iterating `vals` may yield: `deref(vals)` and its dicts' keys, dereferenced.

        A collapsed container stands for its elements, but a dict's elements are its keys,
        which only this adds (`dict_keys`).
        """
        out = self.deref(vals)
        keys = self.dict_keys(vals)
        return out | self.deref(keys) if keys else out

    def add_dict_keys(self, recv: Vals, keys: Vals) -> None:
        """Join `keys` into the keys of every dict `Box` in `recv` (`keys_box`).

        A defaultdict's hook (`stubs.DEFAULTDICT_HOOK`) is left out of `keys`. It stands only
        for a defaultdict, which is unhashable, and the collapse puts it in values such as
        `sorted(d)`, whose elements would then yield it and call its factory. Unlike `add_heap`,
        this keeps the `deref` cache, which never reads a keys box.
        """
        if any(isinstance(t, Builtin) and t.name == DEFAULTDICT_HOOK for t in keys):
            keys = frozenset(t for t in keys
                             if not (isinstance(t, Builtin) and t.name == DEFAULTDICT_HOOK))
        if keys:
            for t in recv:
                if isinstance(t, Box) and t.kind == "dict":
                    kb = keys_box(t)
                    if self._heap_acc.join(self.heap, kb, keys):
                        self.grew(("heap", kb))

    def backing_boxes(self, vals: Vals) -> list[Box]:
        """Return the container boxes that the instances in `vals` stand for.

        An instance of a class with builtin container bases (`container_kinds`) stands for one
        `Box` of each kind, allocated where the instance was; one with no known allocation site
        stands for none. Reads the hierarchy for those classes.
        """
        if not self.builtin_bases:
            d = self.deps
            if d is not None and any(isinstance(t, Instance) and t.alloc is not None for t in vals):
                d.read_builtin_bases()
            return []
        return [Box(k, t.alloc) for t in vals if isinstance(t, Instance) and t.alloc is not None
                for k in self.container_kinds(t.cls)]

    def add_bases(self, cls: ClassId, slots: Sequence[Sequence[ClassId | None]]) -> None:
        """Join the alternatives of each base slot of `cls` into those known; clear the MRO cache.

        slots  per base expression, in order, the classes it may evaluate to; None stands for a
               value that is no user class (`object`, say), so the slot may add no base
        """
        old = self.bases.get(cls, ())
        merged = [list(s) for s in old] + [[] for _ in range(len(slots) - len(old))]
        for alts, slot in zip(merged, slots):
            for b in slot:
                if b != cls and b not in alts:
                    alts.append(b)
        tup = tuple(tuple(alts) for alts in merged)
        if tup != old:
            self.bases[cls] = tup
            self._mro_cache.clear()
            self._kinds_cache.clear()
            if self.deps is not None and self.deps.seen_mro:
                self.deps.seen_mro.clear()
            self._evict_deref_hier(cls)
            if self.dispatch is not None:
                self.dispatch.invalidate_hier(cls)
            self.grew(("hierarchy", cls))

    def add_builtin_bases(self, cls: ClassId, kinds: Iterable[str]) -> None:
        """Record that `cls` has builtin container bases, by the `Box` kinds their instances hold.

        Clears the caches that depend on the hierarchy, since instances of `cls` and of its
        subclasses now stand for containers (`backing_boxes`).
        """
        own = self.builtin_bases.get(cls)
        new = set(kinds) if own is None else (set(kinds) - own)
        if new:
            was_empty = not self.builtin_bases
            if own is None:
                self.builtin_bases[cls] = new
            else:
                own |= new
            self._kinds_cache.clear()
            if was_empty:
                self._evict_deref_has_inst()
            self._evict_deref_hier(cls)
            if self.dispatch is not None:
                self.dispatch.invalidate_hier(cls)
            if was_empty:
                self.grew(("builtin_bases", None))
            self.grew(("hierarchy", cls))

    def container_kinds(self, cls: ClassId) -> frozenset[str]:
        """Return the `Box` kinds of the builtin containers that `cls` may inherit from.

        These are the `builtin_bases` of every class that may be in its MRO; usually there are
        none. Reads the hierarchy, and is cached until it grows.
        """
        if not self.builtin_bases:
            d = self.deps
            if d is not None:
                d.read_builtin_bases()
            return _NO_NAMES
        m = self._mro(cls)
        kinds = self._kinds_cache.get(cls)
        if kinds is None:
            found: set[str] = set()
            for c in m.merged:
                found |= self.builtin_bases.get(c, _NO_NAMES)
            kinds = self._kinds_cache[cls] = frozenset(found)
        return kinds

    def add_metaclass(self, cls: ClassId, meta: ClassId) -> None:
        """Record `meta` as a metaclass of `cls`; a class is never its own metaclass."""
        if meta == cls:
            return
        group = self.metaclasses.setdefault(cls, set())
        if meta not in group:
            group.add(meta)
            if self.dispatch is not None:
                self.dispatch.invalidate_hier(cls)
            self.grew(("hierarchy", cls))

    def get_metaclasses(self, cls: ClassId) -> frozenset[ClassId]:
        """Return the metaclasses of `cls`: in each MRO, those of the first class that has any."""
        m = self._mro(cls)
        out: set[ClassId] = set()
        for order in m.orders:
            for c in order:
                ms = self.metaclasses.get(c)
                if ms:
                    out |= ms
                    if m.exact:
                        break
        return frozenset(out)

    def _mro(self, cls: ClassId) -> Mro:
        """Return the MROs of `cls` from the bases known so far (cached until the bases grow)."""
        m = self._mro_cache.get(cls)
        if m is None:
            m = self._mro_cache[cls] = compute_mro(cls, self.bases)
        d = self.deps
        if d is not None:
            d.read_mro(cls, m.merged)
        return m

    def mro(self, cls: ClassId) -> tuple[ClassId, ...]:
        """Return every class that may be in the MRO of `cls`, `cls` first, each once.

        This is the C3 linearisation, unless a base expression may be one of several classes:
        then it merges the MROs of `mros`. It suits membership tests.
        """
        return self._mro(cls).merged

    def mro_exact(self, cls: ClassId) -> bool:
        """Return False if `cls` would have more than `mro.MAX_ORDERS` MROs.

        `mros` then gives the merged order, in which a class does not hide the classes after it.
        """
        return self._mro(cls).exact

    def mros(self, cls: ClassId) -> tuple[tuple[ClassId, ...], ...]:
        """Return the C3 MROs that `cls` may have, one per choice among alternative bases.

        An ordinary class has one. When there would be more than `mro.MAX_ORDERS`, this is the
        merged order of `mro`.
        """
        return self._mro(cls).orders

    def lookup_class_attr(self, cls: ClassId, name: str, *, after: ClassId | None = None) -> Vals:
        """Return the values that attribute `name` of class `cls` may have, or `EMPTY`.

        Along each MRO, the classes that define `name` are joined up to the first that binds
        it on every path through its body (`ClassInfo.must_attrs`), which hides the others.
        The results of all MROs are joined. Each `(class, name)` looked at is recorded as read.

        after  search each MRO after this class, as `super()` does; an MRO without it gives
               `EMPTY`
        """
        m = self._mro(cls)
        single = m.single
        if single is not None and after is None:  # the common case, inlined
            d = self.deps
            found: Vals | None = None
            acc: set[Token] | None = None
            for c in single:
                if d is not None:
                    d.read_class_attr(c, name)
                attrs = self.class_attrs.get(c)
                if attrs is not None and name in attrs:
                    if self._class_acc.dirty:
                        self._class_acc.flush_name(self.class_attrs, c, name)
                    v = attrs[name]
                    if acc is not None:
                        acc.update(v)
                    elif found is None:
                        found = v
                    elif v and v is not found:
                        acc = set(found)
                        acc.update(v)
                    if name in self.class_must.get(c, _NO_NAMES):
                        return frozenset(acc) if acc is not None else (EMPTY if found is None else found)
            return frozenset(acc) if acc is not None else (EMPTY if found is None else found)
        out = ValAcc()
        for order in m.orders:
            if after is not None:
                if after not in order:
                    continue
                if m.exact:
                    order = order[order.index(after) + 1:]
                else:  # in the merged order, any other class but `cls` may come after it
                    order = tuple(c for c in order if c != after and c != cls)
            out.add(self._lookup_in(order, name, m.exact))
        return out.finish()

    def _lookup_in(self, order: tuple[ClassId, ...], name: str, hide: bool) -> Vals:
        """Return the values of `name` on the classes of `order`, up to one that surely binds it.

        hide  stop at a class that binds `name` on every path; False joins every class
        """
        d = self.deps
        out = ValAcc()
        for c in order:
            if d is not None:
                d.read_class_attr(c, name)
            attrs = self.class_attrs.get(c)
            if attrs is None or name not in attrs:
                continue
            self._class_acc.flush_name(self.class_attrs, c, name)
            out.add(attrs[name])
            if hide and name in self.class_must.get(c, _NO_NAMES):
                break
        return out.finish()

    def surely_has_class_attr(self, cls: ClassId, name: str) -> bool:
        """Return True if every lookup of `name` on `cls` finds it on a class.

        That is the case when each MRO has a class that binds `name` on every path through its
        body. Every `(class, name)` looked at, up to that one, is recorded as read.
        """
        m = self._mro(cls)
        d = self.deps
        for order in m.orders if m.exact else ((cls,),):
            for c in order:
                if d is not None:
                    d.read_class_attr(c, name)
                if name in self.class_must.get(c, _NO_NAMES):
                    break
            else:
                return False
        return True

    def class_attr_items(self, cls: ClassId) -> list[tuple[str, Vals]]:
        """Return the attributes defined on class `cls` itself, in definition order."""
        self._class_acc.flush_key(self.class_attrs, cls)
        items = list(self.class_attrs.get(cls, _EMPTY_ENV).items())
        d = self.deps
        if d is not None:
            d.read_class(cls)
            for name, _ in items:
                d.read_class_attr(cls, name)
        return items

    def has_own_class_attr(self, cls: ClassId, name: str) -> bool:
        """Return True if class `cls` itself may define attribute `name`."""
        d = self.deps
        if d is not None:
            d.read_class_attr(cls, name)
        return name in self.class_attrs.get(cls, {})

    def surely_has_own_class_attr(self, cls: ClassId, name: str) -> bool:
        """Return True if class `cls` itself binds `name` on every path through its body."""
        d = self.deps
        if d is not None:
            d.read_class_attr(cls, name)
        return name in self.class_must.get(cls, _NO_NAMES)

    def register(self, node: Node) -> None:
        """Add `node` to the nodes to analyse, if it is new, and set `changed`.

        A new node is `fresh` until its first analysis. While the worklist solver runs, it is
        also queued.
        """
        group = self.by_func.setdefault(node.func, set())
        if node not in group:
            group.add(node)
            self.order.append(node)
            self.fresh.add(node)
            self.grew(("contexts", node.func))
            if self.deps is not None:
                self.deps.registered.append(node)

    def resolve(self, func: FuncId, params: ParamState, parent: Node | None) -> Node:
        """Return the node entered by calling `func` with entry state `params` and closure `parent`.

        A new context is registered while `func` has fewer than `max_ctx` of them. After that,
        every new context is widened: the call goes to the single `func[*]` node, whose context is
        `Ctx(merged=True)`, and `params` are joined into its entry state in `entry`.
        """
        node = Node(func, Ctx(params, parent))
        group = self.by_func.setdefault(func, set())
        if node in group:
            return node
        if len(group) < self.max_ctx:
            self.register(node)
            return node
        merged = self._merged.get(func)
        if merged is None:
            merged = Node(func, Ctx((), None, True))  # too many contexts: widen
            self._merged[func] = merged
            self.register(merged)
        grown = False
        for name, toks in params:
            if self._entry_acc.join(self.entry, merged, name, toks):
                grown = True
        if grown:
            self.grew(("entry", merged))
        return merged

    def union_env(self, func: FuncId, name: str) -> Vals:
        """Return the union of local `name`'s summary over every context of `func`."""
        d = self.deps
        if d is not None:
            d.read_contexts(func)
            d.read_func_env(func, name)
        out = ValAcc()
        for n in self.by_func.get(func, ()):
            out.add(self.env_val(n, name))
        return out.finish()


def join_envs(envs: Iterable[Env]) -> Env:
    """Return the pointwise union of environments, the join where control-flow paths meet."""
    out: Env = {}
    acc: dict[str, set[Token]] | None = None
    for env in envs:
        for k, v in env.items():
            if acc is not None and k in acc:
                if v:
                    acc[k].update(v)
                continue
            old = out.get(k)
            if old is None:
                out[k] = v
            elif v and v is not old:
                if acc is None:
                    acc = {}
                s = set(old)
                s.update(v)
                acc[k] = s
    if acc is not None:
        for k, s in acc.items():
            out[k] = frozenset(s)
    return out


def mk_closure(func: FuncId, node: Node | None) -> Closure:
    """Return the closure token for `func` defined while `node` was running.

    The parent is dropped (set to None) when `node` is None, or when the closure would nest
    contexts deeper than `MAX_DEPTH`; its free variables are then read from every context of
    the enclosing function.
    """
    if node is None:
        return Closure(func, None)
    depth = 1 + max((t.depth for _, ts in node.ctx.params for t in ts), default=0)
    if depth > MAX_DEPTH:
        return Closure(func, None)
    return Closure(func, node, depth)
