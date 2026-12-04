"""Layer 1 of the interpreter, `NameLayer`: names and stores."""
from __future__ import annotations

import ast
from abc import ABC
from collections.abc import Mapping, Sequence
from typing import Final

from ...model import (
    EMPTY,
    Alloc,
    Box,
    Builtin,
    ClassMethod,
    ClassObj,
    Closure,
    Ctx,
    FuncId,
    Instance,
    Module,
    Node,
    Property,
    Site,
    StaticMethod,
    Super,
    Token,
    ValAcc,
    Vals,
    is_widen_box,
    join_vals,
)
from ...stubs import BUILTIN_NAMES, STUBS
from ..state import Env
from .base import BaseLayer


INEXACT: Final[Vals] = frozenset([Builtin("<inexact>")])  # the value of an `inexact_key`


def inexact_key(name: str) -> str:
    """Return the flow-env key whose presence means local `name` may hold more than its def.

    The key is set while `name` may hold anything other than the closures its own undecorated
    defs made (`NameLayer.holds_its_def`). Being a key of the environment, it is copied and
    joined with it, so after paths meet it is set if it was set on any of them. No identifier
    starts with a NUL, so it cannot clash with a variable.
    """
    return "\0" + name


_LITERAL_CONTAINERS = (
    ast.List, ast.Tuple, ast.Set, ast.Dict,
    ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp,
)


