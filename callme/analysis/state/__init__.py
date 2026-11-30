"""The global solver state: every table the analysis fills, and the joins that grow them.

`State` holds contexts, environments, return values, call edges, the default values of
closures, the class and instance attribute tables, the heap and the writes to other scopes.
An instance of a class with a builtin container base, such as `class L(list)`, stands for a
container `Box` of that kind allocated with it (`State.container_kinds`).
While the worklist solver runs, it also records which parts of itself each node reads
(`State.read`) and which grew (`State.grew`). `mk_closure` makes the closure token for a `def`
or `lambda`, widening its parent past `MAX_DEPTH` nested contexts.

`State` is a chain of classes, each subclassing the one below: `base` (`StateBase`, the
fields) → `tables` → `classes` → `heap` → `State`, defined here, which adds the contexts.
`deref` memoises its results in a `DerefMemo` (`memo`).
"""
from __future__ import annotations

from collections.abc import Iterable
from typing import final

from ...model import Closure, Ctx, FuncId, Node, ParamState, Token, ValAcc, Vals
from ..staging import Env, Writes
from .heap import HeapLayer

__all__ = ["MAX_DEPTH", "Env", "State", "Writes", "join_envs", "mk_closure"]

MAX_DEPTH = 3  # nesting of captured contexts before widening to "unknown parent"


@final
class State(HeapLayer):
    """Global analysis state: contexts, environments, return values, call edges and object tables.

    One `State` holds the result of the whole fixpoint. Every table only grows, because each
    write is a join, and `changed` records whether anything grew since it was last reset.
    `solver.step` resets it once per round. `deps` is set only while the worklist solver runs;
    it is not copied, saved or compared. `fresh` is copied but neither saved nor compared.
    """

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
