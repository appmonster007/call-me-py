//! Stubs for `collections`: defaultdict, deque, the dict- and list-like classes, ChainMap and
//! namedtuple.

use crate::model::{Alloc, EMPTY, Site, Token, Vals};
use crate::name;
use crate::syntax::Name;

use super::containers::new_dict;
use super::registry::{Args, Host, Registry, boxes_of, builtin, builtin_val, call, shallow};

/// Return the name of the hook a defaultdict's value holds, which models `d[k]`.
///
/// The hook stands only for a defaultdict, so it is never a dict key (`State::add_dict_keys`).
pub fn defaultdict_hook() -> Name {
    name!("<defaultdict>")
}

/// Register this module's stubs, in the Python version's order.
pub fn register(r: &mut Registry) {
    r.add(&["collections.defaultdict"], defaultdict);
    r.add(&["<defaultdict>.__getitem__"], defaultdict_getitem);
    r.add(&["<defaultdict>.default_factory"], defaultdict_factory);
    r.add(&["collections.deque"], deque);
    r.add(&["collections.OrderedDict", "collections.Counter", "collections.UserDict"], dict_like);
    r.add(&["collections.UserList"], user_list);
    r.add(&["collections.ChainMap"], chainmap);
    r.add(&["collections.namedtuple"], namedtuple);
    r.add(&["<namedtuple_cls>"], call_namedtuple);
    r.add(&["<namedtuple_cls>._make"], namedtuple_make);
    r.add(&["<namedtuple>._replace"], namedtuple_replace);
    r.add(&["<namedtuple>._asdict"], namedtuple_asdict);
}

/// Return `vals` plus a new container token of `kind` allocated at `site`.
fn with_box(it: &mut dyn Host, vals: Vals, kind: Name, site: Site) -> Vals {
    let v = it.values();
    let b = v.tok(Token::Box { kind, alloc: Alloc::of(&site) });
    v.add(vals, b)
}

/// Model `collections.defaultdict(default_factory=None, ...)`: dict box plus factory hook.
///
/// The other arguments fill it as they fill a `dict` (`new_dict`).
fn defaultdict(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let rest = a.rest(it.values(), 1);
    let (b, vals) = new_dict(it, rest, site);
    let raw_factory = a.pos.first().copied().or(a.star).unwrap_or(EMPTY);
    let factory = shallow(it, raw_factory, site);
    let v = it.values();
    let kv = v.union_all(a.kws.values().copied());
    let e1 = v.union(vals, kv);
    let elems = v.union(e1, a.kwstar.unwrap_or(EMPTY));
    let with = v.add(elems, b);
    if factory == EMPTY {
        return with;
    }
    let bv = v.single(b);
    let hook = builtin(v, defaultdict_hook(), vec![factory, bv], Vec::new());
    v.add(with, hook)
}

/// Model `d[k]` on a `defaultdict`: call `default_factory()`, store the result, return it.
///
/// `k` becomes one of the keys, as a missing key is inserted.
fn defaultdict_getitem(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let res = call(it, a.p(0), &[], site, None);
    if res != EMPTY {
        for b in boxes_of(it.values(), a.p(1), name!("dict")) {
            it.state().add_heap(b, res);
        }
    }
    let key = a.get(it.values(), 2, None);
    it.state().add_dict_keys(a.p(1), key);
    res
}

/// Model calling `d.default_factory(...)`: invoke the factory stored on the `defaultdict`.
fn defaultdict_factory(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    it.apply(a.p(0), a.from(2), a.star, &a.kws, a.kwstar, site)
}

/// Model `collections.deque(iterable=(), maxlen=None)`: elements plus a mutable deque box.
fn deque(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let x = a.get(it.values(), 0, Some(name!("iterable")));
    let elems = it.iterate(x, site, false);
    with_box(it, elems, name!("deque"), site)
}

/// Model dict-like classes in `collections`: a mutable dict box filled as `dict` does.
fn dict_like(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let all = a.all(it.values());
    let (b, vals) = new_dict(it, all, site);
    it.values().add(vals, b)
}

/// Model `collections.UserList`: elements plus a mutable list box.
fn user_list(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let all = a.all(it.values());
    let elems = it.iterate(all, site, false);
    with_box(it, elems, name!("list"), site)
}

/// Model `collections.ChainMap(*maps)`: union of all input maps plus a dict box.
fn chainmap(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let maps = a.rest(it.values(), 0);
    with_box(it, maps, name!("dict"), site)
}

/// Model `collections.namedtuple(..., defaults=...)`: return a namedtuple constructor token.
fn namedtuple(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let d = a.kw(it.values(), name!("defaults"));
    let defaults = shallow(it, d, site);
    builtin_val(it.values(), name!("<namedtuple_cls>"), vec![defaults])
}

/// Model instantiating a `namedtuple` class: return field values plus a `<namedtuple>` token.
fn call_namedtuple(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let elems = a.all(it.values());
    let s = shallow(it, elems, site);
    let v = it.values();
    let tok = builtin(v, name!("<namedtuple>"), vec![s], Vec::new());
    v.add(elems, tok)
}

/// Model `NT._make(iterable)`: return the iterable's elements plus a `<namedtuple>` token.
fn namedtuple_make(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let x = a.get(it.values(), 1, None);
    let elems = it.iterate(x, site, false);
    let s = shallow(it, elems, site);
    let v = it.values();
    let tok = builtin(v, name!("<namedtuple>"), vec![s], Vec::new());
    v.add(elems, tok)
}

/// Model `nt._replace(**kw)`: join updated field values into a new `<namedtuple>` token.
fn namedtuple_replace(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let elems = {
        let v = it.values();
        let kv = v.union_all(a.kws.values().copied());
        let u1 = v.union(a.p(0), kv);
        v.union(u1, a.kwstar.unwrap_or(EMPTY))
    };
    let s = shallow(it, elems, site);
    let v = it.values();
    let tok = builtin(v, name!("<namedtuple>"), vec![s], Vec::new());
    v.add(elems, tok)
}

/// Model `nt._asdict()`: return the namedtuple's field values plus a mutable dict box.
fn namedtuple_asdict(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    with_box(it, a.p(0), name!("dict"), site)
}
