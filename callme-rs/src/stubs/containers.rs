//! Stubs for tuple / zip / list / set / dict and similar constructors, container methods, and
//! `__import__`.

use crate::model::{Alloc, EMPTY, Site, Token, Vals};
use crate::name;
use crate::syntax::Name;

use super::registry::{Args, Host, Registry, boxes_of};

/// Register this module's stubs, in the Python version's order.
pub fn register(r: &mut Registry) {
    r.add(
        &["tuple", "frozenset", "enumerate", "zip", "itertools.chain", "itertools.cycle", "itertools.islice"],
        passthrough,
    );
    r.add(&["list"], list);
    r.add(&["set"], set);
    r.add(&["dict"], dict);
    r.add(
        &[
            "<elements>",
            "list.copy",
            "list.pop",
            "set.copy",
            "set.pop",
            "dict.values",
            "dict.items",
            "dict.keys",
            "dict.copy",
            "dict.pop",
            "dict.popitem",
            "collections.deque.copy",
            "collections.deque.pop",
            "collections.deque.popleft",
        ],
        elements,
    );
    r.add(&["__import__", "importlib.import_module"], import);
    r.add(&["set.union", "set.intersection", "set.symmetric_difference"], set_combine);
    r.add(&["set.difference"], set_difference);
    r.add(&["dict.fromkeys"], dict_fromkeys);
    r.add(&["<dict_fromkeys>"], dict_fromkeys_bound);
    r.add(&["list.append"], list_append);
    r.add(&["list.extend"], list_extend);
    r.add(&["list.insert"], list_insert);
    r.add(&["set.add"], set_add);
    r.add(&["set.update", "set.symmetric_difference_update"], set_update);
    r.add(&["dict.update"], dict_update);
    r.add(&["dict.setdefault"], dict_setdefault);
    r.add(&["collections.deque.append", "collections.deque.appendleft"], deque_append);
    r.add(&["collections.deque.extend", "collections.deque.extendleft"], deque_extend);
}

/// Model `tuple`, `zip`, `enumerate`, `chain` and the like: return every argument's elements.
fn passthrough(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let all = a.all(it.values());
    it.iterate(all, site, false)
}

/// Model `list(xs)`, `set(xs)` or `dict(...)`: the elements and a `Box` of `kind` for this call.
fn container(it: &mut dyn Host, a: &Args, site: Site, kind: Name) -> Vals {
    let all = a.all(it.values());
    let elems = it.iterate(all, site, false);
    let v = it.values();
    let b = v.tok(Token::Box { kind, alloc: Alloc::of(&site) });
    v.add(elems, b)
}

/// Model `list(xs)`.
fn list(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    container(it, a, site, name!("list"))
}

/// Model `set(xs)`.
fn set(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    container(it, a, site, name!("set"))
}

/// Model `dict(...)`.
fn dict(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    container(it, a, site, name!("dict"))
}

/// Model the element methods of containers: return the receiver's elements and any default.
///
/// Covers bound and unbound `d.values()`, `d.items()`, `d.keys()`, `xs.copy()`, `xs.pop(i)`,
/// `d.pop(k, default)` and `d.popitem()`; the receiver is the first argument.
fn elements(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let v = it.values();
    let recv = a.get(v, 0, None);
    let defaults = a.rest(v, 2);
    let r1 = v.union(recv, defaults);
    v.union(r1, a.kwstar.unwrap_or(EMPTY))
}

/// Model `__import__(name)` and `importlib.import_module(name)`: return any program module.
///
/// Strings are not tracked, so the name is unknown: every module of the program may come
/// back, and each one runs (`Host::import_any`). Modules outside the program are not found.
fn import(it: &mut dyn Host, _a: &Args, _site: Site) -> Vals {
    it.import_any()
}

/// Join `vals` into every container `Box` of `kind` in `recv`, unless read-only.
fn store_boxes(it: &mut dyn Host, recv: Vals, kind: Name, vals: Vals) {
    if vals != EMPTY && !it.readonly() {
        for b in boxes_of(it.values(), recv, kind) {
            it.state().add_heap(b, vals);
        }
    }
}

