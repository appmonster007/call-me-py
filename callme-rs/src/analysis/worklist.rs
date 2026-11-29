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
                    let items: Vec<HeapItem> = wl
                        .next_wave
                        .drain()
                        .map(|Reverse((_, seq, m))| Reverse((d.post_of(m), seq, m)))
                        .collect();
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
mod tests {
    use crate::analysis::{SolveOptions, Solver, solve, step};
    use crate::frontend::build_program;

    #[test]
    fn worklist_converges_in_one_pipeline_round() {
        let src = "def f(g):\n    return g()\ndef h():\n    return 1\nf(h)\n";
        let prog = build_program(src, "t.py").unwrap();
        let mut rounds = Vec::new();
        let opts = SolveOptions { solver: Solver::Worklist, max_rounds: 1, ..SolveOptions::default() };
        let wl = solve(&prog, None, &opts, Some(&mut |r, _| rounds.push(r))).unwrap();
        assert_eq!(rounds, vec![0]);
        let mut check = wl.copy();
        step(&prog, &mut check);
        assert!(!check.changed, "worklist missed a dependency");
        let plain = solve(&prog, None, &SolveOptions::default(), None).unwrap();
        assert!(wl.same_result(&plain));
    }

    #[test]
    fn flow_worklist_does_not_self_requeue_on_own_env() {
        use crate::analysis::init_state;
        use crate::analysis::trace::SolveTrace;
        let src = "def f(x):\n    y = x\n    return y\ndef g(): pass\nf(g)\n";
        let prog = build_program(src, "t.py").unwrap();
        let opts = SolveOptions { solver: Solver::Worklist, ..SolveOptions::default() };
        let mut st = init_state(&prog, None, &opts).unwrap();
        let mut tr = SolveTrace::default();
        tr.begin_run(&st.order);
        st.trace = Some(Box::new(tr));
        super::solve_worklist(&prog, &mut st);
        let visits = st.trace.as_ref().unwrap().visits.len();
        assert_eq!(visits, st.order.len(), "each node should be visited once in flow mode");
        let mut check = st.copy();
        step(&prog, &mut check);
        assert!(!check.changed, "worklist missed a dependency");
    }

    #[test]
    fn worklist_resumes_rounds_state_with_cached_deref() {
        let src = "\
def f(): pass
def sink(a=None): pass

other = []
other.append(f)

Base = None
class C(Base):
    pass

def use(x, s):
    s(**x)

c = C()
use([c], sink)

def dead():
    global Base
    Base = list
    c.append(f)
";
        let prog = build_program(src, "t.py").unwrap();
        let fi = SolveOptions { flow_sensitive: Some(false), ..SolveOptions::default() };
        let s1 = solve(&prog, None, &fi, None).unwrap();
        let expected = solve(
            &prog,
            Some(s1.copy()),
            &SolveOptions { include_unreachable: true, flow_sensitive: Some(false), ..SolveOptions::default() },
            None,
        )
        .unwrap();
        let resume = SolveOptions {
            include_unreachable: true,
            solver: Solver::Worklist,
            flow_sensitive: Some(false),
            ..SolveOptions::default()
        };
        let s2 = solve(&prog, Some(s1.copy()), &resume, None).unwrap();
        let mut check = s2.copy();
        step(&prog, &mut check);
        assert!(!check.changed, "worklist missed a hierarchy dependency via deref_cache");
        assert!(s2.same_result(&expected));
    }

