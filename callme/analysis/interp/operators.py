"""Layer 6 of the interpreter, `OperatorLayer`: operators."""
from __future__ import annotations

import ast

from ...model import EMPTY, Alloc, Box, Builtin, Instance, Token, ValAcc, Vals, join_vals
from ...stubs import STUBS
from .expressions import ExprLayer


BINOP_DUNDERS: dict[type[ast.operator], tuple[str, str, str]] = {
    ast.Add: ("__add__", "__radd__", "__iadd__"),
    ast.Sub: ("__sub__", "__rsub__", "__isub__"),
    ast.Mult: ("__mul__", "__rmul__", "__imul__"),
    ast.MatMult: ("__matmul__", "__rmatmul__", "__imatmul__"),
    ast.Div: ("__truediv__", "__rtruediv__", "__itruediv__"),
    ast.FloorDiv: ("__floordiv__", "__rfloordiv__", "__ifloordiv__"),
    ast.Mod: ("__mod__", "__rmod__", "__imod__"),
    ast.Pow: ("__pow__", "__rpow__", "__ipow__"),
    ast.LShift: ("__lshift__", "__rlshift__", "__ilshift__"),
    ast.RShift: ("__rshift__", "__rrshift__", "__irshift__"),
    ast.BitOr: ("__or__", "__ror__", "__ior__"),
    ast.BitXor: ("__xor__", "__rxor__", "__ixor__"),
    ast.BitAnd: ("__and__", "__rand__", "__iand__"),
}
UNARYOP_DUNDERS: dict[type[ast.unaryop], str] = {
    ast.UAdd: "__pos__",
    ast.USub: "__neg__",
    ast.Invert: "__invert__",
}
CMP_DUNDERS: dict[type[ast.cmpop], tuple[str, str]] = {
    ast.Eq: ("__eq__", "__eq__"),
    ast.NotEq: ("__ne__", "__ne__"),
    ast.Lt: ("__lt__", "__gt__"),
    ast.LtE: ("__le__", "__ge__"),
    ast.Gt: ("__gt__", "__lt__"),
    ast.GtE: ("__ge__", "__le__"),
}


_CONTAINER_BINOPS: dict[type[ast.operator], tuple[frozenset[str], bool]] = {
    ast.Add: (frozenset({"list", "deque"}), True),
    ast.Mult: (frozenset({"list", "deque"}), True),
    ast.BitOr: (frozenset({"set", "dict"}), True),
    ast.BitXor: (frozenset({"set"}), True),
    ast.BitAnd: (frozenset({"set"}), True),
    ast.Sub: (frozenset({"set"}), False),
}


