//! Layer 6 of the interpreter: expressions. `eval` dispatches on the expression's kind; names,
//! lambdas, calls, literals and containers, conditional and boolean expressions, `await`,
//! `yield` and comprehensions live here.

use crate::model::{EMPTY, FuncId, SiteKind, TokId, ValBuilder, Vals};
use crate::name;
use crate::stubs::{Kws, MUTATOR_KINDS, boxes_of, holds_box};
use crate::syntax::Name;
use crate::syntax::ast::{Call, Comprehension, Ctx, Expr, IfExp, Lambda, Pos};
use crate::syntax::walk::NodeRef;

use super::base::Interp;
use crate::analysis::state::{Env, State, join_envs, mk_closure};

impl<'a> Interp<'a> {
    /// Evaluate expression `e` by dispatching on its kind (`e_<Expr>` in the Python version).
    pub fn eval(&mut self, e: &Expr) -> Vals {
        match e {
            Expr::Name(n) => {
                if n.ctx == Ctx::Load {
                    self.lookup(n.id)
                } else {
                    EMPTY
                }
            }
            Expr::Lambda(l) => self.e_lambda(l),
            Expr::Call(c) => self.e_call_with(e, c, true),
            Expr::IfExp(x) => self.e_if_exp(x),
            Expr::BoolOp(x) => self.e_bool_op(&x.values),
            Expr::NamedExpr(x) => {
                // the binding is weak, since it may sit in a branch
                let v = self.eval(&x.value);
                if let Expr::Name(n) = &*x.target {
                    self.bind(n.id, v, true);
                }
                v
            }
            Expr::List(x) => {
                let u = self.union_of(&x.elts);
                let b = self.new_box(name!("list"), e);
                self.u(u, b)
            }
            Expr::Set(x) => {
                let u = self.union_of(&x.elts);
                let b = self.new_box(name!("set"), e);
                self.u(u, b)
            }
            Expr::Tuple(x) => self.union_of(&x.elts), // immutable: no Box needed
            Expr::Dict(d) => self.e_dict(e, &d.keys, &d.values),
            Expr::Starred(s) => {
                // [*xs]: the elements of xs
                let v = self.eval(&s.value);
                self.state.elements(v)
            }
            Expr::Await(a) => self.e_await(e, &a.value),
            Expr::Yield(y) => {
                let v = match &y.value {
                    Some(x) => self.eval(x),
                    None => EMPTY,
                };
                self.ret.push(v);
                EMPTY
            }
            Expr::YieldFrom(y) => {
                let v = self.eval(&y.value);
                let d = self.state.elements(v);
                self.ret.push(d);
                EMPTY
            }
            Expr::GeneratorExp(c) => self.e_comp_elements(c.pos, &c.generators, &c.elt),
            Expr::ListComp(c) => {
                let out = self.e_comp_elements(c.pos, &c.generators, &c.elt);
                let b = self.new_box(name!("list"), e);
                self.u(out, b)
            }
            Expr::SetComp(c) => {
                let out = self.e_comp_elements(c.pos, &c.generators, &c.elt);
                let b = self.new_box(name!("set"), e);
                self.u(out, b)
            }
            Expr::DictComp(c) => {
                let b = self.new_box(name!("dict"), e);
                self.e_dict_comp(b, c.pos, &c.generators, &c.key, &c.value)
            }
            Expr::Attribute(a) => self.e_attribute(e, a),
            Expr::Subscript(s) => self.e_subscript(e, s),
            Expr::BinOp(b) => self.e_binop(e, b),
            Expr::UnaryOp(u) => self.e_unaryop(e, u),
            Expr::Compare(c) => self.e_compare(e, c),
            Expr::FormattedValue(f) => self.e_formatted_value(e, f),
            Expr::Constant(_) => EMPTY,
            Expr::JoinedStr(j) => {
                for v in &j.values {
                    self.eval_discard(v);
                }
                EMPTY
            }
            Expr::Slice(s) => {
                self.eval_discard_opt(s.lower.as_deref());
                self.eval_discard_opt(s.upper.as_deref());
                self.eval_discard_opt(s.step.as_deref());
                EMPTY
            }
        }
    }

