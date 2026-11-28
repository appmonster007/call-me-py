"""Stubs for the remaining builtins: tuple, frozenset, enumerate, zip (and itertools.chain,
cycle and islice), list / set / dict, the element methods of containers, and `__import__`.

These are registered after `objects`, as they were before the stubs were split into modules,
so the order of `STUBS` is unchanged.
"""
from __future__ import annotations

from ..model import EMPTY, Alloc, Box, Site, Vals
from .registry import Args, Host, StubFn, boxes_of, stub, union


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


for _kind in ("list", "set", "dict"):
    stub(_kind)(_container(_kind))


@stub("<elements>", "list.copy", "list.pop", "set.copy", "set.pop",
      "dict.values", "dict.items", "dict.keys", "dict.copy", "dict.pop", "dict.popitem",
      "collections.deque.copy", "collections.deque.pop", "collections.deque.popleft")
def _elements(_it: Host, a: Args, _site: Site) -> Vals:
    """Model the element methods of containers: return the receiver's elements and any default.

    Covers bound and unbound `d.values()`, `d.items()`, `d.keys()`, `xs.copy()`, `xs.pop(i)`,
    `d.pop(k, default)` and `d.popitem()`; the receiver is the first argument.
    """
    return a.get(0) | a.rest(2) | (a.kwstar or EMPTY)


@stub("__import__", "importlib.import_module")
def _import(it: Host, _a: Args, _site: Site) -> Vals:
    """Model `__import__(name)` and `importlib.import_module(name)`: return any program module.

    Strings are not tracked, so the name is unknown: every module of the program may come
    back, and each one runs (`Host.import_any`). Modules outside the program are not found.
    """
    return it.import_any()


def _store_boxes(it: Host, recv: Vals, kind: str, vals: Vals) -> None:
    """Join `vals` into every container `Box` of `kind` in `recv`, unless read-only."""
    if vals and not it.readonly:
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


@stub("dict.fromkeys")
def _dict_fromkeys(it: Host, a: Args, site: Site) -> Vals:
    """Model `dict.fromkeys(iterable, value=None)`: iterate keys and return `value` in a dict."""
    it.iterate(a.get(0), site)
    return a.get(1) | frozenset([Box("dict", Alloc.of(site))])


@stub("<dict_fromkeys>")
def _dict_fromkeys_bound(it: Host, a: Args, site: Site) -> Vals:
    """Model `d.fromkeys(iterable, value=None)` with receiver `d` bound at position 0."""
    it.iterate(a.get(1), site)
    return a.get(2) | frozenset([Box("dict", Alloc.of(site))])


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
    """Model unbound `dict.update(d, *others, **kws)`: store values into `d`'s dict boxes."""
    added = it.iterate(a.rest(1), site) | union(a.kws.values()) | (a.kwstar or EMPTY)
    _store_boxes(it, a.get(0), "dict", added)
    return EMPTY


@stub("dict.setdefault")
def _dict_setdefault(it: Host, a: Args, _site: Site) -> Vals:
    """Model unbound `dict.setdefault(d, k, default=None)`: store and return elements + default."""
    added = a.get(2, "default")
    _store_boxes(it, a.get(0), "dict", added)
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