    #[test]
    fn staged_widening_and_table_growth_matches_rounds() {
        use crate::output::persist::{state_from_json, state_to_json};
        let n = 20;
        let mut lines = vec![
            "def pipe(*fns):".to_owned(),
            "    for fn in fns:".to_owned(),
            "        fn()".to_owned(),
            "class BoxObj: pass".to_owned(),
            "obj = BoxObj()".to_owned(),
            "reg_list = []".to_owned(),
            "reg_dict = {}".to_owned(),
            "G = None".to_owned(),
        ];
        for i in 0..n {
            lines.push(format!("def f{i}(): return f{i}"));
            lines.push(format!("def w{i}():\n    global G\n    G = f{i}"));
        }
        lines.push("def multi_ret(k):".to_owned());
        for i in 0..n {
            lines.push(format!("    if k == {i}: return f{i}"));
        }
        lines.push("def run():".to_owned());
        lines.push("    try:".to_owned());
        lines.push("        x = None".to_owned());
        for i in 0..n {
            lines.push(format!("        x = f{i}"));
            lines.push(format!("        reg_list.append(f{i})"));
            lines.push(format!("        reg_dict[f{i}] = f{i}"));
            lines.push(format!("        obj.cb = f{i}"));
            lines.push(format!("        BoxObj.cb = f{i}"));
            lines.push(format!("        w{i}()"));
            lines.push(format!("        pipe(f{i}, lambda: f{i}())"));
        }
        lines.push("    except Exception:".to_owned());
        lines.push("        x()".to_owned());
        lines.push("    G()".to_owned());
        lines.push("    obj.cb()".to_owned());
        lines.push("    BoxObj.cb()".to_owned());
        lines.push("    for fn in reg_list: fn()".to_owned());
        lines.push("    for k in reg_dict: k()".to_owned());
        lines.push("    reg_dict[0]()".to_owned());
        lines.push("    multi_ret(0)()".to_owned());
        let entries: Vec<String> = (0..n).map(|i| format!("'k{i}': f{i}")).collect();
        lines.push(format!("big_dict = {{{}}}", entries.join(", ")));
        lines.push("big_dict['k0']()".to_owned());
        lines.push("run()".to_owned());
        let src = lines.join("\n") + "\n";
        let prog = build_program(&src, "staged.py").unwrap();
        for flow in [true, false] {
            let wl = solve(
                &prog,
                None,
                &SolveOptions {
                    max_contexts: Some(2),
                    flow_sensitive: Some(flow),
                    solver: Solver::Worklist,
                    ..SolveOptions::default()
                },
                None,
            )
            .unwrap();
            let rd = solve(
                &prog,
                None,
                &SolveOptions { max_contexts: Some(2), flow_sensitive: Some(flow), ..SolveOptions::default() },
                None,
            )
            .unwrap();
            let mut check = wl.copy();
            step(&prog, &mut check);
            assert!(!check.changed);
            let wl_edges: std::collections::BTreeSet<_> = wl
                .edges
                .iter()
                .map(|e| {
                    (
                        prog.func(wl.values.node_func(e.caller)).sym.name(),
                        prog.func(wl.values.node_func(e.callee)).sym.name(),
                    )
                })
                .collect();
            let rd_edges: std::collections::BTreeSet<_> = rd
                .edges
                .iter()
                .map(|e| {
                    (
                        prog.func(rd.values.node_func(e.caller)).sym.name(),
                        prog.func(rd.values.node_func(e.callee)).sym.name(),
                    )
                })
                .collect();
            assert_eq!(wl_edges, rd_edges);
            let doc = state_to_json(&wl, &prog);
            let loaded = state_from_json(&prog, &doc).unwrap();
            assert!(loaded.same_result(&wl));
        }
    }

    #[test]
    fn granular_deps_avoid_unrelated_revisits() {
        use crate::analysis::init_state;
        use crate::analysis::trace::SolveTrace;
        let src = "\
def f1(): pass
def f2(): pass

class A:
    def m(self): return f1

class B:
    pass

class Holder:
    def __init__(self):
        self.a = f1
        self.b = f2

h = Holder()
G_A = f1
G_B = f2
DynBase = None

class Unrelated(DynBase):
    pass

def read_inst_b():
    return h.b()

def read_cls_b():
    return A.m

def read_global_b():
    return G_B()

def read_mro_a():
    return A().m()()

read_inst_b()
read_cls_b()
read_global_b()
read_mro_a()

def mutate():
    global G_A, DynBase
    h.a = f2
    A.other = f2
    G_A = f2
    DynBase = B

mutate()
";
        let prog = build_program(src, "granular.py").unwrap();
        let opts = SolveOptions { solver: Solver::Worklist, ..SolveOptions::default() };
        let mut st = init_state(&prog, None, &opts).unwrap();
        let mut tr = SolveTrace::default();
        tr.begin_run(&st.order);
        st.trace = Some(Box::new(tr));
        super::solve_worklist(&prog, &mut st);
        let visits = st.trace.take().unwrap().visits;
        let mut by_func: std::collections::BTreeMap<&str, usize> = std::collections::BTreeMap::new();
        for v in &visits {
            let name = prog.func(st.values.node_func(v.node)).sym.name();
            *by_func.entry(name).or_insert(0) += 1;
        }
        for name in ["read_inst_b", "read_cls_b", "read_global_b", "read_mro_a"] {
            assert_eq!(by_func.get(name).copied(), Some(1), "{name} was spuriously revisited: {by_func:?}");
        }
        let mut check = st.copy();
        step(&prog, &mut check);
        assert!(!check.changed, "worklist missed a dependency");
        let plain = solve(&prog, None, &SolveOptions::default(), None).unwrap();
        assert!(st.same_result(&plain));
    }