    /// Evaluate `body if test else orelse`: either branch may run, so both bind weakly.
    fn e_if_exp(&mut self, x: &IfExp) -> Vals {
        self.eval_discard(&x.test);
        self.weakly(|it| {
            let b = it.eval(&x.body);
            let o = it.eval(&x.orelse);
            it.u(b, o)
        })
    }

    /// Evaluate `a and b ...` or `a or b ...` (operands `values`): any operand may be the
    /// result, and the ones after the first may not run, so they bind weakly.
    fn e_bool_op(&mut self, values: &[Expr]) -> Vals {
        let mut out = ValBuilder::new();
        if let Some(first) = values.first() {
            let v = self.eval(first);
            out.push(v);
        }
        if values.len() > 1 {
            self.weakly(|it| {
                for v in &values[1..] {
                    let r = it.eval(v);
                    out.push(r);
                }
            });
        }
        out.finish(&mut self.state.values)
    }

    /// Evaluate dict display `e` with `keys` and `values` (a None key is `**other`): a new dict
    /// box, joined with the values, whose keys and those of each `other` become the box's keys.
    fn e_dict(&mut self, e: &Expr, keys: &[Option<Expr>], values: &[Expr]) -> Vals {
        let bx = self.new_box(name!("dict"), e);
        let mut out = ValBuilder::new();
        out.push(bx);
        let mut all_keys = ValBuilder::new();
        for (k, v) in keys.iter().zip(values) {
            let r = match k {
                None => {
                    let x = self.eval(v);
                    let ks = self.state.dict_keys(x);
                    all_keys.push(ks);
                    self.state.deref(x)
                }
                Some(k) => {
                    let ks = self.eval(k);
                    all_keys.push(ks);
                    self.eval(v)
                }
            };
            out.push(r);
        }
        let all_keys = all_keys.finish(&mut self.state.values);
        self.state.add_dict_keys(bx, all_keys);
        out.finish(&mut self.state.values)
    }

    /// Evaluate `await value` (expression `e`): the result of `value.__await__()`, or `value`
    /// itself when it has no `__await__`.
    fn e_await(&mut self, e: &Expr, value: &Expr) -> Vals {
        let v = self.eval(value);
        let site = self.site(e, SiteKind::Op);
        let (found, out) = self.invoke_dunder(v, name!("__await__"), &[], site);
        if found { out } else { v }
    }

    /// Evaluate a dict comprehension `{key: value for ...}` at `pos`, whose dict is box `b`: the
    /// box joined with the values, whose keys become the box's keys.
    fn e_dict_comp(&mut self, b: Vals, pos: Pos, generators: &[Comprehension], key: &Expr, value: &Expr) -> Vals {
        let out = self.run_comp(pos, generators, |it| {
            let k = it.eval(key);
            it.state.add_dict_keys(b, k);
            it.eval(value)
        });
        self.u(out, b)
    }

    /// Evaluate `e` if it is present; `None` gives `EMPTY`.
    pub fn eval_opt(&mut self, e: Option<&Expr>) -> Vals {
        e.map_or(EMPTY, |e| self.eval(e))
    }

