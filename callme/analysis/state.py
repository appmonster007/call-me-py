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
    Vals,
    keys_box,
)
from ..stubs import DEFAULTDICT_HOOK
from .deps import DepKey, Deps
from .mro import Mro, Slot, compute_mro

Env = dict[str, Vals]
Writes = dict[FuncId, Env]  # owner function -> {name: values written by a node / its callees}
_NO_NAMES: frozenset[str] = frozenset()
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
    _deref_cache: dict[Vals, tuple[Vals, tuple[Box, ...], bool]]  # result, boxes, hierarchy read
    changed: bool
    deps: Deps | None  # dependency tracking, while the worklist solver runs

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
        self.changed = False
        self.deps = None

    def copy(self) -> State:
        """Return an independent copy: tables are copied, the immutable values are shared."""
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
        return new

    def same_result(self, other: State) -> bool:
        """Return True if both states hold the same results, ignoring node order and `changed`."""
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
            cur = d.current
            if cur is not None:
                readers = d.readers.get(key)
                if readers is None:
                    d.readers[key] = {cur: None}
                else:
                    readers[cur] = None

    def grew(self, key: DepKey) -> None:
        """Record that `key` grew: set `changed`, and mark its current readers stale."""
        self.changed = True
        d = self.deps
        if d is not None:
            readers = d.readers.get(key)
            if readers:
                d.stale.update(readers)

    def add_defaults(self, tok: Closure, env: Env) -> None:
        """Join `env`, default values by parameter name, into those of closure `tok`.

        A def or lambda records the values its default expressions had when it ran; calls that
        leave the parameter open bind them (`Interp.bind_args`). Closures whose parent was
        widened away share one token, so their defaults are joined.
        """
        own = self.defaults.setdefault(tok, {})
        grown = False
        for name, vals in env.items():
            old = own.get(name, EMPTY)
            if not vals <= old:
                own[name] = old | vals
                grown = True
        if grown:
            self.grew(("defaults", tok))

    def add_class_attr(self, cls: ClassId, name: str, vals: Vals, must: bool = False) -> None:
        """Join `vals` into attribute `name` of class `cls`, setting `changed` if it grew.

        must  the class body binds `name` on every path through it, or a decorator always
              sets it, so it hides the attribute of the same name on the bases
        """
        attrs = self.class_attrs.setdefault(cls, {})
        grown = False
        if name not in attrs:
            attrs[name] = vals
            grown = True
        elif not vals <= attrs[name]:
            attrs[name] = attrs[name] | vals
            grown = True
        if must:
            names = self.class_must.setdefault(cls, set())
            if name not in names:
                names.add(name)
                grown = True
        if grown:
            self.grew(("class", cls))

    def add_inst_attr(self, inst: Instance, name: str, vals: Vals) -> None:
        """Join `vals` into attribute `name` of instance `inst`, setting `changed` if it grew."""
        attrs = self.inst_attrs.setdefault(inst, {})
        if name not in attrs:
            attrs[name] = vals
            self.grew(("inst", inst))
        elif not vals <= attrs[name]:
            attrs[name] = attrs[name] | vals
            self.grew(("inst", inst))

    def inst_attr(self, inst: Instance, name: str) -> Vals:
        """Return what has been stored into attribute `name` of instance `inst` itself."""
        self.read(("inst", inst))
        return self.inst_attrs.get(inst, {}).get(name, EMPTY)

    def add_heap(self, box: Box, vals: Vals) -> None:
        """Join `vals` into what is stored in container `box`, setting `changed` if it grew."""
        old = self.heap.get(box, EMPTY)
        if not vals <= old:
            self.heap[box] = old | vals
            self._deref_cache.clear()
            self.grew(("heap", box))

    def add_extern(self, func: FuncId, name: str, vals: Vals) -> None:
        """Join `vals` into the writes to variable `name` of `func` made from other scopes.

        These are `global` and `nonlocal` writes, and attribute writes to a module object,
        which `func`, a module body, then holds as a global.
        """
        env = self.extern.setdefault(func, {})
        old = env.get(name, EMPTY)
        if not vals <= old:
            env[name] = old | vals
            self.grew(("extern", func))

    def add_write(self, node: Node, func: FuncId, name: str, vals: Vals) -> None:
        """Join `vals` into the side-effect writes of `node` to `(func, name)`.

        Records `global`, `nonlocal` and module-attribute writes performed directly by `node`
        or transitively by its callees, so callers in flow mode can apply them at call sites.
        """
        if not vals:
            return
        env = self.writes.setdefault(node, {}).setdefault(func, {})
        old = env.get(name, EMPTY)
        if not vals <= old:
            env[name] = old | vals
            self.grew(("writes", node))

    def deref(self, vals: Vals) -> Vals:
        """Return `vals` plus everything stored into the containers it holds, transitively.

        Containers found among the stored values are read too, so a list of lists yields the
        elements of both. An instance of a container subclass adds the boxes it stands for
        (`backing_boxes`) and their contents. Internal widening boxes (`is_widen_kind`) are
        expanded and stripped from the result so they do not leak into user values or
        contexts. Every box looked at is recorded as read, even while the heap is still empty.
        Results are memoised until the heap or the hierarchy next grows.
        """
        if not vals:
            return EMPTY
        cached = self._deref_cache.get(vals)
        if cached is not None:
            res, boxes, hier = cached
            if self.deps is not None:
                if hier:
                    self.read(("hierarchy", None))
                for b in boxes:
                    self.read(("heap", b))
            return res
        todo = [t for t in vals if isinstance(t, Box)]
        backing: list[Box] = []
        hier = False
        if self.builtin_bases or self.deps is not None:
            hier = any(isinstance(t, Instance) for t in vals)
            if hier:
                backing = self.backing_boxes(vals)
                todo += backing
        if not todo:
            return vals
        has_widen = any(t.widen for t in todo)
        if not self.heap and self.deps is None and not has_widen and not backing:
            return vals
        out = ({t for t in vals if not (isinstance(t, Box) and t.widen)}
               if has_widen else set(vals))
        out.update(backing)
        seen: set[Box] = set()
        while todo:
            box = todo.pop()
            if box in seen:
                continue
            seen.add(box)
            stored = self.heap.get(box)
            if not stored:
                continue
            stored_has_widen = False
            for t in stored:
                if isinstance(t, Box):
                    if t not in seen:
                        todo.append(t)
                    if t.widen:
                        stored_has_widen = True
            if stored_has_widen:
                out.update(t for t in stored if not (isinstance(t, Box) and t.widen))
            else:
                out.update(stored)
        res = frozenset(out)
        boxes = tuple(seen)
        if self.deps is not None:
            for b in boxes:
                self.read(("heap", b))
        elif not hier and not self.builtin_bases:
            # keep the cache sound if the worklist solver runs later on this state
            hier = any(isinstance(t, Instance) for t in vals)
        self._deref_cache[vals] = (res, boxes, hier)
        return res

    def dict_keys(self, vals: Vals) -> Vals:
        """Return the keys stored into the dicts in `vals`, as iterating them yields.

        The dicts are its dict boxes and those its instances of dict subclasses stand for
        (`backing_boxes`). Their contents are not looked into: a dict held by a list is an
        element of the list, and iterating the list yields the dict itself. Each keys box looked
        at is recorded as read.
        """
        out = EMPTY
        subclasses = bool(self.builtin_bases) or self.deps is not None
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
            self.read(("heap", kb))
            out |= self.heap.get(kb, EMPTY)
        return out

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
                    old = self.heap.get(kb, EMPTY)
                    if not keys <= old:
                        self.heap[kb] = old | keys
                        self.grew(("heap", kb))

    def backing_boxes(self, vals: Vals) -> list[Box]:
        """Return the container boxes that the instances in `vals` stand for.

        An instance of a class with builtin container bases (`container_kinds`) stands for one
        `Box` of each kind, allocated where the instance was; one with no known allocation site
        stands for none. Reads the hierarchy.
        """
        self.read(("hierarchy", None))
        if not self.builtin_bases:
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
            if self.builtin_bases:
                self._deref_cache.clear()
            self.grew(("hierarchy", None))

    def add_builtin_bases(self, cls: ClassId, kinds: Iterable[str]) -> None:
        """Record that `cls` has builtin container bases, by the `Box` kinds their instances hold.

        Clears the caches that depend on the hierarchy, since instances of `cls` and of its
        subclasses now stand for containers (`backing_boxes`).
        """
        own = self.builtin_bases.setdefault(cls, set())
        new = set(kinds) - own
        if new:
            own |= new
            self._kinds_cache.clear()
            self._deref_cache.clear()
            self.grew(("hierarchy", None))

    def container_kinds(self, cls: ClassId) -> frozenset[str]:
        """Return the `Box` kinds of the builtin containers that `cls` may inherit from.

        These are the `builtin_bases` of every class that may be in its MRO; usually there are
        none. Reads the hierarchy, and is cached until it grows.
        """
        self.read(("hierarchy", None))
        kinds = self._kinds_cache.get(cls)
        if kinds is None:
            found: set[str] = set()
            if self.builtin_bases:
                for c in self._mro(cls).merged:
                    found |= self.builtin_bases.get(c, set())
            kinds = self._kinds_cache[cls] = frozenset(found)
        return kinds

    def add_metaclass(self, cls: ClassId, meta: ClassId) -> None:
        """Record `meta` as a metaclass of `cls`; a class is never its own metaclass."""
        if meta == cls:
            return
        group = self.metaclasses.setdefault(cls, set())
        if meta not in group:
            group.add(meta)
            self.grew(("hierarchy", None))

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
        self.read(("hierarchy", None))
        m = self._mro_cache.get(cls)
        if m is None:
            m = self._mro_cache[cls] = compute_mro(cls, self.bases)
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
        The results of all MROs are joined. Each class looked at is recorded as read.

        after  search each MRO after this class, as `super()` does; an MRO without it gives
               `EMPTY`
        """
        m = self._mro_cache.get(cls)
        if m is None:
            m = self._mro(cls)
        elif self.deps is not None:
            self.read(("hierarchy", None))
        single = m.single
        if single is not None and after is None:  # the common case, inlined
            tracking = self.deps is not None
            found: Vals | None = None
            for c in single:
                if tracking:
                    self.read(("class", c))
                attrs = self.class_attrs.get(c)
                if attrs is not None and name in attrs:
                    v = attrs[name]
                    if name in self.class_must.get(c, _NO_NAMES):
                        return v if found is None else found | v
                    found = v if found is None else found | v
            return EMPTY if found is None else found
        out = EMPTY
        for order in m.orders:
            if after is not None:
                if after not in order:
                    continue
                if m.exact:
                    order = order[order.index(after) + 1:]
                else:  # in the merged order, any other class but `cls` may come after it
                    order = tuple(c for c in order if c != after and c != cls)
            out |= self._lookup_in(order, name, m.exact)
        return out

    def _lookup_in(self, order: tuple[ClassId, ...], name: str, hide: bool) -> Vals:
        """Return the values of `name` on the classes of `order`, up to one that surely binds it.

        hide  stop at a class that binds `name` on every path; False joins every class
        """
        tracking = self.deps is not None
        out: Vals | None = None
        for c in order:
            if tracking:
                self.read(("class", c))
            attrs = self.class_attrs.get(c)
            if attrs is None:
                continue
            v = attrs.get(name)
            if v is None:
                continue
            out = v if out is None else out | v
            if hide and name in self.class_must.get(c, _NO_NAMES):
                break
        return EMPTY if out is None else out

    def surely_has_class_attr(self, cls: ClassId, name: str) -> bool:
        """Return True if every lookup of `name` on `cls` finds it on a class.

        That is the case when each MRO has a class that binds `name` on every path through its
        body. Every class looked at, up to that one, is recorded as read.
        """
        m = self._mro(cls)
        tracking = self.deps is not None
        for order in m.orders if m.exact else ((cls,),):
            for c in order:
                if tracking:
                    self.read(("class", c))
                if name in self.class_must.get(c, _NO_NAMES):
                    break
            else:
                return False
        return True

    def class_attr_items(self, cls: ClassId) -> list[tuple[str, Vals]]:
        """Return the attributes defined on class `cls` itself, in definition order."""
        self.read(("class", cls))
        return list(self.class_attrs.get(cls, {}).items())

    def has_own_class_attr(self, cls: ClassId, name: str) -> bool:
        """Return True if class `cls` itself may define attribute `name`."""
        self.read(("class", cls))
        return name in self.class_attrs.get(cls, {})

    def surely_has_own_class_attr(self, cls: ClassId, name: str) -> bool:
        """Return True if class `cls` itself binds `name` on every path through its body."""
        self.read(("class", cls))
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
        merged = Node(func, Ctx((), None, True))  # too many contexts: widen
        self.register(merged)
        old = self.entry.get(merged, {})
        new = dict(old)
        for name, toks in params:
            new[name] = new.get(name, EMPTY) | toks
        if new != old:
            self.entry[merged] = new
            self.grew(("entry", merged))
        return merged

    def union_env(self, func: FuncId, name: str) -> Vals:
        """Return the union of local `name`'s summary over every context of `func`."""
        self.read(("contexts", func))
        self.read(("func_env", func))
        out = EMPTY
        for n in self.by_func.get(func, ()):
            out |= self.envs.get(n, {}).get(name, EMPTY)
        return out


def join_envs(envs: Iterable[Env]) -> Env:
    """Return the pointwise union of environments, the join where control-flow paths meet."""
    out: Env = {}
    for env in envs:
        for k, v in env.items():
            out[k] = out.get(k, EMPTY) | v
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
