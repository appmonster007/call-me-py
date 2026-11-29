"""Layer 4 of the interpreter, `AttributeLayer`: attribute reads."""
from __future__ import annotations

import ast
from abc import ABC

from ...frontend import make_site
from ...model import (
    EMPTY,
    Alloc,
    BoundMethod,
    Box,
    Builtin,
    ClassObj,
    Closure,
    Instance,
    Module,
    Property,
    Site,
    Super,
    Token,
    Vals,
)
from ...stubs import (BUILTIN_NAMES, CONTAINER_DUNDERS, METHOD_KINDS, METHOD_STUBS, STUBS,
                      STUB_MODULES, STUB_PACKAGES, holds_box, shallow)
from .calls import CallLayer


class AttributeLayer(CallLayer, ABC):
    """Layer 4: attribute reads. Methods and binding, descriptors and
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
        self.state.read(("inst", inst))
        if attr in self.state.inst_attrs.get(inst, {}) or self.state.surely_has_class_attr(inst.cls, attr):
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
        return self.attr_value(v, e.attr, make_site(self.info.id, e, "attr"))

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
                    full = f"{t.name}.{attr}"
                    if full in STUBS or full in STUB_MODULES or full in STUB_PACKAGES:
                        out.add(Builtin(full, t.bound, t.bound_kw))
                    elif t.name == "builtins" and attr in BUILTIN_NAMES:
                        out.add(Builtin(attr))
                    elif t.name in ("<partial>", "<partial*>", "<partialmethod>", "<partialmethod*>"):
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
                    elif t.name == "<namedtuple>":
                        out.update(self.state.deref(t.bound[0]))
                elif isinstance(t, Module):
                    out.update(self.module_attr(t.name, attr))
                elif isinstance(t, Property):
                    if attr in ("getter", "setter", "deleter"):
                        out.add(Builtin(f"<property_{attr}>", (shallow(self, frozenset([t]), site),)))
                    elif attr == "fget":
                        out.update(self.state.deref(t.fget))
                    elif attr == "fset":
                        out.update(self.state.deref(t.fset))
                    elif attr == "fdel":
                        out.update(self.state.deref(t.fdel))
                elif isinstance(t, ClassObj):
                    cls_vals = self.state.lookup_class_attr(t.cls, attr)
                    for attr_tok in cls_vals:
                        if isinstance(attr_tok, Instance):
                            get_fn = self.state.lookup_class_attr(attr_tok.cls, "__get__")
                            if get_fn:
                                bound = self.bind_all(get_fn, attr_tok.cls, attr_tok)
                                out.update(self.apply(bound, [EMPTY, frozenset([t])], None, {}, None, site))
                                continue
                        out.update(self.bind_one(attr_tok, t.cls, t))
                    if not self.state.surely_has_class_attr(t.cls, attr):
                        for m in self.state.get_metaclasses(t.cls):
                            for attr_tok in self.state.lookup_class_attr(m, attr):
                                if isinstance(attr_tok, Closure):
                                    out.add(BoundMethod(attr_tok, t))
                                else:
                                    out.update(self.bind_one(attr_tok, m, t))
                elif isinstance(t, Instance):
                    self.state.read(("inst", t))
                    out.update(self.state.inst_attrs.get(t, {}).get(attr, EMPTY))
                    cls_vals = self.state.lookup_class_attr(t.cls, attr)
                    fgets = EMPTY
                    for attr_tok in cls_vals:
                        if isinstance(attr_tok, Property):
                            fgets |= attr_tok.fget
                        elif isinstance(attr_tok, Instance):
                            get_fn = self.state.lookup_class_attr(attr_tok.cls, "__get__")
                            if get_fn:
                                bound = self.bind_all(get_fn, attr_tok.cls, attr_tok)
                                out.update(self.apply(
                                    bound, [frozenset([t]), frozenset([ClassObj(t.cls)])],
                                    None, {}, None, site))
                            else:
                                out.add(attr_tok)
                        else:
                            out.update(self.bind_one(attr_tok, t.cls, t))
                    fgets = self.state.deref(fgets)
                    if fgets:
                        out.update(self.apply(fgets, [frozenset([t])], None, {}, None, site))
                    if not self._has_instance_attr(t, attr):
                        getattr_fn = self.state.lookup_class_attr(t.cls, "__getattr__")
                        if getattr_fn:
                            bound = self.bind_all(getattr_fn, t.cls, t)
                            out.update(self.apply(bound, [EMPTY], None, {}, None, site))
                elif isinstance(t, Super):
                    if isinstance(t.receiver, ClassObj) and t.start not in self.state.mro(t.receiver.cls):
                        # Metaclass super(Meta, Cls): walk Cls's metaclass MRO after Meta
                        metas = self.state.get_metaclasses(t.receiver.cls)
                        found_any = False
                        for m in metas:
                            found = self.state.lookup_class_attr(m, attr, after=t.start)
                            if found:
                                found_any = True
                                for attr_tok in found:
                                    if isinstance(attr_tok, Closure):
                                        out.add(BoundMethod(attr_tok, t.receiver))
                                    else:
                                        out.update(self.bind_one(attr_tok, m, t.receiver))
                        if not found_any:
                            if attr == "__call__":
                                out.add(Builtin("type.__call__", (frozenset([t.receiver]),)))
                            elif attr == "__new__":
                                out.add(Builtin("object.__new__"))
                            elif attr == "__setattr__":
                                out.add(Builtin("object.__setattr__", (frozenset([t.receiver]),)))
                    else:
                        found = self.state.lookup_class_attr(t.receiver.cls, attr, after=t.start)
                        if found:
                            out.update(self.bind_all(found, t.receiver.cls, t.receiver))
                        elif attr in CONTAINER_DUNDERS and (
                                boxes := self.container_boxes(frozenset([t]), attr)):
                            out.add(Builtin(CONTAINER_DUNDERS[attr], (boxes,)))
                        elif attr == "__new__":
                            out.add(Builtin("<container_new>"
                                            if self.state.container_kinds(t.receiver.cls)
                                            else "object.__new__"))
                        elif attr == "__setattr__":
                            out.add(Builtin("object.__setattr__", (frozenset([t.receiver]),)))
        finally:
            self._weak_depth -= 1
        # xs.sort(key=...), d.get(k, default): on a container, or when nothing else matched
        if attr in METHOD_STUBS:
            recv = v
            boxes = self.container_boxes(v, attr)  # container subclass instances, super()
            if boxes:
                recv = frozenset(t for t in v if not isinstance(t, Super)) | boxes
            if not out or holds_box(recv, METHOD_KINDS[attr]):
                out.add(Builtin(METHOD_STUBS[attr], (shallow(self, recv, site),)))
        return frozenset(out)