    /// Evaluate expression `e` for its calls and side effects, discarding its result.
    ///
    /// For a call, skips reading closure return values (`need_value = false`); for bare constants
    /// and variable names, does nothing (avoiding spurious read dependencies).
    pub fn eval_discard(&mut self, e: &Expr) {
        match e {
            Expr::Constant(_) | Expr::Name(_) => {}
            Expr::Call(c) => {
                self.e_call_with(e, c, false);
            }
            Expr::BoolOp(x) => {
                if let Some(first) = x.values.first() {
                    self.eval_discard(first);
                }
                if x.values.len() > 1 {
                    self.weakly(|it| {
                        for v in &x.values[1..] {
                            it.eval_discard(v);
                        }
                    });
                }
            }
            Expr::IfExp(x) => {
                self.eval_discard(&x.test);
                self.weakly(|it| {
                    it.eval_discard(&x.body);
                    it.eval_discard(&x.orelse);
                });
            }
            Expr::JoinedStr(j) => {
                for v in &j.values {
                    self.eval_discard(v);
                }
            }
            Expr::Slice(s) => {
                self.eval_discard_opt(s.lower.as_deref());
                self.eval_discard_opt(s.upper.as_deref());
                self.eval_discard_opt(s.step.as_deref());
            }
            other => {
                self.eval(other);
            }
        }
    }

    /// Evaluate `e` for side effects if present, discarding its result.
    pub fn eval_discard_opt(&mut self, e: Option<&Expr>) {
        if let Some(e) = e {
            self.eval_discard(e);
        }
    }

    /// Evaluate the subexpressions of `e` for their calls, and return `EMPTY`.
    pub fn generic(&mut self, e: &Expr) -> Vals {
        for c in NodeRef::Expr(e).children() {
            if let NodeRef::Expr(x) = c {
                self.eval(x);
            }
        }
        EMPTY
    }

    /// Evaluate the default values of function `func`, record them, and return its closure token.
    ///
    /// They are evaluated in source order, positional ones first, in the scope that runs the
    /// def or lambda (its class body, comprehension and flow state included), and joined into
    /// `State.defaults` under the closure token made here, where `bind_args` reads them. In
    /// flow-insensitive mode the body re-runs until its environment is stable, so they are kept
    /// in `pending_defaults` until then (`analyze`): the values of the earlier runs are partial.
    pub fn closure_with_defaults(&mut self, func: FuncId) -> TokId {
        let info = self.prog.func(func);
        let mut found = Env::default();
        for &(name, d) in &info.sig.defaults {
            let vals = self.eval(info.default_expr(d));
            if vals != EMPTY {
                found.insert(name, vals);
            }
        }
        let tok = mk_closure(&mut self.state.values, func, Some(self.node));
        if found.is_empty() {
            return tok;
        }
        if self.flow {
            self.state.add_defaults(tok, &found);
            return tok;
        }
        let acc = self.pending_defaults.entry(tok).or_default();
        for (name, vals) in found {
            State::join_into(&mut self.state.values, acc, name, vals);
        }
        tok
    }

    /// Return the closure token of a lambda, after recording its default values.
    fn e_lambda(&mut self, l: &Lambda) -> Vals {
        let c = self.closure_with_defaults(self.prog.by_node[&l.key]);
        self.single(c)
    }