class NameLayer(BaseLayer, ABC):
    """Layer 1: names and stores. Binding and looking up variables, applying callee
    writes to enclosing scopes, attribute writes and data descriptors, assignment targets and
    container stores, and the implicit dunder calls (`invoke_dunder`, `iterate`).
    """

    # fields of BaseLayer that this layer assigns
    _weak_depth: int

    def _bind_local(self, name: str, vals: Vals, *, weak: bool = False) -> None:
        """Bind `name` to `vals` in the current function's (or module's) own environment."""
        sw = self._stmt_writes
        if sw is not None:
            sw.add(name)
            if weak or self._stmt_weak_writes or self._weak_depth > 0:
                assert self._stmt_deps is not None
                self._stmt_deps.add(name)
        if self.flow and not weak:  # strong update: this binding replaces the old one
            if vals:
                self.env[name] = vals
            else:
                self.env.pop(name, None)
        elif vals:
            old = self.env.get(name)
            if old is None:
                self.env[name] = vals
                if not self.flow:
                    self._dirty_env.add(name)
            elif vals is not old and not vals <= old:
                self.env[name] = old | vals
                if not self.flow:
                    self._dirty_env.add(name)
        if self.flow and vals:
            if self.summary.join(name, vals):
                self._dirty_env.add(name)
            for acc in self.tries:
                acc.join(name, vals)
        if self.flow and name in self.info.def_names:
            self._mark_inexact(name)  # `s_FunctionDef` clears it again for a plain def

    def _mark_inexact(self, name: str) -> None:
        """Record that local `name` may now hold more than its def, here and in the `try` bodies."""
        key = inexact_key(name)
        self.env[key] = INEXACT
        sw = self._stmt_writes
        if sw is not None:
            sw.add(key)
            if self._stmt_weak_writes or self._weak_depth > 0:
                assert self._stmt_deps is not None
                self._stmt_deps.add(key)
        for acc in self.tries:
            acc.set_val(key, INEXACT)

    def holds_its_def(self, name: str) -> bool:
        """Return True if local `name` holds only closures made by its own defs, on every path.

        That is the case in flow mode after an undecorated plain `def name` of this scope, when
        no other binding of `name` and no callee write to it can have happened since, on any
        path that reaches here. Then the closures in `env[name]` are all the values the name
        can have at runtime, and a call through it may strongly kill what they must write
        (`ApplyLayer.apply`, info/docs/analysis.md §6).
        """
        if not (self.flow and name in self.info.def_names and not self.class_stack
                and not (self.comp_stack and self._comp_key(name) is not None)):
            return False
        key = inexact_key(name)
        sd = self._stmt_deps
        if sd is not None:
            sd.add(name)
            sd.add(key)
        return name in self.env and key not in self.env

    def _comp_key(self, name: str) -> str | None:
        """Return the key of comprehension variable `name` if a running comprehension binds it."""
        for frame in reversed(self.comp_stack):
            key = frame.get(name)
            if key is not None:
                return key
        return None

    def _bind_comp(self, key: str, vals: Vals, *, weak: bool = False) -> None:
        """Bind the comprehension variable stored under `key`, as `_bind_local` binds a local.

        The summary receives it only when a lambda reads it (`FuncInfo.comp_captured`), and
        the `try` accumulators never do: the variable is gone once the comprehension ends.
        """
        if self.flow and not weak:
            if vals:
                self.env[key] = vals
            else:
                self.env.pop(key, None)
        elif vals:
            old = self.env.get(key)
            if old is None:
                self.env[key] = vals
                if not self.flow and key in self.info.comp_captured:
                    self._dirty_env.add(key)
            elif vals is not old and not vals <= old:
                self.env[key] = old | vals
                if not self.flow and key in self.info.comp_captured:
                    self._dirty_env.add(key)
        if self.flow and vals and key in self.info.comp_captured:
            if self.summary.join(key, vals):
                self._dirty_env.add(key)

    def _bind_global(self, name: str, vals: Vals, *, weak: bool = False) -> None:
        """Bind `name` to `vals` in the enclosing module's globals."""
        if self.info.kind == "module":
            self._bind_local(name, vals, weak=weak)
        elif vals:
            owner = self.prog.module_body(self.info.id)
            self.state.add_extern(owner, name, vals)
            if self.flow:
                self.state.add_write(self.node, owner, name, vals)

    def _lookup_global(self, name: str) -> Vals:
        """Return the value of module global `name`, falling back to `BUILTIN_NAMES`."""
        if self.info.kind == "module":
            sd = self._stmt_deps
            if sd is not None:
                sd.add(name)
            val = self.env.get(name, EMPTY)
        else:
            mod_node = Node(self.prog.module_body(self.info.id), Ctx())
            d = self.state.deps
            if d is not None:
                d.read_env_var(mod_node, name)
            val = self.state.env_val(mod_node, name)
        if val:
            return val
        if name in BUILTIN_NAMES:
            return frozenset([Builtin(name)])
        return EMPTY

    def bind(self, name: str, vals: Vals, *, weak: bool = False) -> None:
        """Bind `name` to `vals` in the current scope.

        In a class body the name becomes a class attribute unless declared `global` or
        `nonlocal` in that class body; `__new__` is wrapped as a staticmethod and
        `__init_subclass__` as a classmethod, as Python does. A local is replaced in flow mode
        (a strong update) unless `weak` is set, and joined otherwise; flow mode also joins it
        into the summary and the enclosing `try` bodies. Names declared `global` or `nonlocal`
        are joined into `State.extern` of the function that owns them. A variable of a running
        comprehension is bound under its key (`_bind_comp`), even in a class body.
        """
        if self.comp_stack:
            key = self._comp_key(name)
            if key is not None:
                self._bind_comp(key, vals, weak=weak)
                return
        if self.class_stack:
            cid, ns = self.class_stack[-1]
            cinfo = self.prog.classes[cid]
            if name in cinfo.globals:
                self._bind_global(name, vals, weak=weak)
                return
            if name in cinfo.nonlocals:
                if name in self.info.locals:
                    self._bind_local(name, vals, weak=weak)
                elif vals:
                    owner = self.nonlocal_owner(name)
                    if owner is not None:
                        self.state.add_extern(owner, name, vals)
                        if self.flow:
                            self.state.add_write(self.node, owner, name, vals)
                return
            if name == "__new__":
                vals = frozenset(StaticMethod(t) if isinstance(t, Closure) else t for t in vals)
            elif name == "__init_subclass__":
                vals = frozenset(ClassMethod(t) if isinstance(t, Closure) else t for t in vals)
            old_ns = ns.get(name)
            ns[name] = vals if old_ns is None else join_vals(old_ns, vals)
            self.state.add_class_attr(cid, name, vals, must=name in cinfo.must_attrs)
        elif name in self.info.locals or self.info.kind == "module":
            self._bind_local(name, vals, weak=weak)
        elif name in self.info.globals:
            self._bind_global(name, vals, weak=weak)
        elif vals and name in self.info.nonlocals:
            owner = self.nonlocal_owner(name)
            if owner is not None:
                self.state.add_extern(owner, name, vals)
                if self.flow:
                    self.state.add_write(self.node, owner, name, vals)

    def nonlocal_owner(self, name: str) -> FuncId | None:
        """Return the nearest enclosing function with local `name`, which `nonlocal name` writes."""
        f = self.info.parent
        while f is not None and self.prog.funcs[f].kind != "module":
            if name in self.prog.funcs[f].locals:
                return f
            f = self.prog.funcs[f].parent
        return None

    def lookup(self, name: str) -> Vals:
        """Return the value of variable `name` in the current scope.

        The search follows Python's scoping. The variables of the comprehensions being run come
        first, then the class body being run (respecting its own `global` / `nonlocal`
        declarations), then `global` declarations of the current function, then the function's
        locals, then enclosing functions, then the module, and finally a builtin with that
        name. Between a function and its parent, the comprehension variables that it reads
        there (`FuncInfo.comp_keys`) are looked up in the parent's summary. An unresolved name
        gives `EMPTY`, so calling it adds no edge.
        """
        if self.comp_stack:
            key = self._comp_key(name)
            if key is not None:
                return self.env.get(key, EMPTY)
        if self.class_stack:
            cid, ns = self.class_stack[-1]
            cinfo = self.prog.classes[cid]
            if name in cinfo.globals:
                return self._lookup_global(name)
            if name not in cinfo.nonlocals and name in ns:
                return ns[name]
        if name in self.info.globals and self.info.kind != "module":
            return self._lookup_global(name)
        if name in self.info.locals:
            sd = self._stmt_deps
            if sd is not None:
                sd.add(name)
            return self.env.get(name, EMPTY)
        if self.info.kind == "module":
            sd = self._stmt_deps
            if sd is not None:
                sd.add(name)
            val = self.env.get(name, EMPTY)
            if val:
                return val
        parent_node = self.node.ctx.parent
        f = self.info.parent
        child = self.info
        while f is not None:  # lexical chain: closures, then module
            pinfo = self.prog.funcs[f]
            key = child.comp_keys.get(name) if child.comp_keys else None
            if key is not None:  # a variable of a comprehension that `child` is defined in
                if parent_node is not None:
                    d = self.state.deps
                    if d is not None:
                        d.read_env_var(parent_node, key)
                    return self.state.env_val(parent_node, key)
                return self.state.union_env(f, key)
            if name in pinfo.locals:
                if parent_node is not None:
                    d = self.state.deps
                    if d is not None:
                        d.read_env_var(parent_node, name)
                    return self.state.env_val(parent_node, name)
                return self.state.union_env(f, name)
            if pinfo.kind == "module":
                if parent_node is not None:
                    d = self.state.deps
                    if d is not None:
                        d.read_env_var(parent_node, name)
                    val = self.state.env_val(parent_node, name)
                else:
                    val = self.state.union_env(f, name)
                if val:
                    return val
            parent_node = parent_node.ctx.parent if parent_node is not None else None
            f = pinfo.parent
            child = pinfo
        if name in BUILTIN_NAMES:  # not shadowed anywhere: the builtin
            return frozenset([Builtin(name)])
        return EMPTY  # unresolved

    def invoke_data_descriptor_set(self, obj: Instance, cls_vals: Vals,
                                   vals: Vals, site: Site) -> bool:
        """Call the setters of the data descriptors in `cls_vals` with `obj` and `vals`.

        A property's `fset` and the `__set__` of a descriptor instance are called. Return True
        if any setter was found, which means the value is not stored on the instance.
        """
        fsets = ValAcc()
        handled = False
        self._weak_depth += 1
        try:
            for tok in cls_vals:
                if isinstance(tok, Property) and tok.fset:
                    fsets.add(tok.fset)
                elif isinstance(tok, Instance):
                    set_fn = self.state.lookup_class_attr(tok.cls, "__set__")
                    if set_fn:
                        bound = self.bind_all(set_fn, tok.cls, tok)
                        self.apply(bound, [frozenset([obj]), vals], None, {}, None, site,
                                   need_value=False)
                        handled = True
            fsets_val = self.state.deref(fsets.finish())
            if fsets_val:
                self.apply(fsets_val, [frozenset([obj]), vals], None, {}, None, site,
                           need_value=False)
                handled = True
        finally:
            self._weak_depth -= 1
        return handled

    def set_attr(self, objs: Vals, attr: str, vals: Vals, site: Site) -> None:
        """Store `vals` into attribute `attr` of every object in `objs`, as `obj.attr = vals` does.

        On an instance, a custom `__setattr__` is called instead if the class has one, then a
        data descriptor's setter; only when neither exists is the value joined into the instance
        attribute. On a class object it is joined into the class attribute, and on a module
        into that module's global (`State.extern`).
        """
        for t in objs:
            if isinstance(t, Instance):
                setattr_fn = self.state.lookup_class_attr(t.cls, "__setattr__")
                if setattr_fn:
                    bound = self.bind_all(setattr_fn, t.cls, t)
                    self._weak_depth += 1
                    try:
                        self.apply(bound, [EMPTY, vals], None, {}, None, site, need_value=False)
                    finally:
                        self._weak_depth -= 1
                    continue
                cls_vals = self.state.lookup_class_attr(t.cls, attr)
                if not self.invoke_data_descriptor_set(t, cls_vals, vals, site):
                    self.state.add_inst_attr(t, attr, vals)
            elif isinstance(t, ClassObj):
                self.state.add_class_attr(t.cls, attr, vals)
            elif isinstance(t, Module):
                body = self.prog.modules[t.name].func
                if body is not None:  # a namespace package has no globals of its own
                    self.state.add_extern(body, attr, vals)
                    if self.flow:
                        self.state.add_write(self.node, body, attr, vals)

    def assign(self, t: ast.expr, vals: Vals) -> None:
        """Assign `vals` to an assignment target, following Python's forms of target.

        A name is bound; an attribute goes through `set_attr`; a subscript calls `__setitem__`
        and otherwise stores into the container, the index becoming one of a dict's keys. Tuple
        and list targets each receive the elements of `vals` (`State.elements`), since unpacking
        reads them; `*rest` targets receive them too.
        """
        if isinstance(t, ast.Name):
            self.bind(t.id, vals)
        elif isinstance(t, ast.Attribute):
            self.set_attr(self.eval(t.value), t.attr, vals, self.site(t, "attr"))
        elif isinstance(t, ast.Subscript):
            slc = self.eval(t.slice)
            obj = self.eval(t.value)
            found, _ = self.invoke_dunder(obj, "__setitem__", [slc, vals], self.site(t, "op"),
                                          need_value=False)
            boxes = obj | self.container_boxes(obj, "__setitem__")
            self.store(t.value, boxes, vals, fallback=not found)
            self.state.add_dict_keys(boxes, slc)
        elif isinstance(t, (ast.Tuple, ast.List)):
            elems = self.state.elements(vals)  # unpacking reads the elements
            for x in t.elts:
                self.assign(x, elems)
        elif isinstance(t, ast.Starred):
            self.assign(t.value, vals)
        else:
            self.eval(t)

    def new_box(self, kind: str, e: ast.expr) -> Vals:
        """Return a new `Box` of `kind` for the container created by expression `e`."""
        return frozenset([Box(kind, Alloc(self.info.id, e.lineno, e.col_offset))])

    def store(self, target: ast.expr, recv: Vals, vals: Vals, *, fallback: bool = True) -> None:
        """Join `vals` into the containers in `recv`, the value of `target`, as a weak update.

        Each `Box` in `recv` receives the values in `State.heap`. If `recv` holds no box (the
        container's origin is unknown) and `fallback` is set, the target expression itself is
        widened instead, as if the container were the union of its elements.
        """
        if not vals:
            return
        boxes = [t for t in recv if isinstance(t, Box) and not is_widen_box(t)]
        if boxes:
            for box in boxes:
                self.state.add_heap(box, vals)
        elif fallback and isinstance(target, (ast.Name, ast.Attribute, ast.Subscript)):
            if isinstance(target, ast.Name):
                self.bind(target.id, vals, weak=True)
            else:
                self.assign(target, vals)

    def container_boxes(self, recv: Vals, method: str) -> Vals:
        """Return the boxes that a builtin container method `method` called on `recv` acts on.

        An instance of a container subclass stands for boxes (`State.backing_boxes`), and the
        builtin method runs on them unless, in every MRO, a user class surely defines it. Through
        `super()`, it runs unless a user class after the start class defines it. Usually there
        are no container subclasses, and this is `EMPTY`.
        """
        st = self.state
        if not st.builtin_bases:
            d = st.deps
            if d is not None and any(isinstance(t, (Instance, Super)) for t in recv):
                d.read_builtin_bases()
            return EMPTY
        out: list[Box] = []
        for t in recv:
            if isinstance(t, Instance):
                if not st.surely_has_class_attr(t.cls, method):
                    out += st.backing_boxes(frozenset([t]))
            elif isinstance(t, Super) and isinstance(t.receiver, Instance):
                if not st.lookup_class_attr(t.receiver.cls, method, after=t.start):
                    out += st.backing_boxes(frozenset([t.receiver]))
        return frozenset(out)

    def invoke_dunder(self, recv: Vals, name: str, pos: Sequence[Vals], site: Site,
                      hits: list[Token] | None = None, *,
                      need_value: bool = True) -> tuple[bool, Vals]:
        """Call special method `name` on every instance or stub object in `recv` that defines it.

        Return whether any token defined it, and the union of the results (or `EMPTY` when
        `need_value` is False). A `Builtin` token matches when `<tok.name>.<name>` is
        registered in `STUBS`.

        hits        if given, the tokens that defined it are appended to it
        need_value  when False, skip reading callees' return values and building the union
        """
        found = False
        out = ValAcc() if need_value else None
        self._weak_depth += 1
        try:
            for t in recv:
                if isinstance(t, Instance):
                    fn = self.state.lookup_class_attr(t.cls, name)
                    if fn:
                        found = True
                        if hits is not None:
                            hits.append(t)
                        bound = self.bind_all(fn, t.cls, t)
                        res = self.apply(bound, pos, None, {}, None, site, need_value=need_value)
                        if out is not None:
                            out.add(res)
                elif isinstance(t, Builtin) and f"{t.name}.{name}" in STUBS:
                    found = True
                    if hits is not None:
                        hits.append(t)
                    res = self.apply(frozenset([Builtin(f"{t.name}.{name}", t.bound, t.bound_kw)]),
                                     pos, None, {}, None, site, need_value=need_value)
                    if out is not None:
                        out.add(res)
        finally:
            self._weak_depth -= 1
        return found, (out.finish() if out is not None else EMPTY)

    def iterate(self, iterable: Vals, site: Site, *, is_async: bool = False) -> Vals:
        """Return the elements produced by iterating over `iterable`, as a `for` loop does.

        `__iter__` is called on what defines it, then `__next__` on what that returns; with
        `is_async`, `__aiter__` and `__anext__` are used instead. What does not define them,
        such as a collapsed container or what a generator `__iter__` yields, stands for its own
        elements (`iter_step`), and is returned with its containers' contents and, for a dict,
        its keys (`State.elements`).
        """
        elems, keys = self.iter_split(iterable, site, is_async=is_async)
        return elems | self.state.deref(keys) if keys else elems

    def iter_split(self, iterable: Vals, site: Site, *,
                   is_async: bool = False) -> tuple[Vals, Vals]:
        """Return what iterating `iterable` yields, split into the keys of its dicts and the rest.

        The result is (the rest, the keys): `iterate` without the keys, and the keys of the
        dicts that stand for their own elements (`State.dict_keys`), not dereferenced. A stub
        that builds a dict takes the rest as its values, since `dict(d)` copies the values of
        `d`, and both as its keys, since `dict(pairs)` takes them from the pairs.
        """
        iters, kept = self.iter_step(iterable, "__aiter__" if is_async else "__iter__", site)
        elems, kept_too = self.iter_step(iters, "__anext__" if is_async else "__next__", site)
        own = kept | kept_too
        return elems | self.state.deref(own), self.state.dict_keys(own)

    def iter_step(self, vals: Vals, name: str, site: Site) -> tuple[Vals, Vals]:
        """Call special method `name`, such as `__iter__` or `__next__`, on `vals` as a loop does.

        Return what the calls return, and the tokens of `vals` that stand for their own
        elements. Those are the tokens that do not define `name`, and, when `vals` also holds a
        container `Box`, those that do: a collapsed container's value holds its elements, so
        an iterable object there may be one of them rather than the iterable.
        """
        hits: list[Token] = []
        found, out = self.invoke_dunder(vals, name, [], site, hits)
        if not found or any(isinstance(t, Box) for t in vals):
            return out, vals
        return out, vals.difference(hits)

    def _iter_expr(self, expr: ast.expr, *, is_async: bool = False) -> Vals:
        """Evaluate `expr` and return its elements; literal containers are read directly."""
        v = self.eval(expr)
        if isinstance(expr, _LITERAL_CONTAINERS):
            return self.state.elements(v)
        return self.iterate(v, self.site(expr, "iter"), is_async=is_async)

    def _must_kills(self, tok: Closure) -> frozenset[str]:
        """Return the locals of `self.info.id` that calling closure `tok` definitely overwrites.

        `tok` must come from a def of this activation (`holds_its_def`). Then a `global` that
        it must write is ours when we are its module's body, and a `nonlocal` one is ours when
        the def is directly in our scope and the name is our local.
        """
        finfo = self.prog.funcs[tok.func]
        if not finfo.must_writes:
            return frozenset()
        mine = finfo.parent == self.info.id
        module = self.prog.module_body(tok.func) == self.info.id
        return frozenset(name for name in finfo.must_writes
                         if (module and name in finfo.globals)
                         or (mine and name in finfo.nonlocals and name in self.info.locals))

    def _apply_writes(self, writes: Mapping[FuncId, Env],
                      kills: frozenset[str] | None = None) -> None:
        """Apply callee side-effect `writes` to `self.env` (strong for `kills`) and propagate.

        Writes targeting `self.info.id` update `self.env`, `self.summary` and `self.tries`, and
        mark the written names that a def binds as no longer exact (`holds_its_def`).
        Writes targeting other scopes—or targeting `self.info.id` without a guaranteed kill on a
        non-module function, which may belong to an outer recursive activation—are propagated to
        `State.writes[self.node]`.
        """
        if kills is None:
            kills = frozenset()
        own = writes.get(self.info.id)
        if self.flow:
            sw = self._stmt_writes
            sd = self._stmt_deps
            weak_ctx = self._stmt_weak_writes or self._weak_depth > 0
            for name in kills:
                if sw is not None:
                    sw.add(name)
                    if weak_ctx and sd is not None:
                        sd.add(name)
                vals = own.get(name, EMPTY) if own else EMPTY
                if vals:
                    self.env[name] = vals
                    if self.summary.join(name, vals):
                        self._dirty_env.add(name)
                    for acc in self.tries:
                        acc.join(name, vals)
                else:
                    self.env.pop(name, None)
            if own:
                for name, vals in own.items():
                    if name not in kills and vals:
                        if sw is not None:
                            sw.add(name)
                            if sd is not None:
                                sd.add(name)
                        old = self.env.get(name)
                        self.env[name] = vals if old is None else join_vals(old, vals)
                        if self.summary.join(name, vals):
                            self._dirty_env.add(name)
                        for acc in self.tries:
                            acc.join(name, vals)
            if self.info.def_names:  # the written names no longer hold just their def
                for name in self.info.def_names & {*kills, *(own or ())}:
                    self._mark_inexact(name)
        if self.flow:
            for owner, env in writes.items():
                if owner == self.info.id:
                    if self.info.kind != "module":
                        for name, vals in env.items():
                            if name not in kills:
                                self.state.add_write(self.node, owner, name, vals)
                else:
                    for name, vals in env.items():
                        self.state.add_write(self.node, owner, name, vals)
