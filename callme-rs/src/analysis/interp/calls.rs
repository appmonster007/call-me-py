//! Layer 3 of the interpreter: calls. Binding arguments to parameters (with default values),
//! creating instances, and `apply`, which calls every callable a value may be.

use indexmap::IndexMap;
use rustc_hash::{FxBuildHasher, FxHashMap};

use crate::frontend::NameSet;
use crate::model::{Alloc, ClassId, EMPTY, FuncId, NodeId, Site, TokId, Token, ValBuilder, Vals};
use crate::name;
use crate::stubs::{Args, Kws, STUBS};
use crate::syntax::Name;

use super::base::Interp;
use crate::analysis::dispatch::{EntryId, diff_if_superset};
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
            self.bind_read_defaults = true;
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

    /// Dispatch one `Closure` token into cached entry `entry_id`, subscribing it to ret/writes.
    #[allow(clippy::too_many_arguments)]
    fn dispatch_closure_cached(
        &mut self,
        entry_id: EntryId,
        tok: TokId,
        func: FuncId,
        parent: Option<NodeId>,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
        need_value: bool,
        record_kill: bool,
        snap_def: u64,
        params_buf: &mut Vec<(Name, Vals)>,
    ) -> Vals {
        self.bind_read_defaults = false;
        let matched = self.bind_args_into(tok, func, pos, star, kws, kwstar, params_buf);
        if self.bind_read_defaults
            && let Some(dc) = self.state.dispatch.as_deref_mut()
        {
            let e = dc.entry_mut(entry_id);
            if !e.uses_defaults {
                e.uses_defaults = true;
                e.defaults_ver = snap_def;
            }
        }
        if !matched {
            return EMPTY;
        }
        let target = self.state.resolve(func, params_buf, parent);
        self.visit_fresh(target);
        if self.state.fresh.contains(&target)
            && let Some(dc) = self.state.dispatch.as_deref_mut()
        {
            dc.entry_mut(entry_id).fresh_pending.push(target);
        }
        self.calls.push((site, target));
        if !self.flow
            && let Some(dc) = self.state.dispatch.as_deref_mut()
        {
            dc.add_pending(self.node, entry_id, target);
        }
        if self.flow {
            self.state.read(DepKey::Writes(target));
            if let Some(dc) = self.state.dispatch.as_deref_mut() {
                dc.sub_writes(target, entry_id);
            }
            if let Some(tw) = self.state.writes_of(target).cloned() {
                let state = &mut *self.state;
                if let Some(dc) = state.dispatch.as_deref_mut() {
                    dc.entry_mut(entry_id).add_writes(&mut state.values, &tw);
                }
            }
            if record_kill {
                let tk = self.must_kills(func);
                if let Some(dc) = self.state.dispatch.as_deref_mut() {
                    let e = dc.entry_mut(entry_id);
                    e.kills = Some(match e.kills.take() {
                        None => tk,
                        Some(k) => k.into_iter().filter(|n| tk.contains(n)).collect(),
                    });
                }
            }
        }
        if !need_value {
            return EMPTY;
        }
        self.state.read(DepKey::Ret(target));
        if let Some(dc) = self.state.dispatch.as_deref_mut() {
            dc.sub_ret(target, entry_id);
        }
        self.state.ret_of(target)
    }

    /// Apply accumulated side-effect writes and strong kills of cached entry `entry_id`.
    fn apply_entry_writes(&mut self, entry_id: EntryId, can_kill: bool) {
        let (writes_opt, kills) = {
            let state = &mut *self.state;
            let Some(dc) = state.dispatch.as_deref_mut() else {
                return;
            };
            let e = dc.entry_mut(entry_id);
            let w = e.has_writes().then(|| e.finished_writes(&mut state.values));
            let k = if can_kill && e.all_closures { e.kills.clone().unwrap_or_default() } else { NameSet::default() };
            (w, k)
        };
        if let Some(w) = writes_opt {
            self.apply_writes(&w, &kills);
        } else if !kills.is_empty() {
            self.apply_writes(&Writes::default(), &kills);
        }
    }

    /// Execute `apply_with` semi-naively using `State::dispatch`, dispatching only new, dynamic
    /// and dirty targets.
    #[allow(clippy::too_many_lines, clippy::too_many_arguments)]
    fn apply_cached(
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
        let can_kill = exact && self.flow && self.weak_depth == 0 && !self.state.ctx_of(self.node).merged;
        let callee_len = self.state.values.len(callee);
        let mut delta: Vec<TokId> = Vec::new();
        let (hit, existing_id, snap_def) = {
            let state = &*self.state;
            let dc = state.dispatch.as_deref().expect("dispatch cache active");
            let snap_def = dc.defaults_ver;
            let existing = dc.get(self.node, site);
            let mut is_hit = false;
            if let Some(id) = existing {
                let e = dc.entry(id);
                if e.matches(pos, star, kws, kwstar, need_value, can_kill, snap_def)
                    && (callee == e.last_callee
                        || diff_if_superset(state.values.slice(e.last_callee), state.values.slice(callee), &mut delta))
                {
                    is_hit = true;
                }
            }
            (is_hit, existing, snap_def)
        };

        if hit {
            let id = existing_id.expect("hit implies existing entry");
            if !delta.is_empty() {
                self.state.dispatch.as_deref_mut().expect("dispatch cache active").entry_mut(id).last_callee = callee;
            } else {
                let fast_ret = {
                    let dc = self.state.dispatch.as_deref().expect("dispatch cache active");
                    let e = dc.entry(id);
                    if e.dynamic.is_empty()
                        && e.dirty_ret.is_empty()
                        && e.dirty_writes.is_empty()
                        && e.fresh_pending.is_empty()
                    {
                        Some((
                            e.ret,
                            e.has_writes() || (can_kill && e.all_closures && e.kills.as_ref().is_some_and(|k| !k.is_empty())),
                            !self.flow && !e.pending_targets.is_empty(),
                        ))
                    } else {
                        None
                    }
                };
                if let Some((ret_val, needs_writes, has_pending)) = fast_ret {
                    if has_pending {
                        let dc = self.state.dispatch.as_deref().expect("dispatch cache active");
                        for &t in &dc.entry(id).pending_targets {
                            self.calls.push((site, t));
                        }
                    }
                    if needs_writes {
                        self.apply_entry_writes(id, can_kill);
                    }
                    return if need_value { ret_val } else { EMPTY };
                }
            }
        }

        let (entry_id, prev_dyn, prev_ret, dirty_ret) = if hit {
            let id = existing_id.expect("hit implies existing entry");
            if !self.flow {
                let dc = self.state.dispatch.as_deref().expect("dispatch cache active");
                for &t in &dc.entry(id).pending_targets {
                    self.calls.push((site, t));
                }
            }
            if self.nest.is_some() {
                let fp = std::mem::take(
                    &mut self.state.dispatch.as_deref_mut().expect("dispatch cache active").entry_mut(id).fresh_pending,
                );
                if !fp.is_empty() {
                    let mut still = Vec::new();
                    for t in fp {
                        self.visit_fresh(t);
                        if self.state.fresh.contains(&t) {
                            still.push(t);
                        }
                    }
                    if !still.is_empty() {
                        self.state.dispatch.as_deref_mut().expect("dispatch cache active").entry_mut(id).fresh_pending =
                            still;
                    }
                }
            }
            if self.flow {
                let dw = std::mem::take(
                    &mut self.state.dispatch.as_deref_mut().expect("dispatch cache active").entry_mut(id).dirty_writes,
                );
                for t in dw {
                    if let Some(tw) = self.state.writes_of(t).cloned() {
                        let state = &mut *self.state;
                        state.dispatch.as_deref_mut().expect("dispatch cache active").entry_mut(id).add_writes(
                            &mut state.values,
                            &tw,
                        );
                    }
                }
            }
            let dc = self.state.dispatch.as_deref_mut().expect("dispatch cache active");
            let e = dc.entry_mut(id);
            let prev_dyn = e.dynamic.clone();
            let prev_ret = e.ret;
            let dr = if need_value { std::mem::take(&mut e.dirty_ret) } else { Vec::new() };
            (id, prev_dyn, prev_ret, dr)
        } else {
            let dc = self.state.dispatch.as_deref_mut().expect("dispatch cache active");
            if let Some(old_id) = existing_id {
                dc.entry_mut(old_id).alive = false;
            }
            let id = dc.alloc_entry(pos, star, kws, kwstar, need_value, can_kill, callee);
            delta.clear();
            delta.extend_from_slice(self.state.values.slice(callee));
            (id, Vec::new(), EMPTY, Vec::new())
        };

        let all_closures = {
            let state = &mut *self.state;
            let e = state.dispatch.as_deref_mut().expect("dispatch cache active").entry_mut(entry_id);
            if !delta.is_empty()
                && e.all_closures
                && delta.iter().any(|&t| !matches!(state.values.get(t), Token::Closure { .. }))
            {
                e.all_closures = false;
                e.kills = None;
            }
            e.all_closures
        };
        let record_kill = can_kill && all_closures;
        let guard_poly = !all_closures && callee_len > 1;
        let mut out = ValBuilder::new();
        if hit && need_value && prev_ret != EMPTY {
            out.push(prev_ret);
        }
        if need_value && !dirty_ret.is_empty() {
            for t in dirty_ret {
                let r = self.state.ret_of(t);
                out.push(r);
            }
        }
        let mut dyn_out = ValBuilder::new();
        let mut has_dyn_out = false;
        if guard_poly {
            self.weak_depth += 1;
        }
        for tok in prev_dyn {
            let r = self.dispatch_wrapper(tok, pos, star, kws, kwstar, site, need_value);
            if need_value && r != EMPTY {
                dyn_out.push(r);
                has_dyn_out = true;
            }
        }
        if !delta.is_empty() {
            let mut params_buf: Vec<(Name, Vals)> = Vec::new();
            let mut recv_pos: Vec<Vals> = Vec::new();
            let mut inst_call_cache: FxHashMap<ClassId, Option<Vals>> = FxHashMap::default();
            for tok in delta {
                let mut run_dyn = false;
                match self.tok(tok) {
                    Token::Closure { func, parent } => {
                        let r = self.dispatch_closure_cached(
                            entry_id,
                            tok,
                            func,
                            parent,
                            pos,
                            star,
                            kws,
                            kwstar,
                            site,
                            need_value,
                            record_kill,
                            snap_def,
                            &mut params_buf,
                        );
                        if need_value {
                            out.push(r);
                        }
                    }
                    Token::BoundMethod { func: fn_tok, receiver } => {
                        if let Token::Closure { func, parent } = self.tok(fn_tok) {
                            let recv_val = self.single(receiver);
                            recv_pos.clear();
                            recv_pos.push(recv_val);
                            recv_pos.extend_from_slice(pos);
                            let r = self.dispatch_closure_cached(
                                entry_id,
                                fn_tok,
                                func,
                                parent,
                                &recv_pos,
                                star,
                                kws,
                                kwstar,
                                site,
                                need_value,
                                false,
                                snap_def,
                                &mut params_buf,
                            );
                            if need_value {
                                out.push(r);
                            }
                        } else {
                            run_dyn = true;
                        }
                    }
                    Token::Instance { cls, .. } => {
                        if !self.state.dispatch.as_deref().expect("dispatch cache active").entry(entry_id).alive
                            && !inst_call_cache.is_empty()
                        {
                            inst_call_cache.clear();
                        }
                        let call_fn = if let Some(&cached) = inst_call_cache.get(&cls) {
                            cached
                        } else {
                            let found = self.state.lookup_class_attr(cls, name!("__call__"), None);
                            let all_cl = found == EMPTY
                                || self
                                    .state
                                    .values
                                    .slice(found)
                                    .iter()
                                    .all(|&f| matches!(self.state.values.get(f), Token::Closure { .. }));
                            let v = if all_cl {
                                let mro = self.state.mro(cls);
                                self.state
                                    .dispatch
                                    .as_deref_mut()
                                    .expect("dispatch cache active")
                                    .sub_call(&mro, entry_id);
                                Some(found)
                            } else {
                                None
                            };
                            inst_call_cache.insert(cls, v);
                            v
                        };
                        match call_fn {
                            None => run_dyn = true,
                            Some(EMPTY) => {}
                            Some(fns) => {
                                let recv_val = self.single(tok);
                                recv_pos.clear();
                                recv_pos.push(recv_val);
                                recv_pos.extend_from_slice(pos);
                                for &f in self.toks(fns).iter() {
                                    if let Token::Closure { func, parent } = self.tok(f) {
                                        let r = self.dispatch_closure_cached(
                                            entry_id,
                                            f,
                                            func,
                                            parent,
                                            &recv_pos,
                                            star,
                                            kws,
                                            kwstar,
                                            site,
                                            need_value,
                                            false,
                                            snap_def,
                                            &mut params_buf,
                                        );
                                        if need_value {
                                            out.push(r);
                                        }
                                    }
                                }
                            }
                        }
                    }
                    Token::ClassObj(cls) => {
                        if !self.state.get_metaclasses(cls).is_empty()
                            || self.state.lookup_class_attr(cls, name!("__new__"), None) != EMPTY
                            || (!self.state.builtin_bases.is_empty() && !self.state.container_kinds(cls).is_empty())
                        {
                            run_dyn = true;
                        } else {
                            let init = self.state.lookup_class_attr(cls, name!("__init__"), None);
                            let init_all_cl = init == EMPTY
                                || self
                                    .state
                                    .values
                                    .slice(init)
                                    .iter()
                                    .all(|&f| matches!(self.state.values.get(f), Token::Closure { .. }));
                            if !init_all_cl {
                                run_dyn = true;
                            } else {
                                let mro = self.state.mro(cls);
                                self.state
                                    .dispatch
                                    .as_deref_mut()
                                    .expect("dispatch cache active")
                                    .sub_init(&mro, entry_id);
                                let inst_val = self.one(Token::Instance { cls, alloc: Some(Alloc::of(&site)) });
                                if init != EMPTY {
                                    recv_pos.clear();
                                    recv_pos.push(inst_val);
                                    recv_pos.extend_from_slice(pos);
                                    for &f in self.toks(init).iter() {
                                        if let Token::Closure { func, parent } = self.tok(f) {
                                            self.dispatch_closure_cached(
                                                entry_id,
                                                f,
                                                func,
                                                parent,
                                                &recv_pos,
                                                star,
                                                kws,
                                                kwstar,
                                                site,
                                                false,
                                                false,
                                                snap_def,
                                                &mut params_buf,
                                            );
                                        }
                                    }
                                }
                                if need_value {
                                    out.push(inst_val);
                                }
                            }
                        }
                    }
                    Token::StaticMethod(fn_tok) => {
                        if let Token::Closure { func, parent } = self.tok(fn_tok) {
                            let r = self.dispatch_closure_cached(
                                entry_id,
                                fn_tok,
                                func,
                                parent,
                                pos,
                                star,
                                kws,
                                kwstar,
                                site,
                                need_value,
                                false,
                                snap_def,
                                &mut params_buf,
                            );
                            if need_value {
                                out.push(r);
                            }
                        } else {
                            run_dyn = true;
                        }
                    }
                    Token::Builtin { .. } => run_dyn = true,
                    Token::ClassMethod(_)
                    | Token::Super { .. }
                    | Token::Property { .. }
                    | Token::Box { .. }
                    | Token::Module(_) => {}
                }
                if run_dyn {
                    self.state.dispatch.as_deref_mut().expect("dispatch cache active").entry_mut(entry_id).dynamic.push(
                        tok,
                    );
                    let r = self.dispatch_wrapper(tok, pos, star, kws, kwstar, site, need_value);
                    if need_value && r != EMPTY {
                        dyn_out.push(r);
                        has_dyn_out = true;
                    }
                }
            }
        }
        if guard_poly {
            self.weak_depth -= 1;
        }
        let cached_ret = if need_value { out.finish(&mut self.state.values) } else { EMPTY };
        let needs_writes = {
            let dc = self.state.dispatch.as_deref_mut().expect("dispatch cache active");
            let e = dc.entry_mut(entry_id);
            if need_value {
                e.ret = cached_ret;
            }
            let alive = e.alive;
            let dyn_len = e.dynamic.len();
            let nw = e.has_writes() || (record_kill && e.kills.as_ref().is_some_and(|k| !k.is_empty()));
            if !hit {
                if alive && dyn_len < callee_len {
                    dc.set(self.node, site, entry_id);
                } else {
                    dc.entry_mut(entry_id).alive = false;
                    dc.remove(self.node, site);
                }
            } else if !alive {
                dc.remove(self.node, site);
            }
            nw
        };
        if needs_writes {
            self.apply_entry_writes(entry_id, can_kill);
        }
        if !need_value {
            return EMPTY;
        }
        if has_dyn_out {
            dyn_out.push(cached_ret);
            dyn_out.finish(&mut self.state.values)
        } else {
            cached_ret
        }
    }

    /// Dispatch one `Closure` token without the `DispatchCache`, lazily collecting its writes.
    #[allow(clippy::too_many_arguments)]
    fn dispatch_closure_direct(
        &mut self,
        tok: TokId,
        func: FuncId,
        parent: Option<NodeId>,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
        need_value: bool,
        collected_writes: &mut Option<IndexMap<FuncId, LocalEnv, FxBuildHasher>>,
        params_buf: &mut Vec<(Name, Vals)>,
    ) -> Vals {
        if !self.bind_args_into(tok, func, pos, star, kws, kwstar, params_buf) {
            return EMPTY;
        }
        let target = self.state.resolve(func, params_buf, parent);
        self.visit_fresh(target);
        self.calls.push((site, target));
        if self.flow {
            self.state.read(DepKey::Writes(target));
            if let Some(tw) = self.state.writes_of(target).cloned() {
                let cw = collected_writes.get_or_insert_with(IndexMap::default);
                for (owner, env) in tw {
                    let dst = cw.entry(owner).or_default();
                    for (name, vals) in env {
                        dst.join(&mut self.state.values, name, vals);
                    }
                }
            }
        }
        if !need_value {
            return EMPTY;
        }
        self.state.read(DepKey::Ret(target));
        self.state.ret_of(target)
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
        if callee == EMPTY {
            return EMPTY;
        }
        let n_callee = self.state.values.len(callee);
        if self.state.dispatch.is_some() && self.active_apply.is_empty() && (n_callee >= 2 || self.state.deps.is_none())
        {
            if n_callee == 1 {
                let t0 = self.state.values.slice(callee)[0];
                if matches!(self.state.values.get(t0), Token::Builtin { .. }) {
                    let r = self.dispatch_wrapper(t0, pos, star, kws, kwstar, site, need_value);
                    return if need_value { r } else { EMPTY };
                }
            }
            return self.apply_cached(callee, pos, star, kws, kwstar, site, exact, need_value);
        }
        if n_callee == 1 && self.active_apply.is_empty() {
            let tok = self.state.values.slice(callee)[0];
            match self.tok(tok) {
                Token::Closure { func, parent } => {
                    let mut params_buf: Vec<(Name, Vals)> = Vec::new();
                    if !self.bind_args_into(tok, func, pos, star, kws, kwstar, &mut params_buf) {
                        return EMPTY;
                    }
                    let target = self.state.resolve(func, &params_buf, parent);
                    self.visit_fresh(target);
                    self.calls.push((site, target));
                    if self.flow {
                        self.state.read(DepKey::Writes(target));
                        let tw = self.state.writes_of(target).cloned();
                        let kills = if exact && self.weak_depth == 0 && !self.state.ctx_of(self.node).merged {
                            self.must_kills(func)
                        } else {
                            NameSet::default()
                        };
                        if let Some(w) = tw {
                            self.apply_writes(&w, &kills);
                        } else if !kills.is_empty() {
                            self.apply_writes(&Writes::default(), &kills);
                        }
                    }
                    if !need_value {
                        return EMPTY;
                    }
                    self.state.read(DepKey::Ret(target));
                    return self.state.ret_of(target);
                }
                Token::Builtin { .. } => {
                    let r = self.dispatch_wrapper(tok, pos, star, kws, kwstar, site, need_value);
                    return if need_value { r } else { EMPTY };
                }
                Token::BoundMethod { func: fn_tok, receiver } => {
                    if let Token::Closure { func, parent } = self.tok(fn_tok) {
                        let mut params_buf: Vec<(Name, Vals)> = Vec::new();
                        let mut cw: Option<IndexMap<FuncId, LocalEnv, FxBuildHasher>> = None;
                        let mut args = Vec::with_capacity(pos.len() + 1);
                        args.push(self.single(receiver));
                        args.extend_from_slice(pos);
                        let r = self.dispatch_closure_direct(
                            fn_tok,
                            func,
                            parent,
                            &args,
                            star,
                            kws,
                            kwstar,
                            site,
                            need_value,
                            &mut cw,
                            &mut params_buf,
                        );
                        if let Some(cw) = cw {
                            let finished: Writes =
                                cw.into_iter().map(|(o, a)| (o, a.finish(&mut self.state.values))).collect();
                            self.apply_writes(&finished, &NameSet::default());
                        }
                        return if need_value { r } else { EMPTY };
                    }
                }
                Token::ClassObj(cls) => {
                    if self.state.get_metaclasses(cls).is_empty()
                        && self.state.lookup_class_attr(cls, name!("__new__"), None) == EMPTY
                        && (self.state.builtin_bases.is_empty() || self.state.container_kinds(cls).is_empty())
                    {
                        let init = self.state.lookup_class_attr(cls, name!("__init__"), None);
                        let init_all_cl = init == EMPTY
                            || self
                                .state
                                .values
                                .slice(init)
                                .iter()
                                .all(|&f| matches!(self.state.values.get(f), Token::Closure { .. }));
                        if init_all_cl {
                            let inst_val = self.one(Token::Instance { cls, alloc: Some(Alloc::of(&site)) });
                            if init != EMPTY {
                                let mut params_buf: Vec<(Name, Vals)> = Vec::new();
                                let mut cw: Option<IndexMap<FuncId, LocalEnv, FxBuildHasher>> = None;
                                let mut args = Vec::with_capacity(pos.len() + 1);
                                args.push(inst_val);
                                args.extend_from_slice(pos);
                                for &f in self.toks(init).iter() {
                                    if let Token::Closure { func, parent } = self.tok(f) {
                                        self.dispatch_closure_direct(
                                            f,
                                            func,
                                            parent,
                                            &args,
                                            star,
                                            kws,
                                            kwstar,
                                            site,
                                            false,
                                            &mut cw,
                                            &mut params_buf,
                                        );
                                    }
                                }
                                if let Some(cw) = cw {
                                    let finished: Writes =
                                        cw.into_iter().map(|(o, a)| (o, a.finish(&mut self.state.values))).collect();
                                    self.apply_writes(&finished, &NameSet::default());
                                }
                            }
                            return if need_value { inst_val } else { EMPTY };
                        }
                    }
                }
                Token::StaticMethod(fn_tok) => {
                    if let Token::Closure { func, parent } = self.tok(fn_tok) {
                        let mut params_buf: Vec<(Name, Vals)> = Vec::new();
                        let mut cw: Option<IndexMap<FuncId, LocalEnv, FxBuildHasher>> = None;
                        let r = self.dispatch_closure_direct(
                            fn_tok,
                            func,
                            parent,
                            pos,
                            star,
                            kws,
                            kwstar,
                            site,
                            need_value,
                            &mut cw,
                            &mut params_buf,
                        );
                        if let Some(cw) = cw {
                            let finished: Writes =
                                cw.into_iter().map(|(o, a)| (o, a.finish(&mut self.state.values))).collect();
                            self.apply_writes(&finished, &NameSet::default());
                        }
                        return if need_value { r } else { EMPTY };
                    }
                }
                Token::Instance { cls, .. } => {
                    let call_fn = self.state.lookup_class_attr(cls, name!("__call__"), None);
                    if call_fn == EMPTY {
                        return EMPTY;
                    }
                    let all_cl = self
                        .state
                        .values
                        .slice(call_fn)
                        .iter()
                        .all(|&f| matches!(self.state.values.get(f), Token::Closure { .. }));
                    if all_cl {
                        let mut params_buf: Vec<(Name, Vals)> = Vec::new();
                        let mut cw: Option<IndexMap<FuncId, LocalEnv, FxBuildHasher>> = None;
                        let mut args = Vec::with_capacity(pos.len() + 1);
                        args.push(callee);
                        args.extend_from_slice(pos);
                        let mut out_i = ValBuilder::new();
                        for &f in self.toks(call_fn).iter() {
                            if let Token::Closure { func, parent } = self.tok(f) {
                                let r = self.dispatch_closure_direct(
                                    f,
                                    func,
                                    parent,
                                    &args,
                                    star,
                                    kws,
                                    kwstar,
                                    site,
                                    need_value,
                                    &mut cw,
                                    &mut params_buf,
                                );
                                if need_value {
                                    out_i.push(r);
                                }
                            }
                        }
                        if let Some(cw) = cw {
                            let finished: Writes =
                                cw.into_iter().map(|(o, a)| (o, a.finish(&mut self.state.values))).collect();
                            self.apply_writes(&finished, &NameSet::default());
                        }
                        return if need_value { out_i.finish(&mut self.state.values) } else { EMPTY };
                    }
                }
                Token::ClassMethod(_)
                | Token::Super { .. }
                | Token::Property { .. }
                | Token::Box { .. }
                | Token::Module(_) => return EMPTY,
            }
        }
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