    #[test]
    fn granular_deps_sound_on_wildcards_and_dynamic_container_bases() {
        let src = "\
def f1(): pass
def f2(): pass
def f3(): pass

class AlreadyList(list):
    pass

class Mid:
    pass

class Sub(Mid):
    pass

Base = None
class LateBase(Base):
    pass

class Target:
    pass

t = Target()
sub = Sub()

def read_all(obj):
    match obj:
        case Target():
            pass
    object.__setattr__(obj, 'x', f2)

def use_sub(xs):
    for x in xs:
        x()

read_all(t)
use_sub(sub)

def dead():
    global Base
    Base = list
    Target.p = property(f1, f3)
    t.late = f1
    sub.append(f2)
";
        let prog = build_program(src, "wildcard.py").unwrap();
        for flow in [true, false] {
            let wl = solve(
                &prog,
                None,
                &SolveOptions {
                    include_unreachable: true,
                    flow_sensitive: Some(flow),
                    solver: Solver::Worklist,
                    ..SolveOptions::default()
                },
                None,
            )
            .unwrap();
            let rd = solve(
                &prog,
                None,
                &SolveOptions { include_unreachable: true, flow_sensitive: Some(flow), ..SolveOptions::default() },
                None,
            )
            .unwrap();
            let mut check = wl.copy();
            step(&prog, &mut check);
            assert!(!check.changed);
            let wl_edges: std::collections::BTreeSet<_> = wl
                .edges
                .iter()
                .map(|e| {
                    (
                        prog.func(wl.values.node_func(e.caller)).sym.name(),
                        prog.func(wl.values.node_func(e.callee)).sym.name(),
                    )
                })
                .collect();
            let rd_edges: std::collections::BTreeSet<_> = rd
                .edges
                .iter()
                .map(|e| {
                    (
                        prog.func(rd.values.node_func(e.caller)).sym.name(),
                        prog.func(rd.values.node_func(e.callee)).sym.name(),
                    )
                })
                .collect();
            assert_eq!(wl_edges, rd_edges);
        }
    }

    #[test]
    fn wto_priority_converges_nested_scc_and_chain() {
        let mut lines = vec![
            "def f0(): pass".to_owned(),
            "def f1(): pass".to_owned(),
            "def f2(): pass".to_owned(),
            "x = f0".to_owned(),
            "y = None".to_owned(),
            "def s0(k):".to_owned(),
            "    global y".to_owned(),
            "    y = x".to_owned(),
            "    return s1(k) if k else y".to_owned(),
            "def s1(k):".to_owned(),
            "    r = s0(0)".to_owned(),
            "    return f1 if k else (r or f2)".to_owned(),
        ];
        for i in 0..15 {
            if i == 0 {
                lines.push("def ch0(): return s0(1)".to_owned());
            } else {
                lines.push(format!("def ch{i}(): return ch{}()", i - 1));
            }
        }
        lines.push("res = ch14()".to_owned());
        lines.push("res()".to_owned());
        let src = lines.join("\n") + "\n";
        let prog = build_program(&src, "wto.py").unwrap();
        let wl = solve(
            &prog,
            None,
            &SolveOptions { max_contexts: Some(1), solver: Solver::Worklist, ..SolveOptions::default() },
            None,
        )
        .unwrap();
        let rd = solve(&prog, None, &SolveOptions { max_contexts: Some(1), ..SolveOptions::default() }, None).unwrap();
        let mut check = wl.copy();
        step(&prog, &mut check);
        assert!(!check.changed);
        let wl_edges: std::collections::BTreeSet<_> = wl
            .edges
            .iter()
            .map(|e| {
                (
                    prog.func(wl.values.node_func(e.caller)).sym.name(),
                    prog.func(wl.values.node_func(e.callee)).sym.name(),
                )
            })
            .collect();
        let rd_edges: std::collections::BTreeSet<_> = rd
            .edges
            .iter()
            .map(|e| {
                (
                    prog.func(rd.values.node_func(e.caller)).sym.name(),
                    prog.func(rd.values.node_func(e.callee)).sym.name(),
                )
            })
            .collect();
        assert_eq!(wl_edges, rd_edges);
    }