    /// Evaluate a call: the callee, then the arguments, then the call itself through `apply`.
    ///
    /// For a method call `recv.m(...)` the receiver is evaluated once. If the receiver holds a
    /// container of a kind that has `m` (`MUTATOR_KINDS`), or `m` resolves to nothing, the call
    /// may be a container method such as `xs.append(f)`, and `mutate_container` records what
    /// it stores. An instance of a container subclass counts as its boxes, unless a user class
    /// defines `m` (`container_boxes`). When `need_value` is false, closure return values are
    /// not read.
    fn e_call_with(&mut self, e: &Expr, c: &Call, need_value: bool) -> Vals {
        let mut recv: Option<Vals> = None; // receiver of a method call, evaluated once
        let mut exact = false;
        let callee = match &*c.func {
            Expr::Attribute(a) => {
                let r = self.eval(&a.value);
                recv = Some(r);
                self.attribute(r, &c.func, a)
            }
            other => {
                let v = self.eval(other);
                exact = matches!(other, Expr::Name(n) if self.holds_its_def(n.id));
                v
            }
        };
        let mut pos: Vec<Vals> = Vec::new();
        let mut star_acc: Option<ValBuilder> = None; // None = no `*` at the call
        let mut kws = Kws::default();
        let mut kwstar_acc: Option<ValBuilder> = None; // None = no `**` at the call
        for a in &c.args {
            if let Expr::Starred(s) = a {
                let v = self.eval(&s.value);
                let d = self.state.elements(v);
                star_acc.get_or_insert_with(ValBuilder::new).push(d);
            } else if let Some(acc) = star_acc.as_mut() {
                let v = self.eval(a);
                acc.push(v);
            } else {
                let v = self.eval(a);
                pos.push(v);
            }
        }
        for k in &c.keywords {
            let v = self.eval(&k.value);
            match k.arg {
                None => {
                    let d = self.state.deref(v);
                    kwstar_acc.get_or_insert_with(ValBuilder::new).push(d);
                }
                Some(name) => {
                    State::join_into(&mut self.state.values, &mut kws, name, v);
                }
            }
        }
        let star = star_acc.map(|b| b.finish(&mut self.state.values));
        let kwstar = kwstar_acc.map(|b| b.finish(&mut self.state.values));
        let site = self.site(e, SiteKind::Call);
        let mut out = self.apply_with(callee, &pos, star, &kws, kwstar, site, exact, need_value);
        if let (Some(mut recv), Expr::Attribute(a)) = (recv, &*c.func) {
            let kinds = MUTATOR_KINDS.get(&a.attr);
            if kinds.is_some() {
                // an instance of a container subclass stands for its boxes
                let boxes = self.container_boxes(recv, a.attr);
                recv = self.u(recv, boxes);
            }
            if callee == EMPTY || kinds.is_some_and(|k| holds_box(&self.state.values, recv, k)) {
                let m = self.mutate_container(&a.value, recv, a.attr, &pos, star, &kws, kwstar, need_value);
                if need_value {
                    out = self.u(out, m);
                }
            }
        }
        if need_value { out } else { EMPTY }
    }

    /// Record the values a container method stores into `recv`, and return the call's result.
    ///
    /// Handles `append`, `add`, `extend`, `insert`, `setdefault` and `update`; the stored values
    /// are joined into the containers with `store`, and a dict's new keys into its keys
    /// (`State::add_dict_keys`): those of a mapping, or the items of pairs, which `update` may
    /// take. Only `setdefault` returns something: the container's elements plus the default
    /// (skipped when `need_value` is false). Any other method returns `EMPTY`.
    ///
    /// target  the receiver expression, widened when the container has no `Box`
    #[allow(clippy::too_many_arguments)]
    fn mutate_container(
        &mut self,
        target: &Expr,
        recv: Vals,
        method: Name,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        need_value: bool,
    ) -> Vals {
        let p = |i: usize| pos.get(i).copied().unwrap_or(EMPTY);
        let star = star.unwrap_or(EMPTY);
        let added = match &*method {
            "append" | "appendleft" | "add" => self.u(p(0), star),
            "extend" | "extendleft" => {
                // takes an iterable: its elements
                let x = self.u(p(0), star);
                self.state.elements(x)
            }
            "insert" => self.u(p(1), star),
            "setdefault" => {
                let d = kws.get(&name!("default")).copied().unwrap_or(EMPTY);
                let a = self.u(p(1), d);
                let b = self.u(a, star);
                let added = self.u(b, kwstar.unwrap_or(EMPTY));
                self.store(target, recv, added, true);
                let key = self.u(p(0), star);
                self.state.add_dict_keys(recv, key);
                if !need_value {
                    return EMPTY;
                }
                let elems = self.state.deref(recv);
                return self.u(elems, added);
            }
            "update" | "symmetric_difference_update" => {
                let a = self.u(p(0), star);
                let src = self.u(a, kwstar.unwrap_or(EMPTY));
                let mut added_b = ValBuilder::new();
                added_b.push(self.state.deref(src));
                for &v in kws.values() {
                    added_b.push(v);
                }
                let added = added_b.finish(&mut self.state.values);
                let keys = self.state.dict_keys(src);
                let all = self.u(added, keys);
                self.state.add_dict_keys(recv, all);
                if keys != EMPTY {
                    // a set takes the keys of a dict
                    let sets = boxes_of(&self.state.values, recv, name!("set"));
                    let sets = self.state.values.of(sets);
                    self.store(target, sets, keys, false);
                }
                added
            }
            _ => return EMPTY,
        };
        self.store(target, recv, added, true);
        EMPTY
    }

