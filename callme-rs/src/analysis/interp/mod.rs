//! Abstract interpretation of one function body in one context.
//!
//! An abstract value is a set of tokens ("which functions may this expression be?"):
//! `Closure`s for user code, `Builtin`s for callables modelled in `stubs`, classes and
//! instances. Containers are collapsed to the union of their elements plus a `Box` token (their
//! allocation site); what is stored into a container after it is created lives in
//! `State.heap[box]` and is read back with `deref`. Calls are context sensitive, with the
//! callee's abstract entry state as context:
//!
//! ```text
//!   entering   {param_i -> eval(arg_i)} becomes the callee's context
//!   returning  the call evaluates to the callee's return value for that context
//! ```
//!
//! Flow sensitivity (`State.flow`, the default): a body is interpreted once, in program order.
//! Assigning a local replaces its value (strong update); branches run on copies of the env and
//! are joined where they meet again; a loop repeats its body until the env at its head stops
//! growing; `break` / `continue` / `return` / `raise` end their path. Everything other scopes
//! read from a node (closures, default arguments) is its *summary*: the union of every value
//! each local takes anywhere in the body, stored in `State.envs`. Writes to enclosing scopes
//! (`global` / `nonlocal`) are summarised per node in `State.writes` and applied back at call
//! sites, with a strong update when every callee statically must-writes the variable.
//!
//! With `flow` off, a local is the union of all its bindings (weak updates) and the body is
//! re-run until that union stops changing.
//!
//! `Interp` is one struct; the Python version's layers are its `impl` blocks, one per module:
//! `base`, `names`, `modules`, `calls`, `apply`, `attributes`, `expressions`, `operators`,
//! `statements`, `definitions`, `patterns` and `flow`.

pub mod apply;
pub mod attributes;
pub mod base;
pub mod calls;
pub mod definitions;
pub mod expressions;
pub mod flow;
pub mod modules;
pub mod names;
pub mod operators;
pub mod patterns;
pub mod statements;

use std::sync::Arc;

use crate::frontend::{FuncInfo, Program};
use crate::model::{ClassId, NodeId, Site, TokId, Vals, Values};
use crate::stubs::{Host, HostState, Kws};
use crate::syntax::Name;

pub use base::{Calls, End, Interp, LoopFrame, bind_attr};

use super::staging::LocalEnv;
use super::state::{DepKey, Env, State, join_envs};

/// Analyse one node to its local fixpoint, and return (environment, return value, call edges).
///
/// The call edges are (site, callee node) pairs. In flow mode (`state.flow`) the body runs once
/// in program order from the entry state. The returned environment is the node's summary:
/// every value each local takes, joined with `env`. Otherwise the body re-runs from the entry
/// state joined with `env` until the environment stops growing. Either way, the returned
/// environment can be passed back in: with the same `state`, analysing again from the result
/// returns the same result.
///
/// Side effects: new callee contexts are registered in `state` (`State::resolve`), and widened
/// contexts may grow their entry state. The class and instance attribute tables, the heap, the
/// closures' default values and `extern_` (writes through `global` and `nonlocal`) may grow too. The environment, return
/// value and edges are not written back; `solver::step` joins them.
///
/// ```text
/// env   environment to start from and join; defaults to the one stored for `node` in `state`
/// nest  the depth to visit each `fresh` callee at as soon as it is found, after the
///       environment so far is joined into `state.envs[node]` (`Interp::visit_fresh`);
///       `solver::visit_at` passes one, and None nests nothing
/// ```
pub fn analyze(
    node: NodeId,
    state: &mut State,
    prog: &Program,
    env: Option<Env>,
    nest: Option<usize>,
) -> (Env, Vals, Calls) {
    let ctx = state.ctx_of(node).clone();
    let func = state.values.node_func(node);
    if ctx.merged {
        state.read(DepKey::Entry(node));
    }
    if !state.flow {
        state.read(DepKey::Env(node));
    }
    state.read(DepKey::Extern(func));
    let start: Env = if ctx.merged {
        state.entry_of(node).cloned().unwrap_or_default()
    } else {
        ctx.params.iter().copied().collect()
    };
    let explicit_env = env.is_some();
    let known = match env {
        Some(e) => e,
        None => state.env_of(node).cloned().unwrap_or_default(),
    };
    let ext = state.extern_of(func).cloned().unwrap_or_default();
    if state.flow {
        // callee writes are applied at call sites; `known` only joins the summary
        let summary = join_envs(&mut state.values, [&start, &ext, &known]);
        let mut it = Interp::new(prog, state, node);
        it.nest = nest;
        it.allow_sparse = !explicit_env;
        for &k in start.keys().chain(ext.keys()) {
            it.dirty_env.insert(k);
        }
        if explicit_env {
            for &k in known.keys() {
                it.dirty_env.insert(k);
            }
        }
        it.env = start;
        it.summary = LocalEnv::from_env(summary);
        it.run();
        let pending: Vec<Site> = it.empty_decos.iter().copied().collect();
        let summary = std::mem::take(&mut it.summary).finish(&mut it.state.values);
        let ret = std::mem::take(&mut it.ret).finish(&mut it.state.values);
        let calls = std::mem::take(&mut it.calls);
        for site in pending {
            if !state.unknown_decos.contains(&(node, site)) {
                state.pending_decos.entry(node).or_default().insert(site);
            }
        }
        return (summary, ret, calls);
    }
    let mut it = Interp::new(prog, state, node);
    it.nest = nest;
    for &k in start.keys().chain(ext.keys()) {
        it.dirty_env.insert(k);
    }
    if explicit_env {
        for &k in known.keys() {
            it.dirty_env.insert(k);
        }
    }
    it.env = start;
    for (&name, &vals) in ext.iter().chain(known.iter()) {
        // global / nonlocal writes, then what is already known
        State::join_into(&mut it.state.values, &mut it.env, name, vals);
    }
    loop {
        let snapshot = it.env.clone();
        it.ret.clear();
        it.calls.clear();
        it.empty_decos.clear();
        it.run();
        if it.env == snapshot {
            let pending: Vec<Site> = it.empty_decos.iter().copied().collect();
            let defaults = std::mem::take(&mut it.pending_defaults);
            let env = std::mem::take(&mut it.env);
            let ret = std::mem::take(&mut it.ret).finish(&mut it.state.values);
            let calls = std::mem::take(&mut it.calls);
            for site in pending {
                if !state.unknown_decos.contains(&(node, site)) {
                    state.pending_decos.entry(node).or_default().insert(site);
                }
            }
            for (tok, env) in &defaults {
                state.add_defaults(*tok, env);
            }
            return (env, ret, calls);
        }
    }
}

