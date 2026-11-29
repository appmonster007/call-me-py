"""Layer 8 of the interpreter, `DefLayer`: definitions."""
from __future__ import annotations

import ast
from typing import Final

from ...frontend import def_annotations
from ...model import EMPTY, Builtin, ClassId, ClassObj, Site, ValAcc, Vals, join_vals, token_label
from ...stubs import CONTAINER_BASES, union
from .names import inexact_key
from .statements import StmtLayer


class DefLayer(StmtLayer):
    """Layer 8: definitions. `def` and `class` statements, and decorators.
    """

    def _apply_decorator(self, dec: ast.expr, callee: Vals, vals: Vals) -> Vals:
        """Apply decorator `dec` with evaluated value `callee` to `vals` and return the result.

        When `callee` is non-empty, it is called at the decorator site. When `callee` is empty,
        it is treated as the identity only if `(self.node, site)` has already been confirmed
        unresolved in `State.unknown_decos`; otherwise `site` is recorded in `empty_decos` and
        `EMPTY` is returned so that decorator factories whose return value has not converged yet
        do not leak spurious identity bindings on early rounds.
        """
        site = self.site(dec, "decorator")
        if callee:
            self.empty_decos.discard(site)
            return self.apply(callee, [vals], None, {}, None, site)
        if (self.node, site) in self.state.unknown_decos:
            return vals  # confirmed unresolved decorator: assume identity
        self.empty_decos.add(site)
        return EMPTY

    def s_FunctionDef(self, s: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        """Run a def: evaluate decorators top-down, then defaults and annotations, apply
        decorators, bind it.

        Decorators are evaluated top-down and applied from the bottom one up, each at its own
        decorator site; the default values are evaluated in between and kept in
        `State.defaults`, then the annotations, in `def_annotations` order and only if
        `runs_annotations`, whose values are discarded. A decorator that remains unresolved
        after the fixpoint converges is assumed to be the identity, so the function keeps its
        own value (`_apply_decorator`).
        In flow mode an undecorated plain def makes its name exact (`holds_its_def`) unless
        some code writes the name through `global`, `nonlocal` or a module attribute
        (`State.extern`).
        """
        fid = self.prog.by_node[id(s)]
        decs = [self.eval(dec) for dec in s.decorator_list]
        vals: Vals = frozenset([self.closure_with_defaults(fid)])
        if self.runs_annotations():
            for ann in def_annotations(s):
                self.eval_discard(ann)
        for dec, callee in reversed(list(zip(s.decorator_list, decs))):
            vals = self._apply_decorator(dec, callee, vals)
        self.bind(s.name, vals)
        if (self.flow and s.name in self.info.def_names and not s.decorator_list
                and isinstance(s, ast.FunctionDef) and not self.class_stack):
            d = self.state.deps
            if d is not None:
                d.read_extern_var(self.info.id, s.name)
            if s.name not in self.state.extern.get(self.info.id, {}):
                key = inexact_key(s.name)
                self.env.pop(key, None)
                sw = self._stmt_writes
                if sw is not None:
                    sw.add(key)
                    if self._stmt_weak_writes or self._weak_depth > 0:
                        assert self._stmt_deps is not None
                        self._stmt_deps.add(key)

    s_AsyncFunctionDef: Final = s_FunctionDef

    def s_ClassDef(self, s: ast.ClassDef) -> None:
        """Run a class statement and bind the name to the class object, as Python does.

        The decorators, bases and keywords are evaluated first; the bases and the `metaclass`
        keyword are recorded in `State`. A base expression that may be one of several classes
        is recorded with each of them, as alternatives (`State.add_bases`), and a builtin
        container base by its box kind (`State.add_builtin_bases`). The body then runs with the
        class namespace on `class_stack`, so its bindings become class attributes. Then, at an
        implicit "class" site, the first `__init_subclass__` of a base is called with the other
        keywords, and each metaclass's `__new__` and `__init__` are called with the bases and
        the namespace values. Last, the decorators are applied from the bottom one up; an
        unknown decorator is assumed to be the identity.
        """
        cid = self.prog.class_by_node[id(s)]
        decs = [self.eval(dec) for dec in s.decorator_list]
        slots: list[list[ClassId | None]] = []  # per base, the classes it may be (`add_bases`)
        bases_acc = ValAcc()
        for b in s.bases:
            bv = self.eval(b)
            bases_acc.add(bv)
            slot: list[ClassId | None] = [t.cls for t in sorted(bv, key=token_label)
                                          if isinstance(t, ClassObj)]
            if slot and len(slot) < len(bv):  # it may also be no user class
                slot.append(None)
            slots.append(slot)
        bases_val = bases_acc.finish()
        meta_acc = ValAcc()
        extra_kws: dict[str, Vals] = {}
        extra_kwstar_acc: ValAcc | None = None
        for k in s.keywords:
            kv = self.eval(k.value)
            if k.arg == "metaclass":
                meta_acc.add(kv)
            elif k.arg is None:
                if extra_kwstar_acc is None:
                    extra_kwstar_acc = ValAcc()
                extra_kwstar_acc.add(kv)
            else:
                old = extra_kws.get(k.arg)
                extra_kws[k.arg] = kv if old is None else join_vals(old, kv)
        meta_vals = meta_acc.finish()
        extra_kwstar = None if extra_kwstar_acc is None else extra_kwstar_acc.finish()
        if any(slots):
            self.state.add_bases(cid, slots)
        kinds = {CONTAINER_BASES[t.name] for t in bases_val
                 if isinstance(t, Builtin) and not t.bound and t.name in CONTAINER_BASES}
        if kinds:
            self.state.add_builtin_bases(cid, kinds)
        for t in meta_vals:
            if isinstance(t, ClassObj):
                self.state.add_metaclass(cid, t.cls)
        self.class_stack.append((cid, {}))
        self.block(s.body)
        _, ns = self.class_stack.pop()
        ns_val = union(ns.values())

        cls_obj = ClassObj(cid)
        cls_site = Site(self.info.id, s.lineno, s.col_offset, f"class {s.name}", "class")
        init_sub = self.state.lookup_class_attr(cid, "__init_subclass__", after=cid)
        if init_sub:
            bound_sub = self.bind_all(init_sub, cid, cls_obj)
            self.apply(bound_sub, [], None, extra_kws, extra_kwstar, cls_site, need_value=False)
        for meta_cid in sorted(self.state.get_metaclasses(cid), key=lambda c: c.uid):
            meta_new = self.state.lookup_class_attr(meta_cid, "__new__")
            if meta_new:
                bound_new = self.bind_all(meta_new, meta_cid, ClassObj(meta_cid))
                self.apply(bound_new, [frozenset([ClassObj(meta_cid)]), EMPTY, bases_val, ns_val],
                           None, extra_kws, extra_kwstar, cls_site, need_value=False)
            meta_init = self.state.lookup_class_attr(meta_cid, "__init__")
            if meta_init:
                self.apply(meta_init, [frozenset([cls_obj]), EMPTY, bases_val, ns_val],
                           None, extra_kws, extra_kwstar, cls_site, need_value=False)

        vals: Vals = frozenset([cls_obj])
        for dec, callee in reversed(list(zip(s.decorator_list, decs))):
            vals = self._apply_decorator(dec, callee, vals)
        self.bind(s.name, vals)
