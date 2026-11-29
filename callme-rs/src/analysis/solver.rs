//! Call graph pass: global fixpoint over (function, context) nodes.
//!
//! `solve` maps a State to a State, so passes can be chained:
//!
//! ```text
//!   let s = solve(&prog, None, &SolveOptions::default())?;                  // reachable code
//!   let s = solve(&prog, Some(s), &SolveOptions { include_unreachable: true, ..})?;  // + dead code
//!   solve(&prog, Some(s.copy()), &opts)?.same_result(&s)                     // already a fixpoint
//! ```
//!
//! Every pass only joins (never overwrites), so results grow monotonically and re-running a
//! pass on its own output changes nothing. To combine this analysis with others, use
//! `CallGraphPass` with `pipeline::run_passes`. `worklist::solve_worklist` reaches the same kind
//! of fixpoint visiting only the nodes whose inputs changed.

use std::any::Any;

use crate::error::{Error, Result};
use crate::frontend::{FuncKind, Program};
use crate::model::Edge;

use super::dispatch::DispatchCache;
use super::interp::analyze;
use super::pipeline::{Facts, Pass, PassState, run_passes};
use super::state::{DepKey, State};
use super::trace::{PhaseKind, record_visit, round_phase};

/// Contexts per function before calls are widened, unless a state says otherwise.
pub const DEFAULT_MAX_CONTEXTS: usize = 16;
/// Fresh callees analysed nested inside one another, at most (see `visit_at`).
pub const MAX_NEST: usize = 16;

/// Which fixpoint algorithm `solve` uses.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub enum Solver {
    /// analyse every node once per round
    #[default]
    Rounds,
    /// re-analyse only nodes whose inputs changed
    Worklist,
}

/// Options of `solve`, `init_state` and `CallGraphPass`.
///
/// ```text
/// max_contexts    context budget of a new state (default 16); for an existing state None or
///                 its own value
/// flow_sensitive  flow mode of a new state (default true); for an existing state None or its
///                 own value
/// max_rounds      maximum number of rounds before `Error::Runtime`
/// ```
#[derive(Clone, Debug)]
#[allow(missing_docs)]
pub struct SolveOptions {
    pub include_unreachable: bool,
    pub max_contexts: Option<usize>,
    pub flow_sensitive: Option<bool>,
    pub max_rounds: usize,
    pub solver: Solver,
}

impl Default for SolveOptions {
    fn default() -> SolveOptions {
        SolveOptions {
            include_unreachable: false,
            max_contexts: None,
            flow_sensitive: None,
            max_rounds: 10_000,
            solver: Solver::Rounds,
        }
    }
}

/// Return Python's spelling of a bool, for error messages.
fn py_bool(b: bool) -> &'static str {
    if b { "True" } else { "False" }
}

/// Return a state for `prog` with its root nodes registered, creating it if `state` is None.
///
/// The entry module bodies (`Program.entries`) are always roots; other modules become reachable
/// when they are imported. With `include_unreachable`, every module body and every function is
/// a root too, analysed with no known arguments, so code that is never called or imported is
/// also covered. Calling it again on its own result changes nothing.
///
/// For an existing state, `max_contexts` and `flow_sensitive` must be None or match its own
/// value; any conflict, or a state made for another program, is an `Error::Value`.
pub fn init_state(prog: &Program, state: Option<State>, opts: &SolveOptions) -> Result<State> {
    let mut state = match state {
        None => State::new(
            opts.max_contexts.unwrap_or(DEFAULT_MAX_CONTEXTS),
            Some(prog.fingerprint.clone()),
            opts.flow_sensitive.unwrap_or(true),
        ),
        Some(mut s) => {
            if s.program.as_ref().is_some_and(|p| *p != prog.fingerprint) {
                return Err(Error::Value(
                    "state was produced for a different program (or another version of it)".into(),
                ));
            }
            if let Some(m) = opts.max_contexts
                && m != s.max_ctx
            {
                return Err(Error::Value(format!("max_contexts={m} conflicts with state.max_ctx={}", s.max_ctx)));
            }
            if let Some(f) = opts.flow_sensitive
                && f != s.flow
            {
                return Err(Error::Value(format!(
                    "flow_sensitive={} conflicts with state.flow={}",
                    py_bool(f),
                    py_bool(s.flow)
                )));
            }
            s.program = Some(prog.fingerprint.clone());
            s
        }
    };
    let roots = if prog.entries.is_empty() { vec![prog.module] } else { prog.entries.clone() };
    for entry in roots {
        let n = state.node_of(entry, &[], None, false);
        state.register(n);
    }
    if opts.include_unreachable {
        // also analyse never-called functions (static-only edges)
        for info in &prog.funcs {
            if info.kind == FuncKind::Module {
                let n = state.node_of(info.id, &[], None, false);
                state.register(n);
                continue;
            }
            let in_module = info.parent.is_some_and(|p| prog.func(p).kind == FuncKind::Module);
            let parent = match info.parent {
                Some(p) if in_module => Some(state.node_of(p, &[], None, false)),
                _ => None,
            };
            let n = state.node_of(info.id, &[], parent, false);
            state.register(n);
        }
    }
    Ok(state)
}

