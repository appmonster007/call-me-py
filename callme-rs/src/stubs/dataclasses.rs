//! Stubs for `dataclasses`: the decorator, `field`, the generated `__init__`, `replace`,
//! `asdict`, `astuple` and `make_dataclass`.

use indexmap::IndexMap;
use rustc_hash::{FxBuildHasher, FxHashSet};

use crate::frontend::{DataField, NameSet};
use crate::model::{Alloc, ClassId, EMPTY, Site, TokId, Token, ValBuilder, Vals, is_widen_box};
use crate::name;
use crate::syntax::Name;

use super::registry::{Args, Host, Kws, Registry, builtin_val, call, shallow_kind};

/// Register this module's stubs, in the Python version's order.
pub fn register(r: &mut Registry) {
    r.add(&["dataclasses.dataclass"], dataclass);
    r.add(&["<dataclass>"], dataclass_deco);
    r.add(&["dataclasses.field"], field);
    r.add(&["<dataclass_init>"], dataclass_init);
    r.add(&["dataclasses.replace"], replace);
    r.add(&["dataclasses.asdict"], asdict);
    r.add(&["dataclasses.astuple"], astuple);
    r.add(&["dataclasses.make_dataclass"], make_dataclass);
}

/// Make each class in `cls_vals` a dataclass, and return the classes.
///
/// Each one is marked with a `__dataclass_fields__` class attribute, which `fields` looks for
/// along the MRO, and gets a generated `<dataclass_init>` bound to it as its `__init__`,
/// unless it surely defines its own.
fn apply_dataclass(it: &mut dyn Host, cls_vals: Vals) -> Vals {
    for &t in it.values().toks(cls_vals).iter() {
        let Token::ClassObj(c) = *it.values().get(t) else {
            continue;
        };
        let mark = builtin_val(it.values(), name!("<dataclass_fields>"), Vec::new());
        it.state().add_class_attr(c, name!("__dataclass_fields__"), mark, true);
        if !it.state().surely_has_own_class_attr(c, name!("__init__")) {
            let owner = it.values().single(t);
            let init = builtin_val(it.values(), name!("<dataclass_init>"), vec![owner]);
            it.state().add_class_attr(c, name!("__init__"), init, true);
        }
    }
    cls_vals
}

/// Return the fields of dataclass `cls`, its dataclass bases' first, for each of its MROs.
///
/// Each MRO is walked from the far end, as `dataclasses` does, so a field that a subclass
/// declares again keeps the place of its first declaration and takes the subclass's flags.
/// A class has one MRO unless a base expression may be one of several classes.
pub fn field_lists(it: &mut dyn Host, cls: ClassId) -> Vec<Vec<DataField>> {
    let mut out: Vec<Vec<DataField>> = Vec::new();
    for order in it.state().mros(cls) {
        let mut found: IndexMap<Name, DataField, FxBuildHasher> = IndexMap::default();
        for &c in order.iter().rev() {
            if it.state().has_own_class_attr(c, name!("__dataclass_fields__")) {
                for &f in &it.prog().class(c).fields {
                    found.insert(f.name, f);
                }
            }
        }
        let fs: Vec<DataField> = found.into_values().collect();
        if !out.contains(&fs) {
            out.push(fs);
        }
    }
    out
}

/// Return the fields of dataclass `cls` in any of its MROs, each name once (`field_lists`).
pub fn fields(it: &mut dyn Host, cls: ClassId) -> Vec<DataField> {
    let mut out: IndexMap<Name, DataField, FxBuildHasher> = IndexMap::default();
    for fs in field_lists(it, cls) {
        for f in fs {
            out.entry(f.name).or_insert(f);
        }
    }
    out.into_values().collect()
}

/// Return the `__match_args__` that `@dataclass` gives class `cls`, one per MRO, or None.
///
/// It is None when `cls` itself is no dataclass. The names are those of its fields that are
/// positional `__init__` parameters, in order (`field_lists`).
pub fn dataclass_match_args(it: &mut dyn Host, cls: ClassId) -> Option<Vec<Vec<Name>>> {
    if !it.state().has_own_class_attr(cls, name!("__dataclass_fields__")) {
        return None;
    }
    let positional = |fs: Vec<DataField>| fs.into_iter().filter(|f| f.init && !f.kw_only).map(|f| f.name).collect();
    Some(field_lists(it, cls).into_iter().map(positional).collect())
}

