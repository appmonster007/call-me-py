//! Layer 3 of the interpreter: calls. Binding arguments to parameters (with default values),
//! creating instances, and calling the tokens that wrap a function (`dispatch_wrapper`).
//! `apply` itself, which calls every callable a value may be, is layer 4 (`apply.rs`).

use indexmap::IndexMap;
use rustc_hash::FxBuildHasher;

use crate::frontend::{NameSet, Sig};
use crate::model::{Alloc, ClassId, EMPTY, FuncId, NodeId, Site, TokId, Token, ValBuilder, Vals, Values};
use crate::name;
use crate::stubs::{Args, Kws, STUBS};
use crate::syntax::Name;

use super::base::Interp;
use crate::analysis::state::DepKey;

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
                bind_positional(&mut self.state.values, sig, pos, out);
                return true;
            }
        }
        let mut acc = ParamVals::default();
        let mut assigned = NameSet::default();
        for (i, &v) in pos.iter().enumerate() {
            if let Some(&p) = sig.pos.get(i) {
                acc.put(p, v);
                assigned.insert(p);
            } else if let Some(va) = sig.vararg {
                acc.put(va, v);
            } else {
                return false; // too many positional arguments
            }
        }
        if let Some(s) = star {
            for &n in sig.pos.iter().skip(pos.len()) {
                acc.put(n, s);
            }
            if let Some(va) = sig.vararg {
                acc.put(va, s);
            }
        }
        if (!kws.is_empty() || kwstar.is_some()) && !bind_keywords(sig, kws, kwstar, &mut acc, &mut assigned) {
            return false;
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
                    if !assigned.contains(&n) {
                        acc.put(n, v);
                    }
                }
            }
        }
        acc.finish(&mut self.state.values, out);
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
    pub(super) fn dispatch_wrapper(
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
                    let args = self.stub_args(&bound, &bound_kw, call_pos, call_star, kws, kwstar);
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
                let meta_calls = self.meta_calls(tok, cls);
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

    /// Return the arguments of a call of a builtin with bound arguments `bound` and `bound_kw`
    /// as its stub reads them: the bound arguments first, then the call's, each dereferenced
    /// to its elements.
    fn stub_args(
        &mut self,
        bound: &[Vals],
        bound_kw: &[(Name, Vals)],
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
    ) -> Args {
        let mut args = Args::default();
        for &v in bound.iter().chain(pos) {
            let d = self.state.deref(v);
            args.pos.push(d);
        }
        args.star = star.map(|s| self.state.deref(s));
        for &(k, v) in bound_kw {
            let d = self.state.deref(v);
            args.kws.insert(k, d);
        }
        for (&k, &v) in kws {
            let d = self.state.deref(v);
            args.kws.insert(k, d);
        }
        args.kwstar = kwstar.map(|s| self.state.deref(s));
        args
    }

    /// Return the `__call__` methods of the metaclasses of class `cls` (token `tok`), bound to
    /// it.
    ///
    /// Calling a class runs them in place of `type.__call__`; a function becomes a method of
    /// `tok`, and anything else is bound as `bind_one` binds it.
    fn meta_calls(&mut self, tok: TokId, cls: ClassId) -> Vals {
        let mut out = ValBuilder::new();
        for m in self.state.get_metaclasses(cls) {
            let call_fns = self.state.lookup_class_attr(m, name!("__call__"), None);
            for &f in self.toks(call_fns).iter() {
                let b = if matches!(self.state.values.get(f), Token::Closure { .. }) {
                    self.one(Token::BoundMethod { func: f, receiver: tok })
                } else {
                    self.bind_one(f, m, tok)
                };
                out.push(b);
            }
        }
        out.finish(&mut self.state.values)
    }

    /// Return the callee node of closure `func` (defined in `parent`) for `params`, analysed if
    /// it was new, with an edge from `site`.
    ///
    /// The node is the context `State::resolve` picks; `visit_fresh` analyses it now if no one
    /// did yet, and the `(site, node)` edge is recorded in `calls`.
    pub(super) fn enter(
        &mut self,
        func: FuncId,
        params: &[(Name, Vals)],
        parent: Option<NodeId>,
        site: Site,
    ) -> NodeId {
        let target = self.state.resolve(func, params, parent);
        self.visit_fresh(target);
        self.calls.push((site, target));
        target
    }

    /// Return True if every token of `v` is a closure (also when `v` is empty).
    pub(super) fn only_closures(&self, v: Vals) -> bool {
        self.state.values.slice(v).iter().all(|&f| matches!(self.state.values.get(f), Token::Closure { .. }))
    }

    /// Return class attribute `name` of `cls` if all its values are closures, else None.
    ///
    /// An attribute with no values is returned as `EMPTY`. Calls through such an attribute can
    /// go straight to the closures, without `dispatch_wrapper`.
    pub(super) fn closure_attr(&mut self, cls: ClassId, name: Name) -> Option<Vals> {
        let found = self.state.lookup_class_attr(cls, name, None);
        self.only_closures(found).then_some(found)
    }

    /// Return the `__init__` closures of `cls` if creating an instance needs only those.
    ///
    /// Return None when `instantiate` is needed: for a metaclass, a `__new__`, a builtin
    /// container base (`fill_container`) or an `__init__` that is not only closures.
    pub(super) fn plain_init(&mut self, cls: ClassId) -> Option<Vals> {
        if !self.state.get_metaclasses(cls).is_empty()
            || self.state.lookup_class_attr(cls, name!("__new__"), None) != EMPTY
            || (!self.state.builtin_bases.is_empty() && !self.state.container_kinds(cls).is_empty())
        {
            return None;
        }
        self.closure_attr(cls, name!("__init__"))
    }
}

