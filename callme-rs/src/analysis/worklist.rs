//! Worklist solver: re-analyse only the nodes whose inputs changed.
//!
//! The round solver (`solver::step`) analyses every node in every round, so a program whose
//! graph settled long ago still pays for all its nodes each time one value grows. This solver
//! keeps a priority worklist instead. While a node is analysed, the `State` records which parts
//! of the state it reads (`DepKey`: return values, variables, class and instance attributes,
//! per-class hierarchy, the heap, ...). When a join grows one of those parts, the nodes that
//! read it are queued again, and newly registered nodes are queued too, unless `solver::visit_at`
//! already analysed them nested (their reads are recorded like any other's).
//!
//! Nodes are scheduled in two-wave DFS finish postorder (callees before callers, so bottom-up
//! propagation crosses a call chain in one wave, while back-edges and widened-callee updates
//! batch into the next wave). When a non-trivial strongly connected component (SCC) in the
//! dataflow graph sits strictly below the next outer node in the current wave, its next wave is
//! promoted first (Bourdoncle WTO inner-component stabilization).
//!
//! When the worklist is empty, the decorator sites that are still unresolved are confirmed as
//! the identity (as `solver::step` does after a quiet round), which queues their nodes. Solving
//! stops once the worklist is empty with no new unresolved decorator sites.
//!
//! Results equal the round solver's whenever visit order does not change which intermediate
//! contexts are created or widened.
//!
//! When `state.trace` is set, the solver also records its phases there (`trace::PhaseKind`:
//! draining the queue, confirming decorators) and the nodes that each visit or phase queued.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

use rustc_hash::FxHashSet;

use crate::frontend::Program;
use crate::model::NodeId;

use super::deps::UNSEEN_RANK;
use super::dispatch::DispatchCache;
use super::solver::visit;
use super::sparse::SparseCache;
use super::state::{Deps, State};
use super::trace::PhaseKind;

/// One entry in a wave heap: `(postorder_rank, push_seq, node)`, popped smallest first.
type HeapItem = Reverse<(u32, u32, NodeId)>;

/// Two-wave postorder priority queue with dense membership tracking.
struct Worklist {
    /// dense membership bitmap indexed by `NodeId::index()`
    queued: Vec<bool>,
    /// current-wave min-heap
    current: BinaryHeap<HeapItem>,
    /// next-wave min-heap for back-edges (`rank <= cur_rank`)
    next_wave: BinaryHeap<HeapItem>,
    /// monotonic insertion sequence for deterministic tie-breaking
    seq: u32,
    /// rank of the most recently popped node in the current wave (`None` at wave start)
    cur_rank: Option<u32>,
    /// newly queued nodes since the trace last took them; `None` when not tracing
    log: Option<Vec<NodeId>>,
}

impl Worklist {
    /// Create an empty worklist, recording queued nodes in `log` when `tracing` is true.
    fn new(tracing: bool) -> Worklist {
        Worklist {
            queued: Vec::new(),
            current: BinaryHeap::new(),
            next_wave: BinaryHeap::new(),
            seq: 0,
            cur_rank: None,
            log: tracing.then(Vec::new),
        }
    }

    /// Queue `n` unless it is queued already.
    #[inline]
    fn enqueue(&mut self, n: NodeId, rank: u32, in_wave: bool) {
        let i = n.index();
        if i >= self.queued.len() {
            self.queued.resize(i + 1, false);
        }
        if self.queued[i] {
            return;
        }
        self.queued[i] = true;
        self.seq = self.seq.wrapping_add(1);
        let item = Reverse((rank, self.seq, n));
        if in_wave && self.cur_rank.is_some_and(|cr| rank <= cr) {
            self.next_wave.push(item);
        } else {
            self.current.push(item);
        }
        if let Some(l) = self.log.as_mut() {
            l.push(n);
        }
    }

    /// Return true if both waves are empty.
    #[inline]
    fn is_empty(&self) -> bool {
        self.current.is_empty() && self.next_wave.is_empty()
    }
}

