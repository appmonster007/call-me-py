//! Layer 7 of the interpreter: statements. `block` dispatches on the statement's kind;
//! assignments, `assert`, `del`, `return`, `raise`, and `run`, which runs the whole body.

use crate::frontend::{Body, FuncKind};
use crate::model::{Alloc, EMPTY, SiteKind, Token, ValBuilder};
use crate::name;
use crate::stubs::Kws;
use crate::syntax::ast::{Delete, ExceptHandler, Expr, Stmt};
use crate::syntax::walk::NodeRef;

use super::base::Interp;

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
                }
                other => {
                    self.eval_discard(other);
                }
            }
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
            Body::Stmts(stmts) => self.block(stmts),
        }
    }
}
