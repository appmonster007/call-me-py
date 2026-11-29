"""Stubs for `collections`: defaultdict, deque, OrderedDict / Counter / UserDict, UserList,
ChainMap and namedtuple."""
from __future__ import annotations

from typing import Final

from ..model import EMPTY, Alloc, Box, Builtin, Site, Vals
from .containers import new_dict
from .registry import Args, Host, boxes_of, call, shallow, stub, union

# the name of the hook a defaultdict's value holds, which models `d[k]`; it stands only for a
# defaultdict, so it is never a dict key (`State.add_dict_keys`)
DEFAULTDICT_HOOK: Final = "<defaultdict>"


@stub("collections.defaultdict")
def _defaultdict(it: Host, a: Args, site: Site) -> Vals:
    """Model `collections.defaultdict(default_factory=None, ...)`: dict box plus factory hook.

    The other arguments fill it as they fill a `dict` (`new_dict`).
    """
    box, vals = new_dict(it, a.rest(1), site)
    factory = shallow(it, a.pos[0] if a.pos else (a.star or EMPTY), site)
    elems = vals | union(a.kws.values()) | (a.kwstar or EMPTY)
    if factory:
        return elems | frozenset([box, Builtin(DEFAULTDICT_HOOK, (factory, frozenset([box])))])
    return elems | frozenset([box])


@stub("<defaultdict>.__getitem__")
def _defaultdict_getitem(it: Host, a: Args, site: Site) -> Vals:
    """Model `d[k]` on a `defaultdict`: call `default_factory()`, store the result, return it.

    `k` becomes one of the keys, as a missing key is inserted.
    """
    res = call(it, a.pos[0], [], site)
    if res:
        for b in boxes_of(a.pos[1], "dict"):
            it.state.add_heap(b, res)
    it.state.add_dict_keys(a.pos[1], a.get(2))
    return res


@stub("<defaultdict>.default_factory")
def _defaultdict_factory(it: Host, a: Args, site: Site) -> Vals:
    """Model calling `d.default_factory(...)`: invoke the factory stored on the `defaultdict`."""
    return it.apply(a.pos[0], a.pos[2:], a.star, a.kws, a.kwstar, site)


@stub("collections.deque")
def _deque(it: Host, a: Args, site: Site) -> Vals:
    """Model `collections.deque(iterable=(), maxlen=None)`: elements plus a mutable deque box."""
    return it.iterate(a.get(0, "iterable"), site) | frozenset([Box("deque", Alloc.of(site))])


@stub("collections.OrderedDict", "collections.Counter", "collections.UserDict")
def _dict_like(it: Host, a: Args, site: Site) -> Vals:
    """Model dict-like classes in `collections`: a mutable dict box filled as `dict` does."""
    box, vals = new_dict(it, a.all(), site)
    return vals | frozenset([box])


@stub("collections.UserList")
def _user_list(it: Host, a: Args, site: Site) -> Vals:
    """Model `collections.UserList`: elements plus a mutable list box."""
    return it.iterate(a.all(), site) | frozenset([Box("list", Alloc.of(site))])


@stub("collections.ChainMap")
def _chainmap(_it: Host, a: Args, site: Site) -> Vals:
    """Model `collections.ChainMap(*maps)`: union of all input maps plus a dict box."""
    return a.rest(0) | frozenset([Box("dict", Alloc.of(site))])


@stub("collections.namedtuple")
def _namedtuple(it: Host, a: Args, site: Site) -> Vals:
    """Model `collections.namedtuple(..., defaults=...)`: return a namedtuple constructor token."""
    defaults = shallow(it, a.kw("defaults"), site)
    return frozenset([Builtin("<namedtuple_cls>", (defaults,))])


@stub("<namedtuple_cls>")
def _call_namedtuple(it: Host, a: Args, site: Site) -> Vals:
    """Model instantiating a `namedtuple` class: return field values plus a `<namedtuple>` token."""
    elems = a.all()
    return elems | frozenset([Builtin("<namedtuple>", (shallow(it, elems, site),))])


@stub("<namedtuple_cls>._make")
def _namedtuple_make(it: Host, a: Args, site: Site) -> Vals:
    """Model `NT._make(iterable)`: return the iterable's elements plus a `<namedtuple>` token."""
    elems = it.iterate(a.get(1), site)
    return elems | frozenset([Builtin("<namedtuple>", (shallow(it, elems, site),))])


@stub("<namedtuple>._replace")
def _namedtuple_replace(it: Host, a: Args, site: Site) -> Vals:
    """Model `nt._replace(**kw)`: join updated field values into a new `<namedtuple>` token."""
    elems = a.pos[0] | union(a.kws.values()) | (a.kwstar or EMPTY)
    return elems | frozenset([Builtin("<namedtuple>", (shallow(it, elems, site),))])


@stub("<namedtuple>._asdict")
def _namedtuple_asdict(_it: Host, a: Args, site: Site) -> Vals:
    """Model `nt._asdict()`: return the namedtuple's field values plus a mutable dict box."""
    return a.pos[0] | frozenset([Box("dict", Alloc.of(site))])