/// Return True if `CALLME_TRACE` is set: every node visit is then logged to stderr with its
/// duration, to find what makes an analysis slow.
fn trace_enabled() -> bool {
    static ON: std::sync::OnceLock<bool> = std::sync::OnceLock::new();
    *ON.get_or_init(|| std::env::var_os("CALLME_TRACE").is_some())
}

/// Analyse node `node` once and join its environment, return value and call edges into
/// `state`; return True if any of them grew (`visit_at`, not nested in another visit).
pub fn visit(prog: &Program, state: &mut State, node: crate::model::NodeId) -> bool {
    visit_at(prog, state, node, 0)
}

/// Analyse node `node` once, nested in `depth` other visits, and join its environment, return
/// value and call edges into `state`; return True if any of them grew, and then also set
/// `state.changed`.
///
/// What `analyze` writes directly (contexts, attribute tables, the heap, ...) sets
/// `state.changed` but does not count here. A grown environment or return value is reported to
/// the worklist solver through `State::grew`, and the reads are recorded for `node`
/// (`Deps.current`). When `state.trace` is set, the visit is also recorded there
/// (`trace::record_visit`).
///
/// A callee that is still `fresh` when the analysis reaches its call is visited at once,
/// nested in this visit, so its return value is known at the call. Its caller would otherwise
/// go on with partial values, and the contexts it makes from them stay for good. At most
/// `MAX_NEST` visits are nested inside one another; deeper fresh callees wait for the solver.
pub fn visit_at(prog: &Program, state: &mut State, node: crate::model::NodeId, depth: usize) -> bool {
    if state.trace.is_some() {
        return record_visit(state, node, |s| join_visit(prog, s, node, depth));
    }
    join_visit(prog, state, node, depth)
}

/// `visit_at` without the trace: analyse `node` and join the results into `state`.
fn join_visit(prog: &Program, state: &mut State, node: crate::model::NodeId, depth: usize) -> bool {
    state.fresh.remove(&node);
    let outer = state.deps.as_deref_mut().map(|d| {
        let prev_node = d.set_current(Some(node));
        let prev_sub = d.stmt_sub.take();
        (prev_node, prev_sub)
    });
    let started = trace_enabled().then(std::time::Instant::now);
    if started.is_some() {
        let label = crate::output::node_label(&state.values, prog, node, crate::model::Style::Module);
        eprintln!("callme: visiting {label}");
    }
    let (env, ret, calls) = analyze(node, state, prog, None, (depth < MAX_NEST).then_some(depth + 1));
    if let Some(d) = state.deps.as_deref_mut()
        && let Some((prev_node, prev_sub)) = outer
    {
        d.mark_post(node);
        d.set_current(prev_node);
        d.stmt_sub = prev_sub;
    }
    if let Some(t) = started {
        let label = crate::output::node_label(&state.values, prog, node, crate::model::Style::Module);
        eprintln!("callme: visited {label} in {:.3}s", t.elapsed().as_secs_f64());
    }
    let mut changed = false;
    if state.join_env(node, &env) {
        changed = true;
    }
    if state.join_ret(node, ret) {
        state.grew(DepKey::Ret(node));
        changed = true;
    }
    for (site, callee) in calls {
        if state.edges.insert(Edge { caller: node, site, callee }) {
            changed = true;
        }
    }
    if !state.flow
        && let Some(dc) = state.dispatch.as_deref_mut()
    {
        dc.commit_node(node);
    }
    if changed {
        state.changed = true;
    }
    changed
}

/// After a round that changed nothing else, confirm the decorator sites that are still
/// unresolved (`State.pending_decos`) as the identity; return True if any is new.
pub fn confirm_decorators(state: &mut State) -> bool {
    let new: Vec<_> = state
        .pending_decos
        .iter()
        .flat_map(|(&n, sites)| sites.iter().map(move |&s| (n, s)))
        .filter(|d| !state.unknown_decos.contains(d))
        .collect();
    state.pending_decos.clear();
    if new.is_empty() {
        return false;
    }
    state.unknown_decos.extend(new);
    true
}