class OperatorLayer(ExprLayer):
    """Layer 6: operators. The dunders behind binary and unary operators,
    comparisons, subscripts, f-string fields and augmented assignment.
    """

    # fields of BaseLayer that this layer assigns
    _weak_depth: int

    def _subscript_load(self, val: Vals, slc: Vals, e: ast.Subscript) -> Vals:
        """Read `val[slc]` at `e`: call `__getitem__` on instances/stubs and deref containers."""
        site = self.site(e, "op")
        out = ValAcc()
        rest: set[Token] = set()
        self._weak_depth += 1
        try:
            for t in val:
                if isinstance(t, Instance):
                    fn = self.state.lookup_class_attr(t.cls, "__getitem__")
                    if fn:
                        bound = self.bind_all(fn, t.cls, t)
                        out.add(self.apply(bound, [slc], None, {}, None, site))
                        continue
                elif isinstance(t, Builtin) and f"{t.name}.__getitem__" in STUBS:
                    out.add(self.apply(frozenset([Builtin(f"{t.name}.__getitem__", t.bound, t.bound_kw)]),
                                       [slc], None, {}, None, site))
                    continue
                rest.add(t)
        finally:
            self._weak_depth -= 1
        if rest:
            out.add(self.state.deref(frozenset(rest)))
        return out.finish()

    def e_Subscript(self, e: ast.Subscript) -> Vals:
        """Evaluate `x[i]` when it is read: call `__getitem__` on instances that define it.

        Other values are containers, collapsed to their elements, so their value plus their
        stored contents is the result. A store or delete target gives `EMPTY`.
        """
        slc = self.eval(e.slice)
        val = self.eval(e.value)
        if not isinstance(e.ctx, ast.Load):
            return EMPTY
        return self._subscript_load(val, slc, e)

    def e_BinOp(self, e: ast.BinOp) -> Vals:
        """Evaluate `a op b` via dunders and built-in container binary operators.

        Calls `a.__op__(b)`, or `b.__rop__(a)` when `a` does not define it. For container
        operators (`+`, `*`, `|`, `^`, `&`, `-`), combines the operand elements and allocates a
        fresh container `Box` when either operand holds a matching mutable container.
        """
        left = self.eval(e.left)
        right = self.eval(e.right)
        spec = BINOP_DUNDERS.get(type(e.op))
        if spec is None:
            return EMPTY
        site = self.site(e, "op")
        found, out = self.invoke_dunder(left, spec[0], [right], site)
        if not found:
            found, out = self.invoke_dunder(right, spec[1], [left], site)
        c_spec = _CONTAINER_BINOPS.get(type(e.op))
        if c_spec is not None and (left or right):
            kinds, include_right = c_spec
            src = (left | right) if include_right else left
            top_boxes = {t for t in src if isinstance(t, Box) and t.kind in kinds}
            if top_boxes:
                elems = (self.state.deref(left)
                         | (self.state.deref(right) if include_right else EMPTY))
                in_heap = {t for b in top_boxes for t in self.state.direct_heap_val(b)}
                new_boxes = frozenset(Box(b.kind, Alloc.of(site)) for b in top_boxes)
                out = join_vals(out, (elems - top_boxes.difference(in_heap)) | new_boxes)
                self.state.add_dict_keys(new_boxes, self.state.dict_keys(src))  # d1 | d2
            elif not found:
                out |= (self.state.deref(left)
                        | (self.state.deref(right) if include_right else EMPTY))
        return out

    def e_UnaryOp(self, e: ast.UnaryOp) -> Vals:
        """Evaluate `-a`, `+a`, `~a` or `not a` by calling the matching special method.

        `not a` calls `__bool__`, or `__len__` when no class defines it, and returns `EMPTY`.
        """
        v = self.eval(e.operand)
        site = self.site(e, "op")
        if isinstance(e.op, ast.Not):
            found, _ = self.invoke_dunder(v, "__bool__", [], site, need_value=False)
            if not found:
                self.invoke_dunder(v, "__len__", [], site, need_value=False)
            return EMPTY
        dunder = UNARYOP_DUNDERS.get(type(e.op))
        if dunder is None:
            return EMPTY
        _, out = self.invoke_dunder(v, dunder, [], site)
        return out

    def e_Compare(self, e: ast.Compare) -> Vals:
        """Evaluate a comparison chain by calling the comparison methods; the result is `EMPTY`.

        Each `a op b` calls `a.__op__(b)`, or the reflected method of `b` when no instance has
        the first; `in` and `not in` call `b.__contains__(a)`.
        """
        left = self.eval(e.left)
        site = self.site(e, "op")
        for i, (op, comp) in enumerate(zip(e.ops, e.comparators)):
            if i > 0:
                self._weak_depth += 1
            try:
                right = self.eval(comp)
                if isinstance(op, (ast.In, ast.NotIn)):
                    self.invoke_dunder(right, "__contains__", [left], site, need_value=False)
                else:
                    spec = CMP_DUNDERS.get(type(op))
                    if spec is not None:
                        found, _ = self.invoke_dunder(left, spec[0], [right], site,
                                                      need_value=False)
                        if not found:
                            self.invoke_dunder(right, spec[1], [left], site, need_value=False)
                left = right
            finally:
                if i > 0:
                    self._weak_depth -= 1
        return EMPTY

    def e_FormattedValue(self, e: ast.FormattedValue) -> Vals:
        """Evaluate an f-string field, calling the special methods that formatting it would call.

        `!r` calls `__repr__` and `!s` calls `__str__`; otherwise `__format__` is tried first.
        Each falls back to the next of `__str__` and `__repr__` when no class defines it.
        """
        v = self.eval(e.value)
        self.eval_discard(e.format_spec)
        site = self.site(e, "op")
        if e.conversion == ord("r"):
            self.invoke_dunder(v, "__repr__", [], site, need_value=False)
        elif e.conversion == ord("s"):
            found, _ = self.invoke_dunder(v, "__str__", [], site, need_value=False)
            if not found:
                self.invoke_dunder(v, "__repr__", [], site, need_value=False)
        else:
            found, _ = self.invoke_dunder(v, "__format__", [EMPTY], site, need_value=False)
            if not found:
                found, _ = self.invoke_dunder(v, "__str__", [], site, need_value=False)
            if not found:
                self.invoke_dunder(v, "__repr__", [], site, need_value=False)
        return EMPTY

    def s_AugAssign(self, s: ast.AugAssign) -> None:
        """Run `target op= value`, calling `__iop__`, else `__op__`, else reflected `__rop__`.

        Evaluates the target's subexpressions once before reading its value and writing back.
        `+=` and `|=` also store the value's elements into the target's containers, since lists,
        sets and dicts are mutated in place: `xs += d` the keys of a dict (`State.elements`),
        and `d |= e` its values, while `e`'s keys, or the items of pairs, become `d`'s keys. In
        flow mode the target keeps its old value too, because it still refers to the same
        container.
        """
        obj = EMPTY
        slc = EMPTY
        if isinstance(s.target, ast.Name):
            lhs = self.lookup(s.target.id)
        elif isinstance(s.target, ast.Attribute):
            obj = self.eval(s.target.value)
            lhs = self.attribute(obj, s.target)
        elif isinstance(s.target, ast.Subscript):
            obj = self.eval(s.target.value)
            slc = self.eval(s.target.slice)
            lhs = self._subscript_load(obj, slc, s.target)
        else:
            lhs = EMPTY
        rhs = self.eval(s.value)
        spec = BINOP_DUNDERS.get(type(s.op))
        res = EMPTY
        if spec is not None:
            site = self.site(s.value, "op")
            found, res = self.invoke_dunder(lhs, spec[2], [rhs], site)
            if not found:
                found, res = self.invoke_dunder(lhs, spec[0], [rhs], site)
            if not found:
                _, res = self.invoke_dunder(rhs, spec[1], [lhs], site)
        if isinstance(s.op, ast.Add):  # xs += ys mutates in place
            self.store(s.target, lhs, self.state.elements(rhs), fallback=False)
        elif isinstance(s.op, ast.BitOr):  # s |= t / d |= e mutate in place
            rd = self.state.deref(rhs)
            self.store(s.target, lhs, rd, fallback=False)
            self.state.add_dict_keys(lhs, rd | self.state.dict_keys(rhs))
        # flow mode keeps lhs: `xs += ys` rebinds xs to the same (mutated) container
        new_val = (lhs if self.flow else EMPTY) | res | rhs
        if isinstance(s.target, ast.Name):
            self.bind(s.target.id, new_val)
        elif isinstance(s.target, ast.Attribute):
            self.set_attr(obj, s.target.attr, new_val, self.site(s.target, "attr"))
        elif isinstance(s.target, ast.Subscript):
            found, _ = self.invoke_dunder(obj, "__setitem__", [slc, new_val],
                                          self.site(s.target, "op"))
            boxes = obj | self.container_boxes(obj, "__setitem__")
            self.store(s.target.value, boxes, new_val, fallback=not found)
            self.state.add_dict_keys(boxes, slc)
        else:
            self.assign(s.target, new_val)