    /// Return the union of the values of the expressions in `elts`.
    fn union_of(&mut self, elts: &[Expr]) -> Vals {
        let mut out = ValBuilder::new();
        for x in elts {
            let v = self.eval(x);
            out.push(v);
        }
        out.finish(&mut self.state.values)
    }

    /// Drop the variables of a finished comprehension from `env`, as they have their own scope.
    ///
    /// In flow-insensitive mode, the variables a lambda reads (`FuncInfo.comp_captured`) stay,
    /// since `env` is then the summary that the lambda reads them from.
    pub fn end_comp(&mut self, frame: &[(Name, Name)]) {
        for (_, key) in frame {
            if self.flow || !self.info.comp_captured.contains(key) {
                self.env.shift_remove(key);
            }
        }
    }

    /// Run the comprehension at `pos`: its generators and `body`, iterating to a local fixpoint
    /// in flow mode.
    ///
    /// The outermost iterable runs once before the loop, in the enclosing scope; then the
    /// comprehension's variables are bound under their keys (`FuncInfo.comps`), and target
    /// bindings, `if` filters, inner generators and `body` repeat while the enclosing
    /// environment grows (e.g. via `:=` or side-effecting calls). At the end the variables are
    /// dropped (`end_comp`).
    fn run_comp(&mut self, pos: Pos, gens: &[Comprehension], mut body: impl FnMut(&mut Interp<'a>) -> Vals) -> Vals {
        let first_elems = self.iter_expr(&gens[0].iter, gens[0].is_async);
        let frame: &'a [(Name, Name)] = &self.info.comps[&pos];
        self.comp_stack.push(frame);
        let out = if self.flow {
            let mut out = ValBuilder::new();
            let mut head = self.env.clone();
            loop {
                self.env = head.clone();
                let r = self.weakly(|it| {
                    it.assign(&gens[0].target, first_elems);
                    for c in &gens[0].ifs {
                        it.eval_discard(c);
                    }
                    for g in &gens[1..] {
                        let elems = it.iter_expr(&g.iter, g.is_async);
                        it.assign(&g.target, elems);
                        for c in &g.ifs {
                            it.eval_discard(c);
                        }
                    }
                    body(it)
                });
                out.push(r);
                self.end_comp(frame);
                let grown = join_envs(&mut self.state.values, [&head, &self.env]);
                if grown == head {
                    break;
                }
                head = grown;
            }
            self.env = head;
            out.finish(&mut self.state.values)
        } else {
            self.assign(&gens[0].target, first_elems);
            for c in &gens[0].ifs {
                self.eval_discard(c);
            }
            for g in &gens[1..] {
                let elems = self.iter_expr(&g.iter, g.is_async);
                self.assign(&g.target, elems);
                for c in &g.ifs {
                    self.eval_discard(c);
                }
            }
            let out = body(self);
            self.end_comp(frame);
            out
        };
        self.comp_stack.pop();
        out
    }

    /// Evaluate a generator expression, or a list or set comprehension's body: its elements.
    fn e_comp_elements(&mut self, pos: Pos, gens: &[Comprehension], elt: &Expr) -> Vals {
        self.run_comp(pos, gens, |it| it.eval(elt))
    }
}
