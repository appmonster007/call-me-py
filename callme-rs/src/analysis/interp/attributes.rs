//! Layer 5 of the interpreter: attribute reads. Methods and binding, descriptors and
//! properties, `__getattr__`, `super()`, module attributes and stub methods.

use std::sync::Arc;

use crate::model::{Alloc, ClassId, EMPTY, Site, SiteKind, TokId, Token, ValBuilder, Vals};
use crate::name;
use crate::stubs::{
    BUILTIN_NAMES, CONTAINER_DUNDERS, Kws, METHOD_KINDS, METHOD_STUBS, STUB_MODULES, STUB_PACKAGES, STUBS, builtin,
    holds_box, shallow,
};
use crate::syntax::Name;
use crate::syntax::ast::{Attribute, Expr};

use super::base::Interp;
use super::names::is_load;
use crate::analysis::state::DepKey;

impl Interp<'_> {
    /// Return True if `attr` may exist on instance token `inst` (of class `cls`) without
    /// calling `__getattr__`.
    ///
    /// That is the case when it was stored on the instance, is defined on a class in the MRO,
    /// or is assigned or annotated in one of those classes' source.
    fn has_instance_attr(&mut self, inst: TokId, cls: ClassId, attr: Name) -> bool {
        self.state.read(DepKey::InstAttr(inst, attr));
        if self.state.inst_attrs.get(inst).is_some_and(|a| a.contains_key(&attr))
            || self.state.surely_has_class_attr(cls, attr)
        {
            return true;
        }
        let mro = self.state.mro(cls);
        mro.iter().any(|&c| self.prog.class(c).known_attrs.contains(&attr))
    }

    /// Evaluate `obj.attr` when it is read; a store or delete target gives `EMPTY`.
    pub fn e_attribute(&mut self, outer: &Expr, e: &Attribute) -> Vals {
        let v = self.eval(&e.value);
        if !is_load(outer) {
            return EMPTY;
        }
        self.attribute(v, outer, e)
    }

    /// Return the value of attribute expression `outer` (`e`) for the evaluated receiver
    /// values `v`.
    ///
    /// The implicit calls are made at `outer`'s "attr" site (`attr_value`).
    pub fn attribute(&mut self, v: Vals, outer: &Expr, e: &Attribute) -> Vals {
        let site = self.site(outer, SiteKind::Attr);
        self.attr_value(v, e.attr, site)
    }

    /// Return the value of attribute `attr` of the already evaluated receiver values `v`.
    ///
    /// Follows Python's attribute rules on each token. On a class: descriptor `__get__`,
    /// classmethod and staticmethod binding, then metaclass attributes. On an instance: its own
    /// attribute, then class attributes bound as methods, property getters and descriptor
    /// `__get__`, then `__getattr__` when nothing else defines the name. On `super()`: the MRO
    /// after the start class, for classes and for metaclasses. On a module: its global or
    /// submodule of that name (`module_attr`). Builtin method names in `METHOD_STUBS` become
    /// their stub, bound to the receiver, when the receiver holds a container of a kind that has
    /// the method (`METHOD_KINDS`), or when nothing else matched. An instance of a container
    /// subclass, or `super()` in one, counts as the boxes it stands for (`container_boxes`),
    /// and `super()` there also reaches the container's `__init__`, `__setitem__`,
    /// `__getitem__`, `__iter__` and `__new__` (`CONTAINER_DUNDERS`, `<container_new>`).
    ///
    /// site  where the property getters, `__get__` and `__getattr__` it calls are called from
    pub fn attr_value(&mut self, v: Vals, attr: Name, site: Site) -> Vals {
        let mut out: Vec<TokId> = Vec::new();
        self.weak_depth += 1;
        for &t in self.toks(v).iter() {
            match self.tok(t) {
                Token::Builtin { name, bound, bound_kw } => {
                    self.attr_of_builtin(name, &bound, &bound_kw, attr, site, &mut out);
                }
                Token::Module(m) => {
                    let r = self.module_attr(m, attr);
                    out.extend(self.toks(r).iter());
                }
                Token::Property { fget, fset, fdel } => {
                    self.attr_of_property(t, [fget, fset, fdel], attr, site, &mut out)
                }
                Token::ClassObj(cls) => self.attr_of_class(t, cls, attr, site, &mut out),
                Token::Instance { cls, .. } => self.attr_of_instance(t, cls, attr, site, &mut out),
                Token::Super { start, receiver } => self.attr_of_super(t, start, receiver, attr, &mut out),
                _ => {}
            }
        }
        self.weak_depth -= 1;
        if let Some(&stub) = METHOD_STUBS.get(&attr) {
            self.method_stub(v, attr, stub, site, &mut out);
        }
        self.state.values.of(out)
    }

    /// Add the tokens of `deref(v)` to `out`.
    fn extend_deref(&mut self, v: Vals, out: &mut Vec<TokId>) {
        let d = self.state.deref(v);
        out.extend(self.toks(d).iter());
    }

    /// Add attribute `attr` of builtin `name` (with arguments `bound` and `bound_kw`) to `out`.
    ///
    /// That is the stub, stub module or stub package named `name + "." + attr` (keeping the
    /// bound arguments), a builtin of the `builtins` module, a field of a `functools.partial`
    /// object, or the elements of a namedtuple class.
    fn attr_of_builtin(
        &mut self,
        name: Name,
        bound: &Arc<[Vals]>,
        bound_kw: &Arc<[(Name, Vals)]>,
        attr: Name,
        site: Site,
        out: &mut Vec<TokId>,
    ) {
        let full = Name::new(&format!("{name}.{attr}"));
        if STUBS.contains(full) || STUB_MODULES.contains(&full) || STUB_PACKAGES.contains(&full) {
            out.push(self.state.values.tok(Token::Builtin {
                name: full,
                bound: bound.clone(),
                bound_kw: bound_kw.clone(),
            }));
        } else if &*name == "builtins" && BUILTIN_NAMES.contains(&attr) {
            out.push(builtin(&mut self.state.values, attr, Vec::new(), Vec::new()));
        } else if matches!(&*name, "<partial>" | "<partial*>" | "<partialmethod>" | "<partialmethod*>") {
            self.attr_of_partial(name, bound, bound_kw, attr, site, out);
        } else if &*name == "<namedtuple>"
            && let Some(&elems) = bound.first()
        {
            self.extend_deref(elems, out);
        }
    }

    /// Add the `func`, `args` or `keywords` attribute of partial object `name` to `out`.
    ///
    /// `bound` is `(func, *args)`, or for the starred forms (`<partial*>`) `(func, args)` or
    /// `(func, args, kwargs)` with the packed `*args` and `**kwargs` values. `keywords` is a
    /// fresh dict allocated at `site`, together with the keyword values.
    fn attr_of_partial(
        &mut self,
        name: Name,
        bound: &[Vals],
        bound_kw: &[(Name, Vals)],
        attr: Name,
        site: Site,
        out: &mut Vec<TokId>,
    ) {
        let starred = name.ends_with("*>");
        match &*attr {
            "func" => {
                if let Some(&fv) = bound.first() {
                    self.extend_deref(fv, out);
                }
            }
            "args" => {
                let slice = if starred { bound.get(1..2) } else { bound.get(1..) };
                for &bv in slice.unwrap_or(&[]) {
                    self.extend_deref(bv, out);
                }
            }
            "keywords" => {
                out.push(self.state.values.tok(Token::Box { kind: name!("dict"), alloc: Alloc::of(&site) }));
                for &(_, bv) in bound_kw {
                    self.extend_deref(bv, out);
                }
                if starred && let Some(&kw) = bound.get(2) {
                    self.extend_deref(kw, out);
                }
            }
            _ => {}
        }
    }

    /// Add attribute `attr` of property `t` (with functions `fget`, `fset` and `fdel`) to `out`:
    /// its `getter`, `setter` or `deleter` stub bound to it, or one of its functions.
    fn attr_of_property(
        &mut self,
        t: TokId,
        [fget, fset, fdel]: [Vals; 3],
        attr: Name,
        site: Site,
        out: &mut Vec<TokId>,
    ) {
        match &*attr {
            "getter" | "setter" | "deleter" => {
                let tv = self.single(t);
                let pv = shallow(self, tv, site);
                let n = Name::new(&format!("<property_{attr}>"));
                out.push(builtin(&mut self.state.values, n, vec![pv], Vec::new()));
            }
            "fget" => self.extend_deref(fget, out),
            "fset" => self.extend_deref(fset, out),
            "fdel" => self.extend_deref(fdel, out),
            _ => {}
        }
    }

    /// Return the result of `desc.__get__(*args)` called at `site`, where `desc` is an
    /// instance of `cls`, or None when `cls` defines no `__get__`.
    fn descriptor_get(&mut self, desc: TokId, cls: ClassId, args: &[Vals], site: Site) -> Option<Vals> {
        let get_fn = self.state.lookup_class_attr(cls, name!("__get__"), None);
        if get_fn == EMPTY {
            return None;
        }
        let bound = self.bind_all(get_fn, cls, desc);
        Some(self.apply(bound, args, None, &Kws::default(), None, site))
    }

    /// Add the attributes `found` on metaclass `meta`, bound to its class `recv`, to `out`.
    ///
    /// A function becomes a method of `recv`; anything else is bound as `bind_one` binds it.
    fn bind_meta(&mut self, found: Vals, meta: ClassId, recv: TokId, out: &mut Vec<TokId>) {
        for &attr_tok in self.toks(found).iter() {
            if matches!(self.state.values.get(attr_tok), Token::Closure { .. }) {
                out.push(self.state.values.tok(Token::BoundMethod { func: attr_tok, receiver: recv }));
            } else {
                let b = self.bind_one(attr_tok, meta, recv);
                out.extend(self.toks(b).iter());
            }
        }
    }

    /// Add attribute `attr` of class `t` (`cls`) to `out`.
    ///
    /// Each class attribute that is a descriptor gives the result of its `__get__(None, t)`;
    /// the others are bound as `bind_one` binds them. Unless a class in the MRO surely defines
    /// `attr`, the attributes of `t`'s metaclasses are added too, bound to `t`.
    fn attr_of_class(&mut self, t: TokId, cls: ClassId, attr: Name, site: Site, out: &mut Vec<TokId>) {
        let cls_vals = self.state.lookup_class_attr(cls, attr, None);
        let tv = self.single(t);
        for &attr_tok in self.toks(cls_vals).iter() {
            if let Some(acls) = self.instance_cls(attr_tok)
                && let Some(r) = self.descriptor_get(attr_tok, acls, &[EMPTY, tv], site)
            {
                out.extend(self.toks(r).iter());
                continue;
            }
            let b = self.bind_one(attr_tok, cls, t);
            out.extend(self.toks(b).iter());
        }
        if !self.state.surely_has_class_attr(cls, attr) {
            for m in self.state.get_metaclasses(cls) {
                let found = self.state.lookup_class_attr(m, attr, None);
                self.bind_meta(found, m, t, out);
            }
        }
    }

    /// Add attribute `attr` of instance `t` (of class `cls`) to `out`.
    ///
    /// That is its own attribute and every class attribute: a property gives the results of
    /// its getter, a descriptor those of its `__get__(t, type(t))` (or itself, without
    /// `__get__`), and anything else is bound as a method. When `attr` may not exist without
    /// it (`has_instance_attr`), the class's `__getattr__` is called as well.
    fn attr_of_instance(&mut self, t: TokId, cls: ClassId, attr: Name, site: Site, out: &mut Vec<TokId>) {
        let own = self.state.inst_attr(t, attr);
        out.extend(self.toks(own).iter());
        let cls_vals = self.state.lookup_class_attr(cls, attr, None);
        let mut fgets = ValBuilder::new();
        let tv = self.single(t);
        for &attr_tok in self.toks(cls_vals).iter() {
            match self.tok(attr_tok) {
                Token::Property { fget, .. } => fgets.push(fget),
                Token::Instance { cls: acls, .. } => {
                    let owner = self.one(Token::ClassObj(cls));
                    match self.descriptor_get(attr_tok, acls, &[tv, owner], site) {
                        Some(r) => out.extend(self.toks(r).iter()),
                        None => out.push(attr_tok),
                    }
                }
                _ => {
                    let b = self.bind_one(attr_tok, cls, t);
                    out.extend(self.toks(b).iter());
                }
            }
        }
        let fgets = fgets.finish(&mut self.state.values);
        let fgets = self.state.deref(fgets);
        if fgets != EMPTY {
            let r = self.apply(fgets, &[tv], None, &Kws::default(), None, site);
            out.extend(self.toks(r).iter());
        }
        if !self.has_instance_attr(t, cls, attr) {
            let getattr_fn = self.state.lookup_class_attr(cls, name!("__getattr__"), None);
            if getattr_fn != EMPTY {
                let bound = self.bind_all(getattr_fn, cls, t);
                let r = self.apply(bound, &[EMPTY], None, &Kws::default(), None, site);
                out.extend(self.toks(r).iter());
            }
        }
    }

    /// Add attribute `attr` of `super()` object `t` (`super(start, receiver)`) to `out`.
    ///
    /// That is the first definition after `start` in the receiver class's MRO, bound to the
    /// receiver. Without one: in a container subclass, the container's dunder stub bound to
    /// the boxes the receiver stands for (`CONTAINER_DUNDERS`), and `object.__new__` (or
    /// `<container_new>`) and `object.__setattr__`. `super(Meta, cls)` inside a metaclass,
    /// where `Meta` is not in `cls`'s MRO, is `attr_of_meta_super`.
    fn attr_of_super(&mut self, t: TokId, start: ClassId, receiver: TokId, attr: Name, out: &mut Vec<TokId>) {
        let (recv_cls, recv_is_class) = match self.tok(receiver) {
            Token::ClassObj(c) => (c, true),
            Token::Instance { cls, .. } => (cls, false),
            _ => return,
        };
        if recv_is_class && !self.state.mro(recv_cls).contains(&start) {
            self.attr_of_meta_super(start, receiver, recv_cls, attr, out);
            return;
        }
        let found = self.state.lookup_class_attr(recv_cls, attr, Some(start));
        let boxes = if found == EMPTY && CONTAINER_DUNDERS.contains_key(&attr) {
            let sup = self.single(t);
            self.container_boxes(sup, attr)
        } else {
            EMPTY
        };
        if found != EMPTY {
            let b = self.bind_all(found, recv_cls, receiver);
            out.extend(self.toks(b).iter());
        } else if boxes != EMPTY {
            out.push(builtin(&mut self.state.values, CONTAINER_DUNDERS[&attr], vec![boxes], Vec::new()));
        } else if &*attr == "__new__" {
            let n = if self.state.container_kinds(recv_cls).is_empty() {
                name!("object.__new__")
            } else {
                name!("<container_new>")
            };
            out.push(builtin(&mut self.state.values, n, Vec::new(), Vec::new()));
        } else if &*attr == "__setattr__" {
            let rv = self.single(receiver);
            out.push(builtin(&mut self.state.values, name!("object.__setattr__"), vec![rv], Vec::new()));
        }
    }

    /// Add attribute `attr` of `super(Meta, cls)` (`Meta` = `start`, `cls` = `receiver`, of
    /// class `recv_cls`) to `out`.
    ///
    /// That is the first definition after `Meta` in the MRO of each metaclass of `cls`, bound
    /// to `cls`. When no metaclass has one, `__call__`, `__new__` and `__setattr__` fall back
    /// to those of `type` and `object`.
    fn attr_of_meta_super(
        &mut self,
        start: ClassId,
        receiver: TokId,
        recv_cls: ClassId,
        attr: Name,
        out: &mut Vec<TokId>,
    ) {
        let mut found_any = false;
        for m in self.state.get_metaclasses(recv_cls) {
            let found = self.state.lookup_class_attr(m, attr, Some(start));
            if found != EMPTY {
                found_any = true;
                self.bind_meta(found, m, receiver, out);
            }
        }
        if found_any {
            return;
        }
        let rv = self.single(receiver);
        let fallback = match &*attr {
            "__call__" => Some((name!("type.__call__"), vec![rv])),
            "__new__" => Some((name!("object.__new__"), Vec::new())),
            "__setattr__" => Some((name!("object.__setattr__"), vec![rv])),
            _ => None,
        };
        if let Some((n, bound)) = fallback {
            out.push(builtin(&mut self.state.values, n, bound, Vec::new()));
        }
    }

    /// Add `stub`, the stub of builtin method `attr`, bound to receiver `v`, to `out` when `v`
    /// holds a container of a kind with that method, or when `out` is empty.
    ///
    /// Instances of container subclasses, and `super()` in one, stand for their boxes here, so
    /// `xs.sort(key=...)` and `d.get(k, default)` work on them too.
    fn method_stub(&mut self, v: Vals, attr: Name, stub: Name, site: Site, out: &mut Vec<TokId>) {
        let mut recv = v;
        let boxes = self.container_boxes(v, attr);
        if boxes != EMPTY {
            let plain = self.state.values.filter(v, |vs, t| !matches!(vs.get(t), Token::Super { .. }));
            recv = self.u(plain, boxes);
        }
        if out.is_empty() || holds_box(&self.state.values, recv, &METHOD_KINDS[&attr]) {
            let recv = shallow(self, recv, site);
            out.push(builtin(&mut self.state.values, stub, vec![recv], Vec::new()));
        }
    }
}