/// Return True if `cls` or a class it inherits from is a dataclass.
fn is_dataclass(it: &mut dyn Host, cls: ClassId) -> bool {
    it.state().lookup_class_attr(cls, name!("__dataclass_fields__"), None) != EMPTY
}

/// Return the factory and the default of a `<dataclass_field>` token, or None for another token.
fn field_parts(it: &mut dyn Host, tok: TokId) -> Option<(Vals, Vals)> {
    match it.values().get(tok) {
        Token::Builtin { name, bound, .. } if *name == name!("<dataclass_field>") => Some((bound[0], bound[1])),
        _ => None,
    }
}

/// Return the value field `name` of dataclass `cls` gets when no argument supplies it.
///
/// A `field(default_factory=...)` has its factory called, and a `field(default=...)` gives the
/// default. Any other class attribute is the default itself.
fn missing_value(it: &mut dyn Host, cls: ClassId, name: Name, site: Site) -> Vals {
    let mut out = ValBuilder::new();
    let attr = it.state().lookup_class_attr(cls, name, None);
    for &tok in it.values().toks(attr).iter() {
        match field_parts(it, tok) {
            Some((factory, default)) => {
                let f = it.state().deref(factory);
                let made = call(it, f, &[], site, None);
                let d = it.state().deref(default);
                out.push(made);
                out.push(d);
            }
            None => out.push_tok(it.values(), tok),
        }
    }
    out.finish(it.values())
}

/// Call `__post_init__` on instance token `obj` with the `InitVar` values, if its class has one.
///
/// It is bound as Python binds it: to the class for a classmethod, unbound for a
/// staticmethod, and to the instance otherwise.
fn post_init(it: &mut dyn Host, obj: TokId, cls: ClassId, initvars: &[Vals], site: Site) {
    let post = it.state().lookup_class_attr(cls, name!("__post_init__"), None);
    if post == EMPTY {
        return;
    }
    let cls_obj = it.values().tok(Token::ClassObj(cls));
    let mut bound: Vec<TokId> = Vec::new();
    for &t in it.values().toks(post).iter() {
        match *it.values().get(t) {
            Token::ClassMethod(f) => {
                let b = it.values().tok(Token::BoundMethod { func: f, receiver: cls_obj });
                bound.push(b);
            }
            Token::StaticMethod(f) => {
                if is_widen_box(it.values(), f) {
                    let fv = it.values().single(f);
                    let d = it.state().deref(fv);
                    bound.extend(it.values().slice(d));
                } else {
                    bound.push(f);
                }
            }
            _ => {
                let b = it.values().tok(Token::BoundMethod { func: t, receiver: obj });
                bound.push(b);
            }
        }
    }
    let callee = it.values().of(bound);
    it.apply(callee, initvars, None, &Kws::default(), None, site);
}

/// Model `dataclasses.dataclass` used bare or with options.
///
/// `@dataclass` applied to a class turns it into a dataclass at once. `@dataclass(...)` with
/// options returns the `<dataclass>` decorator, which does the same when it is applied. The
/// options are ignored: `kw_only=True` only makes positional arguments raise.
fn dataclass(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let cls = a.p(0);
    let v = it.values();
    if v.slice(cls).iter().any(|&t| matches!(v.get(t), Token::ClassObj(_))) {
        return apply_dataclass(it, cls);
    }
    builtin_val(it.values(), name!("<dataclass>"), Vec::new())
}

/// Apply the `<dataclass>` decorator returned by `dataclass(...)` to a class.
fn dataclass_deco(it: &mut dyn Host, a: &Args, _site: Site) -> Vals {
    let c = a.get(it.values(), 0, None);
    apply_dataclass(it, c)
}

/// Model `dataclasses.field(default=..., default_factory=...)`: record factory and default.
fn field(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let f = a.kw(it.values(), name!("default_factory"));
    let factory = shallow_kind(it, f, site, name!("widen:factory"));
    let d = a.kw(it.values(), name!("default"));
    let default = shallow_kind(it, d, site, name!("widen:default"));
    if factory == EMPTY && default == EMPTY {
        return EMPTY;
    }
    builtin_val(it.values(), name!("<dataclass_field>"), vec![factory, default])
}