impl Host for Interp<'_> {
    fn prog(&self) -> &Program {
        self.prog
    }

    fn info(&self) -> &FuncInfo {
        self.info
    }

    fn state(&mut self) -> &mut dyn HostState {
        self.state
    }

    fn values(&mut self) -> &mut Values {
        &mut self.state.values
    }

    fn lookup(&mut self, name: Name) -> Vals {
        Interp::lookup(self, name)
    }

    fn apply(
        &mut self,
        callee: Vals,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
    ) -> Vals {
        Interp::apply(self, callee, pos, star, kws, kwstar, site)
    }

    fn instantiate(
        &mut self,
        cls: TokId,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        site: Site,
    ) -> Vals {
        Interp::instantiate(self, cls, pos, star, kws, kwstar, site)
    }

    fn invoke_dunder(&mut self, recv: Vals, name: Name, pos: &[Vals], site: Site) -> (bool, Vals) {
        Interp::invoke_dunder(self, recv, name, pos, site)
    }

    fn invoke_data_descriptor_set(&mut self, obj: TokId, cls_vals: Vals, vals: Vals, site: Site) -> bool {
        Interp::invoke_data_descriptor_set(self, obj, cls_vals, vals, site)
    }

    fn iterate(&mut self, iterable: Vals, site: Site, is_async: bool) -> Vals {
        Interp::iterate(self, iterable, site, is_async)
    }

    fn iter_split(&mut self, iterable: Vals, site: Site) -> (Vals, Vals) {
        Interp::iter_split(self, iterable, site, false)
    }

    fn iter_step(&mut self, vals: Vals, name: Name, site: Site) -> (Vals, Vals) {
        Interp::iter_step(self, vals, name, site)
    }

    fn import_any(&mut self) -> Vals {
        Interp::import_any(self)
    }
}

impl HostState for State {
    fn values(&mut self) -> &mut Values {
        &mut self.values
    }

    fn class_attr_items(&mut self, cls: ClassId) -> Vec<(Name, Vals)> {
        State::class_attr_items(self, cls)
    }

    fn has_own_class_attr(&mut self, cls: ClassId, name: Name) -> bool {
        self.read(DepKey::ClassAttr(cls, name));
        self.class_attrs.get(cls).is_some_and(|e| e.contains_key(&name))
    }

    fn surely_has_own_class_attr(&mut self, cls: ClassId, name: Name) -> bool {
        State::surely_has_own_class_attr(self, cls, name)
    }

    fn mro(&mut self, cls: ClassId) -> Arc<[ClassId]> {
        State::mro(self, cls)
    }

    fn mros(&mut self, cls: ClassId) -> Vec<Arc<[ClassId]>> {
        State::mros(self, cls)
    }

    fn add_class_attr(&mut self, cls: ClassId, name: Name, vals: Vals, must: bool) {
        State::add_class_attr(self, cls, name, vals, must);
    }

    fn add_inst_attr(&mut self, inst: TokId, name: Name, vals: Vals) {
        State::add_inst_attr(self, inst, name, vals);
    }

    fn inst_attr(&mut self, inst: TokId, name: Name) -> Vals {
        State::inst_attr(self, inst, name)
    }

    fn add_heap(&mut self, b: TokId, vals: Vals) {
        State::add_heap(self, b, vals);
    }

    fn deref(&mut self, vals: Vals) -> Vals {
        State::deref(self, vals)
    }

    fn dict_keys(&mut self, vals: Vals) -> Vals {
        State::dict_keys(self, vals)
    }

    fn add_dict_keys(&mut self, recv: Vals, keys: Vals) {
        State::add_dict_keys(self, recv, keys);
    }

    fn container_kinds(&mut self, cls: ClassId) -> Arc<[Name]> {
        State::container_kinds(self, cls)
    }

    fn lookup_class_attr(&mut self, cls: ClassId, name: Name, after: Option<ClassId>) -> Vals {
        State::lookup_class_attr(self, cls, name, after)
    }
}