/// Return a dense table mapping each node in a non-trivial dataflow SCC to the maximum
/// postorder rank in its SCC (`UNSEEN_RANK` for singleton SCCs or SCCs with unseen nodes).
///
/// The dataflow graph has `callee -> caller` edges (returns and writes) plus `caller -> callee`
/// edges for widened callees (`ctx.merged`, entry writes), so widened nodes share an SCC with
/// their callers instead of thrashing ahead of them. Uses iterative Tarjan SCC.
fn scc_ceilings(state: &State, deps: &Deps) -> Vec<u32> {
    let n_nodes = state.order.iter().map(|n| n.index() + 1).max().unwrap_or(0);
    let mut adj: Vec<Vec<NodeId>> = vec![Vec::new(); n_nodes];
    for e in &state.edges {
        let ci = e.callee.index();
        let ri = e.caller.index();
        if ci < n_nodes && ri < n_nodes {
            adj[ci].push(e.caller);
            if state.ctx_of(e.callee).merged {
                adj[ri].push(e.callee);
            }
        }
    }
    let mut index = vec![UNSEEN_RANK; n_nodes];
    let mut low = vec![UNSEEN_RANK; n_nodes];
    let mut on_stack = vec![false; n_nodes];
    let mut stack: Vec<NodeId> = Vec::new();
    let mut ceilings = vec![UNSEEN_RANK; n_nodes];
    let mut frames: Vec<(NodeId, usize)> = Vec::new();
    let mut cur_idx: u32 = 0;

    for &root in &state.order {
        let ri = root.index();
        if ri >= n_nodes || index[ri] != UNSEEN_RANK {
            continue;
        }
        index[ri] = cur_idx;
        low[ri] = cur_idx;
        cur_idx += 1;
        stack.push(root);
        on_stack[ri] = true;
        frames.push((root, 0));

        while let Some((v, pos)) = frames.last_mut() {
            let v = *v;
            let vi = v.index();
            if *pos < adj[vi].len() {
                let w = adj[vi][*pos];
                *pos += 1;
                let wi = w.index();
                if index[wi] == UNSEEN_RANK {
                    index[wi] = cur_idx;
                    low[wi] = cur_idx;
                    cur_idx += 1;
                    stack.push(w);
                    on_stack[wi] = true;
                    frames.push((w, 0));
                } else if on_stack[wi] && index[wi] < low[vi] {
                    low[vi] = index[wi];
                }
            } else {
                frames.pop();
                if let Some(&(pv, _)) = frames.last() {
                    let pvi = pv.index();
                    if low[vi] < low[pvi] {
                        low[pvi] = low[vi];
                    }
                }
                if low[vi] == index[vi] {
                    let start = stack.iter().rposition(|&x| x == v).unwrap_or(0);
                    let comp_len = stack.len() - start;
                    let mut mx = 0u32;
                    let mut all_seen = comp_len > 1;
                    for &w in &stack[start..] {
                        on_stack[w.index()] = false;
                        if all_seen {
                            let rk = deps.post_of(w);
                            if rk == UNSEEN_RANK {
                                all_seen = false;
                            } else if rk > mx {
                                mx = rk;
                            }
                        }
                    }
                    if all_seen {
                        for &w in &stack[start..] {
                            ceilings[w.index()] = mx;
                        }
                    }
                    stack.truncate(start);
                }
            }
        }
    }
    ceilings
}

/// Start a phase of `kind` in `state.trace`, holding the nodes in `log` (when tracing).
fn trace_phase(state: &mut State, kind: PhaseKind, log: &mut Option<Vec<NodeId>>, decos: usize) {
    if let Some(t) = state.trace.as_deref_mut()
        && let Some(l) = log.as_mut()
    {
        t.phase(kind, std::mem::take(l), decos);
    }
}