    #[test]
    fn need_value_elision_skips_ret_revisits_and_preserves_side_effects() {
        use super::super::solver::init_state;
        use super::super::trace::SolveTrace;

        let src = r#"
def f1(): pass
def f2(): pass
def f3(): pass
def f4(): pass

G = f1
SIDE = None
D = {}

def producer():
    global SIDE
    SIDE = f3
    return G

class C:
    def __init__(self, x):
        self.x = x
        return G

def bare_caller():
    producer()
    if producer():
        pass
    C(f4)
    D.setdefault("k", f4)

bare_caller()
SIDE()

def grow_g():
    global G
    G = f2

grow_g()
D["k"]()
"#;
        let prog = build_program(src, "discard.py").unwrap();
        let opts = SolveOptions { solver: Solver::Worklist, ..SolveOptions::default() };
        let mut wl = init_state(&prog, None, &opts).unwrap();
        let mut tr = SolveTrace::default();
        tr.begin_run(&wl.order);
        wl.trace = Some(Box::new(tr));
        super::solve_worklist(&prog, &mut wl);
        let visits = wl.trace.take().unwrap().visits;
        let rd = solve(&prog, None, &SolveOptions::default(), None).unwrap();
        let mut check = wl.copy();
        step(&prog, &mut check);
        assert!(!check.changed);
        assert!(wl.same_result(&rd));
        let prod_visits =
            visits.iter().filter(|v| prog.func(wl.values.node_func(v.node)).sym.name() == "producer").count();
        assert!(prod_visits >= 2, "producer should revisit when G grows (got {prod_visits})");
        let bare_visits =
            visits.iter().filter(|v| prog.func(wl.values.node_func(v.node)).sym.name() == "bare_caller").count();
        assert_eq!(bare_visits, 1, "bare_caller should not be revisited when only callee return values grow");
        let edges: std::collections::BTreeSet<_> = wl
            .edges
            .iter()
            .map(|e| {
                (
                    prog.func(wl.values.node_func(e.caller)).sym.name(),
                    prog.func(wl.values.node_func(e.callee)).sym.name(),
                )
            })
            .collect();
        for pair in [("bare_caller", "producer"), ("bare_caller", "__init__"), ("<module>", "f3"), ("<module>", "f4")]
        {
            assert!(edges.contains(&pair), "missing edge {pair:?}");
        }
    }

