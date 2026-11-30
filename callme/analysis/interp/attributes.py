"""Layer 5 of the interpreter, `AttributeLayer`: attribute reads."""
from __future__ import annotations

import ast
from abc import ABC

from ...model import (
    EMPTY,
    Alloc,
    BoundMethod,
    Box,
    Builtin,
    ClassId,
    ClassObj,
    Closure,
    Instance,
    Module,
    Property,
    Site,
    Super,
    Token,
    ValAcc,
    Vals,
)
from ...stubs import (BUILTIN_NAMES, CONTAINER_DUNDERS, METHOD_KINDS, METHOD_STUBS, STUBS,
                      STUB_MODULES, STUB_PACKAGES, holds_box, shallow)
from .apply import ApplyLayer

_PARTIALS = frozenset({"<partial>", "<partial*>", "<partialmethod>", "<partialmethod*>"})


class AttributeLayer(ApplyLayer, ABC):
    """Layer 5: attribute reads. Methods and binding, descriptors and
    properties, `__getattr__`, `super()`, module attributes and stub methods.
    """

    # fields of BaseLayer that this layer assigns
    _weak_depth: int

    def _has_instance_attr(self, inst: Instance, attr: str) -> bool:
        """Return True if `attr` may exist on `inst` without calling `__getattr__`.

        That is the case when it was stored on the instance, is surely found on a class
        (`State.surely_has_class_attr`), or is assigned or annotated in the source of a class
        in the MRO.
        """
        d = self.state.deps
        if d is not None:
            d.read_inst_attr(inst, attr)
        if (attr in self.state.inst_attrs.get(inst, {})
                or self.state.surely_has_class_attr(inst.cls, attr)):
            return True
        return any(attr in self.prog.classes[c].known_attrs for c in self.state.mro(inst.cls))

    def e_Attribute(self, e: ast.Attribute) -> Vals:
        """Evaluate `obj.attr` when it is read; a store or delete target gives `EMPTY`."""
        v = self.eval(e.value)
        if not isinstance(e.ctx, ast.Load):
            return EMPTY
        return self.attribute(v, e)

    def attribute(self, v: Vals, e: ast.Attribute) -> Vals:
        """Return the value of attribute expression `e` for the evaluated receiver values `v`.

        The implicit calls are made at `e`'s "attr" site (`attr_value`).
        """
        return self.attr_value(v, e.attr, self.site(e, "attr"))

    def attr_value(self, v: Vals, attr: str, site: Site) -> Vals:
        """Return the value of attribute `attr` of the already evaluated receiver values `v`.

        Follows Python's attribute rules on each token. On a class: descriptor `__get__`,
        classmethod and staticmethod binding, then metaclass attributes. On an instance: its
        own attribute, then class attributes bound as methods, property getters and descriptor
        `__get__`, then `__getattr__` when nothing else defines the name. On `super()`: the MRO
        after the start class, for classes and for metaclasses. On a module: its global or
        submodule of that name (`module_attr`). Builtin method names in `METHOD_STUBS` become
        their stub, bound to the receiver, when the receiver holds a container of a kind that has
        the method (`METHOD_KINDS`), or when nothing else matched. An instance of a container
        subclass, or `super()` in one, counts as the boxes it stands for (`container_boxes`),
        and `super()` there also reaches the container's `__init__`, `__setitem__`,
        `__getitem__`, `__iter__` and `__new__` (`CONTAINER_DUNDERS`, `<container_new>`).

        site  where the property getters, `__get__` and `__getattr__` it calls are called from
        """
        out: set[Token] = set()
        self._weak_depth += 1
        try:
            for t in v:
                if isinstance(t, Builtin):
                    self._attr_of_builtin(t, attr, site, out)
                elif isinstance(t, Module):
                    out.update(self.module_attr(t.name, attr))
                elif isinstance(t, Property):
                    self._attr_of_property(t, attr, site, out)
                elif isinstance(t, ClassObj):
                    self._attr_of_class(t, attr, site, out)
                elif isinstance(t, Instance):
                    self._attr_of_instance(t, attr, site, out)
                elif isinstance(t, Super):
                    self._attr_of_super(t, attr, out)
        finally:
            self._weak_depth -= 1
        if attr in METHOD_STUBS:
            self._method_stub(v, attr, site, out)
        return frozenset(out)

    def _attr_of_builtin(self, t: Builtin, attr: str, site: Site, out: set[Token]) -> None:
        """Add attribute `attr` of builtin `t` to `out`.

        That is the stub, stub module or stub package named `t.name + "." + attr` (keeping the
        bound arguments), a builtin of the `builtins` module, a field of a `functools.partial`
        object, or the elements of a namedtuple class.
        """
        full = f"{t.name}.{attr}"
        if full in STUBS or full in STUB_MODULES or full in STUB_PACKAGES:
            out.add(Builtin(full, t.bound, t.bound_kw))
        elif t.name == "builtins" and attr in BUILTIN_NAMES:
            out.add(Builtin(attr))
        elif t.name in _PARTIALS:
            self._attr_of_partial(t, attr, site, out)
        elif t.name == "<namedtuple>":
            out.update(self.state.deref(t.bound[0]))

    def _attr_of_partial(self, t: Builtin, attr: str, site: Site, out: set[Token]) -> None:
        """Add the `func`, `args` or `keywords` attribute of partial object `t` to `out`.

        `t.bound` is `(func, *args)`, or for the starred forms (`<partial*>`) `(func, args)` or
        `(func, args, kwargs)` with the packed `*args` and `**kwargs` values. `keywords` is a
        fresh dict allocated at `site`, together with the keyword values.
        """
        if attr == "func":
            out.update(self.state.deref(t.bound[0]))
        elif attr == "args":
            pos_slice = t.bound[1:2] if t.name.endswith("*>") else t.bound[1:]
            for bv in pos_slice:
                out.update(self.state.deref(bv))
        elif attr == "keywords":
            out.add(Box("dict", Alloc.of(site)))
            for _, bv in t.bound_kw:
                out.update(self.state.deref(bv))
            if t.name.endswith("*>") and len(t.bound) > 2:
                out.update(self.state.deref(t.bound[2]))

    def _attr_of_property(self, t: Property, attr: str, site: Site, out: set[Token]) -> None:
        """Add attribute `attr` of property `t` to `out`: its `getter`, `setter` or `deleter`
        stub bound to it, or its `fget`, `fset` or `fdel` function."""
        if attr in ("getter", "setter", "deleter"):
            out.add(Builtin(f"<property_{attr}>", (shallow(self, frozenset([t]), site),)))
        elif attr == "fget":
            out.update(self.state.deref(t.fget))
        elif attr == "fset":
            out.update(self.state.deref(t.fset))
        elif attr == "fdel":
            out.update(self.state.deref(t.fdel))

    def _descriptor_get(self, desc: Instance, args: list[Vals], site: Site) -> Vals | None:
        """Return the result of `desc.__get__(*args)` called at `site`, or None when the class
        of `desc` defines no `__get__`."""
        get_fn = self.state.lookup_class_attr(desc.cls, "__get__")
        if not get_fn:
            return None
        return self.apply(self.bind_all(get_fn, desc.cls, desc), args, None, {}, None, site)

    def _bind_meta(self, found: Vals, meta: ClassId, recv: ClassObj, out: set[Token]) -> None:
        """Add the attributes `found` on metaclass `meta`, bound to its class `recv`, to `out`.

        A function becomes a method of `recv`; anything else is bound as `bind_one` binds it.
        """
        for attr_tok in found:
            if isinstance(attr_tok, Closure):
                out.add(BoundMethod(attr_tok, recv))
            else:
                out.update(self.bind_one(attr_tok, meta, recv))

    def _attr_of_class(self, t: ClassObj, attr: str, site: Site, out: set[Token]) -> None:
        """Add attribute `attr` of class `t` to `out`.

        Each class attribute that is a descriptor gives the result of its `__get__(None, t)`;
        the others are bound as `bind_one` binds them. Unless a class in the MRO surely defines
        `attr`, the attributes of `t`'s metaclasses are added too, bound to `t`.
        """
        for attr_tok in self.state.lookup_class_attr(t.cls, attr):
            if isinstance(attr_tok, Instance):
                got = self._descriptor_get(attr_tok, [EMPTY, frozenset([t])], site)
                if got is not None:
                    out.update(got)
                    continue
            out.update(self.bind_one(attr_tok, t.cls, t))
        if not self.state.surely_has_class_attr(t.cls, attr):
            for m in self.state.get_metaclasses(t.cls):
                self._bind_meta(self.state.lookup_class_attr(m, attr), m, t, out)

    def _attr_of_instance(self, t: Instance, attr: str, site: Site, out: set[Token]) -> None:
        """Add attribute `attr` of instance `t` to `out`.

        That is its own attribute and every class attribute: a property gives the results of
        its getter, a descriptor those of its `__get__(t, type(t))` (or itself, without
        `__get__`), and anything else is bound as a method. When `attr` may not exist without
        it (`_has_instance_attr`), the class's `__getattr__` is called as well.
        """
        out.update(self.state.inst_attr(t, attr))
        fgets = ValAcc()
        for attr_tok in self.state.lookup_class_attr(t.cls, attr):
            if isinstance(attr_tok, Property):
                fgets.add(attr_tok.fget)
            elif isinstance(attr_tok, Instance):
                got = self._descriptor_get(
                    attr_tok, [frozenset([t]), frozenset([ClassObj(t.cls)])], site)
                if got is None:
                    out.add(attr_tok)
                else:
                    out.update(got)
            else:
                out.update(self.bind_one(attr_tok, t.cls, t))
        fgets_val = self.state.deref(fgets.finish())
        if fgets_val:
            out.update(self.apply(fgets_val, [frozenset([t])], None, {}, None, site))
        if not self._has_instance_attr(t, attr):
            getattr_fn = self.state.lookup_class_attr(t.cls, "__getattr__")
            if getattr_fn:
                bound = self.bind_all(getattr_fn, t.cls, t)
                out.update(self.apply(bound, [EMPTY], None, {}, None, site))

    def _attr_of_super(self, t: Super, attr: str, out: set[Token]) -> None:
        """Add attribute `attr` of `super()` object `t` to `out`.

        That is the first definition after `t.start` in the receiver class's MRO, bound to the
        receiver. Without one: in a container subclass, the container's dunder stub bound to
        the boxes the receiver stands for (`CONTAINER_DUNDERS`), and `object.__new__` (or
        `<container_new>`) and `object.__setattr__`. `super(Meta, cls)` inside a metaclass,
        where `Meta` is not in `cls`'s MRO, is `_attr_of_meta_super`.
        """
        recv = t.receiver
        if isinstance(recv, ClassObj) and t.start not in self.state.mro(recv.cls):
            self._attr_of_meta_super(t, recv, attr, out)
            return
        found = self.state.lookup_class_attr(recv.cls, attr, after=t.start)
        if found:
            out.update(self.bind_all(found, recv.cls, recv))
        elif attr in CONTAINER_DUNDERS and (boxes := self.container_boxes(frozenset([t]), attr)):
            out.add(Builtin(CONTAINER_DUNDERS[attr], (boxes,)))
        elif attr == "__new__":
            out.add(Builtin("<container_new>" if self.state.container_kinds(recv.cls)
                            else "object.__new__"))
        elif attr == "__setattr__":
            out.add(Builtin("object.__setattr__", (frozenset([recv]),)))

    def _attr_of_meta_super(self, t: Super, recv: ClassObj, attr: str, out: set[Token]) -> None:
        """Add attribute `attr` of `super(Meta, cls)` (`t`, with `cls` = `recv`) to `out`.

        That is the first definition after `Meta` in the MRO of each metaclass of `cls`, bound
        to `cls`. When no metaclass has one, `__call__`, `__new__` and `__setattr__` fall back
        to those of `type` and `object`.
        """
        found_any = False
        for m in self.state.get_metaclasses(recv.cls):
            found = self.state.lookup_class_attr(m, attr, after=t.start)
            if found:
                found_any = True
                self._bind_meta(found, m, recv, out)
        if found_any:
            return
        if attr == "__call__":
            out.add(Builtin("type.__call__", (frozenset([recv]),)))
        elif attr == "__new__":
            out.add(Builtin("object.__new__"))
        elif attr == "__setattr__":
            out.add(Builtin("object.__setattr__", (frozenset([recv]),)))

    def _method_stub(self, v: Vals, attr: str, site: Site, out: set[Token]) -> None:
        """Add the stub of builtin method `attr` (`METHOD_STUBS`), bound to receiver `v`, to
        `out` when `v` holds a container of a kind with that method, or when `out` is empty.

        Instances of container subclasses, and `super()` in one, stand for their boxes here, so
        `xs.sort(key=...)` and `d.get(k, default)` work on them too.
        """
        recv = v
        boxes = self.container_boxes(v, attr)
        if boxes:
            recv = frozenset(t for t in v if not isinstance(t, Super)) | boxes
        if not out or holds_box(recv, METHOD_KINDS[attr]):
            out.add(Builtin(METHOD_STUBS[attr], (shallow(self, recv, site),)))
