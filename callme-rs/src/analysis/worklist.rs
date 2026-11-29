//! Worklist solver: re-analyse only the nodes whose inputs changed.
//!
//! The round solver (`solver::step`) analyses every node in every round, so a program whose
//! graph settled long ago still pays for all its nodes each time one value grows. This solver
//! keeps a queue instead. While a node is analysed, the `State` records which parts of the
//! state it reads (`DepKey`: return values, summaries, class and instance attributes, the
//! heap, ...). When a join grows one of those parts, the nodes that read it are queued again,
//! and newly registered nodes are queued too, unless `solver::visit_at` already analysed them
//! nested (their reads are recorded like any other's).
//!
//! When the queue is empty, the decorator sites that are still unresolved are confirmed as the
//! identity (as `solver::step` does after a quiet round), which queues their nodes. Solving
//! stops once the queue is empty with no new unresolved decorator sites.
//!
//! Results equal the round solver's whenever no function runs out of contexts: the visiting
//! order only matters for which contexts are created before a function's budget is used up.
//!
//! When `state.trace` is set, the solver also records its phases there (`trace::PhaseKind`:
//! draining the queue, confirming decorators) and the nodes that each visit or phase queued.

use std::collections::VecDeque;

use rustc_hash::FxHashSet;

use crate::frontend::Program;
use crate::model::NodeId;

use super::solver::visit;
use super::state::{Deps, State};
use super::trace::PhaseKind;

/// Queue `n` unless it is queued already, and add it to `log` if it was queued.
///
/// log  the nodes queued since the trace last took them; None when not tracing
fn enqueue(queue: &mut VecDeque<NodeId>, queued: &mut FxHashSet<NodeId>, log: &mut Option<Vec<NodeId>>, n: NodeId) {
    if queued.insert(n) {
        queue.push_back(n);
        if let Some(l) = log.as_mut() {
            l.push(n);
        }
    }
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
    state.deps = Some(Box::<Deps>::default());
    state.pending_decos.clear();
    let mut queue: VecDeque<NodeId> = VecDeque::new();
    let mut queued: FxHashSet<NodeId> = FxHashSet::default();
    let mut log: Option<Vec<NodeId>> = state.trace.is_some().then(Vec::new);
    for &n in &state.order {
        enqueue(&mut queue, &mut queued, &mut log, n);
    }
    trace_phase(state, PhaseKind::Queue, &mut log, 0);
    loop {
        while let Some(n) = queue.pop_front() {
            queued.remove(&n);
            // only the decorator sites of the node's latest run are pending
            state.pending_decos.remove(&n);
            state.changed = false;
            let grew = visit(prog, state, n);
            any_change |= grew || state.changed;
            let Some(d) = state.deps.as_deref_mut() else {
                break;
            };
            for r in d.stale.drain() {
                enqueue(&mut queue, &mut queued, &mut log, r);
            }
            for r in std::mem::take(&mut d.registered) {
                if state.fresh.contains(&r) {
                    // not analysed nested yet
                    enqueue(&mut queue, &mut queued, &mut log, r);
                }
            }
            if let Some(t) = state.trace.as_deref_mut()
                && let Some(l) = log.as_mut()
            {
                t.queued_after_visit(std::mem::take(l));
            }
        }
        // the queue is empty: confirm the decorator sites that are still unresolved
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
        for &m in &state.order {
            if nodes.contains(&m) {
                enqueue(&mut queue, &mut queued, &mut log, m);
            }
        }
        trace_phase(state, PhaseKind::Decorators, &mut log, new.len());
        state.unknown_decos.extend(new);
        any_change = true;
    }
    state.deps = None;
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
}