    #[test]
    fn bind_args_fast_path_matches_rounds() {
        let src = r#"
def f1(): pass
def f2(): pass
def f3(): pass

def p0(): return f1()
def p1(z): return z()
def p2(z, a): return z(), a()
def p3(z, m, a): return z(), m(), a()
def pv(z, a, *m):
    for g in m:
        g()
    return z(), a()
def pdef(z, a=f1): return z(), a()
def pkw(z, *, k=f3): return z(), k()

p0()
p1(f1)
p2(f1, f2)
p3(f1, f2, f3)
pv(f1, f2, f3)
pv(f1, f2, f1, f3)
pv(f1, f2)
pdef(f2, f3)
pkw(f1)
"#;
        let prog = build_program(src, "fast_bind.py").unwrap();
        let wl =
            solve(&prog, None, &SolveOptions { solver: Solver::Worklist, ..SolveOptions::default() }, None).unwrap();
        let rd = solve(&prog, None, &SolveOptions::default(), None).unwrap();
        assert!(wl.same_result(&rd));
        let edges: std::collections::BTreeSet<_> = wl
            .edges
            .iter()
            .map(|e| {
                (
                    prog.func(wl.values.node_func(e.caller)).sym.name(),
                    prog.func(wl.values.node_func(e.callee)).sym.name(),
                )
            })
            .collect();
        for pair in [
            ("p0", "f1"),
            ("p1", "f1"),
            ("p2", "f1"),
            ("p2", "f2"),
            ("p3", "f1"),
            ("p3", "f2"),
            ("p3", "f3"),
            ("pv", "f1"),
            ("pv", "f2"),
            ("pv", "f3"),
            ("pdef", "f2"),
            ("pdef", "f3"),
            ("pkw", "f1"),
            ("pkw", "f3"),
        ] {
            assert!(edges.contains(&pair), "missing edge {pair:?}");
        }
        assert!(!edges.contains(&("pdef", "f1")));
    }

    #[test]
    fn semi_naive_dispatch_delta_invalidation_writes_and_kills() {
        let src = r#"
from functools import partial

def r1(): pass
def r2(): pass
def r3(): pass
def r4(): pass
def r5(): pass
def r6(): pass

G_RET = r1
G_WR = None
G_DEF = r1

def late_ret(x):
    return G_RET

def late_write(x):
    global G_WR
    G_WR = r2
    return x

def make_defaulted():
    def with_default(x, cb=G_DEF):
        cb()
        return x
    return with_default

class CallableObj:
    pass

class LateInit:
    pass

c_inst = CallableObj()

def late_call(self, x):
    return r3

def late_init(self, x):
    x()

def p_target(a, b):
    a()
    return b

fns = [late_ret, late_write, make_defaulted(), c_inst, LateInit, partial(p_target, r4)]

def dispatch_all(arg):
    out = None
    for f in fns:
        out = f(arg)
    return out

def kill_test(flag):
    x = r1
    if flag:
        def k():
            nonlocal x
            x = r2
    else:
        def k():
            nonlocal x
            x = r3
    k()
    x()

res = dispatch_all(r5)
res()
kill_test(True)

def mutate():
    global G_RET, G_DEF
    G_RET = r6
    G_DEF = r6
    make_defaulted()
    CallableObj.__call__ = late_call
    LateInit.__init__ = late_init
    fns.append(lambda x: r6)

mutate()
if G_WR:
    G_WR()
"#;
        let prog = build_program(src, "semi_naive.py").unwrap();
        for flow in [true, false] {
            let wl = solve(
                &prog,
                None,
                &SolveOptions { solver: Solver::Worklist, flow_sensitive: Some(flow), ..SolveOptions::default() },
                None,
            )
            .unwrap();
            let rd = solve(
                &prog,
                None,
                &SolveOptions { solver: Solver::Rounds, flow_sensitive: Some(flow), ..SolveOptions::default() },
                None,
            )
            .unwrap();
            assert!(wl.dispatch.is_none() && rd.dispatch.is_none());
            let mut wl_chk = wl.copy();
            step(&prog, &mut wl_chk);
            assert!(!wl_chk.changed);
            let mut rd_chk = rd.copy();
            step(&prog, &mut rd_chk);
            assert!(!rd_chk.changed);
            assert!(wl.same_result(&rd));
            let edges: std::collections::BTreeSet<_> = wl
                .edges
                .iter()
                .map(|e| {
                    (
                        prog.func(wl.values.node_func(e.caller)).sym.name(),
                        prog.func(wl.values.node_func(e.callee)).sym.name(),
                    )
                })
                .collect();
            for pair in [
                ("dispatch_all", "late_ret"),
                ("dispatch_all", "late_write"),
                ("dispatch_all", "with_default"),
                ("dispatch_all", "late_call"),
                ("dispatch_all", "late_init"),
                ("dispatch_all", "p_target"),
                ("p_target", "r4"),
                ("with_default", "r1"),
                ("with_default", "r6"),
                ("late_init", "r5"),
                ("<module>", "r1"),
                ("<module>", "r2"),
                ("<module>", "r3"),
                ("<module>", "r5"),
                ("<module>", "r6"),
            ] {
                assert!(edges.contains(&pair), "missing edge {pair:?} (flow={flow})");
            }
            if flow {
                assert!(!edges.contains(&("kill_test", "r1")));
                assert!(edges.contains(&("kill_test", "r2")));
                assert!(edges.contains(&("kill_test", "r3")));
            }
        }
    }

