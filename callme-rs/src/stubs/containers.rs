//! Stubs for tuple / zip / list / set / dict and similar constructors, container methods,
//! `__import__`, and the special methods that `super()` reaches in a subclass of a builtin
//! container.

use crate::model::{Alloc, EMPTY, Site, TokId, Token, Vals, is_widen_kind};
use crate::name;
use crate::syntax::Name;

use super::registry::{Args, Host, Registry, boxes_of, with_keys};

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
            "dict.copy",
            "dict.pop",
            "collections.deque.copy",
            "collections.deque.pop",
            "collections.deque.popleft",
        ],
        elements,
    );
    r.add(&["dict.keys"], dict_keys);
    r.add(&["dict.items", "dict.popitem"], dict_items);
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
    r.add(&["<container_init>"], container_init);
    r.add(&["<container_setitem>"], container_setitem);
    r.add(&["<container_new>"], container_new);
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

/// Return a new dict `Box` at `site` built from iterable `src`, and its values.
///
/// A mapping gives its values, and its keys as the box's keys; pairs give their items as both
/// (`Host::iter_split`). The values are returned, as a collapsed dict holds them.
pub fn new_dict(it: &mut dyn Host, src: Vals, site: Site) -> (TokId, Vals) {
    let (vals, keys) = it.iter_split(src, site);
    let v = it.values();
    let b = v.tok(Token::Box { kind: name!("dict"), alloc: Alloc::of(&site) });
    let bv = v.of(vec![b]);
    let all = v.union(vals, keys);
    it.state().add_dict_keys(bv, all);
    (b, vals)
}

/// Model `dict(src, **kws)`: a new dict `Box` and the values of `src` and of the keywords.
fn dict(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let all = a.all(it.values());
    let (b, vals) = new_dict(it, all, site);
    it.values().add(vals, b)
}

/// Model the element methods of containers: return the receiver's elements and any default.
///
/// Covers bound and unbound `d.values()`, `xs.copy()`, `xs.pop(i)` and `d.pop(k, default)`;
/// the receiver is the first argument. A dict's keys are not among them.
fn elements(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let v = it.values();
    let recv = a.get(v, 0, None);
    let defaults = a.rest(v, 2);
    let r1 = v.union(recv, defaults);
    v.union(r1, a.kwstar.unwrap_or(EMPTY))
}

/// Model `d.keys()`: the keys of `d`, with a new list `Box`, so that each is an element.
fn dict_keys(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let keys = it.state().dict_keys(recv);
    let v = it.values();
    let b = v.tok(Token::Box { kind: name!("list"), alloc: Alloc::of(&site) });
    v.add(keys, b)
}

/// Model `d.items()` and `d.popitem()`: the values and the keys of `d`, collapsed as pairs.
fn dict_items(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    with_keys(it, recv)
}

/// Model `__import__(name)` and `importlib.import_module(name)`: return any program module.
///
/// Strings are not tracked, so the name is unknown: every module of the program may come
/// back, and each one runs (`Host::import_any`). Modules outside the program are not found.
fn import(it: &mut dyn Host, _a: &Args, _site: Site) -> Vals {
    it.import_any()
}

