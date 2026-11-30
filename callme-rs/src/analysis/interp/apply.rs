//! Layer 4 of the interpreter: `apply`, which calls every callable a value may be, in one of
//! three ways:
//!
//! ```text
//! apply_cached  through the dispatch cache (`State::dispatch`), which remembers what the call
//!               at this site dispatched before, so only what changed is done again
//! apply_one     for a single callee token, straight at the closures it runs
//! apply_each    token by token, with every wrapper token going through `dispatch_wrapper`;
//!               this is the only way inside a wrapper's dispatch, where the cycle guard
//!               (`active_apply`) is active
//! ```
//!
//! The first two reach the closures behind a bound or static method, an instance's `__call__`
//! or a class's `__init__` directly, where `apply_each` would call `dispatch_wrapper`, which
//! calls `apply` again.

use rustc_hash::FxHashMap;

use crate::frontend::NameSet;
use crate::model::{Alloc, ClassId, EMPTY, FuncId, NodeId, Site, TokId, Token, ValBuilder, Vals, Values};
use crate::name;
use crate::stubs::{CallArgs, Kws};
use crate::syntax::Name;

use super::base::Interp;
use crate::analysis::dispatch::{DispatchCache, DispatchEntry, EntryId};
use crate::analysis::staging::WritesJoin;
use crate::analysis::state::{DepKey, State, Writes};

/// The message of the panic when the cached path runs without a dispatch cache.
const CACHE_ACTIVE: &str = "apply_cached runs only with a dispatch cache";

/// Return the dispatch cache of `state`.
fn cache(state: &mut State) -> &mut DispatchCache {
    state.dispatch.as_deref_mut().expect(CACHE_ACTIVE)
}

/// Return cached entry `id` of `state` together with its value store.
fn entry_and_values(state: &mut State, id: EntryId) -> (&mut DispatchEntry, &mut Values) {
    (state.dispatch.as_deref_mut().expect(CACHE_ACTIVE).entry_mut(id), &mut state.values)
}

/// Fill `buf` with `first` followed by `pos`, the arguments of a call with a receiver.
fn with_receiver<'b>(buf: &'b mut Vec<Vals>, first: Vals, pos: &[Vals]) -> &'b [Vals] {
    buf.clear();
    buf.push(first);
    buf.extend_from_slice(pos);
    buf
}

/// One call through the dispatch cache, as its helpers see it.
#[derive(Clone, Copy)]
struct CachedCall<'a> {
    /// the cache entry the call dispatches into
    entry: EntryId,
    /// the call's arguments
    args: CallArgs<'a>,
    /// the call site
    site: Site,
    /// whether the caller uses the result
    need_value: bool,
    /// every callee is a closure and the call may kill (`can_kill`)
    record_kill: bool,
    /// `defaults_ver` when the call started, kept by entries that read defaults
    snap_def: u64,
}

/// Buffers reused across the tokens of one cached call.
#[derive(Default)]
struct Scratch {
    /// the bound parameters of the closure being dispatched
    params: Vec<(Name, Vals)>,
    /// the positional arguments with a receiver prepended
    recv_pos: Vec<Vals>,
    /// the `__call__` closures found for each instance class, None when not only closures
    inst_calls: FxHashMap<ClassId, Option<Vals>>,
}

