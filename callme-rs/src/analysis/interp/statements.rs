//! Layer 7 of the interpreter: statements. `block` dispatches on the statement's kind;
//! assignments, `assert`, `del`, `return`, `raise`, and `run`, which runs the whole body.

use rustc_hash::FxHashSet;

use crate::analysis::sparse::{SPARSE_MIN_STMTS, StmtSub};
use crate::frontend::{Body, FuncKind};
use crate::model::{Alloc, EMPTY, SiteKind, Token, ValBuilder};
use crate::name;
use crate::stubs::Kws;
use crate::syntax::Name;
use crate::syntax::ast::{Delete, ExceptHandler, Expr, Stmt};
use crate::syntax::walk::NodeRef;

use super::base::Interp;

/// Return true if `s` can fork and join `Interp::env`, making its writes depend on the prior env.
#[inline]
fn is_compound_stmt(s: &Stmt) -> bool {
    matches!(
        s,
        Stmt::If(_)
            | Stmt::For(_)
            | Stmt::While(_)
            | Stmt::Try(_)
            | Stmt::With(_)
            | Stmt::Match(_)
            | Stmt::ClassDef(_)
    )
}

impl Interp<'_> {
    /// Run statements in order, dispatching each one by its kind.
    ///
    /// In flow mode, code after a `return`, `raise`, `break` or `continue` is still analysed,
    /// so its call sites stay in the graph. It starts from the environment at the jump, but the
    /// block stays dead afterwards, so its state never reaches live code.
    pub fn block(&mut self, stmts: &[Stmt]) {
        let mut reached = true;
        for s in stmts {
            if !self.live {
                // flow mode: dead code after a jump is still analysed, from the env at the jump
                reached = false;
                self.live = true;
            }
            self.stmt(s);
        }
        if !reached {
            // ... but its state never reaches live code
            self.live = false;
        }
    }

    /// Run one statement by its kind (`s_<Stmt>` in the Python version), or `generic_stmt`.
    pub fn stmt(&mut self, s: &Stmt) {
        match s {
            Stmt::Import(x) => self.s_import(x),
            Stmt::ImportFrom(x) => self.s_import_from(x),
            Stmt::AugAssign(x) => self.s_aug_assign(x),
            Stmt::Raise(x) => {
                // handlers start from their try's accumulator, which already holds this state
                self.eval_discard_opt(x.exc.as_ref());
                self.eval_discard_opt(x.cause.as_ref());
                if self.flow {
                    self.live = false;
                }
            }
            Stmt::Assign(x) => {
                let v = self.eval(&x.value);
                for t in &x.targets {
                    self.assign(t, v);
                }
            }
            Stmt::AnnAssign(x) => {
                // without a value nothing is bound, but the object of an attribute or subscript
                // target (and the index) is still evaluated; `T` is evaluated last, and only in
                // a module or class body (PEP 526 leaves a function's locals alone)
                match (&x.value, &x.target) {
                    (Some(value), t) => {
                        let v = self.eval(value);
                        self.assign(t, v);
                    }
                    (None, Expr::Attribute(a)) => {
                        self.eval_discard(&a.value);
                    }
                    (None, Expr::Subscript(i)) => {
                        self.eval_discard(&i.value);
                        self.eval_discard(&i.slice);
                    }
                    (None, _) => {}
                }
                if (!self.class_stack.is_empty() || matches!(self.info.kind, FuncKind::Module))
                    && self.runs_annotations()
                {
                    self.eval_discard(&x.annotation);
                }
            }
            Stmt::Assert(x) => {
                // `msg` runs only on failure, so its effects stay weak
                self.eval_discard(&x.test);
                if let Some(m) = &x.msg {
                    self.weakly(|it| it.eval_discard(m));
                }
            }
            Stmt::Delete(x) => self.s_delete(x),
            Stmt::Return(x) => {
                let v = self.eval_opt(x.value.as_ref());
                self.ret.push(v);
                if self.flow {
                    self.live = false;
                }
            }
            Stmt::FunctionDef(d) => self.s_function_def(d),
            Stmt::ClassDef(c) => self.s_class_def(c),
            Stmt::If(x) => self.s_if(s, x),
            Stmt::While(x) => self.s_while(s, x),
            Stmt::Break(_) => self.s_break(),
            Stmt::Continue(_) => self.s_continue(),
            Stmt::Try(x) => self.s_try(s, x),
            Stmt::Match(x) => self.s_match(x),
            Stmt::For(x) => self.s_for(x),
            Stmt::With(x) => self.s_with(x),
            Stmt::Expr(x) => self.eval_discard(&x.value),
            Stmt::Pass(_) | Stmt::Global(_) | Stmt::Nonlocal(_) => {}
            Stmt::TypeAlias(_) => self.generic_stmt(s),
        }
    }

    /// Return True if this function's module evaluates its annotations.
    ///
    /// Only a module with `from __future__ import annotations` does not
    /// (`ModuleInfo::future_annotations`). The CFG builder makes the same choice, so the call
    /// sites in annotations exist exactly when they are analysed.
    pub fn runs_annotations(&self) -> bool {
        !self.prog.module_of(&self.info.sym).future_annotations
    }

    /// Run a statement without its own handler: its expressions, nested statements and handlers.
    ///
    /// This is also how compound statements run in flow-insensitive mode, where branches and
    /// loops need no special treatment.
    pub fn generic_stmt(&mut self, s: &Stmt) {
        for c in NodeRef::Stmt(s).children() {
            match c {
                NodeRef::Expr(e) => self.eval_discard(e),
                NodeRef::Stmt(x) => self.block(std::slice::from_ref(x)),
                NodeRef::ExceptHandler(h) => self.handler(h),
                _ => {}
            }
        }
    }

    /// Run an `except` clause, binding `as name` to an instance of each caught class.
    pub fn handler(&mut self, h: &ExceptHandler) {
        if let Some(name) = h.name {
            let exc = self.eval_opt(h.type_.as_ref());
            let at = Alloc { func: self.info.id, line: h.pos.line, col: h.pos.col };
            let mut insts = Vec::new();
            for &t in self.toks(exc).iter() {
                if let Token::ClassObj(cls) = self.tok(t) {
                    insts.push(self.state.values.tok(Token::Instance { cls, alloc: Some(at) }));
                }
            }
            let v = self.state.values.of(insts);
            self.bind(name, v, false);
        } else {
            self.eval_discard_opt(h.type_.as_ref());
        }
        self.block(&h.body);
    }

    /// Run `del` on each target, calling the special methods involved.
    ///
    /// `del obj.attr` calls a property's deleter or a descriptor's `__delete__`, and `del x[i]`
    /// calls `__delitem__`. In flow mode `del name` leaves a local empty until it is rebound.
    fn s_delete(&mut self, s: &Delete) {
        for t in &s.targets {
            match t {
                Expr::Attribute(a) => {
                    let site = self.site(t, SiteKind::Attr);
                    self.weakly(|it| {
                        let objs = it.eval(&a.value);
                        for &obj in it.toks(objs).iter() {
                            let Some(cls) = it.instance_cls(obj) else {
                                continue;
                            };
                            let cls_vals = it.state.lookup_class_attr(cls, a.attr, None);
                            let mut fdels = ValBuilder::new();
                            let objv = it.single(obj);
                            for &tok in it.toks(cls_vals).iter() {
                                match it.tok(tok) {
                                    Token::Property { fdel, .. } if fdel != EMPTY => fdels.push(fdel),
                                    Token::Instance { cls: dcls, .. } => {
                                        let del_fn = it.state.lookup_class_attr(dcls, name!("__delete__"), None);
                                        if del_fn != EMPTY {
                                            let bound = it.bind_all(del_fn, dcls, tok);
                                            it.apply_discard(bound, &[objv], None, &Kws::default(), None, site);
                                        }
                                    }
                                    _ => {}
                                }
                            }
                            let fdels = fdels.finish(&mut it.state.values);
                            let fdels = it.state.deref(fdels);
                            if fdels != EMPTY {
                                it.apply_discard(fdels, &[objv], None, &Kws::default(), None, site);
                            }
                        }
                    });
                }
                Expr::Subscript(x) => {
                    let slc = self.eval(&x.slice);
                    let obj = self.eval(&x.value);
                    let site = self.site(t, SiteKind::Op);
                    self.invoke_dunder_discard(obj, name!("__delitem__"), &[slc], site);
                }
                Expr::Name(n) if self.flow && self.class_stack.is_empty() && self.info.locals.contains(&n.id) => {
                    self.env.shift_remove(&n.id); // `del x`: x holds nothing until rebound
                    if self.stmt_recording {
                        self.stmt_writes.insert(n.id);
                        if self.stmt_weak_writes || self.weak_depth > 0 {
                            self.stmt_deps.insert(n.id);
                        }
                    }
                }
                other => {
                    self.eval_discard(other);
                }
            }
        }
    }

    /// Run `stmts` incrementally via `SparseCache`, replaying clean top-level statements.
    #[allow(clippy::too_many_lines)]
    fn run_sparse(&mut self, stmts: &[Stmt]) {
        let plan_id = self
            .state
            .deps
            .as_deref_mut()
            .and_then(|d| d.sparse.as_deref_mut())
            .expect("run_sparse called without sparse cache")
            .get_or_create(self.node, stmts.len());
        let is_merged = self.state.ctx_of(self.node).merged;
        let initialized = self
            .state
            .deps
            .as_deref()
            .and_then(|d| d.sparse.as_deref())
            .expect("sparse cache present")
            .plan(plan_id)
            .initialized;
        let mut reached = true;
        if !initialized {
            if is_merged {
                let entry_copy = self.env.clone();
                self.state
                    .deps
                    .as_deref_mut()
                    .and_then(|d| d.sparse.as_deref_mut())
                    .expect("sparse cache present")
                    .plan_mut(plan_id)
                    .entry_env = entry_copy;
            }
            let mut always_cnt: u32 = 0;
            for (i, s) in stmts.iter().enumerate() {
                if !self.live {
                    reached = false;
                    self.live = true;
                }
                self.stmt_deps.clear();
                self.stmt_writes.clear();
                self.stmt_recording = true;
                self.stmt_weak_writes = is_compound_stmt(s);
                let empty_before = self.empty_decos.len();
                if let Some(d) = self.state.deps.as_deref_mut() {
                    if let Some(sp) = d.sparse.as_deref_mut() {
                        sp.plan_mut(plan_id).clear_dirty(i);
                    }
                    d.set_stmt(Some(StmtSub { plan: plan_id, idx: i as u32 }));
                }
                self.stmt(s);
                self.stmt_recording = false;
                self.stmt_weak_writes = false;
                let ad = self.empty_decos.len() > empty_before;
                if ad {
                    always_cnt += 1;
                }
                let plan = self
                    .state
                    .deps
                    .as_deref_mut()
                    .and_then(|d| d.sparse.as_deref_mut())
                    .expect("sparse cache present")
                    .plan_mut(plan_id);
                let rec = &mut plan.stmts[i];
                rec.dep_locals.clear();
                rec.dep_locals.extend(self.stmt_deps.iter().copied());
                rec.effects.clear();
                rec.effects.extend(self.stmt_writes.iter().map(|&k| (k, self.env.get(&k).copied())));
                rec.ended_live = self.live;
                rec.always_dirty = ad;
            }
            if let Some(d) = self.state.deps.as_deref_mut() {
                d.set_stmt(None);
                if let Some(sp) = d.sparse.as_deref_mut() {
                    let plan = sp.plan_mut(plan_id);
                    plan.always_dirty_count = always_cnt;
                    plan.initialized = true;
                }
            }
            if !reached {
                self.live = false;
            }
            return;
        }

        let mut changed_locals: FxHashSet<Name> = FxHashSet::default();
        if is_merged {
            let plan = self
                .state
                .deps
                .as_deref_mut()
                .and_then(|d| d.sparse.as_deref_mut())
                .expect("sparse cache present")
                .plan_mut(plan_id);
            for (&k, &v) in &self.env {
                if plan.entry_env.get(&k).copied() != Some(v) {
                    changed_locals.insert(k);
                }
            }
            for &k in plan.entry_env.keys() {
                if !self.env.contains_key(&k) {
                    changed_locals.insert(k);
                }
            }
            if !changed_locals.is_empty() {
                plan.entry_env = self.env.clone();
            }
        }
        {
            let plan = self
                .state
                .deps
                .as_deref()
                .and_then(|d| d.sparse.as_deref())
                .expect("sparse cache present")
                .plan(plan_id);
            if plan.dirty_is_empty() && changed_locals.is_empty() && plan.always_dirty_count == 0 {
                return;
            }
        }

        for (i, s) in stmts.iter().enumerate() {
            if !self.live {
                reached = false;
                self.live = true;
            }
            let is_clean = {
                let plan = self
                    .state
                    .deps
                    .as_deref()
                    .and_then(|d| d.sparse.as_deref())
                    .expect("sparse cache present")
                    .plan(plan_id);
                let rec = &plan.stmts[i];
                if !rec.always_dirty
                    && !plan.is_dirty(i)
                    && (changed_locals.is_empty() || !rec.dep_locals.iter().any(|k| changed_locals.contains(k)))
                {
                    for &(k, v) in &rec.effects {
                        match v {
                            Some(val) => {
                                self.env.insert(k, val);
                            }
                            None => {
                                self.env.shift_remove(&k);
                            }
                        }
                        if !changed_locals.is_empty() {
                            changed_locals.remove(&k);
                        }
                    }
                    self.live = rec.ended_live;
                    true
                } else {
                    false
                }
            };
            if is_clean {
                continue;
            }
            self.stmt_deps.clear();
            self.stmt_writes.clear();
            self.stmt_recording = true;
            self.stmt_weak_writes = is_compound_stmt(s);
            let empty_before = self.empty_decos.len();
            if let Some(d) = self.state.deps.as_deref_mut() {
                if let Some(sp) = d.sparse.as_deref_mut() {
                    sp.plan_mut(plan_id).clear_dirty(i);
                }
                d.set_stmt(Some(StmtSub { plan: plan_id, idx: i as u32 }));
            }
            self.stmt(s);
            self.stmt_recording = false;
            self.stmt_weak_writes = false;
            let ad = self.empty_decos.len() > empty_before;
            let plan = self
                .state
                .deps
                .as_deref_mut()
                .and_then(|d| d.sparse.as_deref_mut())
                .expect("sparse cache present")
                .plan_mut(plan_id);
            let rec = &mut plan.stmts[i];
            for &(k, old_v) in &rec.effects {
                if self.env.get(&k).copied() == old_v {
                    changed_locals.remove(&k);
                } else {
                    changed_locals.insert(k);
                }
            }
            if rec.effects.len() <= 16 {
                for &k in &self.stmt_writes {
                    if !rec.effects.iter().any(|&(ek, _)| ek == k) {
                        changed_locals.insert(k);
                    }
                }
            } else {
                let old_keys: FxHashSet<Name> = rec.effects.iter().map(|&(k, _)| k).collect();
                for &k in &self.stmt_writes {
                    if !old_keys.contains(&k) {
                        changed_locals.insert(k);
                    }
                }
            }
            rec.dep_locals.clear();
            rec.dep_locals.extend(self.stmt_deps.iter().copied());
            rec.effects.clear();
            rec.effects.extend(self.stmt_writes.iter().map(|&k| (k, self.env.get(&k).copied())));
            rec.ended_live = self.live;
            if ad != rec.always_dirty {
                rec.always_dirty = ad;
                if ad {
                    plan.always_dirty_count += 1;
                } else {
                    plan.always_dirty_count -= 1;
                }
            }
        }
        if let Some(d) = self.state.deps.as_deref_mut() {
            d.set_stmt(None);
        }
        if !reached {
            self.live = false;
        }
    }

    /// Run the function's body: a lambda's expression becomes its return value.
    ///
    /// In flow mode the names that defs bind start out not exact (`holds_its_def`): until its
    /// def has run, a name holds whatever the caller or an outer scope gave it.
    pub fn run(&mut self) {
        let info = self.info;
        if self.flow && !info.def_names.is_empty() {
            let mark = self.inexact();
            for &key in info.def_names.values() {
                self.env.insert(key, mark);
            }
        }
        match info.body() {
            Body::Expr(e) => {
                let v = self.eval(e);
                self.ret.push(v);
            }
            Body::Stmts(stmts) => {
                if self.flow
                    && self.allow_sparse
                    && stmts.len() >= SPARSE_MIN_STMTS
                    && self.state.deps.as_deref().is_some_and(|d| d.sparse.is_some())
                {
                    self.run_sparse(stmts);
                } else {
                    self.block(stmts);
                }
            }
        }
    }
}
