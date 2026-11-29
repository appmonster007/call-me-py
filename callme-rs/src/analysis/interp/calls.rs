//! Layer 3 of the interpreter: calls. Binding arguments to parameters (with default values),
//! creating instances, and `apply`, which calls every callable a value may be.

use indexmap::IndexMap;
use rustc_hash::FxBuildHasher;

use crate::frontend::NameSet;
use crate::model::{Alloc, EMPTY, FuncId, Site, TokId, Token, ValBuilder, Vals};
use crate::name;
use crate::stubs::{Args, Kws, STUBS};
use crate::syntax::Name;

use super::base::Interp;
use crate::analysis::staging::LocalEnv;
use crate::analysis::state::{DepKey, Writes};

/// Return True if dispatching `tok` in `apply` can recursively re-enter `apply` via a cycle.
fn needs_cycle_guard(tok: &Token) -> bool {
    match tok {
        Token::BoundMethod { .. } | Token::StaticMethod(_) | Token::Instance { .. } | Token::ClassObj(_) => true,
        Token::Builtin { bound, bound_kw, .. } => !bound.is_empty() || !bound_kw.is_empty(),
        _ => false,
    }
}

impl Interp<'_> {
    /// Bind call arguments to the parameters of closure `func`; return the callee's entry state.
    ///
    /// The result is a list of (parameter, values) pairs sorted by name, without parameters
    /// that get no values. With `*args` or `**kwargs` at the call, their values may fill any
    /// parameter that is still open. A parameter that no argument names gets its default value,
    /// as evaluated where the closure was defined (`State.defaults`). Return None when the call
    /// cannot match the signature: too many positional arguments, an unknown or repeated
    /// keyword, or a missing required argument.
    pub fn bind_args(
        &mut self,
        tok: TokId,
        func: FuncId,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
    ) -> Option<Vec<(Name, Vals)>> {
        let mut out = Vec::new();
        self.bind_args_into(tok, func, pos, star, kws, kwstar, &mut out).then_some(out)
    }

    /// Bind call arguments into `out` (cleared first); return `false` when the signature rejects.
    #[allow(clippy::too_many_arguments)]
    pub fn bind_args_into(
        &mut self,
        tok: TokId,
        func: FuncId,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        out: &mut Vec<(Name, Vals)>,
    ) -> bool {
        out.clear();
        let sig = &self.prog.func(func).sig;
        if star.is_none() && kws.is_empty() && kwstar.is_none() {
            if sig.req_kwonly {
                return false;
            }
            let n_pos = pos.len();
            let n_sig = sig.pos.len();
            if n_pos < sig.min_pos || (n_pos > n_sig && sig.vararg.is_none()) {
                return false;
            }
            if n_pos >= n_sig && !sig.has_kw_defaults {
                if n_pos == n_sig {
                    for &(name, idx) in &sig.pos_order {
                        let v = pos[idx];
                        if v != EMPTY {
                            out.push((name, v));
                        }
                    }
                    return true;
                }
                let var_val = if n_pos == n_sig + 1 {
                    pos[n_sig]
                } else {
                    self.state.values.union_all(pos[n_sig..].iter().copied())
                };
                if var_val != EMPTY {
                    for &(name, idx) in &sig.pos_var_order {
                        let v = if idx == usize::MAX { var_val } else { pos[idx] };
                        if v != EMPTY {
                            out.push((name, v));
                        }
                    }
                } else {
                    for &(name, idx) in &sig.pos_order {
                        let v = pos[idx];
                        if v != EMPTY {
                            out.push((name, v));
                        }
                    }
                }
                return true;
            }
        }
        let mut vals: IndexMap<Name, ValBuilder, FxBuildHasher> = IndexMap::default();
        let mut assigned = NameSet::default();
        for (i, &v) in pos.iter().enumerate() {
            if let Some(&p) = sig.pos.get(i) {
                if v != EMPTY {
                    vals.entry(p).or_default().push(v);
                }
                assigned.insert(p);
            } else {
                let Some(va) = sig.vararg else {
                    return false; // without `*args`: too many positional arguments
                };
                if v != EMPTY {
                    vals.entry(va).or_default().push(v);
                }
            }
        }
        if let Some(s) = star
            && s != EMPTY
        {
            for &n in sig.pos.iter().skip(pos.len()) {
                vals.entry(n).or_default().push(s);
            }
            if let Some(va) = sig.vararg {
                vals.entry(va).or_default().push(s);
            }
        }
        if !kws.is_empty() || kwstar.is_some() {
            for (&k, &v) in kws {
                if sig.kw_names.contains(&k) {
                    if assigned.contains(&k) {
                        return false;
                    }
                    if v != EMPTY {
                        vals.entry(k).or_default().push(v);
                    }
                    assigned.insert(k);
                } else {
                    let Some(kw) = sig.kwarg else {
                        return false; // without `**kwargs`: an unknown keyword
                    };
                    if v != EMPTY {
                        vals.entry(kw).or_default().push(v);
                    }
                }
            }
            if let Some(ks) = kwstar
                && ks != EMPTY
            {
                for &n in &sig.kw_names {
                    if !assigned.contains(&n) {
                        vals.entry(n).or_default().push(ks);
                    }
                }
                if let Some(kw) = sig.kwarg {
                    vals.entry(kw).or_default().push(ks);
                }
            }
        }
        let missing_posonly =
            sig.posonly > 0 && sig.pos[..sig.posonly].iter().any(|n| sig.required.contains(n) && !assigned.contains(n));
        if (missing_posonly && star.is_none())
            || (sig.required.iter().any(|n| !assigned.contains(n)) && star.is_none() && kwstar.is_none())
        {
            return false; // missing required argument
        }
        if !sig.defaults.is_empty() {
            self.state.read(DepKey::Defaults(tok));
            if let Some(defaults) = self.state.defaults_of(tok) {
                for (&n, &v) in defaults {
                    if !assigned.contains(&n) && v != EMPTY {
                        vals.entry(n).or_default().push(v);
                    }
                }
            }
        }
        let values = &mut self.state.values;
        for (n, b) in vals {
            let v = b.finish(values);
            if v != EMPTY {
                out.push((n, v));
            }
        }
        out.sort_by_key(|p| p.0);
        true
    }

    /// Create instances of class token `tok` as `type.__call__` does, and return them.
    ///
    /// `__new__` is called if the class or a base defines it; otherwise a new instance is
    /// allocated at `site`. Each created instance of the class then has `__init__` called with
    /// the same arguments. An instance of a container subclass also gets the elements the
    /// builtin `__init__` or `__new__` would store (`fill_container`).
    pub fn instantiate(
        &mut self,
        tok: TokId,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
    ) -> Vals {
        let Token::ClassObj(cls) = self.tok(tok) else {
            return EMPTY;
        };
        self.weakly(|it| {
            let new_fn = it.state.lookup_class_attr(cls, name!("__new__"), None);
            let created = if new_fn == EMPTY {
                it.one(Token::Instance { cls, alloc: Some(Alloc::of(&site)) })
            } else {
                let bound_new = it.bind_all(new_fn, cls, tok);
                let mut args = vec![it.single(tok)];
                args.extend_from_slice(pos);
                it.apply(bound_new, &args, star, kws, kwstar, site)
            };
            for &obj in it.toks(created).iter() {
                let Some(ocls) = it.instance_cls(obj) else {
                    continue;
                };
                if it.state.mro(ocls).contains(&cls) {
                    let init = it.state.lookup_class_attr(ocls, name!("__init__"), None);
                    if init != EMPTY {
                        let bound_init = it.bind_all(init, ocls, obj);
                        it.apply_discard(bound_init, pos, star, kws, kwstar, site);
                    }
                    if !it.state.builtin_bases.is_empty() {
                        it.fill_container(obj, pos, star, kws, kwstar, site);
                    }
                }
            }
            created
        })
    }

    /// Store the constructor arguments into the boxes of `obj`, if it is a container subclass.
    ///
    /// `list`, `dict`, `set` and `deque` take their elements in `__init__`, and `tuple` and
    /// `frozenset` in `__new__`, so this happens unless a user class surely overrides those.
    /// The elements are those of the first argument, plus the keyword values for a dict, which
    /// takes the first argument's keys as its keys (`iter_split`).
    fn fill_container(
        &mut self,
        obj: TokId,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
    ) {
        let Token::Instance { cls, alloc: Some(alloc) } = self.tok(obj) else {
            return;
        };
        let kinds = self.state.container_kinds(cls);
        if kinds.is_empty() {
            return;
        }
        if self.state.surely_has_class_attr(cls, name!("__init__"))
            && (!kinds.iter().any(|k| matches!(&**k, "tuple" | "set"))
                || self.state.surely_has_class_attr(cls, name!("__new__")))
        {
            return;
        }
        let first = pos.first().copied().unwrap_or(EMPTY);
        let args = self.u(first, star.unwrap_or(EMPTY));
        let (vals, keys) = self.iter_split(args, site, false);
        let mut extra = ValBuilder::new();
        for &v in kws.values() {
            extra.push(v);
        }
        if let Some(ks) = kwstar {
            let d = self.state.deref(ks);
            extra.push(d);
        }
        let extra = extra.finish(&mut self.state.values);
        for &kind in kinds.iter() {
            let b = self.state.values.tok(Token::Box { kind, alloc });
            let added = if &*kind == "dict" {
                let bv = self.state.values.of(vec![b]);
                let all = self.u(vals, keys);
                self.state.add_dict_keys(bv, all);
                self.u(vals, extra)
            } else {
                let dk = self.state.deref(keys);
                self.u(vals, dk)
            };
            if added != EMPTY {
                self.state.add_heap(b, added);
            }
        }
    }

    /// Dispatch a non-`Closure` callable token `tok`, guarding against recursive cycles.
    ///
    /// Widening deep nested wrappers into a heap `Box` can introduce cycles (such as recursive
    /// `classmethod` or `partial(staticmethod(...))` wrapping). The first time an active
    /// wrapper token is re-entered, its positional arguments are widened into `*args` for one
    /// sound pass; a subsequent re-entry stops.
    #[allow(clippy::too_many_arguments)]
    fn dispatch_wrapper(
        &mut self,
        tok: TokId,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
        need_value: bool,
    ) -> Vals {
        let data = self.tok(tok);
        let guard = needs_cycle_guard(&data);
        let mut entered_active = false;
        let mut entered_widened = false;
        let (call_pos, call_star) = if guard {
            if self.active_apply.contains(&tok) {
                if self.widened_apply.contains(&tok) {
                    return EMPTY;
                }
                self.widened_apply.insert(tok);
                entered_widened = true;
                let widened_star = if !pos.is_empty() || star.is_some() {
                    let p = self.state.values.union_all(pos.iter().copied());
                    Some(self.u(star.unwrap_or(EMPTY), p))
                } else {
                    None
                };
                (&[][..], widened_star)
            } else {
                self.active_apply.insert(tok);
                entered_active = true;
                (pos, star)
            }
        } else {
            (pos, star)
        };
        let res = match data {
            Token::Builtin { name, bound, bound_kw } => {
                if let Some(f) = STUBS.get(name) {
                    // stubs read their arguments as elements
                    let mut args = Args::default();
                    for &v in bound.iter().chain(call_pos) {
                        let d = self.state.deref(v);
                        args.pos.push(d);
                    }
                    args.star = call_star.map(|s| self.state.deref(s));
                    for &(k, v) in bound_kw.iter() {
                        let d = self.state.deref(v);
                        args.kws.insert(k, d);
                    }
                    for (&k, &v) in kws {
                        let d = self.state.deref(v);
                        args.kws.insert(k, d);
                    }
                    args.kwstar = kwstar.map(|s| self.state.deref(s));
                    self.weakly(|it| f(it, &args, site))
                } else {
                    EMPTY
                }
            }
            Token::BoundMethod { func, receiver } => {
                let f = self.unwrap_widen(func);
                let mut args = vec![self.single(receiver)];
                args.extend_from_slice(call_pos);
                self.apply_with(f, &args, call_star, kws, kwstar, site, false, need_value)
            }
            Token::ClassObj(cls) => {
                let metas = self.state.get_metaclasses(cls);
                let mut meta_calls = ValBuilder::new();
                for m in metas {
                    let call_fns = self.state.lookup_class_attr(m, name!("__call__"), None);
                    for &f in self.toks(call_fns).iter() {
                        let b = if matches!(self.state.values.get(f), Token::Closure { .. }) {
                            self.one(Token::BoundMethod { func: f, receiver: tok })
                        } else {
                            self.bind_one(f, m, tok)
                        };
                        meta_calls.push(b);
                    }
                }
                let meta_calls = meta_calls.finish(&mut self.state.values);
                if meta_calls == EMPTY {
                    self.instantiate(tok, call_pos, call_star, kws, kwstar, site)
                } else {
                    self.apply_with(meta_calls, call_pos, call_star, kws, kwstar, site, false, need_value)
                }
            }
            Token::StaticMethod(f) => {
                let fv = self.unwrap_widen(f);
                self.apply_with(fv, call_pos, call_star, kws, kwstar, site, false, need_value)
            }
            Token::Instance { cls, .. } => {
                let call_fn = self.state.lookup_class_attr(cls, name!("__call__"), None);
                if call_fn != EMPTY {
                    let others: Vec<TokId> = self.toks(call_fn).iter().copied().filter(|&t| t != tok).collect();
                    let ov = self.state.values.of(others);
                    let bv = self.bind_all(ov, cls, tok);
                    self.apply_with(bv, call_pos, call_star, kws, kwstar, site, false, need_value)
                } else {
                    EMPTY
                }
            }
            _ => EMPTY,
        };
        if entered_active {
            self.active_apply.remove(&tok);
            if self.active_apply.is_empty() {
                self.widened_apply.clear();
            }
        } else if entered_widened && self.active_apply.is_empty() {
            self.widened_apply.clear();
        }
        res
    }

    /// Call every callable in `callee` with these arguments at `site`, and return the results.
    ///
    /// What happens depends on the token:
    ///
    /// ```text
    ///   Closure      the arguments are bound (`bind_args`), the callee node is resolved (a new
    ///                context if needed), a (site, callee) edge is recorded, and its return
    ///                value so far is the result; a call that cannot match the signature is
    ///                skipped
    ///   Builtin      its stub runs, with bound arguments prepended and containers dereferenced
    ///   BoundMethod  the receiver is passed as the first argument
    ///   ClassObj     a metaclass `__call__` if there is one, else `instantiate`
    ///   Instance     its class's `__call__`
    ///   StaticMethod its function is called unbound
    /// ```
    ///
    /// Other tokens, modules among them, are not callable and are skipped. In read-only mode no
    /// context is registered and no edge is recorded. In flow mode, side-effect writes from
    /// `State.writes` are applied back to `env` and propagated to this node's `State.writes`.
    /// Nothing is killed: that takes `apply_exact`.
    ///
    /// ```text
    /// star    values passed through `*args`, or None when the call has no `*` argument
    /// kwstar  values passed through `**kwargs`, or None when the call has no `**` argument
    /// ```
    pub fn apply(
        &mut self,
        callee: Vals,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
    ) -> Vals {
        self.apply_with(callee, pos, star, kws, kwstar, site, false, true)
    }

    /// Call `callee` for its edges and side effects, discarding the return value.
    pub fn apply_discard(
        &mut self,
        callee: Vals,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
    ) {
        self.apply_with(callee, pos, star, kws, kwstar, site, false, false);
    }

    /// Call `callee` as `apply` does, killing what the callee must write when `exact` is set.
    ///
    /// The callee's writes replace the old value (a strong kill) only for a variable that every
    /// matching closure must write, when `exact` is set and the call is unconditional and its
    /// caller not widened.
    ///
    /// ```text
    /// exact  `callee` is every value the callee can have, each made by a def of this
    ///        activation (`holds_its_def`); without it nothing is killed
    /// ```
    #[allow(clippy::too_many_arguments)]
    pub fn apply_exact(
        &mut self,
        callee: Vals,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
        exact: bool,
    ) -> Vals {
        self.apply_with(callee, pos, star, kws, kwstar, site, exact, true)
    }

    /// Call `callee` with control over both strong-kill `exact`ness and return-value `need_value`.
    #[allow(clippy::too_many_lines, clippy::too_many_arguments)]
    pub fn apply_with(
        &mut self,
        callee: Vals,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
        exact: bool,
        need_value: bool,
    ) -> Vals {
        let mut out = ValBuilder::new();
        let toks = self.toks(callee);
        let all_closures =
            !toks.is_empty() && toks.iter().all(|&t| matches!(self.state.values.get(t), Token::Closure { .. }));
        let can_kill = exact && self.flow && self.weak_depth == 0 && !self.state.ctx_of(self.node).merged;
        let mut collected_writes: IndexMap<FuncId, LocalEnv, FxBuildHasher> = IndexMap::default();
        let mut kills: Option<NameSet> = None;
        let guard_poly = !all_closures && toks.len() > 1;
        if guard_poly {
            self.weak_depth += 1;
        }
        let mut params_buf: Vec<(Name, Vals)> = Vec::new();
        for &tok in toks.iter() {
            match self.tok(tok) {
                Token::Builtin { .. }
                | Token::BoundMethod { .. }
                | Token::ClassObj(_)
                | Token::StaticMethod(_)
                | Token::Instance { .. } => {
                    let r = self.dispatch_wrapper(tok, pos, star, kws, kwstar, site, need_value);
                    if need_value {
                        out.push(r);
                    }
                }
                Token::ClassMethod(_)
                | Token::Super { .. }
                | Token::Property { .. }
                | Token::Box { .. }
                | Token::Module(_) => {}
                Token::Closure { func, parent } => {
                    if !self.bind_args_into(tok, func, pos, star, kws, kwstar, &mut params_buf) {
                        continue;
                    }
                    let target = self.state.resolve(func, &params_buf, parent);
                    self.visit_fresh(target);
                    self.calls.push((site, target));
                    if self.flow {
                        self.state.read(DepKey::Writes(target));
                        if let Some(tw) = self.state.writes_of(target).cloned() {
                            for (owner, env) in tw {
                                let dst = collected_writes.entry(owner).or_default();
                                for (name, vals) in env {
                                    dst.join(&mut self.state.values, name, vals);
                                }
                            }
                        }
                        if can_kill && all_closures {
                            let tk = self.must_kills(func);
                            kills = Some(match kills {
                                None => tk,
                                Some(k) => k.into_iter().filter(|n| tk.contains(n)).collect(),
                            });
                        }
                    }
                    if need_value {
                        self.state.read(DepKey::Ret(target));
                        let r = self.state.ret_of(target);
                        out.push(r);
                    }
                }
            }
        }
        if guard_poly {
            self.weak_depth -= 1;
        }
        let kills = kills.unwrap_or_default();
        if !collected_writes.is_empty() || !kills.is_empty() {
            let finished: Writes =
                collected_writes.into_iter().map(|(owner, acc)| (owner, acc.finish(&mut self.state.values))).collect();
            self.apply_writes(&finished, &kills);
        }
        if need_value { out.finish(&mut self.state.values) } else { EMPTY }
    }
}