/// Join `vals` into the value of `name` in `given`.
fn give(it: &mut dyn Host, given: &mut IndexMap<Name, Vals, FxBuildHasher>, name: Name, vals: Vals) {
    let old = given.get(&name).copied().unwrap_or(EMPTY);
    let new = it.values().union(old, vals);
    given.insert(name, new);
}

/// Model the `__init__` that `@dataclass` generates: bind the arguments to the fields.
///
/// The bound class comes first, then the instance. The arguments are bound to the fields of
/// each MRO of the class in turn (`field_lists`, `bind_fields`).
fn dataclass_init(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let owners = a.get(it.values(), 0, None);
    for &owner in it.values().toks(owners).iter() {
        if let Token::ClassObj(cls) = *it.values().get(owner) {
            for fs in field_lists(it, cls) {
                bind_fields(it, cls, &fs, a, site);
            }
        }
    }
    EMPTY
}

/// Bind the arguments of a generated `__init__` call to fields `fs` of dataclass `cls`.
///
/// Positional arguments go to the fields that are init parameters and not keyword-only, in
/// order, and keywords to the fields they name; `*args` and `**kwargs` may fill any field
/// still open. A field that no argument surely supplies also gets its default or runs its
/// factory (`missing_value`). Fields are stored as instance attributes, and the `InitVar`
/// values are passed positionally to `__post_init__`.
fn bind_fields(it: &mut dyn Host, cls: ClassId, fs: &[DataField], a: &Args, site: Site) {
    let pos: &[Vals] = a.pos.get(2..).unwrap_or(&[]);
    let objs = a.get(it.values(), 1, None);
    let params: Vec<DataField> = fs.iter().copied().filter(|f| f.init).collect();
    let positional: Vec<DataField> = params.iter().copied().filter(|f| !f.kw_only).collect();
    let mut given: IndexMap<Name, Vals, FxBuildHasher> = IndexMap::default();
    let mut sure = NameSet::default();
    for (f, &v) in positional.iter().zip(pos) {
        given.insert(f.name, v);
        sure.insert(f.name);
    }
    if let Some(star) = a.star {
        for f in positional.iter().skip(pos.len()) {
            give(it, &mut given, f.name, star);
        }
    }
    for (&name, &v) in &a.kws {
        if params.iter().any(|f| f.name == name) {
            give(it, &mut given, name, v);
            sure.insert(name);
        }
    }
    if let Some(kwstar) = a.kwstar {
        for f in &params {
            if !sure.contains(&f.name) {
                give(it, &mut given, f.name, kwstar);
            }
        }
    }
    for &obj in it.values().toks(objs).iter() {
        let Token::Instance { cls: obj_cls, .. } = *it.values().get(obj) else {
            continue;
        };
        let mut initvars: Vec<Vals> = Vec::new();
        for f in fs {
            let mut val = given.get(&f.name).copied().unwrap_or(EMPTY);
            if !sure.contains(&f.name) {
                let m = missing_value(it, cls, f.name, site);
                val = it.values().union(val, m);
            }
            if f.initvar {
                initvars.push(val);
            } else if f.init || val != EMPTY {
                it.state().add_inst_attr(obj, f.name, val);
            }
        }
        post_init(it, obj, obj_cls, &initvars, site);
    }
}

/// Return what attribute `name` of dataclass instance token `obj` (of class `cls`) may hold.
///
/// That is its own value or the class default: a `field(default=...)` stands for its default,
/// and a default factory's results are already on the instance.
fn current(it: &mut dyn Host, obj: TokId, cls: ClassId, name: Name) -> Vals {
    let mut out = ValBuilder::new();
    let own = it.state().inst_attr(obj, name);
    out.push(own);
    let attr = it.state().lookup_class_attr(cls, name, None);
    for &tok in it.values().toks(attr).iter() {
        match field_parts(it, tok) {
            Some((_, default)) => {
                let d = it.state().deref(default);
                out.push(d);
            }
            None => out.push_tok(it.values(), tok),
        }
    }
    out.finish(it.values())
}

