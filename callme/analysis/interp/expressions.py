"""Layer 5 of the interpreter, `ExprLayer`: expressions."""
from __future__ import annotations

import ast
from collections.abc import Callable, Iterable, Mapping, Sequence
from typing import ClassVar, Final, override

from ...frontend import CompNode
from ...model import EMPTY, Closure, FuncId, ValAcc, Vals, join_vals
from ...stubs import MUTATOR_KINDS, boxes_of, holds_box
from ..state import Env, join_envs, mk_closure
from .attributes import AttributeLayer


class ExprLayer(AttributeLayer):
    """Layer 5: expressions. `eval` dispatches to `e_<Expr>`; names, lambdas,
    calls, literals and containers, conditional and boolean expressions, `await`, `yield` and
    comprehensions.
    """

    # fields of BaseLayer that this layer assigns
    _weak_depth: int
    _expr_dispatch: ClassVar[dict[type[ast.AST], Callable[..., Vals]]] = {}
    _discard_dispatch: ClassVar[dict[type[ast.AST], Callable[..., None]]] = {}

    @override
    def eval(self, e: ast.expr | None) -> Vals:
        """Evaluate expression `e` by dispatching to `e_<ExprType>`; `None` gives `EMPTY`."""
        if e is None:
            return EMPTY
        fn = self._expr_dispatch.get(type(e))
        return fn(self, e) if fn is not None else self.generic(e)

    def eval_discard(self, e: ast.expr | None) -> None:
        """Evaluate expression `e` for its calls and side effects, discarding its result.

        Dispatches through `d_<ExprType>` when a discard-specific handler exists (skipping
        closure return reads on calls and skipping bare constants/names), and falls back to
        `eval` otherwise.
        """
        if e is None:
            return
        fn = self._discard_dispatch.get(type(e))
        if fn is not None:
            fn(self, e)
        else:
            self.eval(e)

    def d_Constant(self, _e: ast.Constant | ast.Name) -> None:
        """Discard a literal constant or bare variable name without registering read deps."""

    d_Name: Final = d_Constant

    def d_Call(self, e: ast.Call) -> None:
        """Evaluate call `e` for side effects and edges, discarding its return value."""
        self._eval_call(e, need_value=False)

    def d_BoolOp(self, e: ast.BoolOp) -> None:
        """Evaluate boolean operation `e` for side effects, discarding every operand's value."""
        if e.values:
            self.eval_discard(e.values[0])
            if len(e.values) > 1:
                self._weak_depth += 1
                try:
                    for v in e.values[1:]:
                        self.eval_discard(v)
                finally:
                    self._weak_depth -= 1

    def d_IfExp(self, e: ast.IfExp) -> None:
        """Evaluate conditional expression `e` for side effects, discarding both branches."""
        self.eval_discard(e.test)
        self._weak_depth += 1
        try:
            self.eval_discard(e.body)
            self.eval_discard(e.orelse)
        finally:
            self._weak_depth -= 1

    def d_JoinedStr(self, e: ast.JoinedStr) -> None:
        """Evaluate an f-string for its formatting calls, discarding the result."""
        for v in e.values:
            self.eval_discard(v)

    def d_Slice(self, e: ast.Slice) -> None:
        """Evaluate a slice's bounds and step for side effects, discarding the result."""
        self.eval_discard(e.lower)
        self.eval_discard(e.upper)
        self.eval_discard(e.step)

    def e_Constant(self, _e: ast.Constant) -> Vals:
        """Return `EMPTY` for a literal constant without walking its fields."""
        return EMPTY

    def e_JoinedStr(self, e: ast.JoinedStr) -> Vals:
        """Evaluate the parts of an f-string for their formatting calls, returning `EMPTY`."""
        for v in e.values:
            self.eval_discard(v)
        return EMPTY

    def e_Slice(self, e: ast.Slice) -> Vals:
        """Evaluate the bounds and step of a slice for their calls, returning `EMPTY`."""
        self.eval_discard(e.lower)
        self.eval_discard(e.upper)
        self.eval_discard(e.step)
        return EMPTY

    def generic(self, e: ast.expr) -> Vals:
        """Evaluate the subexpressions of `e` for their calls, and return `EMPTY`."""
        for c in ast.iter_child_nodes(e):
            if isinstance(c, ast.expr):
                self.eval(c)
        return EMPTY

    def e_Name(self, e: ast.Name) -> Vals:
        """Return the value of a variable that is read; a store or delete target gives `EMPTY`."""
        return self.lookup(e.id) if isinstance(e.ctx, ast.Load) else EMPTY

    def closure_with_defaults(self, fid: FuncId) -> Closure:
        """Evaluate the default values of function `fid`, record them, and return its closure.

        They are evaluated in source order, positional ones first, in the scope that runs the
        def or lambda (its class body, comprehension and flow state included), and joined into
        `State.defaults` under the closure made here, where `bind_args` reads them. In
        flow-insensitive mode the body re-runs until its environment is stable, so they are kept
        in `pending_defaults` until then (`analyze`): the values of the earlier runs are partial.
        """
        found: Env = {}
        for name, d in self.prog.funcs[fid].sig.defaults:
            vals = self.eval(d)
            if vals:
                found[name] = vals
        tok = mk_closure(fid, self.node)
        if not found:
            return tok
        if self.flow:
            self.state.add_defaults(tok, found)
            return tok
        acc = self.pending_defaults.setdefault(tok, {})
        for name, vals in found.items():
            old = acc.get(name)
            acc[name] = vals if old is None else join_vals(old, vals)
        return tok

    def e_Lambda(self, e: ast.Lambda) -> Vals:
        """Return a lambda's closure token, after recording its default values."""
        return frozenset([self.closure_with_defaults(self.prog.by_node[id(e)])])

    def e_Call(self, e: ast.Call) -> Vals:
        """Evaluate a call: the callee, then the arguments, then the call itself through `apply`."""
        return self._eval_call(e, need_value=True)

    def _eval_call(self, e: ast.Call, *, need_value: bool) -> Vals:
        """Evaluate call `e`, optionally discarding its return value (`need_value=False`).

        For a method call `recv.m(...)` the receiver is evaluated once. If the receiver holds a
        container of a kind that has `m` (`MUTATOR_KINDS`), or `m` resolves to nothing, the call
        may be a container method such as `xs.append(f)`, and `_mutate_container` records what
        it stores. An instance of a container subclass counts as its boxes, unless a user class
        defines `m` (`container_boxes`). A call through a name that holds only its
        own defs (`holds_its_def`) is exact, so it may strongly kill what the callee must write.
        """
        recv: Vals | None = None  # receiver of a method call, evaluated once
        exact = False
        if isinstance(e.func, ast.Attribute):
            recv = self.eval(e.func.value)
            callee = self.attribute(recv, e.func)
        else:
            callee = self.eval(e.func)
            exact = isinstance(e.func, ast.Name) and self.holds_its_def(e.func.id)
        pos: list[Vals] = []
        star_acc: ValAcc | None = None  # None = no `*` at the call
        kws: dict[str, Vals] = {}
        kwstar_acc: ValAcc | None = None  # None = no `**` at the call
        for a in e.args:
            if isinstance(a, ast.Starred):
                if star_acc is None:
                    star_acc = ValAcc()
                star_acc.add(self.state.elements(self.eval(a.value)))
            elif star_acc is not None:
                star_acc.add(self.eval(a))
            else:
                pos.append(self.eval(a))
        for k in e.keywords:
            v = self.eval(k.value)
            if k.arg is None:
                if kwstar_acc is None:
                    kwstar_acc = ValAcc()
                kwstar_acc.add(self.state.deref(v))
            else:
                old = kws.get(k.arg)
                kws[k.arg] = v if old is None else join_vals(old, v)
        star = None if star_acc is None else star_acc.finish()
        kwstar = None if kwstar_acc is None else kwstar_acc.finish()
        out = self.apply(callee, pos, star, kws, kwstar, self.site(e),
                         exact=exact, need_value=need_value)
        if recv is not None and isinstance(e.func, ast.Attribute):
            kinds = MUTATOR_KINDS.get(e.func.attr, ())
            if kinds:  # an instance of a container subclass stands for its boxes
                recv = join_vals(recv, self.container_boxes(recv, e.func.attr))
            if not callee or holds_box(recv, kinds):
                mut = self._mutate_container(
                    e.func.value, recv, e.func.attr, pos, star, kws, kwstar,
                    need_value=need_value)
                if need_value:
                    out = join_vals(out, mut)
        return out if need_value else EMPTY

    def _mutate_container(self, target: ast.expr, recv: Vals, method: str, pos: Sequence[Vals],
                          star: Vals | None, kws: Mapping[str, Vals],
                          kwstar: Vals | None, *, need_value: bool = True) -> Vals:
        """Record the values a container method stores into `recv`, and return the call's result.

        Handles `append`, `add`, `extend`, `insert`, `setdefault` and `update`; the stored
        values are joined into the containers with `store`, and a dict's new keys into its keys
        (`State.add_dict_keys`): those of a mapping, or the items of pairs, which `update` may
        take. Only `setdefault` returns something: the container's elements plus the default
        (skipped when `need_value` is False). Any other method returns `EMPTY`.

        target  the receiver expression, widened when the container has no `Box`
        """
        d = self.state.deref
        added = EMPTY
        if method in ("append", "appendleft", "add"):
            added = (pos[0] if pos else EMPTY) | (star or EMPTY)
        elif method in ("extend", "extendleft"):  # takes an iterable: its elements
            added = self.state.elements((pos[0] if pos else EMPTY) | (star or EMPTY))
        elif method == "insert":
            added = (pos[1] if len(pos) > 1 else EMPTY) | (star or EMPTY)
        elif method == "setdefault":
            added = ((pos[1] if len(pos) > 1 else EMPTY)
                     | kws.get("default", EMPTY) | (star or EMPTY) | (kwstar or EMPTY))
            self.store(target, recv, added)
            self.state.add_dict_keys(recv, (pos[0] if pos else EMPTY) | (star or EMPTY))
            return (d(recv) | added) if need_value else EMPTY
        elif method in ("update", "symmetric_difference_update"):
            src = (pos[0] if pos else EMPTY) | (star or EMPTY) | (kwstar or EMPTY)
            added_acc = ValAcc(d(src))
            for v in kws.values():
                added_acc.add(v)
            added = added_acc.finish()
            keys = self.state.dict_keys(src)
            self.state.add_dict_keys(recv, join_vals(added, keys))
            if keys:  # a set takes the keys of a dict
                self.store(target, frozenset(boxes_of(recv, "set")), keys, fallback=False)
        else:
            return EMPTY
        self.store(target, recv, added)
        return EMPTY

    def e_IfExp(self, e: ast.IfExp) -> Vals:
        """Evaluate `a if c else b`: the test for its calls, then the union of both branches."""
        self.eval_discard(e.test)
        self._weak_depth += 1
        try:
            return join_vals(self.eval(e.body), self.eval(e.orelse))
        finally:
            self._weak_depth -= 1

    def e_BoolOp(self, e: ast.BoolOp) -> Vals:
        """Evaluate `and` or `or`: the union of all operands, since any may be the result."""
        out = ValAcc(self.eval(e.values[0]) if e.values else EMPTY)
        if len(e.values) > 1:
            self._weak_depth += 1
            try:
                for v in e.values[1:]:
                    out.add(self.eval(v))
            finally:
                self._weak_depth -= 1
        return out.finish()

    def e_NamedExpr(self, e: ast.NamedExpr) -> Vals:
        """Evaluate `target := value`; the binding is weak, since it may sit in a branch."""
        v = self.eval(e.value)
        self.bind(e.target.id, v, weak=True)
        return v

    def _union(self, elts: Iterable[ast.expr]) -> Vals:
        """Return the union of the values of the expressions in `elts`."""
        out = ValAcc()
        for x in elts:
            out.add(self.eval(x))
        return out.finish()

    def e_List(self, e: ast.List) -> Vals:
        """Evaluate a list display: its elements plus a new list `Box`."""
        return self._union(e.elts) | self.new_box("list", e)

    def e_Set(self, e: ast.Set) -> Vals:
        """Evaluate a set display: its elements plus a new set `Box`."""
        return self._union(e.elts) | self.new_box("set", e)

    def e_Tuple(self, e: ast.Tuple) -> Vals:  # immutable: no Box needed
        """Evaluate a tuple display: just its elements, since an immutable tuple needs no `Box`."""
        return self._union(e.elts)

    def e_Dict(self, e: ast.Dict) -> Vals:
        """Evaluate a dict display: its values, the contents of `**other`, and a new `Box`.

        The keys, and those of `**other`, are stored as the box's keys (`State.add_dict_keys`).
        """
        box = self.new_box("dict", e)
        out = ValAcc(box)
        keys = ValAcc()
        for k, v in zip(e.keys, e.values):
            if k is None:  # {**other}
                other = self.eval(v)
                out.add(self.state.deref(other))
                keys.add(self.state.dict_keys(other))
            else:
                keys.add(self.eval(k))
                out.add(self.eval(v))
        self.state.add_dict_keys(box, keys.finish())
        return out.finish()

    def e_Starred(self, e: ast.Starred) -> Vals:  # [*xs]: the elements of xs
        """Evaluate `*xs` in a display: the elements of `xs` (`State.elements`)."""
        return self.state.elements(self.eval(e.value))

    def e_Await(self, e: ast.Await) -> Vals:
        """Evaluate `await x`: call `__await__` if defined, otherwise return `x` itself."""
        v = self.eval(e.value)
        found, out = self.invoke_dunder(v, "__await__", [], self.site(e, "op"))
        return out if found else v

    def e_Yield(self, e: ast.Yield | ast.YieldFrom) -> Vals:
        """Evaluate `yield x` or `yield from xs`: join the yielded values into the return value.

        The function's return value thus stands for what iterating the generator produces. The
        expression itself, the value sent in, is `EMPTY`.
        """
        v = self.eval(e.value)
        self.add_ret(self.state.elements(v) if isinstance(e, ast.YieldFrom) else v)
        return EMPTY

    e_YieldFrom: Final = e_Yield

    def _end_comp(self, frame: dict[str, str]) -> None:
        """Drop the variables of a finished comprehension from `env`, as they have their own scope.

        In flow-insensitive mode, the variables a lambda reads (`FuncInfo.comp_captured`) stay,
        since `env` is then the summary that the lambda reads them from.
        """
        for key in frame.values():
            if self.flow or key not in self.info.comp_captured:
                self.env.pop(key, None)

    def _run_comp(self, e: CompNode, body: Callable[[], Vals]) -> Vals:
        """Run comprehension `e`'s generators and `body`, iterating to a local fixpoint in flow mode.

        The outermost iterable runs once before the loop, in the enclosing scope; then the
        comprehension's variables are bound under their keys (`FuncInfo.comps`), and target
        bindings, `if` filters, inner generators and `body` repeat while the enclosing
        environment grows (e.g. via `:=` or side-effecting calls). At the end the variables
        are dropped (`_end_comp`).
        """
        gens = e.generators
        first_elems = self._iter_expr(gens[0].iter, is_async=bool(gens[0].is_async))
        frame = self.info.comps[(e.lineno, e.col_offset)]
        self.comp_stack.append(frame)
        try:
            if not self.flow:
                self.assign(gens[0].target, first_elems)
                for c in gens[0].ifs:
                    self.eval_discard(c)
                for g in gens[1:]:
                    self.assign(g.target, self._iter_expr(g.iter, is_async=bool(g.is_async)))
                    for c in g.ifs:
                        self.eval_discard(c)
                out = body()
                self._end_comp(frame)
                return out
            out = ValAcc()
            head = dict(self.env)
            while True:
                self.env = dict(head)
                self._weak_depth += 1
                try:
                    self.assign(gens[0].target, first_elems)
                    for c in gens[0].ifs:
                        self.eval_discard(c)
                    for g in gens[1:]:
                        self.assign(g.target, self._iter_expr(g.iter, is_async=bool(g.is_async)))
                        for c in g.ifs:
                            self.eval_discard(c)
                    out.add(body())
                finally:
                    self._weak_depth -= 1
                self._end_comp(frame)
                grown = join_envs([head, self.env])
                if grown == head:
                    break
                head = grown
            self.env = head
            return out.finish()
        finally:
            self.comp_stack.pop()

    def e_GeneratorExp(self, e: ast.ListComp | ast.SetComp | ast.GeneratorExp) -> Vals:
        """Evaluate a generator expression, or a list or set comprehension's body: its elements."""
        return self._run_comp(e, lambda: self.eval(e.elt))

    def e_ListComp(self, e: ast.ListComp) -> Vals:
        """Evaluate a list comprehension: its elements plus a new list `Box`."""
        return self.e_GeneratorExp(e) | self.new_box("list", e)

    def e_SetComp(self, e: ast.SetComp) -> Vals:
        """Evaluate a set comprehension: its elements plus a new set `Box`."""
        return self.e_GeneratorExp(e) | self.new_box("set", e)

    def e_DictComp(self, e: ast.DictComp) -> Vals:
        """Evaluate a dict comprehension: its values plus a new dict `Box`, which gets the keys."""
        box = self.new_box("dict", e)

        def body() -> Vals:
            """Store the key as one of the box's keys and return the value's tokens."""
            self.state.add_dict_keys(box, self.eval(e.key))
            return self.eval(e.value)

        return self._run_comp(e, body) | box