/// Model `s.union(*others)`, `intersection` and `symmetric_difference`: new set of elements.
fn set_combine(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let rest = a.rest(it.values(), 1);
    let elems = it.iterate(rest, site, false);
    let v = it.values();
    let combined = v.union(recv, elems);
    let b = v.tok(Token::Box { kind: name!("set"), alloc: Alloc::of(&site) });
    v.add(combined, b)
}

/// Model `s.difference(*others)`: iterate `others`, return `s`'s elements in a new set.
fn set_difference(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let rest = a.rest(it.values(), 1);
    it.iterate(rest, site, false);
    let v = it.values();
    let recv = a.get(v, 0, None);
    let b = v.tok(Token::Box { kind: name!("set"), alloc: Alloc::of(&site) });
    v.add(recv, b)
}

/// Model `dict.fromkeys(iterable, value=None)`: iterate keys and return `value` in a dict.
fn dict_fromkeys(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let keys = a.get(it.values(), 0, None);
    it.iterate(keys, site, false);
    let v = it.values();
    let val = a.get(v, 1, None);
    let b = v.tok(Token::Box { kind: name!("dict"), alloc: Alloc::of(&site) });
    v.add(val, b)
}

/// Model `d.fromkeys(iterable, value=None)` with receiver `d` bound at position 0.
fn dict_fromkeys_bound(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let keys = a.get(it.values(), 1, None);
    it.iterate(keys, site, false);
    let v = it.values();
    let val = a.get(v, 2, None);
    let b = v.tok(Token::Box { kind: name!("dict"), alloc: Alloc::of(&site) });
    v.add(val, b)
}

/// Model unbound `list.append(xs, x)`: store `x` into `xs`'s list boxes.
fn list_append(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let val = a.get(it.values(), 1, None);
    store_boxes(it, recv, name!("list"), val);
    EMPTY
}

/// Model unbound `list.extend(xs, iterable)`: store the iterable's elements into `xs`.
fn list_extend(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let x = a.get(it.values(), 1, None);
    let elems = it.iterate(x, site, false);
    store_boxes(it, recv, name!("list"), elems);
    EMPTY
}

/// Model unbound `list.insert(xs, index, x)`: store `x` into `xs`'s list boxes.
fn list_insert(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let val = a.get(it.values(), 2, None);
    store_boxes(it, recv, name!("list"), val);
    EMPTY
}

/// Model unbound `set.add(s, x)`: store `x` into `s`'s set boxes.
fn set_add(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let val = a.get(it.values(), 1, None);
    store_boxes(it, recv, name!("set"), val);
    EMPTY
}

/// Model unbound `set.update(s, *others)` and `symmetric_difference_update`.
fn set_update(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let rest = a.rest(it.values(), 1);
    let elems = it.iterate(rest, site, false);
    store_boxes(it, recv, name!("set"), elems);
    EMPTY
}

/// Model unbound `dict.update(d, *others, **kws)`: store values into `d`'s dict boxes.
fn dict_update(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let rest = a.rest(it.values(), 1);
    let elems = it.iterate(rest, site, false);
    let v = it.values();
    let kv = v.union_all(a.kws.values().copied());
    let u1 = v.union(elems, kv);
    let added = v.union(u1, a.kwstar.unwrap_or(EMPTY));
    store_boxes(it, recv, name!("dict"), added);
    EMPTY
}

/// Model unbound `dict.setdefault(d, k, default=None)`: store and return elements + default.
fn dict_setdefault(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let added = a.get(it.values(), 2, Some(name!("default")));
    store_boxes(it, recv, name!("dict"), added);
    it.values().union(recv, added)
}

/// Model unbound `deque.append(dq, x)` and `appendleft`: store `x` into `dq`'s deque boxes.
fn deque_append(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let val = a.get(it.values(), 1, None);
    store_boxes(it, recv, name!("deque"), val);
    EMPTY
}

/// Model unbound `deque.extend(dq, iterable)` and `extendleft`: store elements into `dq`.
fn deque_extend(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let x = a.get(it.values(), 1, None);
    let elems = it.iterate(x, site, false);
    store_boxes(it, recv, name!("deque"), elems);
    EMPTY
}
