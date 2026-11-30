//! Layer 9 of the interpreter: definitions. `def` and `class` statements, and decorators.

use crate::frontend::def_annotations;
use crate::model::{ClassId, EMPTY, Site, SiteKind, Style, TokId, Token, ValBuilder, Vals};
use crate::name;
use crate::stubs::{CONTAINER_BASES, Kws};
use crate::syntax::Name;
use crate::syntax::ast::{ClassDef, Expr, FunctionDef, Keyword};

use super::base::Interp;
use crate::analysis::mro::Slot;
use crate::analysis::state::{DepKey, Env, State};

impl Interp<'_> {
    /// Apply decorator `dec` with evaluated value `callee` to `vals` and return the result.
    ///
    /// When `callee` is non-empty, it is called at the decorator site. When `callee` is empty,
    /// it is treated as the identity only if `(node, site)` has already been confirmed
    /// unresolved in `State.unknown_decos`; otherwise the site is recorded in `empty_decos` and
    /// `EMPTY` is returned, so that decorator factories whose return value has not converged
    /// yet do not leak spurious identity bindings on early rounds.
    fn apply_decorator(&mut self, dec: &Expr, callee: Vals, vals: Vals) -> Vals {
        let site = self.site(dec, SiteKind::Decorator);
        if callee != EMPTY {
            self.empty_decos.shift_remove(&site);
            return self.apply(callee, &[vals], None, &Kws::default(), None, site);
        }
        if self.state.unknown_decos.contains(&(self.node, site)) {
            return vals; // confirmed unresolved decorator: assume identity
        }
        self.empty_decos.insert(site);
        EMPTY
    }

    /// Run a def: evaluate decorators top-down, then defaults and annotations, apply
    /// decorators, bind it.
    ///
    /// Decorators are evaluated top-down and applied from the bottom one up, each at its own
    /// decorator site; the default values are evaluated in between and kept in
    /// `State.defaults`, then the annotations, in `def_annotations` order and only if
    /// `runs_annotations`, whose values are discarded. A decorator that remains unresolved
    /// after the fixpoint converges is assumed to be the identity, so the function keeps its
    /// own value (`apply_decorator`).
    /// In flow mode an undecorated plain def makes its name exact (`holds_its_def`) unless some
    /// code writes the name through `global`, `nonlocal` or a module attribute (`State.extern`).
    pub fn s_function_def(&mut self, s: &FunctionDef) {
        let fid = self.prog.by_node[&s.key];
        let decs: Vec<Vals> = s.decorator_list.iter().map(|d| self.eval(d)).collect();
        let c = self.closure_with_defaults(fid);
        let mut vals = self.single(c);
        if self.runs_annotations() {
            for ann in def_annotations(s) {
                self.eval_discard(ann);
            }
        }
        for (dec, callee) in s.decorator_list.iter().zip(decs).rev() {
            vals = self.apply_decorator(dec, callee, vals);
        }
        self.bind(s.name, vals, false);
        if self.flow
            && s.decorator_list.is_empty()
            && !s.is_async
            && self.class_stack.is_empty()
            && let Some(&key) = self.info.def_names.get(&s.name)
        {
            let own = self.info.id;
            self.state.read(DepKey::ExternVar(own, s.name));
            if !self.state.extern_.get(own).is_some_and(|e| e.contains_key(&s.name)) {
                self.env.shift_remove(&key);
                if self.stmt_recording {
                    self.stmt_writes.insert(key);
                    if self.stmt_weak_writes || self.weak_depth > 0 {
                        self.stmt_deps.insert(key);
                    }
                }
            }
        }
    }

    /// Run a class statement and bind the name to the class object, as Python does.
    ///
    /// The decorators, bases and keywords are evaluated first; the bases and the `metaclass`
    /// keyword are recorded in `State`. A base expression that may be one of several classes
    /// is recorded with each of them, as alternatives (`State::add_bases`), and a builtin
    /// container base by its box kind (`State::add_builtin_bases`). The body then runs with the
    /// class namespace on `class_stack`, so its bindings become class attributes. Then, at an
    /// implicit "class" site, the first `__init_subclass__` of a base is called with the other
    /// keywords, and each metaclass's `__new__` and `__init__` are called with the bases and
    /// the namespace values. Last, the decorators are applied from the bottom one up; an
    /// unknown decorator is assumed to be the identity.
    pub fn s_class_def(&mut self, s: &ClassDef) {
        let cid = self.prog.class_by_node[&s.key];
        let decs: Vec<Vals> = s.decorator_list.iter().map(|d| self.eval(d)).collect();
        let (slots, bases_val) = self.eval_bases(&s.bases);
        let (meta_vals, kws, kwstar) = self.eval_class_keywords(&s.keywords);
        self.record_hierarchy(cid, &slots, bases_val, meta_vals);
        self.class_stack.push((cid, Env::default()));
        self.block(&s.body);
        let (_, ns) = self.class_stack.pop().expect("the class frame is on top");
        let ns_val = self.state.values.union_all(ns.values().copied());
        let site = Site {
            caller: self.info.id,
            line: s.pos.line,
            col: s.pos.col,
            text: Name::new(&format!("class {}", s.name)),
            kind: SiteKind::Class,
        };
        let mut vals = self.call_class_hooks(cid, bases_val, ns_val, &kws, kwstar, site);
        for (dec, callee) in s.decorator_list.iter().zip(decs).rev() {
            vals = self.apply_decorator(dec, callee, vals);
        }
        self.bind(s.name, vals, false);
    }

    /// Evaluate the base expressions of a class statement; return their slots and values.
    ///
    /// A base's slot lists the classes it may be, sorted, plus None when it may also be no user
    /// class (`State::add_bases`).
    fn eval_bases(&mut self, bases: &[Expr]) -> (Vec<Slot>, Vals) {
        let mut slots: Vec<Slot> = Vec::new();
        let mut bases_acc = ValBuilder::new();
        for b in bases {
            let bv = self.eval(b);
            bases_acc.push(bv);
            let mut toks: Vec<TokId> = self.toks(bv).to_vec();
            let prog = self.prog;
            toks.sort_by_cached_key(|&t| self.state.values.label(prog, t, Style::Full));
            let mut slot: Slot = Vec::new();
            for &t in &toks {
                if let Token::ClassObj(c) = self.tok(t) {
                    slot.push(Some(c));
                }
            }
            if !slot.is_empty() && slot.len() < toks.len() {
                slot.push(None);
            }
            slots.push(slot);
        }
        (slots, bases_acc.finish(&mut self.state.values))
    }

    /// Evaluate the keywords of a class statement; return the `metaclass` values, the other
    /// keywords, and the values of its `**kwargs` (None without one).
    fn eval_class_keywords(&mut self, keywords: &[Keyword]) -> (Vals, Kws, Option<Vals>) {
        let mut meta_acc = ValBuilder::new();
        let mut kws = Kws::default();
        let mut kwstar_acc: Option<ValBuilder> = None;
        for k in keywords {
            let kv = self.eval(&k.value);
            match k.arg {
                Some(a) if a == name!("metaclass") => meta_acc.push(kv),
                None => kwstar_acc.get_or_insert_with(ValBuilder::new).push(kv),
                Some(a) => {
                    State::join_into(&mut self.state.values, &mut kws, a, kv);
                }
            }
        }
        let meta_vals = meta_acc.finish(&mut self.state.values);
        let kwstar = kwstar_acc.map(|b| b.finish(&mut self.state.values));
        (meta_vals, kws, kwstar)
    }

    /// Record in `State` the base slots of class `cid`, its builtin container bases (by box
    /// kind) and its metaclasses.
    fn record_hierarchy(&mut self, cid: ClassId, slots: &[Slot], bases: Vals, metas: Vals) {
        if slots.iter().any(|s| !s.is_empty()) {
            self.state.add_bases(cid, slots);
        }
        let mut kinds: Vec<Name> = Vec::new();
        for &t in self.toks(bases).iter() {
            if let Token::Builtin { name, bound, .. } = self.tok(t)
                && bound.is_empty()
                && let Some(&k) = CONTAINER_BASES.get(&name)
                && !kinds.contains(&k)
            {
                kinds.push(k);
            }
        }
        if !kinds.is_empty() {
            self.state.add_builtin_bases(cid, &kinds);
        }
        for &t in self.toks(metas).iter() {
            if let Token::ClassObj(m) = self.tok(t) {
                self.state.add_metaclass(cid, m);
            }
        }
    }

    /// Call what Python calls once a class body has run, at the class statement's `site`, and
    /// return the class object's value.
    ///
    /// That is the first `__init_subclass__` of a base, with the class keywords, then each
    /// metaclass's `__new__` and `__init__`, with the bases and the namespace values `ns`.
    fn call_class_hooks(
        &mut self,
        cid: ClassId,
        bases: Vals,
        ns: Vals,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
    ) -> Vals {
        let cls_obj = self.state.values.tok(Token::ClassObj(cid));
        let init_sub = self.state.lookup_class_attr(cid, name!("__init_subclass__"), Some(cid));
        if init_sub != EMPTY {
            let bound_sub = self.bind_all(init_sub, cid, cls_obj);
            self.apply_discard(bound_sub, &[], None, kws, kwstar, site);
        }
        let mut metas = self.state.get_metaclasses(cid);
        let prog = self.prog;
        metas.sort_by(|a, b| prog.class(*a).sym.uid().cmp(prog.class(*b).sym.uid()));
        let cls_val = self.single(cls_obj);
        for meta_cid in metas {
            let meta_new = self.state.lookup_class_attr(meta_cid, name!("__new__"), None);
            if meta_new != EMPTY {
                let meta_obj = self.state.values.tok(Token::ClassObj(meta_cid));
                let bound_new = self.bind_all(meta_new, meta_cid, meta_obj);
                let mv = self.single(meta_obj);
                self.apply_discard(bound_new, &[mv, EMPTY, bases, ns], None, kws, kwstar, site);
            }
            let meta_init = self.state.lookup_class_attr(meta_cid, name!("__init__"), None);
            if meta_init != EMPTY {
                self.apply_discard(meta_init, &[cls_val, EMPTY, bases, ns], None, kws, kwstar, site);
            }
        }
        cls_val
    }
}