/// Analyse every known node once and join the results into `state`, in place.
///
/// Each node's environment, return value and call edges are joined into the state.
/// `state.changed` is true afterwards if anything grew, including the contexts and tables that
/// `analyze` writes directly. When a round makes no other changes, any decorator sites that
/// still evaluated to `EMPTY` are confirmed unresolved in `state.unknown_decos` (so the next
/// round treats them as the identity) and `state.changed` is set.
pub fn step(prog: &Program, state: &mut State) {
    state.changed = false;
    state.pending_decos.clear();
    let n = state.order.len();
    for i in 0..n {
        let node = state.order[i];
        if visit(prog, state, node) {
            state.changed = true;
        }
    }
    if !state.changed && confirm_decorators(state) {
        state.changed = true;
    }
    state.pending_decos.clear();
    state.flush(false);
}

/// The call graph analysis as a pipeline pass, whose state is a `State`.
///
/// The options are passed to `init_state`; None for `max_contexts` or `flow_sensitive` means
/// the default for a new state, or the value of a state being resumed.
pub struct CallGraphPass {
    /// the options of `init_state`
    pub opts: SolveOptions,
    /// the key of its state in `Facts`
    pub name: String,
}

impl CallGraphPass {
    /// Create the pass with these options, named "callgraph".
    pub fn new(opts: SolveOptions) -> CallGraphPass {
        CallGraphPass { opts, name: "callgraph".into() }
    }
}

impl PassState for State {
    fn copy_state(&self) -> Box<dyn PassState> {
        Box::new(self.copy())
    }

    fn same_result(&self, other: &dyn PassState) -> bool {
        other.as_any().downcast_ref::<State>().is_some_and(|o| State::same_result(self, o))
    }

    fn as_any(&self) -> &dyn Any {
        self
    }

    fn as_any_mut(&mut self) -> &mut dyn Any {
        self
    }

    fn type_name(&self) -> &'static str {
        "State"
    }
}

impl Pass for CallGraphPass {
    fn name(&self) -> &str {
        &self.name
    }

    fn init(&self, prog: &Program, _facts: &Facts, state: Option<Box<dyn PassState>>) -> Result<Box<dyn PassState>> {
        let state = match state {
            None => None,
            Some(s) => {
                let tn = s.type_name();
                let any: Box<dyn Any> = s;
                Some(
                    *any.downcast::<State>()
                        .map_err(|_| Error::Type(format!("{} state must be a State, not a {tn}", self.name)))?,
                )
            }
        };
        Ok(Box::new(init_state(prog, state, &self.opts)?))
    }

    fn step(&self, prog: &Program, facts: &mut Facts) -> Result<bool> {
        let state = facts.get_mut::<State>(&self.name)?;
        if let Some(t) = state.trace.as_deref_mut() {
            t.begin_run(&state.order);
        }
        match self.opts.solver {
            Solver::Rounds => {
                if state.dispatch.is_none() {
                    state.dispatch = Some(Box::new(DispatchCache::new()));
                }
                round_phase(state, PhaseKind::Round, |s| step(prog, s));
            }
            Solver::Worklist => super::worklist::solve_worklist(prog, state),
        }
        Ok(state.changed)
    }

    fn self_fixpoint(&self) -> bool {
        self.opts.solver == Solver::Worklist
    }

    fn finish(&self, facts: &mut Facts) {
        if let Ok(state) = facts.get_mut::<State>(&self.name) {
            state.dispatch = None;
        }
    }
}

/// A callback run after each round of `solve`: `on_round(round, state)`.
pub type StateHook<'h> = &'h mut dyn FnMut(usize, &State);

/// Run the call graph pass to a fixpoint, starting from `state` or from an empty state.
///
/// The state is taken by value; pass `state.copy()` to keep the original. `max_contexts`
/// defaults to 16 and `flow_sensitive` to true for a new state; for a given state they default
/// to its own values, and a different value is an `Error::Value`. The fixpoint takes at most
/// `opts.max_rounds` rounds, or `Error::Runtime` is returned.
///
/// on_round  called as `on_round(round, state)` after each round, e.g. to record a trace
pub fn solve(
    prog: &Program,
    state: Option<State>,
    opts: &SolveOptions,
    on_round: Option<StateHook<'_>>,
) -> Result<State> {
    let p = CallGraphPass::new(opts.clone());
    let facts = state.map(|s| {
        let mut f = Facts::new(prog.fingerprint.clone());
        f.states.insert(p.name.clone(), Box::new(s) as Box<dyn PassState>);
        f
    });
    let mut hook = on_round.map(|f| {
        move |rnd: usize, facts: &Facts| {
            if let Ok(s) = facts.get::<State>("callgraph") {
                f(rnd, s);
            }
        }
    });
    let hook_ref: Option<super::pipeline::RoundHook<'_>> = hook.as_mut().map(|h| h as super::pipeline::RoundHook<'_>);
    let mut facts = run_passes(prog, &[&p], facts, opts.max_rounds, hook_ref)?;
    let boxed = facts.states.shift_remove(&p.name).expect("the call graph pass has a state");
    let any: Box<dyn Any> = boxed;
    Ok(*any.downcast::<State>().expect("the call graph state is a State"))
}
