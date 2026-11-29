//! Layer 1 of the interpreter: names and stores. Binding and looking up variables, applying
//! callee writes to enclosing scopes, attribute writes and data descriptors, assignment
//! targets and container stores, and the implicit dunder calls (`invoke_dunder`, `iterate`).

use crate::frontend::{FuncKind, NameSet};
use crate::model::{Alloc, EMPTY, FuncId, Site, SiteKind, TokId, Token, ValBuilder, Vals, is_widen_box};
use crate::name;
use crate::stubs::{BUILTIN_NAMES, Kws, STUBS};
use crate::syntax::Name;
use crate::syntax::ast::{Ctx, Expr};

use super::base::Interp;
use crate::analysis::state::{DepKey, State, Writes};

impl Interp<'_> {
    /// Join `vals` into `name` in the summary and in every enclosing `try` accumulator.
    fn join_summary(&mut self, name: Name, vals: Vals) {
        if self.summary.join(&mut self.state.values, name, vals) {
            self.dirty_env.insert(name);
        }
        for acc in &mut self.tries {
            acc.join(&mut self.state.values, name, vals);
        }
    }

    /// Bind `name` to `vals` in the current function's (or module's) own environment.
    fn bind_local(&mut self, name: Name, vals: Vals, weak: bool) {
        if self.stmt_recording {
            self.stmt_writes.insert(name);
            if weak || self.stmt_weak_writes || self.weak_depth > 0 {
                self.stmt_deps.insert(name);
            }
        }
        if self.flow && !weak {
            // strong update: this binding replaces the old one
            if vals == EMPTY {
                self.env.shift_remove(&name);
            } else {
                self.env.insert(name, vals);
            }
        } else if vals != EMPTY && State::join_into(&mut self.state.values, &mut self.env, name, vals) && !self.flow {
            self.dirty_env.insert(name);
        }
        if self.flow && vals != EMPTY {
            self.join_summary(name, vals);
        }
        if self.flow
            && let Some(&key) = self.info.def_names.get(&name)
        {
            self.mark_inexact(key); // `s_function_def` clears it again for a plain def
        }
    }

    /// Return the value of a marker key (`FuncInfo.def_names`): any non-empty value will do.
    pub fn inexact(&mut self) -> Vals {
        let t = crate::stubs::builtin(&mut self.state.values, name!("<inexact>"), Vec::new(), Vec::new());
        self.state.values.single(t)
    }

    /// Record under marker `key` that its name may now hold more than its def, here and in the
    /// `try` bodies.
    fn mark_inexact(&mut self, key: Name) {
        let mark = self.inexact();
        self.env.insert(key, mark);
        if self.stmt_recording {
            self.stmt_writes.insert(key);
            if self.stmt_weak_writes || self.weak_depth > 0 {
                self.stmt_deps.insert(key);
            }
        }
        for acc in &mut self.tries {
            acc.set_val(key, mark);
        }
    }

    /// Return True if local `name` holds only closures made by its own defs, on every path.
    ///
    /// That is the case in flow mode after an undecorated plain `def name` of this scope, when
    /// no other binding of `name` and no callee write to it can have happened since, on any
    /// path that reaches here. Then the closures in `env[name]` are all the values the name can
    /// have at runtime, and a call through it may strongly kill what they must write
    /// (`apply_exact`, docs/analysis.md §6). The marker key `"\0" + name` is set while it may
    /// hold anything else; being a key of the environment, it is copied and joined with it.
    pub fn holds_its_def(&mut self, name: Name) -> bool {
        if !(self.flow
            && self.class_stack.is_empty()
            && (self.comp_stack.is_empty() || self.comp_key(name).is_none()))
        {
            return false;
        }
        let Some(&key) = self.info.def_names.get(&name) else {
            return false;
        };
        if self.stmt_recording {
            self.stmt_deps.insert(name);
            self.stmt_deps.insert(key);
        }
        self.env.contains_key(&name) && !self.env.contains_key(&key)
    }

    /// Return the key of comprehension variable `name` if a running comprehension binds it.
    fn comp_key(&self, name: Name) -> Option<Name> {
        self.comp_stack.iter().rev().find_map(|frame| frame.iter().find(|(n, _)| *n == name).map(|(_, k)| *k))
    }

    /// Bind the comprehension variable stored under `key`, as `bind_local` binds a local.
    ///
    /// The summary receives it only when a lambda reads it (`FuncInfo.comp_captured`), and
    /// the `try` accumulators never do: the variable is gone once the comprehension ends.
    fn bind_comp(&mut self, key: Name, vals: Vals, weak: bool) {
        if self.flow && !weak {
            if vals == EMPTY {
                self.env.shift_remove(&key);
            } else {
                self.env.insert(key, vals);
            }
        } else if vals != EMPTY
            && State::join_into(&mut self.state.values, &mut self.env, key, vals)
            && !self.flow
            && self.info.comp_captured.contains(&key)
        {
            self.dirty_env.insert(key);
        }
        if self.flow
            && vals != EMPTY
            && self.info.comp_captured.contains(&key)
            && self.summary.join(&mut self.state.values, key, vals)
        {
            self.dirty_env.insert(key);
        }
    }

    /// Bind `name` to `vals` in the enclosing module's globals.
    fn bind_global(&mut self, name: Name, vals: Vals, weak: bool) {
        if self.info.kind == FuncKind::Module {
            self.bind_local(name, vals, weak);
        } else if vals != EMPTY {
            let owner = self.prog.module_body(&self.info.sym);
            self.state.add_extern(owner, name, vals);
            if self.flow {
                self.state.add_write(self.node, owner, name, vals);
            }
        }
    }

    /// Return the value of module global `name`, falling back to `BUILTIN_NAMES`.
    fn lookup_global(&mut self, name: Name) -> Vals {
        let val = if self.info.kind == FuncKind::Module {
            if self.stmt_recording {
                self.stmt_deps.insert(name);
            }
            self.env.get(&name).copied().unwrap_or(EMPTY)
        } else {
            let mod_id = self.prog.module_body(&self.info.sym);
            let mod_node = self.state.node_of(mod_id, &[], None, false);
            self.state.read(DepKey::EnvVar(mod_node, name));
            self.state.env_val(mod_node, name)
        };
        if val != EMPTY {
            return val;
        }
        if BUILTIN_NAMES.contains(&name) {
            return self.one(Token::Builtin { name, bound: Vec::new().into(), bound_kw: Vec::new().into() });
        }
        EMPTY
    }

    /// Bind `name` to `vals` in the current scope.
    ///
    /// In a class body the name becomes a class attribute unless declared `global` or `nonlocal`
    /// in that class body; `__new__` is wrapped as a staticmethod and `__init_subclass__` as a
    /// classmethod, as Python does. A local is replaced in flow mode (a strong update) unless
    /// `weak` is set, and joined otherwise; flow mode also joins it into the summary and the
    /// enclosing `try` bodies. Names declared `global` or `nonlocal` are joined into
    /// `State.extern_` of the function that owns them. A variable of a running comprehension is
    /// bound under its key (`bind_comp`), even in a class body.
    pub fn bind(&mut self, name: Name, vals: Vals, weak: bool) {
        if !self.comp_stack.is_empty()
            && let Some(key) = self.comp_key(name)
        {
            self.bind_comp(key, vals, weak);
            return;
        }
        if let Some(&(cid, _)) = self.class_stack.last() {
            let cinfo = self.prog.class(cid);
            if cinfo.globals.contains(&name) {
                self.bind_global(name, vals, weak);
                return;
            }
            if cinfo.nonlocals.contains(&name) {
                if self.info.locals.contains(&name) {
                    self.bind_local(name, vals, weak);
                } else if vals != EMPTY
                    && let Some(owner) = self.nonlocal_owner(name)
                {
                    self.state.add_extern(owner, name, vals);
                    if self.flow {
                        self.state.add_write(self.node, owner, name, vals);
                    }
                }
                return;
            }
            let mut vals = vals;
            if name == name!("__new__") {
                vals = self.map_vals(vals, |it, t| match it.state.values.get(t) {
                    Token::Closure { .. } => it.state.values.tok(Token::StaticMethod(t)),
                    _ => t,
                });
            } else if name == name!("__init_subclass__") {
                vals = self.map_vals(vals, |it, t| match it.state.values.get(t) {
                    Token::Closure { .. } => it.state.values.tok(Token::ClassMethod(t)),
                    _ => t,
                });
            }
            let (cid, ns) = self.class_stack.last_mut().expect("a class body is running");
            let cid = *cid;
            State::join_into(&mut self.state.values, ns, name, vals);
            let must = self.prog.class(cid).must_attrs.contains(&name);
            self.state.add_class_attr(cid, name, vals, must);
        } else if self.info.locals.contains(&name) || self.info.kind == FuncKind::Module {
            self.bind_local(name, vals, weak);
        } else if self.info.globals.contains(&name) {
            self.bind_global(name, vals, weak);
        } else if vals != EMPTY
            && self.info.nonlocals.contains(&name)
            && let Some(owner) = self.nonlocal_owner(name)
        {
            self.state.add_extern(owner, name, vals);
            if self.flow {
                self.state.add_write(self.node, owner, name, vals);
            }
        }
    }

    /// Return the nearest enclosing function with local `name`, which `nonlocal name` writes.
    pub fn nonlocal_owner(&self, name: Name) -> Option<FuncId> {
        let mut f = self.info.parent;
        while let Some(id) = f {
            let info = self.prog.func(id);
            if info.kind == FuncKind::Module {
                break;
            }
            if info.locals.contains(&name) {
                return Some(id);
            }
            f = info.parent;
        }
        None
    }

    /// Return the value of variable `name` in the current scope.
    ///
    /// The search follows Python's scoping. The variables of the comprehensions being run come
    /// first, then the class body being run (respecting its own `global` / `nonlocal`
    /// declarations), then `global` declarations of the current function, then the function's
    /// locals, then enclosing functions, then the module, and finally a builtin with that name.
    /// Between a function and its parent, the comprehension variables that it reads there
    /// (`FuncInfo.comp_keys`) are looked up in the parent's summary. An unresolved name gives
    /// `EMPTY`, so calling it adds no edge.
    pub fn lookup(&mut self, name: Name) -> Vals {
        if !self.comp_stack.is_empty()
            && let Some(key) = self.comp_key(name)
        {
            return self.env.get(&key).copied().unwrap_or(EMPTY);
        }
        if let Some((cid, ns)) = self.class_stack.last() {
            let cinfo = self.prog.class(*cid);
            if cinfo.globals.contains(&name) {
                return self.lookup_global(name);
            }
            if !cinfo.nonlocals.contains(&name)
                && let Some(&v) = ns.get(&name)
            {
                return v;
            }
        }
        if self.info.globals.contains(&name) && self.info.kind != FuncKind::Module {
            return self.lookup_global(name);
        }
        if self.info.locals.contains(&name) {
            if self.stmt_recording {
                self.stmt_deps.insert(name);
            }
            return self.env.get(&name).copied().unwrap_or(EMPTY);
        }
        if self.info.kind == FuncKind::Module {
            if self.stmt_recording {
                self.stmt_deps.insert(name);
            }
            let val = self.env.get(&name).copied().unwrap_or(EMPTY);
            if val != EMPTY {
                return val;
            }
        }
        let mut parent_node = self.state.ctx_of(self.node).parent;
        let mut f = self.info.parent;
        let mut child = self.info;
        while let Some(id) = f {
            // lexical chain: closures, then module
            let pinfo = self.prog.func(id);
            if let Some(&(_, key)) = child.comp_keys.iter().find(|(n, _)| *n == name) {
                // a variable of a comprehension that `child` is defined in
                return match parent_node {
                    Some(p) => {
                        self.state.read(DepKey::EnvVar(p, key));
                        self.state.env_val(p, key)
                    }
                    None => self.state.union_env(id, key),
                };
            }
            if pinfo.locals.contains(&name) {
                return match parent_node {
                    Some(p) => {
                        self.state.read(DepKey::EnvVar(p, name));
                        self.state.env_val(p, name)
                    }
                    None => self.state.union_env(id, name),
                };
            }
            if pinfo.kind == FuncKind::Module {
                let val = match parent_node {
                    Some(p) => {
                        self.state.read(DepKey::EnvVar(p, name));
                        self.state.env_val(p, name)
                    }
                    None => self.state.union_env(id, name),
                };
                if val != EMPTY {
                    return val;
                }
            }
            parent_node = parent_node.and_then(|p| self.state.ctx_of(p).parent);
            f = pinfo.parent;
            child = pinfo;
        }
        if BUILTIN_NAMES.contains(&name) {
            // not shadowed anywhere: the builtin
            return self.one(Token::Builtin { name, bound: Vec::new().into(), bound_kw: Vec::new().into() });
        }
        EMPTY // unresolved
    }

    /// Call the setters of the data descriptors in `cls_vals` with `obj` and `vals`.
    ///
    /// A property's `fset` and the `__set__` of a descriptor instance are called. Return True
    /// if any setter was found, which means the value is not stored on the instance.
    pub fn invoke_data_descriptor_set(&mut self, obj: TokId, cls_vals: Vals, vals: Vals, site: Site) -> bool {
        self.weakly(|it| {
            let mut fsets = ValBuilder::new();
            let mut handled = false;
            let objv = it.single(obj);
            for &tok in it.toks(cls_vals).iter() {
                match it.tok(tok) {
                    Token::Property { fset, .. } if fset != EMPTY => fsets.push(fset),
                    Token::Instance { cls, .. } => {
                        let set_fn = it.state.lookup_class_attr(cls, name!("__set__"), None);
                        if set_fn != EMPTY {
                            let bound = it.bind_all(set_fn, cls, tok);
                            it.apply_discard(bound, &[objv, vals], None, &Kws::default(), None, site);
                            handled = true;
                        }
                    }
                    _ => {}
                }
            }
            let fsets = fsets.finish(&mut it.state.values);
            let fsets = it.state.deref(fsets);
            if fsets != EMPTY {
                it.apply_discard(fsets, &[objv, vals], None, &Kws::default(), None, site);
                handled = true;
            }
            handled
        })
    }

    /// Store `vals` into attribute `attr` of every object in `objs`, as `obj.attr = vals` does.
    ///
    /// On an instance, a custom `__setattr__` is called instead if the class has one, then a
    /// data descriptor's setter; only when neither exists is the value joined into the instance
    /// attribute. On a class object it is joined into the class attribute, and on a module into
    /// that module's global (`State.extern_`).
    pub fn set_attr(&mut self, objs: Vals, attr: Name, vals: Vals, site: Site) {
        for &t in self.toks(objs).iter() {
            match self.tok(t) {
                Token::Instance { cls, .. } => {
                    let setattr_fn = self.state.lookup_class_attr(cls, name!("__setattr__"), None);
                    if setattr_fn != EMPTY {
                        let bound = self.bind_all(setattr_fn, cls, t);
                        self.weakly(|it| it.apply_discard(bound, &[EMPTY, vals], None, &Kws::default(), None, site));
                        continue;
                    }
                    let cls_vals = self.state.lookup_class_attr(cls, attr, None);
                    if !self.invoke_data_descriptor_set(t, cls_vals, vals, site) {
                        self.state.add_inst_attr(t, attr, vals);
                    }
                }
                Token::ClassObj(cls) => self.state.add_class_attr(cls, attr, vals, false),
                Token::Module(m) => {
                    // a namespace package has no globals of its own
                    if let Some(body) = self.prog.module(m).and_then(|i| i.func) {
                        self.state.add_extern(body, attr, vals);
                        if self.flow {
                            self.state.add_write(self.node, body, attr, vals);
                        }
                    }
                }
                _ => {}
            }
        }
    }

    /// Assign `vals` to an assignment target, following Python's forms of target.
    ///
    /// A name is bound; an attribute goes through `set_attr`; a subscript calls `__setitem__`
    /// and otherwise stores into the container, the index becoming one of a dict's keys. Tuple
    /// and list targets each receive the elements of `vals` (`State::elements`), since unpacking
    /// reads them; `*rest` targets receive them too.
    pub fn assign(&mut self, t: &Expr, vals: Vals) {
        match t {
            Expr::Name(n) => self.bind(n.id, vals, false),
            Expr::Attribute(a) => {
                let obj = self.eval(&a.value);
                let site = self.site(t, SiteKind::Attr);
                self.set_attr(obj, a.attr, vals, site);
            }
            Expr::Subscript(s) => {
                let slc = self.eval(&s.slice);
                let obj = self.eval(&s.value);
                let site = self.site(t, SiteKind::Op);
                let found = self.invoke_dunder_discard(obj, name!("__setitem__"), &[slc, vals], site);
                let backing = self.container_boxes(obj, name!("__setitem__"));
                let recv = self.u(obj, backing);
                self.store(&s.value, recv, vals, !found);
                self.state.add_dict_keys(recv, slc);
            }
            Expr::Tuple(x) | Expr::List(x) => {
                let elems = self.state.elements(vals); // unpacking reads the elements
                for e in &x.elts {
                    self.assign(e, elems);
                }
            }
            Expr::Starred(s) => self.assign(&s.value, vals),
            other => {
                self.eval(other);
            }
        }
    }

    /// Return a new `Box` of `kind` for the container created by expression `e`.
    pub fn new_box(&mut self, kind: Name, e: &Expr) -> Vals {
        let p = e.pos();
        self.one(Token::Box { kind, alloc: Alloc { func: self.info.id, line: p.line, col: p.col } })
    }

    /// Join `vals` into the containers in `recv`, the value of `target`, as a weak update.
    ///
    /// Each `Box` in `recv` receives the values in `State.heap`. If `recv` holds no box (the
    /// container's origin is unknown) and `fallback` is set, the target expression itself is
    /// widened instead, as if the container were the union of its elements.
    pub fn store(&mut self, target: &Expr, recv: Vals, vals: Vals, fallback: bool) {
        if vals == EMPTY {
            return;
        }
        let boxes: Vec<TokId> = self
            .toks(recv)
            .iter()
            .copied()
            .filter(|&t| matches!(self.state.values.get(t), Token::Box { .. }) && !is_widen_box(&self.state.values, t))
            .collect();
        if !boxes.is_empty() {
            for b in boxes {
                self.state.add_heap(b, vals);
            }
        } else if fallback {
            match target {
                Expr::Name(n) => self.bind(n.id, vals, true),
                Expr::Attribute(_) | Expr::Subscript(_) => self.assign(target, vals),
                _ => {}
            }
        }
    }

    /// Return the boxes that a builtin container method `method` called on `recv` acts on.
    ///
    /// An instance of a container subclass stands for boxes (`State::backing_boxes`), and the
    /// builtin method runs on them unless, in every MRO, a user class surely defines it. Through
    /// `super()`, it runs unless a user class after the start class defines it. Usually there
    /// are no container subclasses, and this is `EMPTY`.
    pub fn container_boxes(&mut self, recv: Vals, method: Name) -> Vals {
        if self.state.builtin_bases.is_empty() {
            if self.state.deps.is_some()
                && self
                    .state
                    .values
                    .slice(recv)
                    .iter()
                    .any(|&t| matches!(self.state.values.get(t), Token::Instance { .. } | Token::Super { .. }))
            {
                self.state.read(DepKey::BuiltinBases);
            }
            return EMPTY;
        }
        let mut out: Vec<TokId> = Vec::new();
        for &t in self.toks(recv).iter() {
            let inst = match self.tok(t) {
                Token::Instance { cls, .. } => (!self.state.surely_has_class_attr(cls, method)).then_some(t),
                Token::Super { start, receiver } => match self.tok(receiver) {
                    Token::Instance { cls, .. } => {
                        (self.state.lookup_class_attr(cls, method, Some(start)) == EMPTY).then_some(receiver)
                    }
                    _ => None,
                },
                _ => None,
            };
            if let Some(inst) = inst {
                let one = self.state.values.single(inst);
                out.extend(self.state.backing_boxes(one));
            }
        }
        self.state.values.of(out)
    }

    /// Call special method `name` on every instance or stub object in `recv` that defines it.
    ///
    /// Return whether any token defined it, and the union of the results. A `Builtin` token
    /// matches when `<tok.name>.<name>` is registered in `STUBS`.
    pub fn invoke_dunder(&mut self, recv: Vals, name: Name, pos: &[Vals], site: Site) -> (bool, Vals) {
        self.invoke_dunder_inner(recv, name, pos, site, None, true)
    }

    /// Call special method `name` for side effects, discarding return values; return whether found.
    pub fn invoke_dunder_discard(&mut self, recv: Vals, name: Name, pos: &[Vals], site: Site) -> bool {
        self.invoke_dunder_inner(recv, name, pos, site, None, false).0
    }

    /// Do what `invoke_dunder` does, and append the tokens that defined `name` to `hits`.
    pub fn invoke_dunder_hits(
        &mut self,
        recv: Vals,
        name: Name,
        pos: &[Vals],
        site: Site,
        hits: Option<&mut Vec<TokId>>,
    ) -> (bool, Vals) {
        self.invoke_dunder_inner(recv, name, pos, site, hits, true)
    }

    /// Core implementation for `invoke_dunder*`, skipping return reads when `need_value` is false.
    fn invoke_dunder_inner(
        &mut self,
        recv: Vals,
        name: Name,
        pos: &[Vals],
        site: Site,
        mut hits: Option<&mut Vec<TokId>>,
        need_value: bool,
    ) -> (bool, Vals) {
        self.weakly(|it| {
            let mut found = false;
            let mut out = ValBuilder::new();
            for &t in it.toks(recv).iter() {
                match it.tok(t) {
                    Token::Instance { cls, .. } => {
                        let f = it.state.lookup_class_attr(cls, name, None);
                        if f != EMPTY {
                            found = true;
                            if let Some(h) = hits.as_deref_mut() {
                                h.push(t);
                            }
                            let bound = it.bind_all(f, cls, t);
                            let r = it.apply_with(bound, pos, None, &Kws::default(), None, site, false, need_value);
                            if need_value {
                                out.push(r);
                            }
                        }
                    }
                    Token::Builtin { name: bname, bound, bound_kw } => {
                        let full = Name::new(&format!("{bname}.{name}"));
                        if STUBS.contains(full) {
                            found = true;
                            if let Some(h) = hits.as_deref_mut() {
                                h.push(t);
                            }
                            let callee = it.one(Token::Builtin { name: full, bound, bound_kw });
                            let r = it.apply_with(callee, pos, None, &Kws::default(), None, site, false, need_value);
                            if need_value {
                                out.push(r);
                            }
                        }
                    }
                    _ => {}
                }
            }
            (found, if need_value { out.finish(&mut it.state.values) } else { EMPTY })
        })
    }

    /// Return the elements produced by iterating over `iterable`, as a `for` loop does.
    ///
    /// `__iter__` is called on what defines it, then `__next__` on what that returns; with
    /// `is_async`, `__aiter__` and `__anext__` are used instead. What does not define them,
    /// such as a collapsed container or what a generator `__iter__` yields, stands for its own
    /// elements (`iter_step`), and is returned with its containers' contents and, for a dict,
    /// its keys (`State::elements`).
    pub fn iterate(&mut self, iterable: Vals, site: Site, is_async: bool) -> Vals {
        let (elems, keys) = self.iter_split(iterable, site, is_async);
        if keys == EMPTY {
            return elems;
        }
        let keys = self.state.deref(keys);
        self.u(elems, keys)
    }

    /// Return what iterating `iterable` yields, split into the keys of its dicts and the rest.
    ///
    /// The result is (the rest, the keys): `iterate` without the keys, and the keys of the
    /// dicts that stand for their own elements (`State::dict_keys`), not dereferenced. A stub
    /// that builds a dict takes the rest as its values, since `dict(d)` copies the values of
    /// `d`, and both as its keys, since `dict(pairs)` takes them from the pairs.
    pub fn iter_split(&mut self, iterable: Vals, site: Site, is_async: bool) -> (Vals, Vals) {
        let (iter_name, next_name) =
            if is_async { (name!("__aiter__"), name!("__anext__")) } else { (name!("__iter__"), name!("__next__")) };
        let (iters, kept) = self.iter_step(iterable, iter_name, site);
        let (elems, kept_too) = self.iter_step(iters, next_name, site);
        let own = self.u(kept, kept_too);
        let d = self.state.deref(own);
        let keys = self.state.dict_keys(own);
        (self.u(elems, d), keys)
    }

    /// Call special method `name`, such as `__iter__` or `__next__`, on `vals` as a loop does.
    ///
    /// Return what the calls return, and the tokens of `vals` that stand for their own
    /// elements. Those are the tokens that do not define `name`, and, when `vals` also holds a
    /// container `Box`, those that do: a collapsed container's value holds its elements, so
    /// an iterable object there may be one of them rather than the iterable.
    pub fn iter_step(&mut self, vals: Vals, name: Name, site: Site) -> (Vals, Vals) {
        let mut hits: Vec<TokId> = Vec::new();
        let (found, out) = self.invoke_dunder_hits(vals, name, &[], site, Some(&mut hits));
        if !found || self.toks(vals).iter().any(|&t| matches!(self.state.values.get(t), Token::Box { .. })) {
            return (out, vals);
        }
        let kept = self.state.values.filter(vals, |_, t| !hits.contains(&t));
        (out, kept)
    }

    /// Evaluate `expr` and return its elements; literal containers are read directly.
    pub fn iter_expr(&mut self, expr: &Expr, is_async: bool) -> Vals {
        let v = self.eval(expr);
        if matches!(
            expr,
            Expr::List(_)
                | Expr::Tuple(_)
                | Expr::Set(_)
                | Expr::Dict(_)
                | Expr::ListComp(_)
                | Expr::SetComp(_)
                | Expr::DictComp(_)
                | Expr::GeneratorExp(_)
        ) {
            return self.state.elements(v);
        }
        let site = self.site(expr, SiteKind::Iter);
        self.iterate(v, site, is_async)
    }

    /// Return the locals of this function that calling closure `func` definitely overwrites.
    ///
    /// The closure must come from a def of this activation (`holds_its_def`). Then a `global`
    /// that it must write is ours when we are its module's body, and a `nonlocal` one is ours
    /// when the def is directly in our scope and the name is our local.
    pub fn must_kills(&self, func: FuncId) -> NameSet {
        let finfo = self.prog.func(func);
        if finfo.must_writes.is_empty() {
            return NameSet::default();
        }
        let mine = finfo.parent == Some(self.info.id);
        let module = self.prog.module_body(&finfo.sym) == self.info.id;
        finfo
            .must_writes
            .iter()
            .copied()
            .filter(|n| {
                (module && finfo.globals.contains(n))
                    || (mine && finfo.nonlocals.contains(n) && self.info.locals.contains(n))
            })
            .collect()
    }

    /// Apply callee side-effect `writes` to `env` (strong for `kills`) and propagate them.
    ///
    /// Writes targeting this function update `env`, `summary` and `tries`, and mark the written
    /// names that a def binds as no longer exact (`holds_its_def`). Writes targeting
    /// other scopes, or targeting this function without a guaranteed kill on a non-module
    /// function (which may belong to an outer recursive activation), are propagated to
    /// `State.writes` of this node.
    pub fn apply_writes(&mut self, writes: &Writes, kills: &NameSet) {
        let own = writes.get(&self.info.id);
        if self.flow {
            let rec = self.stmt_recording;
            let weak_ctx = self.stmt_weak_writes || self.weak_depth > 0;
            for &name in kills {
                if rec {
                    self.stmt_writes.insert(name);
                    if weak_ctx {
                        self.stmt_deps.insert(name);
                    }
                }
                let vals = own.and_then(|o| o.get(&name)).copied().unwrap_or(EMPTY);
                if vals == EMPTY {
                    self.env.shift_remove(&name);
                } else {
                    self.env.insert(name, vals);
                    self.join_summary(name, vals);
                }
            }
            if let Some(own) = own {
                for (&name, &vals) in own {
                    if !kills.contains(&name) && vals != EMPTY {
                        if rec {
                            self.stmt_writes.insert(name);
                            self.stmt_deps.insert(name);
                        }
                        State::join_into(&mut self.state.values, &mut self.env, name, vals);
                        self.join_summary(name, vals);
                    }
                }
            }
            if !self.info.def_names.is_empty() {
                // the written names no longer hold just their def
                let written = kills.iter().chain(own.into_iter().flat_map(|o| o.keys()));
                let keys: Vec<Name> = written.filter_map(|n| self.info.def_names.get(n).copied()).collect();
                for key in keys {
                    self.mark_inexact(key);
                }
            }
        }
        if self.flow {
            let node = self.node;
            for (&owner, env) in writes {
                if owner == self.info.id {
                    if self.info.kind != FuncKind::Module {
                        for (&name, &vals) in env {
                            if !kills.contains(&name) {
                                self.state.add_write(node, owner, name, vals);
                            }
                        }
                    }
                } else {
                    for (&name, &vals) in env {
                        self.state.add_write(node, owner, name, vals);
                    }
                }
            }
        }
    }
}

/// Return True if expression `e` is read (its context is `Load`).
pub fn is_load(e: &Expr) -> bool {
    e.ctx().is_none_or(|c| c == Ctx::Load)
}