    #[test]
    fn sparse_statement_incremental_re_eval_corner_cases() {
        let src = r#"
import nowhere

def s1(): pass
def s2(): pass
def s3(): pass
def s4(): pass
def s5(): pass
def s6(): pass
def s7(): pass
def s8(): pass

G_SRC = s1
G_LATE = None
G_EXT = None

def get_src():
    return G_SRC

def weak_writer():
    global G_EXT
    if G_LATE:
        G_EXT = G_LATE

box_a = []
box_b = []

def big_body(arg, cond):
    u1 = s1
    u2 = s2
    x = get_src()
    if cond:
        x = s3
    x()
    y = arg
    del y
    if cond:
        y = s4
    y()
    z = s5
    def killer():
        nonlocal z
        z = s6
    killer()
    z()
    for item in box_a:
        item()
    @nowhere.missing_deco
    def dec_fn():
        s7()
    dec_fn()
    return x

def trigger_changes():
    global G_SRC, G_LATE
    G_SRC = s2
    G_LATE = s8
    weak_writer()
    box_a.append(box_b)
    box_b.append(box_a)
    box_b.append(s8)

def call_many():
    r1 = big_body(s1, True)
    r2 = big_body(s2, False)
    r3 = big_body(s3, True)
    r4 = big_body(s4, False)
    r1()
    r2()
    r3()
    r4()

m_val = s1
def m_kill():
    global m_val
    m_val = s2

def corrupt_m_kill():
    global m_kill
    m_kill = s3

call_many()
m_kill()
m_val()
trigger_changes()
corrupt_m_kill()
m_kill()
"#;
        let prog = build_program(src, "sparse_corners.py").unwrap();
        for max_ctx in [2, 16] {
            let wl = solve(
                &prog,
                None,
                &SolveOptions { solver: Solver::Worklist, max_contexts: Some(max_ctx), ..SolveOptions::default() },
                None,
            )
            .unwrap();
            let rd = solve(
                &prog,
                None,
                &SolveOptions { solver: Solver::Rounds, max_contexts: Some(max_ctx), ..SolveOptions::default() },
                None,
            )
            .unwrap();
            assert!(wl.deps.is_none() && wl.pending_decos.is_empty());
            let mut wl_chk = wl.copy();
            step(&prog, &mut wl_chk);
            assert!(!wl_chk.changed, "sparse replay missed a dependency (max_ctx={max_ctx})");
            assert!(wl.same_result(&rd));
            let edges: std::collections::BTreeSet<_> = wl
                .edges
                .iter()
                .map(|e| {
                    (
                        prog.func(wl.values.node_func(e.caller)).sym.name(),
                        prog.func(wl.values.node_func(e.callee)).sym.name(),
                    )
                })
                .collect();
            for pair in [
                ("big_body", "get_src"),
                ("big_body", "s1"),
                ("big_body", "s2"),
                ("big_body", "s3"),
                ("big_body", "s4"),
                ("big_body", "s6"),
                ("big_body", "dec_fn"),
                ("big_body", "s8"),
                ("dec_fn", "s7"),
                ("<module>", "s1"),
                ("<module>", "s2"),
                ("<module>", "s3"),
            ] {
                assert!(edges.contains(&pair), "missing edge {pair:?} (max_ctx={max_ctx})");
            }
            if max_ctx == 16 {
                assert!(!edges.contains(&("big_body", "s5")));
            } else {
                assert!(edges.contains(&("big_body", "s5")));
            }
        }
    }
}