/// Join `vals` into every container `Box` of `kind` in `recv`.
fn store_boxes(it: &mut dyn Host, recv: Vals, kind: Name, vals: Vals) {
    if vals != EMPTY {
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

/// Return a new dict `Box` whose keys are the elements of `keys`, with `value`.
fn fromkeys(it: &mut dyn Host, keys: Vals, value: Vals, site: Site) -> Vals {
    let elems = it.iterate(keys, site, false);
    let v = it.values();
    let b = v.tok(Token::Box { kind: name!("dict"), alloc: Alloc::of(&site) });
    let bv = v.of(vec![b]);
    it.state().add_dict_keys(bv, elems);
    it.values().union(value, bv)
}

/// Model `dict.fromkeys(iterable, value=None)`: a dict with the elements as its keys.
fn dict_fromkeys(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let keys = a.get(it.values(), 0, None);
    let value = a.get(it.values(), 1, None);
    fromkeys(it, keys, value, site)
}

/// Model `d.fromkeys(iterable, value=None)` with receiver `d` bound at position 0.
fn dict_fromkeys_bound(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let keys = a.get(it.values(), 1, None);
    let value = a.get(it.values(), 2, None);
    fromkeys(it, keys, value, site)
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

/// Model unbound `dict.update(d, *others, **kws)`: store values and keys into `d`'s dicts.
///
/// A mapping gives its values and its keys, pairs their items as both (`Host::iter_split`).
fn dict_update(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let rest = a.rest(it.values(), 1);
    let (vals, keys) = it.iter_split(rest, site);
    let v = it.values();
    let kv = v.union_all(a.kws.values().copied());
    let u1 = v.union(vals, kv);
    let added = v.union(u1, a.kwstar.unwrap_or(EMPTY));
    store_boxes(it, recv, name!("dict"), added);
    let all = it.values().union(vals, keys);
    it.state().add_dict_keys(recv, all);
    EMPTY
}

/// Model unbound `dict.setdefault(d, k, default=None)`: store and return elements + default.
///
/// `k` becomes one of `d`'s keys.
fn dict_setdefault(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let recv = a.get(it.values(), 0, None);
    let added = a.get(it.values(), 2, Some(name!("default")));
    store_boxes(it, recv, name!("dict"), added);
    let key = a.get(it.values(), 1, None);
    it.state().add_dict_keys(recv, key);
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

/// Return the container boxes in `recv`, leaving out the internal widening boxes.
fn own_boxes(it: &mut dyn Host, recv: Vals) -> Vec<TokId> {
    let v = it.values();
    v.slice(recv)
        .iter()
        .copied()
        .filter(|&t| matches!(v.get(t), Token::Box { kind, .. } if !is_widen_kind(kind)))
        .collect()
}

/// Model `super().__init__(iterable, **kws)` in a container subclass: store the elements.
///
/// The receiver is the box the instance stands for (`State::backing_boxes`). The elements of
/// the iterable, and the keyword values as a dict takes them, are stored into it. A dict
/// takes the iterable's keys as its keys (`Host::iter_split`), any other container as elements.
fn container_init(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let rest = a.rest(it.values(), 1);
    let (vals, keys) = it.iter_split(rest, site);
    let v = it.values();
    let kw = v.union_all(a.kws.values().copied());
    let extra = v.union(kw, a.kwstar.unwrap_or(EMPTY));
    let recv = a.get(it.values(), 0, None);
    for b in own_boxes(it, recv) {
        let added = if matches!(it.values().get(b), Token::Box { kind, .. } if &**kind == "dict") {
            let v = it.values();
            let bv = v.of(vec![b]);
            let all = v.union(vals, keys);
            it.state().add_dict_keys(bv, all);
            it.values().union(vals, extra)
        } else {
            let dk = it.state().deref(keys);
            let v = it.values();
            let u = v.union(vals, dk);
            v.union(u, extra)
        };
        if added != EMPTY {
            it.state().add_heap(b, added);
        }
    }
    EMPTY
}

/// Model `super().__setitem__(key, value)` in a container subclass: store the value.
///
/// The key becomes one of the keys of a dict.
fn container_setitem(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let value = a.get(it.values(), 2, None);
    let recv = a.get(it.values(), 0, None);
    if value != EMPTY {
        for b in own_boxes(it, recv) {
            it.state().add_heap(b, value);
        }
    }
    let key = a.get(it.values(), 1, None);
    it.state().add_dict_keys(recv, key);
    EMPTY
}

/// Model `super().__new__(cls, iterable)` in a container subclass, as `tuple.__new__` does.
///
/// Return a new instance of each class, allocated at this call, with the elements of the
/// iterable stored into the boxes it stands for.
fn container_new(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let rest = a.rest(it.values(), 1);
    let elems = it.iterate(rest, site, false);
    let recv = a.get(it.values(), 0, None);
    let mut out: Vec<TokId> = Vec::new();
    for i in 0..it.values().slice(recv).len() {
        let t = it.values().slice(recv)[i];
        let Token::ClassObj(cls) = *it.values().get(t) else {
            continue;
        };
        let alloc = Alloc::of(&site);
        out.push(it.values().tok(Token::Instance { cls, alloc: Some(alloc) }));
        if elems != EMPTY {
            for &kind in it.state().container_kinds(cls).iter() {
                let b = it.values().tok(Token::Box { kind, alloc });
                it.state().add_heap(b, elems);
            }
        }
    }
    it.values().of(out)
}