/// Write into `out` the entry state of a call that passes only positional arguments, at least
/// as many as `sig` has positional parameters, to a function without keyword-only defaults.
///
/// The extra arguments go to `*args`, which the caller has checked exists. This is the most
/// common call shape, so the result is built without the general path's bookkeeping.
fn bind_positional(values: &mut Values, sig: &Sig, pos: &[Vals], out: &mut Vec<(Name, Vals)>) {
    let n_sig = sig.pos.len();
    let var_val = match pos.len() {
        n if n == n_sig => EMPTY,
        n if n == n_sig + 1 => pos[n_sig],
        _ => values.union_all(pos[n_sig..].iter().copied()),
    };
    if var_val == EMPTY {
        out.extend(sig.pos_order.iter().map(|&(name, idx)| (name, pos[idx])).filter(|&(_, v)| v != EMPTY));
    } else {
        for &(name, idx) in &sig.pos_var_order {
            let v = if idx == usize::MAX { var_val } else { pos[idx] };
            if v != EMPTY {
                out.push((name, v));
            }
        }
    }
}

/// Bind the keyword arguments `kws` and the `**kwargs` values `kwstar` of a call to the
/// parameters of `sig`, and return false when a keyword is unknown or given twice.
///
/// A keyword that names no parameter goes to `**kwargs`; `kwstar` may fill every parameter that
/// no argument has named yet, and `**kwargs`. The values are joined into `acc`, and the
/// parameters named are added to `assigned`.
fn bind_keywords(sig: &Sig, kws: &Kws, kwstar: Option<Vals>, acc: &mut ParamVals, assigned: &mut NameSet) -> bool {
    for (&k, &v) in kws {
        if sig.kw_names.contains(&k) {
            if assigned.contains(&k) {
                return false;
            }
            acc.put(k, v);
            assigned.insert(k);
        } else if let Some(kw) = sig.kwarg {
            acc.put(kw, v);
        } else {
            return false;
        }
    }
    if let Some(ks) = kwstar {
        for &n in &sig.kw_names {
            if !assigned.contains(&n) {
                acc.put(n, ks);
            }
        }
        if let Some(kw) = sig.kwarg {
            acc.put(kw, ks);
        }
    }
    true
}

/// The values bound to each parameter while `bind_args` matches a call, joined as they come.
#[derive(Default)]
struct ParamVals(IndexMap<Name, ValBuilder, FxBuildHasher>);

impl ParamVals {
    /// Join `v` into the value bound to parameter `n`; an empty `v` binds nothing.
    #[inline]
    fn put(&mut self, n: Name, v: Vals) {
        if v != EMPTY {
            self.0.entry(n).or_default().push(v);
        }
    }

    /// Write the bound values into `out` as an entry state, sorted by parameter name.
    fn finish(self, values: &mut Values, out: &mut Vec<(Name, Vals)>) {
        for (n, b) in self.0 {
            let v = b.finish(values);
            if v != EMPTY {
                out.push((n, v));
            }
        }
        out.sort_by_key(|p| p.0);
    }
}