/// Model `dataclasses.replace(obj, **changes)`: build a new instance of `obj`'s class.
///
/// Its `__init__` is called with each init field as a keyword: the change if there is one,
/// otherwise the field's current value on `obj`. An `InitVar` gets only its change; when there
/// is none, its default applies.
fn replace(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let mut out = ValBuilder::new();
    let extra = a.kwstar.unwrap_or(EMPTY);
    let objs = a.get(it.values(), 0, None);
    for &obj in it.values().toks(objs).iter() {
        let Token::Instance { cls, .. } = *it.values().get(obj) else {
            continue;
        };
        if !is_dataclass(it, cls) {
            continue;
        }
        let mut kws = Kws::default();
        for f in fields(it, cls) {
            if !f.init {
                continue;
            }
            if let Some(&change) = a.kws.get(&f.name) {
                let v = it.values().union(change, extra);
                kws.insert(f.name, v);
            } else if !f.initvar {
                let cur = current(it, obj, cls, f.name);
                let v = it.values().union(cur, extra);
                kws.insert(f.name, v);
            }
        }
        let cls_tok = it.values().tok(Token::ClassObj(cls));
        let r = it.instantiate(cls_tok, &[], None, &kws, None, site);
        out.push(r);
    }
    out.finish(it.values())
}

/// Return the values of the fields of the dataclass instances in `objs`, nested ones flattened.
///
/// Containers are collapsed to their elements, as everywhere, and a dataclass instance found
/// among the values is replaced by its own field values, as `asdict` and `astuple` turn it
/// into a dict or tuple. `seen` stops cycles.
fn field_values(it: &mut dyn Host, objs: Vals, seen: &mut FxHashSet<TokId>) -> Vals {
    let mut out: Vec<TokId> = Vec::new();
    let mut nested: Vec<TokId> = Vec::new();
    for &t in it.values().toks(objs).iter() {
        let Token::Instance { cls, .. } = *it.values().get(t) else {
            continue;
        };
        if seen.contains(&t) || !is_dataclass(it, cls) {
            continue;
        }
        seen.insert(t);
        for f in fields(it, cls) {
            if f.initvar {
                continue;
            }
            let cur = current(it, t, cls, f.name);
            let d = it.state().deref(cur);
            for &v in it.values().toks(d).iter() {
                if let Token::Instance { cls: c, .. } = *it.values().get(v)
                    && is_dataclass(it, c)
                {
                    nested.push(v);
                } else {
                    out.push(v);
                }
            }
        }
    }
    if !nested.is_empty() {
        let n = it.values().of(nested);
        let inner = field_values(it, n, seen);
        out.extend(it.values().slice(inner));
    }
    it.values().of(out)
}

/// Return `vals` plus a new `kind` box allocated at `site`.
fn with_box(it: &mut dyn Host, vals: Vals, kind: Name, site: Site) -> Vals {
    let v = it.values();
    let b = v.tok(Token::Box { kind, alloc: Alloc::of(&site) });
    let bv = v.single(b);
    v.union(vals, bv)
}

/// Model `dataclasses.asdict(obj, dict_factory=dict)`: a new dict of the field values.
///
/// With a `dict_factory`, it is called with a new list of the (name, value) pairs instead,
/// and its result is returned.
fn asdict(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let objs = a.get(it.values(), 0, None);
    let vals = field_values(it, objs, &mut FxHashSet::default());
    let factory = a.get(it.values(), 1, Some(name!("dict_factory")));
    if factory != EMPTY {
        let items = with_box(it, vals, name!("list"), site);
        return call(it, factory, &[items], site, None);
    }
    with_box(it, vals, name!("dict"), site)
}

/// Model `dataclasses.astuple(obj, tuple_factory=tuple)`: a tuple of the field values.
///
/// With a `tuple_factory`, it is called with a new list of the values instead, and its result
/// is returned.
fn astuple(it: &mut dyn Host, a: &Args, site: Site) -> Vals {
    let objs = a.get(it.values(), 0, None);
    let vals = field_values(it, objs, &mut FxHashSet::default());
    let factory = a.get(it.values(), 1, Some(name!("tuple_factory")));
    if factory != EMPTY {
        let items = with_box(it, vals, name!("list"), site);
        return call(it, factory, &[items], site, None);
    }
    vals
}

/// Model `dataclasses.make_dataclass(...)`: dynamic class creation is not tracked.
fn make_dataclass(_it: &mut dyn Host, _a: &Args, _site: Site) -> Vals {
    EMPTY
}
