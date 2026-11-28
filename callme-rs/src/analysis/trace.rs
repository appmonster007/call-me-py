//! Recording what the solvers do, one node visit at a time (Rust only).
//!
//! `python -m visualize` traces the Python solvers by wrapping their functions while `solve`
//! runs. A compiled solver cannot be wrapped, so the port records the same events itself, when
//! `State.trace` holds a `SolveTrace`:
//!
//! ```text
//! solver::visit           each visit: its node, what it grew, the nodes it registered
//! State::grew             the keys grown by the visit in progress
//! CallGraphPass::step     each pipeline round, and for the round solver its "round" phase
//! worklist::solve_worklist  its phases and the nodes each visit or phase queued
//! ```
//!
//! While `State.trace` is None, every hook is one branch, and the solvers behave the same
//! whether they are traced or not. `output::trace` turns two traces into the JSON that the
//! visualizer draws.

use rustc_hash::FxHashSet;

use crate::model::NodeId;

use super::deps::DepKey;
use super::state::State;

/// What the solver is doing during a run of consecutive visits.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum PhaseKind {
    /// one `step` of the round solver
    Round,
    /// one `solve_worklist` call draining its queue
    Queue,
    /// the queue ran empty and unresolved decorator sites were confirmed
    Decorators,
    /// the worklist's confirming round
    Confirm,
    /// the confirming round changed something, so every node is queued again
    Requeue,
}

impl PhaseKind {
    /// Return the name of the phase kind in the trace format: "round", "queue", ...
    pub fn as_str(self) -> &'static str {
        match self {
            PhaseKind::Round => "round",
            PhaseKind::Queue => "queue",
            PhaseKind::Decorators => "decorators",
            PhaseKind::Confirm => "confirm",
            PhaseKind::Requeue => "requeue",
        }
    }
}

/// One call of `solver::visit`: which node, in which phase, and what it changed.
///
/// ```text
/// phase    index of the phase in `SolveTrace.phases`
/// changed  true if the visit grew anything, a new call edge included
/// grew     the keys that grew, in order, without repeats
/// new      nodes registered during the visit
/// edges    number of new call edges
/// queued   nodes the worklist appended to its queue after this visit
/// ```
#[derive(Clone, Debug)]
#[allow(missing_docs)]
pub struct TraceVisit {
    pub node: NodeId,
    pub phase: usize,
    pub changed: bool,
    pub grew: Vec<DepKey>,
    pub new: Vec<NodeId>,
    pub edges: usize,
    pub queued: Vec<NodeId>,
}

/// A run of consecutive visits that the solver spends on one job; it lasts until the next one.
///
/// ```text
/// run     the pipeline round (`run_passes`) the phase belongs to, from 1
/// start   index of the phase's first visit
/// queued  nodes appended to the worklist's queue when the phase starts
/// decos   decorator sites confirmed unresolved (during a round, or to start a "decorators"
///         phase)
/// ```
#[derive(Clone, Debug)]
#[allow(missing_docs)]
pub struct TracePhase {
    pub kind: PhaseKind,
    pub run: usize,
    pub start: usize,
    pub queued: Vec<NodeId>,
    pub decos: usize,
}

/// Everything one solver did: its visits, grouped into phases.
///
/// ```text
/// roots  nodes known when the first pipeline round started
/// run    pipeline rounds so far
/// ```
#[derive(Clone, Debug, Default)]
pub struct SolveTrace {
    #[allow(missing_docs)]
    pub roots: Option<Vec<NodeId>>,
    /// every visit, in order
    pub visits: Vec<TraceVisit>,
    /// every phase, in order
    pub phases: Vec<TracePhase>,
    #[allow(missing_docs)]
    pub run: usize,
    /// keys grown by the visit in progress; None outside a visit
    grown: Option<Vec<DepKey>>,
}

impl SolveTrace {
    /// Start a pipeline round: count it, and record the roots on the first one.
    pub fn begin_run(&mut self, order: &[NodeId]) {
        self.roots.get_or_insert_with(|| order.to_vec());
        self.run += 1;
    }

    /// Start a phase of `kind` at the next visit, holding the nodes queued to start it.
    pub fn phase(&mut self, kind: PhaseKind, queued: Vec<NodeId>, decos: usize) {
        self.phases.push(TracePhase { kind, run: self.run, start: self.visits.len(), queued, decos });
    }

    /// Record that the worklist queued `nodes` after the last visit.
    pub fn queued_after_visit(&mut self, nodes: Vec<NodeId>) {
        if let Some(v) = self.visits.last_mut() {
            v.queued.extend(nodes);
        }
    }

    /// Note that `key` grew, if a visit is in progress (`State::grew`).
    #[inline]
    pub fn grew(&mut self, key: DepKey) {
        if let Some(g) = self.grown.as_mut() {
            g.push(key);
        }
    }
}

/// Run `inner`, the visit of `node`, and record it in `state.trace`; return what `inner` returns.
///
/// `state.changed` is cleared before the visit, so that the visit's own changes show, and set
/// back to its old value or'ed with them afterwards, so the solver sees what it would without
/// tracing. The visit lands in the last phase started.
pub fn record_visit(state: &mut State, node: NodeId, inner: impl FnOnce(&mut State) -> bool) -> bool {
    let (known, edges, outer) = (state.order.len(), state.edges.len(), state.changed);
    state.changed = false;
    if let Some(t) = state.trace.as_deref_mut() {
        t.grown = Some(Vec::new());
    }
    let grew = inner(state);
    let changed = grew || state.changed;
    state.changed = outer || changed;
    let Some(t) = state.trace.as_deref_mut() else {
        return grew;
    };
    let mut keys = t.grown.take().unwrap_or_default();
    let mut seen = FxHashSet::default();
    keys.retain(|k| seen.insert(*k));
    t.visits.push(TraceVisit {
        node,
        phase: t.phases.len().saturating_sub(1),
        changed,
        grew: keys,
        new: state.order[known..].to_vec(),
        edges: state.edges.len() - edges,
        queued: Vec::new(),
    });
    grew
}

/// Run `round` (one `solver::step`) as a phase of `kind` in `state.trace`.
///
/// The phase records how many decorator sites the round confirmed unresolved. Without a
/// trace this only runs `round`.
pub fn round_phase(state: &mut State, kind: PhaseKind, round: impl FnOnce(&mut State)) {
    let before = state.unknown_decos.len();
    if let Some(t) = state.trace.as_deref_mut() {
        t.phase(kind, Vec::new(), 0);
    }
    round(state);
    let decos = state.unknown_decos.len() - before;
    if let Some(t) = state.trace.as_deref_mut()
        && let Some(p) = t.phases.last_mut()
    {
        p.decos = decos;
    }
}