impl Interp<'_> {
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
    /// Other tokens, modules among them, are not callable and are skipped. In flow mode,
    /// side-effect writes from `State.writes` are applied back to `env` and propagated to this
    /// node's `State.writes`. Nothing is killed: that takes `apply_exact`.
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

    /// Call `callee` as `apply` does, with control over both `exact` (see `apply_exact`) and
    /// `need_value`: when it is false the result is discarded, so closure targets skip reading
    /// `State::ret` and recording a `ret` dependency.
    #[allow(clippy::too_many_arguments)]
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
        let args = CallArgs { pos, star, kws, kwstar };
        if !self.active_apply.is_empty() {
            return self.apply_each(callee, &args, site, exact, need_value);
        }
        let cached = self.state.dispatch.is_some();
        if self.state.values.len(callee) == 1 {
            let tok = self.state.values.slice(callee)[0];
            if matches!(self.tok(tok), Token::Builtin { .. }) {
                let r = self.dispatch_wrapper(tok, pos, star, kws, kwstar, site, need_value);
                return if need_value { r } else { EMPTY };
            }
            // The worklist solver revisits only nodes whose inputs grew, so a single callee
            // there gains little from the cache; the rounds solver re-runs every call.
            if !cached || self.state.deps.is_some() {
                return match self.apply_one(callee, tok, &args, site, exact, need_value) {
                    Some(r) => r,
                    None => self.apply_each(callee, &args, site, exact, need_value),
                };
            }
        }
        if cached {
            self.apply_cached(callee, &args, site, exact, need_value)
        } else {
            self.apply_each(callee, &args, site, exact, need_value)
        }
    }

    /// Return True if a call through an `exact` callee may kill: flow mode, and not weak.
    fn can_kill(&self, exact: bool) -> bool {
        exact && self.flow && self.weak_depth == 0 && !self.state.ctx_of(self.node).merged
    }

    /// Apply the joined `writes` of a call that kills nothing.
    fn apply_joined(&mut self, writes: WritesJoin) {
        if !writes.is_empty() {
            let w = writes.finish(&mut self.state.values);
            self.apply_writes(&w, &NameSet::default());
        }
    }

    /// Call closure `tok` (of `func`, defined in `parent`), joining its side-effect writes into
    /// `writes`; return its result.
    ///
    /// Return None when the call does not match the signature, and `EMPTY` when `need_value`
    /// is false.
    #[allow(clippy::too_many_arguments)]
    fn call_closure(
        &mut self,
        tok: TokId,
        func: FuncId,
        parent: Option<NodeId>,
        args: &CallArgs,
        site: Site,
        need_value: bool,
        writes: &mut WritesJoin,
        params: &mut Vec<(Name, Vals)>,
    ) -> Option<Vals> {
        if !self.bind_args_into(tok, func, args.pos, args.star, args.kws, args.kwstar, params) {
            return None;
        }
        let target = self.enter(func, params, parent, site);
        if self.flow {
            self.state.read(DepKey::Writes(target));
            if let Some(tw) = self.state.writes_of(target).cloned() {
                writes.join(&mut self.state.values, &tw);
            }
        }
        if !need_value {
            return Some(EMPTY);
        }
        self.state.read(DepKey::Ret(target));
        Some(self.state.ret_of(target))
    }

    /// Call the single callee `tok` (the one token of `callee`) straight at the closures it
    /// runs, without the cache.
    ///
    /// A closure is called directly, killing what it must write when `exact` allows it
    /// (`can_kill`). A bound or static method of a closure, an instance whose `__call__` is
    /// only closures and a class whose instances need only `__init__` closures (`plain_init`)
    /// call those closures. Return None for any other callable, which needs `apply_each`.
    fn apply_one(
        &mut self,
        callee: Vals,
        tok: TokId,
        args: &CallArgs,
        site: Site,
        exact: bool,
        need_value: bool,
    ) -> Option<Vals> {
        let mut params: Vec<(Name, Vals)> = Vec::new();
        let mut writes = WritesJoin::default();
        let mut buf: Vec<Vals> = Vec::new();
        let out = match self.tok(tok) {
            Token::Closure { func, parent } => {
                if !self.bind_args_into(tok, func, args.pos, args.star, args.kws, args.kwstar, &mut params) {
                    return Some(EMPTY);
                }
                let target = self.enter(func, &params, parent, site);
                if self.flow {
                    self.state.read(DepKey::Writes(target));
                    let tw = self.state.writes_of(target).cloned();
                    let kills = if self.can_kill(exact) { self.must_kills(func) } else { NameSet::default() };
                    if let Some(w) = tw {
                        self.apply_writes(&w, &kills);
                    } else if !kills.is_empty() {
                        self.apply_writes(&Writes::default(), &kills);
                    }
                }
                if !need_value {
                    return Some(EMPTY);
                }
                self.state.read(DepKey::Ret(target));
                return Some(self.state.ret_of(target));
            }
            Token::BoundMethod { func: fn_tok, receiver } => {
                let Token::Closure { func, parent } = self.tok(fn_tok) else { return None };
                let recv = self.single(receiver);
                let a = CallArgs { pos: with_receiver(&mut buf, recv, args.pos), ..*args };
                self.call_closure(fn_tok, func, parent, &a, site, need_value, &mut writes, &mut params)
            }
            Token::StaticMethod(fn_tok) => {
                let Token::Closure { func, parent } = self.tok(fn_tok) else { return None };
                self.call_closure(fn_tok, func, parent, args, site, need_value, &mut writes, &mut params)
            }
            Token::ClassObj(cls) => {
                let init = self.plain_init(cls)?;
                let inst = self.one(Token::Instance { cls, alloc: Some(Alloc::of(&site)) });
                if init != EMPTY {
                    let a = CallArgs { pos: with_receiver(&mut buf, inst, args.pos), ..*args };
                    for &f in self.toks(init).iter() {
                        if let Token::Closure { func, parent } = self.tok(f) {
                            self.call_closure(f, func, parent, &a, site, false, &mut writes, &mut params);
                        }
                    }
                }
                Some(inst)
            }
            Token::Instance { cls, .. } => {
                let call_fn = self.closure_attr(cls, name!("__call__"))?;
                let a = CallArgs { pos: with_receiver(&mut buf, callee, args.pos), ..*args };
                let mut acc = ValBuilder::new();
                for &f in self.toks(call_fn).iter() {
                    if let Token::Closure { func, parent } = self.tok(f)
                        && let Some(r) =
                            self.call_closure(f, func, parent, &a, site, need_value, &mut writes, &mut params)
                    {
                        acc.push(r);
                    }
                }
                Some(acc.finish(&mut self.state.values))
            }
            Token::Builtin { .. } => return None,
            Token::ClassMethod(_)
            | Token::Super { .. }
            | Token::Property { .. }
            | Token::Box { .. }
            | Token::Module(_) => return Some(EMPTY),
        };
        self.apply_joined(writes);
        Some(if need_value { out.unwrap_or(EMPTY) } else { EMPTY })
    }

    /// Call each token of `callee` in turn, without the cache, and return the results.
    ///
    /// Closures are called here; every other callable goes through `dispatch_wrapper`. With
    /// more than one callee and not only closures, the calls are weak (`weak_depth`).
    fn apply_each(&mut self, callee: Vals, args: &CallArgs, site: Site, exact: bool, need_value: bool) -> Vals {
        let toks = self.toks(callee);
        let all_closures = self.only_closures(callee);
        let record_kill = self.can_kill(exact) && all_closures;
        let guard_poly = !all_closures && toks.len() > 1;
        let mut out = ValBuilder::new();
        let mut writes = WritesJoin::default();
        let mut kills: Option<NameSet> = None;
        let mut params: Vec<(Name, Vals)> = Vec::new();
        if guard_poly {
            self.weak_depth += 1;
        }
        for &tok in toks.iter() {
            let r = match self.tok(tok) {
                Token::Closure { func, parent } => {
                    let Some(r) =
                        self.call_closure(tok, func, parent, args, site, need_value, &mut writes, &mut params)
                    else {
                        continue;
                    };
                    if record_kill {
                        let tk = self.must_kills(func);
                        kills = Some(match kills {
                            None => tk,
                            Some(k) => k.into_iter().filter(|n| tk.contains(n)).collect(),
                        });
                    }
                    r
                }
                Token::Builtin { .. }
                | Token::BoundMethod { .. }
                | Token::ClassObj(_)
                | Token::StaticMethod(_)
                | Token::Instance { .. } => {
                    self.dispatch_wrapper(tok, args.pos, args.star, args.kws, args.kwstar, site, need_value)
                }
                Token::ClassMethod(_)
                | Token::Super { .. }
                | Token::Property { .. }
                | Token::Box { .. }
                | Token::Module(_) => continue,
            };
            if need_value {
                out.push(r);
            }
        }
        if guard_poly {
            self.weak_depth -= 1;
        }
        let kills = kills.unwrap_or_default();
        if !writes.is_empty() || !kills.is_empty() {
            let w = writes.finish(&mut self.state.values);
            self.apply_writes(&w, &kills);
        }
        if need_value { out.finish(&mut self.state.values) } else { EMPTY }
    }

    /// Call `callee` as `apply` does, through this site's entry in the dispatch cache.
    ///
    /// The entry for `(node, site)` remembers the last call made there with the same
    /// arguments: the callee tokens it dispatched, the union of their results, their writes
    /// and the variables they all kill. When `callee` is that callee set or a superset of it
    /// (`DispatchEntry::delta`), only the new tokens are dispatched (`dispatch_delta`), the
    /// tokens the cache cannot summarise (`dynamic`) run again, and only the targets whose
    /// result or writes grew since are read again. Any other call replaces the entry.
    fn apply_cached(&mut self, callee: Vals, args: &CallArgs, site: Site, exact: bool, need_value: bool) -> Vals {
        let can_kill = self.can_kill(exact);
        let callee_len = self.state.values.len(callee);
        let mut delta: Vec<TokId> = Vec::new();
        let (existing, hit, snap_def) = {
            let state = &mut *self.state;
            let dc = state.dispatch.as_deref_mut().expect(CACHE_ACTIVE);
            let snap_def = dc.defaults_ver;
            let existing = dc.get(self.node, site);
            let hit = existing.is_some_and(|id| {
                dc.entry_mut(id).delta(&state.values, callee, args, need_value, can_kill, snap_def, &mut delta)
            });
            (existing, hit, snap_def)
        };
        if let Some(id) = existing.filter(|_| hit && delta.is_empty()) {
            let e = cache(self.state).entry(id);
            if e.is_clean() {
                // The hot path: replay the cached edges, writes and result.
                if !self.flow {
                    self.calls.extend(e.pending_targets.iter().map(|&t| (site, t)));
                }
                let (ret, effects) = (e.ret, e.has_effects(can_kill));
                if effects {
                    self.apply_entry_writes(id, can_kill);
                }
                return if need_value { ret } else { EMPTY };
            }
        }
        let (entry, rerun) = match existing {
            Some(id) if hit => {
                self.refresh_entry(id, site);
                (id, cache(self.state).entry(id).dynamic.clone())
            }
            _ => {
                let dc = cache(self.state);
                if let Some(old) = existing {
                    dc.entry_mut(old).alive = false;
                }
                let id = dc.alloc_entry(args, need_value, can_kill, callee);
                delta.clear();
                delta.extend_from_slice(self.state.values.slice(callee));
                (id, Vec::new())
            }
        };
        let all_closures = {
            let (e, values) = entry_and_values(self.state, entry);
            e.note_kinds(values, &delta);
            e.all_closures
        };
        let guard_poly = !all_closures && callee_len > 1;
        let mut out = ValBuilder::new();
        if hit && need_value {
            let e = cache(self.state).entry_mut(entry);
            out.push(e.ret);
            for t in std::mem::take(&mut e.dirty_ret) {
                out.push(self.state.ret_of(t));
            }
        }
        let mut dyn_out = ValBuilder::new();
        if guard_poly {
            self.weak_depth += 1;
        }
        for tok in rerun {
            let r = self.dispatch_wrapper(tok, args.pos, args.star, args.kws, args.kwstar, site, need_value);
            if need_value {
                dyn_out.push(r);
            }
        }
        if !delta.is_empty() {
            let call =
                CachedCall { entry, args: *args, site, need_value, record_kill: can_kill && all_closures, snap_def };
            self.dispatch_delta(&call, &delta, &mut out, &mut dyn_out);
        }
        if guard_poly {
            self.weak_depth -= 1;
        }
        let ret = if need_value { out.finish(&mut self.state.values) } else { EMPTY };
        let node = self.node;
        let dc = cache(self.state);
        let e = dc.entry_mut(entry);
        if need_value {
            e.ret = ret;
        }
        let (alive, n_dynamic, effects) = (e.alive, e.dynamic.len(), e.has_effects(can_kill));
        if !hit {
            // Keep a new entry only if some token is not dynamic: otherwise it saves nothing.
            if alive && n_dynamic < callee_len {
                dc.set(node, site, entry);
            } else {
                dc.entry_mut(entry).alive = false;
                dc.remove(node, site);
            }
        } else if !alive {
            dc.remove(node, site);
        }
        if effects {
            self.apply_entry_writes(entry, can_kill);
        }
        if !need_value {
            return EMPTY;
        }
        dyn_out.push(ret);
        dyn_out.finish(&mut self.state.values)
    }

    /// Bring the reused cache entry `id` up to date before new tokens are dispatched into it.
    ///
    /// In flow-insensitive mode, the edges it dispatched are recorded again. Its targets that
    /// are still fresh are analysed now (`visit_fresh`), and in flow mode the writes of its
    /// targets whose writes grew are joined in again.
    fn refresh_entry(&mut self, id: EntryId, site: Site) {
        if !self.flow {
            let e = cache(self.state).entry(id);
            self.calls.extend(e.pending_targets.iter().map(|&t| (site, t)));
        }
        if self.nest.is_some() {
            let pending = std::mem::take(&mut cache(self.state).entry_mut(id).fresh_pending);
            let mut still = Vec::new();
            for t in pending {
                self.visit_fresh(t);
                if self.state.fresh.contains(&t) {
                    still.push(t);
                }
            }
            if !still.is_empty() {
                cache(self.state).entry_mut(id).fresh_pending = still;
            }
        }
        if self.flow {
            for t in std::mem::take(&mut cache(self.state).entry_mut(id).dirty_writes) {
                if let Some(tw) = self.state.writes_of(t).cloned() {
                    let (e, values) = entry_and_values(self.state, id);
                    e.add_writes(values, &tw);
                }
            }
        }
    }

    /// Dispatch the callee tokens `delta` that the entry of `call` has not dispatched yet.
    ///
    /// Each token's closures are dispatched into the entry (`dispatch_static`) and their
    /// results join `out`. A token the cache cannot summarise becomes one of the entry's
    /// `dynamic` tokens, which run through `dispatch_wrapper` now and on every later call;
    /// their results join `dyn_out`.
    fn dispatch_delta(&mut self, call: &CachedCall, delta: &[TokId], out: &mut ValBuilder, dyn_out: &mut ValBuilder) {
        let mut scratch = Scratch::default();
        for &tok in delta {
            if let Some(r) = self.dispatch_static(call, tok, &mut scratch) {
                if call.need_value {
                    out.push(r);
                }
            } else {
                cache(self.state).entry_mut(call.entry).dynamic.push(tok);
                let a = &call.args;
                let r = self.dispatch_wrapper(tok, a.pos, a.star, a.kws, a.kwstar, call.site, call.need_value);
                if call.need_value {
                    dyn_out.push(r);
                }
            }
        }
    }

    /// Dispatch the closures that callee `tok` runs into the entry of `call`; return their
    /// results.
    ///
    /// These are the token itself for a closure, the function of a bound or static method,
    /// the `__call__` of an instance (`closure_attr`) and the `__init__` of a class
    /// (`plain_init`), when those are closures. The entry subscribes to the classes whose
    /// attributes chose them. Return None if `tok` must be dispatched dynamically.
    fn dispatch_static(&mut self, call: &CachedCall, tok: TokId, scratch: &mut Scratch) -> Option<Vals> {
        let Scratch { params, recv_pos, inst_calls } = scratch;
        let pos = call.args.pos;
        match self.tok(tok) {
            Token::Closure { func, parent } => Some(self.dispatch_closure_cached(
                call,
                tok,
                func,
                parent,
                pos,
                call.need_value,
                call.record_kill,
                params,
            )),
            Token::BoundMethod { func: fn_tok, receiver } => {
                let Token::Closure { func, parent } = self.tok(fn_tok) else { return None };
                let recv = self.single(receiver);
                let pos = with_receiver(recv_pos, recv, pos);
                Some(self.dispatch_closure_cached(call, fn_tok, func, parent, pos, call.need_value, false, params))
            }
            Token::StaticMethod(fn_tok) => {
                let Token::Closure { func, parent } = self.tok(fn_tok) else { return None };
                Some(self.dispatch_closure_cached(call, fn_tok, func, parent, pos, call.need_value, false, params))
            }
            Token::Instance { cls, .. } => {
                if !cache(self.state).entry(call.entry).alive {
                    inst_calls.clear(); // the entry was invalidated: a class may have changed
                }
                let call_fn = if let Some(&found) = inst_calls.get(&cls) {
                    found
                } else {
                    let found = self.closure_attr(cls, name!("__call__"));
                    if found.is_some() {
                        let mro = self.state.mro(cls);
                        cache(self.state).sub_call(&mro, call.entry);
                    }
                    inst_calls.insert(cls, found);
                    found
                };
                let fns = call_fn?;
                if fns == EMPTY {
                    return Some(EMPTY);
                }
                let recv = self.single(tok);
                let pos = with_receiver(recv_pos, recv, pos);
                let mut acc = ValBuilder::new();
                for &f in self.toks(fns).iter() {
                    if let Token::Closure { func, parent } = self.tok(f) {
                        acc.push(self.dispatch_closure_cached(
                            call,
                            f,
                            func,
                            parent,
                            pos,
                            call.need_value,
                            false,
                            params,
                        ));
                    }
                }
                Some(acc.finish(&mut self.state.values))
            }
            Token::ClassObj(cls) => {
                let init = self.plain_init(cls)?;
                let mro = self.state.mro(cls);
                cache(self.state).sub_init(&mro, call.entry);
                let inst = self.one(Token::Instance { cls, alloc: Some(Alloc::of(&call.site)) });
                if init != EMPTY {
                    let pos = with_receiver(recv_pos, inst, pos);
                    for &f in self.toks(init).iter() {
                        if let Token::Closure { func, parent } = self.tok(f) {
                            self.dispatch_closure_cached(call, f, func, parent, pos, false, false, params);
                        }
                    }
                }
                Some(inst)
            }
            Token::Builtin { .. } => None,
            Token::ClassMethod(_)
            | Token::Super { .. }
            | Token::Property { .. }
            | Token::Box { .. }
            | Token::Module(_) => Some(EMPTY),
        }
    }

    /// Dispatch closure `tok` (of `func`, defined in `parent`) with positional arguments `pos`
    /// into the entry of `call`, subscribing the entry to its result and writes.
    ///
    /// The entry notes whether binding read default values (it is then stale once defaults
    /// grow), which targets are still fresh, and in flow-insensitive mode the edges it made.
    /// In flow mode it joins the target's writes, and with `record_kill` the kills.
    #[allow(clippy::too_many_arguments)]
    fn dispatch_closure_cached(
        &mut self,
        call: &CachedCall,
        tok: TokId,
        func: FuncId,
        parent: Option<NodeId>,
        pos: &[Vals],
        need_value: bool,
        record_kill: bool,
        params: &mut Vec<(Name, Vals)>,
    ) -> Vals {
        let a = &call.args;
        let id = call.entry;
        self.bind_read_defaults = false;
        let matched = self.bind_args_into(tok, func, pos, a.star, a.kws, a.kwstar, params);
        if self.bind_read_defaults {
            let e = cache(self.state).entry_mut(id);
            if !e.uses_defaults {
                e.uses_defaults = true;
                e.defaults_ver = call.snap_def;
            }
        }
        if !matched {
            return EMPTY;
        }
        let target = self.enter(func, params, parent, call.site);
        if self.state.fresh.contains(&target) {
            cache(self.state).entry_mut(id).fresh_pending.push(target);
        }
        if !self.flow {
            let node = self.node;
            cache(self.state).add_pending(node, id, target);
        }
        if self.flow {
            self.state.read(DepKey::Writes(target));
            cache(self.state).sub_writes(target, id);
            if let Some(tw) = self.state.writes_of(target).cloned() {
                let (e, values) = entry_and_values(self.state, id);
                e.add_writes(values, &tw);
            }
            if record_kill {
                let tk = self.must_kills(func);
                let e = cache(self.state).entry_mut(id);
                e.kills = Some(match e.kills.take() {
                    None => tk,
                    Some(k) => k.into_iter().filter(|n| tk.contains(n)).collect(),
                });
            }
        }
        if !need_value {
            return EMPTY;
        }
        self.state.read(DepKey::Ret(target));
        cache(self.state).sub_ret(target, id);
        self.state.ret_of(target)
    }

    /// Apply the accumulated writes and strong kills of cache entry `id` to `env`.
    fn apply_entry_writes(&mut self, id: EntryId, can_kill: bool) {
        let (e, values) = entry_and_values(self.state, id);
        let writes = e.has_writes().then(|| e.finished_writes(values));
        let kills = if can_kill && e.all_closures { e.kills.clone().unwrap_or_default() } else { NameSet::default() };
        if let Some(w) = writes {
            self.apply_writes(&w, &kills);
        } else if !kills.is_empty() {
            self.apply_writes(&Writes::default(), &kills);
        }
    }
}
