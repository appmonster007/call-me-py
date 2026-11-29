"""Stubs for the remaining builtins: tuple, frozenset, enumerate, zip (and itertools.chain,
cycle and islice), list / set / dict, the element methods of containers, `__import__`, and
the special methods that `super()` reaches in a subclass of a builtin container.

These are registered after `objects`, as they were before the stubs were split into modules,
so the order of `STUBS` is unchanged.
"""
from __future__ import annotations

from ..model import EMPTY, Alloc, Box, ClassObj, Instance, Site, Vals, is_widen_kind
from .registry import Args, Host, StubFn, boxes_of, stub, union, with_keys


@stub("tuple", "frozenset", "enumerate", "zip",
      "itertools.chain", "itertools.cycle", "itertools.islice")
def _passthrough(it: Host, a: Args, site: Site) -> Vals:
    """Model `tuple`, `zip`, `enumerate`, `chain` and the like: return every argument's elements."""
    return it.iterate(a.all(), site)


def _container(kind: str) -> StubFn:
    """Return the stub for `list`, `set` or `dict` (by `kind`), which builds a new container."""
    def fn(it: Host, a: Args, site: Site) -> Vals:
        """Model `list(xs)`, `set(xs)` or `dict(...)`: the elements and a `Box` for this call."""
        return it.iterate(a.all(), site) | frozenset([Box(kind, Alloc.of(site))])
    return fn


for _kind in ("list", "set"):
    stub(_kind)(_container(_kind))


def new_dict(it: Host, src: Vals, site: Site) -> tuple[Box, Vals]:
    """Return a new dict `Box` at `site` built from iterable `src`, and its values.

    A mapping gives its values, and its keys as the box's keys; pairs give their items as both
    (`Host.iter_split`). The values are returned, as a collapsed dict holds them.
    """
    box = Box("dict", Alloc.of(site))
    vals, keys = it.iter_split(src, site)
    it.state.add_dict_keys(frozenset([box]), vals | keys)
    return box, vals


@stub("dict")
def _dict(it: Host, a: Args, site: Site) -> Vals:
    """Model `dict(src, **kws)`: a new dict `Box` and the values of `src` and of the keywords."""
    box, vals = new_dict(it, a.all(), site)
    return vals | frozenset([box])


@stub("<elements>", "list.copy", "list.pop", "set.copy", "set.pop",
      "dict.values", "dict.copy", "dict.pop",
      "collections.deque.copy", "collections.deque.pop", "collections.deque.popleft")
def _elements(_it: Host, a: Args, _site: Site) -> Vals:
    """Model the element methods of containers: return the receiver's elements and any default.

    Covers bound and unbound `d.values()`, `xs.copy()`, `xs.pop(i)` and `d.pop(k, default)`;
    the receiver is the first argument. A dict's keys are not among them.
    """
    return a.get(0) | a.rest(2) | (a.kwstar or EMPTY)


@stub("dict.keys")
def _dict_keys(it: Host, a: Args, site: Site) -> Vals:
    """Model `d.keys()`: the keys of `d`, with a new list `Box`, so that each is an element."""
    return it.state.dict_keys(a.get(0)) | frozenset([Box("list", Alloc.of(site))])


@stub("dict.items", "dict.popitem")
def _dict_items(it: Host, a: Args, _site: Site) -> Vals:
    """Model `d.items()` and `d.popitem()`: the values and the keys of `d`, collapsed as pairs."""
    return with_keys(it, a.get(0))


@stub("__import__", "importlib.import_module")
def _import(it: Host, _a: Args, _site: Site) -> Vals:
    """Model `__import__(name)` and `importlib.import_module(name)`: return any program module.

    Strings are not tracked, so the name is unknown: every module of the program may come
    back, and each one runs (`Host.import_any`). Modules outside the program are not found.
    """
    return it.import_any()


def _store_boxes(it: Host, recv: Vals, kind: str, vals: Vals) -> None:
    """Join `vals` into every container `Box` of `kind` in `recv`."""
    if vals:
        for b in boxes_of(recv, kind):
            it.state.add_heap(b, vals)


@stub("set.union", "set.intersection", "set.symmetric_difference")
def _set_combine(it: Host, a: Args, site: Site) -> Vals:
    """Model `s.union(*others)`, `intersection` and `symmetric_difference`: new set of elements."""
    return a.get(0) | it.iterate(a.rest(1), site) | frozenset([Box("set", Alloc.of(site))])


@stub("set.difference")
def _set_difference(it: Host, a: Args, site: Site) -> Vals:
    """Model `s.difference(*others)`: iterate `others`, return `s`'s elements in a new set."""
    it.iterate(a.rest(1), site)
    return a.get(0) | frozenset([Box("set", Alloc.of(site))])


def _fromkeys(it: Host, keys: Vals, value: Vals, site: Site) -> Vals:
    """Return a new dict `Box` whose keys are the elements of `keys`, with `value`."""
    box = frozenset([Box("dict", Alloc.of(site))])
    it.state.add_dict_keys(box, it.iterate(keys, site))
    return value | box


@stub("dict.fromkeys")
def _dict_fromkeys(it: Host, a: Args, site: Site) -> Vals:
    """Model `dict.fromkeys(iterable, value=None)`: a dict with the elements as its keys."""
    return _fromkeys(it, a.get(0), a.get(1), site)


@stub("<dict_fromkeys>")
def _dict_fromkeys_bound(it: Host, a: Args, site: Site) -> Vals:
    """Model `d.fromkeys(iterable, value=None)` with receiver `d` bound at position 0."""
    return _fromkeys(it, a.get(1), a.get(2), site)


