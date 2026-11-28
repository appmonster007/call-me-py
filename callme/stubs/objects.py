"""Stubs for the builtins of classes and objects: classmethod, staticmethod, super, property,
object, type, `type.__call__`, `object.__new__` and `object.__setattr__`."""
from __future__ import annotations

from ..model import (
    EMPTY,
    Alloc,
    Box,
    ClassMethod,
    ClassObj,
    Instance,
    Property,
    Site,
    StaticMethod,
    Super,
    Token,
    Vals,
)
from .registry import MAX_PARTIAL_DEPTH, Args, Host, shallow, stub


@stub("classmethod")
def _classmethod(it: Host, a: Args, site: Site) -> Vals:
    """Model `classmethod(f)`: wrap each function in a `ClassMethod`, widening too-deep tokens."""
    out: set[Token] = set()
    deep: set[Token] = set()
    for t in a.get(0):
        if isinstance(t, ClassMethod):
            out.add(t)
        elif t.depth >= MAX_PARTIAL_DEPTH:
            deep.add(t)
        else:
            out.add(ClassMethod(t))
    if deep:
        box = Box("widen", Alloc.of(site))
        if not it.readonly:
            it.state.add_heap(box, frozenset(deep))
        out.add(ClassMethod(box))
    return frozenset(out)


@stub("staticmethod")
def _staticmethod(it: Host, a: Args, site: Site) -> Vals:
    """Model `staticmethod(f)`: wrap each function in a `StaticMethod`, widening too-deep tokens."""
    out: set[Token] = set()
    deep: set[Token] = set()
    for t in a.get(0):
        if isinstance(t, StaticMethod):
            out.add(t)
        elif t.depth >= MAX_PARTIAL_DEPTH:
            deep.add(t)
        else:
            out.add(StaticMethod(t))
    if deep:
        box = Box("widen", Alloc.of(site))
        if not it.readonly:
            it.state.add_heap(box, frozenset(deep))
        out.add(StaticMethod(box))
    return frozenset(out)


@stub("super")
def _super(it: Host, a: Args, _site: Site) -> Vals:
    """Model `super()` and `super(C, obj)`: return a `Super` token per start class and receiver.

    The zero-argument form uses the class whose body defines the current function, and the
    value of its first positional parameter (`self` or `cls`). It returns `EMPTY` outside a
    method.
    """
    if not a.pos:  # 0-arg super(): enclosing class + first positional param (self / cls)
        owner = it.info.owner
        if owner is None or not it.info.sig.pos:
            return EMPTY
        recv = it.lookup(it.info.sig.pos[0])
        return frozenset(Super(owner, r) for r in recv if isinstance(r, (ClassObj, Instance)))
    starts = [t.cls for t in a.get(0) if isinstance(t, ClassObj)]
    recvs = [r for r in a.get(1) if isinstance(r, (ClassObj, Instance))]
    return frozenset(Super(s, r) for s in starts for r in recvs)


def property_fn(it: Host, v: Vals, site: Site, kind: str = "widen") -> Vals:
    """Return the accessor functions in `v`, dropping properties and widening too-deep tokens."""
    non_prop = frozenset(t for t in v if not isinstance(t, Property))
    return shallow(it, non_prop, site, kind)


@stub("property")
def _property(it: Host, a: Args, site: Site) -> Vals:
    """Model `property(fget, fset, fdel)`: return one `Property` holding the three accessors."""
    return frozenset([Property(
        property_fn(it, a.get(0, "fget"), site, "widen:fget"),
        property_fn(it, a.get(1, "fset"), site, "widen:fset"),
        property_fn(it, a.get(2, "fdel"), site, "widen:fdel"),
    )])


@stub("<property_getter>")
def _property_getter(it: Host, a: Args, site: Site) -> Vals:
    """Model `prop.getter(f)`: return a copy of each property with `f` as its getter."""
    fn = property_fn(it, a.get(1), site, "widen:fget")
    return frozenset(Property(fn, p.fset, p.fdel) for p in a.get(0) if isinstance(p, Property))


@stub("<property_setter>")
def _property_setter(it: Host, a: Args, site: Site) -> Vals:
    """Model `prop.setter(f)`: return a copy of each property with `f` as its setter."""
    fn = property_fn(it, a.get(1), site, "widen:fset")
    return frozenset(Property(p.fget, fn, p.fdel) for p in a.get(0) if isinstance(p, Property))


@stub("<property_deleter>")
def _property_deleter(it: Host, a: Args, site: Site) -> Vals:
    """Model `prop.deleter(f)`: return a copy of each property with `f` as its deleter."""
    fn = property_fn(it, a.get(1), site, "widen:fdel")
    return frozenset(Property(p.fget, p.fset, fn) for p in a.get(0) if isinstance(p, Property))


@stub("object")
def _object(_it: Host, _a: Args, _site: Site) -> Vals:
    """Model `object()`: return nothing callable."""
    return EMPTY


@stub("type")
def _type(_it: Host, _a: Args, _site: Site) -> Vals:
    """Model `type(...)` as returning nothing: neither `type(x)` nor new classes are tracked."""
    return EMPTY


@stub("type.__call__")
def _type_call(it: Host, a: Args, site: Site) -> Vals:
    """Model the default metaclass call `type.__call__(cls, ...)`: instantiate each class."""
    out = EMPTY
    for tok in a.get(0):
        if isinstance(tok, ClassObj):
            out |= it.instantiate(tok, a.pos[1:], a.star, a.kws, a.kwstar, site)
    return out


@stub("object.__new__")
def _object_new(_it: Host, a: Args, site: Site) -> Vals:
    """Model `object.__new__(cls)`: return a new instance of each class, allocated at this call."""
    return frozenset(Instance(t.cls, Alloc.of(site)) for t in a.get(0) if isinstance(t, ClassObj))


@stub("object.__setattr__")
def _object_setattr(it: Host, a: Args, site: Site) -> Vals:
    """Model `object.__setattr__(obj, name, value)`, which skips a custom `__setattr__`.

    The attribute name is not tracked, so `value` goes to the setter of every data descriptor
    (a property or an object with `__set__`) found in the classes of `obj`'s MRO.
    """
    val = a.get(2)
    for obj in a.get(0):
        if isinstance(obj, Instance):
            seen: set[str] = set()
            for c in it.state.mro(obj.cls):
                for attr, toks in it.state.class_attr_items(c):
                    if attr in seen:
                        continue
                    seen.add(attr)
                    it.invoke_data_descriptor_set(obj, toks, val, site)
    return EMPTY