/// Run `state` to its fixpoint, visiting only nodes whose inputs changed.
///
/// `state.changed` is true afterwards if anything grew, a new call edge included. A second
/// call on the result changes nothing.
pub fn solve_worklist(prog: &Program, state: &mut State) {
    let mut any_change = false;
    let mut deps = Box::<Deps>::default();
    if state.flow {
        deps.sparse = Some(Box::new(SparseCache::default()));
    }
    state.deps = Some(deps);
    state.dispatch = Some(Box::new(DispatchCache::new()));
    state.pending_decos.clear();
    let mut wl = Worklist::new(state.trace.is_some());
    let mut stale_buf: Vec<NodeId> = Vec::new();
    let mut scc_ceil: Vec<u32> = Vec::new();
    let mut edge_mark: usize = 0;

    for &n in &state.order {
        wl.enqueue(n, UNSEEN_RANK, false);
    }
    trace_phase(state, PhaseKind::Queue, &mut wl.log, 0);

    loop {
        while !wl.is_empty() {
            if let (Some(&Reverse((cur_top, _, _))), Some(&Reverse((_, _, next_node)))) =
                (wl.current.peek(), wl.next_wave.peek())
            {
                let edges_len = state.edges.len();
                if edges_len > edge_mark
                    && (edge_mark == 0 || edges_len >= edge_mark * 2)
                    && let Some(d) = state.deps.as_deref()
                {
                    scc_ceil = scc_ceilings(state, d);
                    edge_mark = edges_len;
                }
                let ceil = scc_ceil.get(next_node.index()).copied().unwrap_or(UNSEEN_RANK);
                if ceil != UNSEEN_RANK && ceil < cur_top {
                    // Stabilize this inner SCC before visiting outer callers (WTO)
                    while let Some(&Reverse((rk, _, _))) = wl.next_wave.peek() {
                        if rk <= ceil {
                            if let Some(item) = wl.next_wave.pop() {
                                wl.current.push(item);
                            }
                        } else {
                            break;
                        }
                    }
                    wl.cur_rank = None;
                }
            }
            if wl.current.is_empty() {
                if let Some(d) = state.deps.as_deref() {
                    let items: Vec<HeapItem> =
                        wl.next_wave.drain().map(|Reverse((_, seq, m))| Reverse((d.post_of(m), seq, m))).collect();
                    wl.current = BinaryHeap::from(items);
                } else {
                    std::mem::swap(&mut wl.current, &mut wl.next_wave);
                }
                wl.cur_rank = None;
            }
            let Some(Reverse((rk, _, n))) = wl.current.pop() else {
                break;
            };
            wl.queued[n.index()] = false;
            wl.cur_rank = Some(rk);
            // only the decorator sites of the node's latest run are pending
            state.pending_decos.remove(&n);
            state.changed = false;
            let grew = visit(prog, state, n);
            any_change |= grew || state.changed;
            let Some(d) = state.deps.as_deref_mut() else {
                break;
            };
            d.take_stale(&mut stale_buf);
            for &r in &stale_buf {
                wl.enqueue(r, d.post_of(r), true);
            }
            for r in std::mem::take(&mut d.registered) {
                if state.fresh.contains(&r) {
                    // not analysed nested yet
                    wl.enqueue(r, d.post_of(r), true);
                }
            }
            if let Some(t) = state.trace.as_deref_mut()
                && let Some(l) = wl.log.as_mut()
            {
                t.queued_after_visit(std::mem::take(l));
            }
        }
        // the worklist is empty: confirm the decorator sites that are still unresolved
        let new: Vec<_> = state
            .pending_decos
            .iter()
            .flat_map(|(&n, sites)| sites.iter().map(move |&s| (n, s)))
            .filter(|d| !state.unknown_decos.contains(d))
            .collect();
        if new.is_empty() {
            break;
        }
        let nodes: FxHashSet<NodeId> = new.iter().map(|&(n, _)| n).collect();
        wl.cur_rank = None;
        if let Some(d) = state.deps.as_deref() {
            for &m in &state.order {
                if nodes.contains(&m) {
                    wl.enqueue(m, d.post_of(m), false);
                }
            }
        }
        trace_phase(state, PhaseKind::Decorators, &mut wl.log, new.len());
        state.unknown_decos.extend(new);
        any_change = true;
    }
    state.deps = None;
    state.dispatch = None;
    state.pending_decos.clear();
    state.flush(true);
    state.changed = any_change;
}

#[cfg(test)]
mod tests;