@stub("list.append")
def _list_append(it: Host, a: Args, _site: Site) -> Vals:
    """Model unbound `list.append(xs, x)`: store `x` into `xs`'s list boxes."""
    _store_boxes(it, a.get(0), "list", a.get(1))
    return EMPTY


@stub("list.extend")
def _list_extend(it: Host, a: Args, site: Site) -> Vals:
    """Model unbound `list.extend(xs, iterable)`: store the iterable's elements into `xs`."""
    _store_boxes(it, a.get(0), "list", it.iterate(a.get(1), site))
    return EMPTY


@stub("list.insert")
def _list_insert(it: Host, a: Args, _site: Site) -> Vals:
    """Model unbound `list.insert(xs, index, x)`: store `x` into `xs`'s list boxes."""
    _store_boxes(it, a.get(0), "list", a.get(2))
    return EMPTY


@stub("set.add")
def _set_add(it: Host, a: Args, _site: Site) -> Vals:
    """Model unbound `set.add(s, x)`: store `x` into `s`'s set boxes."""
    _store_boxes(it, a.get(0), "set", a.get(1))
    return EMPTY


@stub("set.update", "set.symmetric_difference_update")
def _set_update(it: Host, a: Args, site: Site) -> Vals:
    """Model unbound `set.update(s, *others)` and `symmetric_difference_update`."""
    _store_boxes(it, a.get(0), "set", it.iterate(a.rest(1), site))
    return EMPTY


@stub("dict.update")
def _dict_update(it: Host, a: Args, site: Site) -> Vals:
    """Model unbound `dict.update(d, *others, **kws)`: store values and keys into `d`'s dicts.

    A mapping gives its values and its keys, pairs their items as both (`Host.iter_split`).
    """
    vals, keys = it.iter_split(a.rest(1), site)
    _store_boxes(it, a.get(0), "dict", vals | union(a.kws.values()) | (a.kwstar or EMPTY))
    it.state.add_dict_keys(a.get(0), vals | keys)
    return EMPTY


@stub("dict.setdefault")
def _dict_setdefault(it: Host, a: Args, _site: Site) -> Vals:
    """Model unbound `dict.setdefault(d, k, default=None)`: store and return elements + default.

    `k` becomes one of `d`'s keys.
    """
    added = a.get(2, "default")
    _store_boxes(it, a.get(0), "dict", added)
    it.state.add_dict_keys(a.get(0), a.get(1))
    return a.get(0) | added


@stub("collections.deque.append", "collections.deque.appendleft")
def _deque_append(it: Host, a: Args, _site: Site) -> Vals:
    """Model unbound `deque.append(dq, x)` and `appendleft`: store `x` into `dq`'s deque boxes."""
    _store_boxes(it, a.get(0), "deque", a.get(1))
    return EMPTY


@stub("collections.deque.extend", "collections.deque.extendleft")
def _deque_extend(it: Host, a: Args, site: Site) -> Vals:
    """Model unbound `deque.extend(dq, iterable)` and `extendleft`: store elements into `dq`."""
    _store_boxes(it, a.get(0), "deque", it.iterate(a.get(1), site))
    return EMPTY


def _own_boxes(recv: Vals) -> list[Box]:
    """Return the container boxes in `recv`, leaving out the internal widening boxes."""
    return [t for t in recv if isinstance(t, Box) and not is_widen_kind(t.kind)]


@stub("<container_init>")
def _container_init(it: Host, a: Args, site: Site) -> Vals:
    """Model `super().__init__(iterable, **kws)` in a container subclass: store the elements.

    The receiver is the box the instance stands for (`State.backing_boxes`). The elements of
    the iterable, and the keyword values as a dict takes them, are stored into it. A dict
    takes the iterable's keys as its keys (`Host.iter_split`), any other container as elements.
    """
    vals, keys = it.iter_split(a.rest(1), site)
    extra = union(a.kws.values()) | (a.kwstar or EMPTY)
    for b in _own_boxes(a.get(0)):
        if b.kind == "dict":
            it.state.add_dict_keys(frozenset([b]), vals | keys)
            added = vals | extra
        else:
            added = vals | it.state.deref(keys) | extra
        if added:
            it.state.add_heap(b, added)
    return EMPTY


@stub("<container_setitem>")
def _container_setitem(it: Host, a: Args, _site: Site) -> Vals:
    """Model `super().__setitem__(key, value)` in a container subclass: store the value.

    The key becomes one of the keys of a dict.
    """
    value = a.get(2)
    if value:
        for b in _own_boxes(a.get(0)):
            it.state.add_heap(b, value)
    it.state.add_dict_keys(a.get(0), a.get(1))
    return EMPTY


@stub("<container_new>")
def _container_new(it: Host, a: Args, site: Site) -> Vals:
    """Model `super().__new__(cls, iterable)` in a container subclass, as `tuple.__new__` does.

    Return a new instance of each class, allocated at this call, with the elements of the
    iterable stored into the boxes it stands for.
    """
    out: set[Instance] = set()
    elems = it.iterate(a.rest(1), site)
    for t in a.get(0):
        if isinstance(t, ClassObj):
            alloc = Alloc.of(site)
            out.add(Instance(t.cls, alloc))
            if elems:
                for k in it.state.container_kinds(t.cls):
                    it.state.add_heap(Box(k, alloc), elems)
    return frozenset(out)
