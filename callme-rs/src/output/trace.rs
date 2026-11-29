//! The visit-by-visit trace of both solvers on one program, as `python -m visualize --rust`
//! draws it.
//!
//! This is the port of `trace_program` and `Trace.to_dict` in `visualize/trace.py`. Python
//! records its trace by wrapping the solver functions. Here the solvers record it themselves in
//! `State.trace` (see `analysis::trace`), and this module numbers the nodes and state parts of
//! both runs in shared tables and writes the JSON. The layout is that of visualize/README.md
//! ("Trace format"), with `"implementation": "rust"`.

use std::time::Instant;

use rustc_hash::{FxHashMap, FxHashSet};

use crate::analysis::compare::{NodeKey, TokKey, node_key, tok_key};
use crate::analysis::deps::DepKey;
use crate::analysis::trace::SolveTrace;
use crate::analysis::{SolveOptions, Solver, State, init_state, solve};
use crate::error::Result;
use crate::frontend::Program;
use crate::model::{ClassId, FuncId, IdTable, NodeId, Style, Values};
use crate::obj;
use crate::syntax::Name;

use super::callgraph::node_label;
use super::json::Json;

/// The solvers in the order they are traced; the first one numbers the nodes.
pub const SOLVERS: [Solver; 2] = [Solver::Rounds, Solver::Worklist];

/// Return the name of `solver` in the trace format: "rounds" or "worklist".
pub fn solver_name(solver: Solver) -> &'static str {
    match solver {
        Solver::Rounds => "rounds",
        Solver::Worklist => "worklist",
    }
}

/// One solver's traced run.
///
/// ```text
/// seconds  wall time of the same `solve` without tracing, or None if it was not measured
/// ```
#[allow(missing_docs)]
pub struct TracedRun {
    pub solver: Solver,
    pub state: State,
    pub trace: SolveTrace,
    pub seconds: Option<f64>,
}

/// Run `solve` on `prog` with `opts`, but with `solver`, recording every node visit.
///
/// The state it returns is the one an untraced `solve` returns: tracing does not change what
/// the solvers do.
pub fn record(prog: &Program, solver: Solver, opts: &SolveOptions) -> Result<TracedRun> {
    let opts = SolveOptions { solver, ..opts.clone() };
    let mut state = init_state(prog, None, &opts)?;
    state.trace = Some(Box::default());
    let mut state = solve(prog, Some(state), &opts, None)?;
    let trace = state.trace.take().map(|t| *t).unwrap_or_default();
    Ok(TracedRun { solver, state, trace, seconds: None })
}

/// What a key of the state names, independent of any `Values` table.
#[derive(Clone, PartialEq, Eq, Hash)]
enum Target {
    /// a node, by its index in `Tables.nodes`
    Node(usize),
    /// a variable in a node's environment, by the node's index in `Tables.nodes`
    NodeVar(usize, Name),
    /// a function
    Func(FuncId),
    /// a variable of a function
    FuncVar(FuncId, Name),
    /// a class
    Class(ClassId),
    /// an attribute of a class
    ClassAttr(ClassId, Name),
    /// a token
    Tok(TokKey),
    /// an attribute of an instance token
    TokAttr(TokKey, Name),
    /// nothing (global builtin container bases flag)
    None,
}

/// The handles of one run's state that are already numbered in the shared tables.
struct RunIx<'s> {
    /// the table the run's handles belong to
    values: &'s Values,
    /// index in `Tables.nodes` per node
    nodes: FxHashMap<NodeId, usize>,
    /// index in `Tables.keys` per key
    keys: FxHashMap<DepKey, usize>,
}

/// The nodes and state parts that the traces refer to by index, shared by both runs.
///
/// Nodes are numbered in the order the runs first meet them, so the round solver, which goes
/// first, numbers them in its discovery order. Labels are made in the style of the tables.
struct Tables<'p> {
    /// the program both runs analysed
    prog: &'p Program,
    /// id style of every name
    style: Style,
    /// label (repeats not yet numbered) and function of each node
    nodes: Vec<(String, String)>,
    /// index per node
    node_ix: FxHashMap<NodeKey, usize>,
    /// kind, target and label of each key (the label is unused for a node, which has its own)
    keys: Vec<(&'static str, Target, String)>,
    /// index per key
    key_ix: FxHashMap<(&'static str, Target), usize>,
}

impl<'p> Tables<'p> {
    /// Create empty tables for `prog`, with names in `style`.
    fn new(prog: &'p Program, style: Style) -> Tables<'p> {
        Tables {
            prog,
            style,
            nodes: Vec::new(),
            node_ix: FxHashMap::default(),
            keys: Vec::new(),
            key_ix: FxHashMap::default(),
        }
    }

    /// Return the id of function `f`.
    fn func(&self, f: FuncId) -> String {
        self.prog.func_sym(f).render(self.style).to_owned()
    }

    /// Return the index of node `n` of run `r`, numbering it if it is new.
    fn node(&mut self, r: &mut RunIx<'_>, n: NodeId) -> usize {
        if let Some(&ix) = r.nodes.get(&n) {
            return ix;
        }
        let key = node_key(r.values, n);
        let ix = match self.node_ix.get(&key) {
            Some(&ix) => ix,
            None => {
                let ix = self.nodes.len();
                let label = node_label(r.values, self.prog, n, self.style);
                self.nodes.push((label, self.func(r.values.node_func(n))));
                self.node_ix.insert(key, ix);
                ix
            }
        };
        r.nodes.insert(n, ix);
        ix
    }

    /// Return the indices of nodes `ns` of run `r`, as JSON.
    fn node_list(&mut self, r: &mut RunIx<'_>, ns: &[NodeId]) -> Json {
        Json::List(ns.iter().map(|&n| self.node(r, n).into()).collect())
    }

    /// Return the index of key `k` of run `r`, numbering it if it is new.
    fn key(&mut self, r: &mut RunIx<'_>, k: DepKey) -> usize {
        if let Some(&ix) = r.keys.get(&k) {
            return ix;
        }
        let (target, label) = match k {
            DepKey::Ret(n) | DepKey::Env(n) | DepKey::Entry(n) | DepKey::Writes(n) => {
                (Target::Node(self.node(r, n)), String::new())
            }
            DepKey::EnvVar(n, name) => (Target::NodeVar(self.node(r, n), name), String::new()),
            DepKey::Contexts(f) | DepKey::Extern(f) => (Target::Func(f), self.func(f)),
            DepKey::FuncEnv(f, name) | DepKey::ExternVar(f, name) => {
                (Target::FuncVar(f, name), format!("{}.{name}", self.func(f)))
            }
            DepKey::Class(c) | DepKey::Hierarchy(c) => {
                (Target::Class(c), self.prog.class_sym(c).render(self.style).to_owned())
            }
            DepKey::ClassAttr(c, name) => (
                Target::ClassAttr(c, name),
                format!("{}.{name}", self.prog.class_sym(c).render(self.style)),
            ),
            DepKey::Inst(t) | DepKey::Heap(t) | DepKey::Defaults(t) => {
                (Target::Tok(tok_key(r.values, t)), r.values.label(self.prog, t, self.style))
            }
            DepKey::InstAttr(t, name) => (
                Target::TokAttr(tok_key(r.values, t), name),
                format!("{}.{name}", r.values.label(self.prog, t, self.style)),
            ),
            DepKey::BuiltinBases => (Target::None, String::new()),
        };
        let id = (k.kind(), target);
        let ix = match self.key_ix.get(&id) {
            Some(&ix) => ix,
            None => {
                let ix = self.keys.len();
                self.keys.push((id.0, id.1.clone(), label));
                self.key_ix.insert(id, ix);
                ix
            }
        };
        r.keys.insert(k, ix);
        ix
    }

    /// Return the JSON form of one solver's trace, numbering its nodes and keys.
    fn run_dict(&mut self, run: &TracedRun) -> Json {
        let s = &run.state;
        let mut r = RunIx { values: &s.values, nodes: FxHashMap::default(), keys: FxHashMap::default() };
        let roots = self.node_list(&mut r, run.trace.roots.as_deref().unwrap_or_default());
        let visits: Vec<Json> = run
            .trace
            .visits
            .iter()
            .map(|v| {
                let node = self.node(&mut r, v.node);
                let grew: Vec<Json> = v.grew.iter().map(|&k| self.key(&mut r, k).into()).collect();
                Json::List(vec![
                    node.into(),
                    v.phase.into(),
                    usize::from(v.changed).into(),
                    Json::List(grew),
                    self.node_list(&mut r, &v.new),
                    v.edges.into(),
                    self.node_list(&mut r, &v.queued),
                    v.depth.into(),
                ])
            })
            .collect();
        let phases: Vec<Json> = run
            .trace
            .phases
            .iter()
            .map(|p| {
                obj! {
                    "kind" => p.kind.as_str(),
                    "run" => p.run,
                    "start" => p.start,
                    "queued" => self.node_list(&mut r, &p.queued),
                    "decos" => p.decos,
                }
            })
            .collect();
        obj! {
            "name" => solver_name(run.solver),
            "seconds" => run.seconds,
            "roots" => roots,
            "visits" => Json::List(visits),
            "phases" => Json::List(phases),
            "final" => obj! {
                "nodes" => s.order.len(),
                "edges" => s.edges.len(),
                "function_edges" => func_edges(s).len(),
            },
        }
    }

    /// Return the `[label, function]` row of every node, with repeated labels numbered.
    fn node_rows(&self) -> (Vec<String>, Json) {
        let labels = unique(self.nodes.iter().map(|(l, _)| l.clone()));
        let rows =
            labels.iter().zip(&self.nodes).map(|(l, (_, f))| Json::List(vec![l.as_str().into(), f.as_str().into()]));
        let rows = Json::List(rows.collect());
        (labels, rows)
    }

    /// Return the `[kind, label, node]` row of every key; node is -1 unless the key is a node's.
    ///
    /// labels  the unique labels of the nodes
    fn key_rows(&self, labels: &[String]) -> Json {
        let rows = self.keys.iter().map(|(kind, target, label)| match target {
            Target::Node(ix) => Json::List(vec![(*kind).into(), labels[*ix].as_str().into(), Json::from(*ix)]),
            Target::NodeVar(ix, name) => {
                let s = format!("{}.{name}", labels[*ix]);
                Json::List(vec![(*kind).into(), s.into(), Json::from(*ix)])
            }
            _ => Json::List(vec![(*kind).into(), label.as_str().into(), Json::Int(-1)]),
        });
        Json::List(rows.collect())
    }
}

/// Return `labels` with repeated ones numbered `#1`, `#2`, ... (the first stays as it is).
fn unique(labels: impl Iterator<Item = String>) -> Vec<String> {
    let mut seen: FxHashMap<String, usize> = FxHashMap::default();
    labels
        .map(|s| {
            let k = seen.entry(s.clone()).and_modify(|k| *k += 1).or_insert(0);
            if *k == 0 { s } else { format!("{s}#{k}") }
        })
        .collect()
}

/// Return the call edges of `s` with contexts merged.
fn func_edges(s: &State) -> FxHashSet<(FuncId, FuncId)> {
    s.edges.iter().map(|e| (s.values.node_func(e.caller), s.values.node_func(e.callee))).collect()
}

/// Return the contexts of each function of `s`, in table-independent form.
fn contexts(s: &State) -> FxHashMap<FuncId, FxHashSet<NodeKey>> {
    s.by_func.iter().map(|(f, ns)| (f, ns.iter().map(|&n| node_key(&s.values, n)).collect())).collect()
}

/// Trace both solvers on `prog` with the same options; return the trace as JSON.
///
/// The round solver is recorded first, so nodes are numbered in its discovery order. With
/// `timing`, each solver also runs once without tracing, to measure its wall time. Names are
/// short ids, or module-qualified ones when the program has more than one module.
///
/// ```text
/// title  what was analysed, shown as the page heading
/// opts   the options of both runs; `opts.solver` is ignored
/// ```
pub fn trace_program(prog: &Program, title: &str, opts: &SolveOptions, timing: bool) -> Result<Json> {
    let mut runs = SOLVERS.iter().map(|&s| record(prog, s, opts)).collect::<Result<Vec<_>>>()?;
    if timing {
        for r in &mut runs {
            let started = Instant::now();
            solve(prog, None, &SolveOptions { solver: r.solver, ..opts.clone() }, None)?;
            r.seconds = Some(started.elapsed().as_secs_f64());
        }
    }
    let style = if prog.modules.len() > 1 { Style::Module } else { Style::Short };
    let mut t = Tables::new(prog, style);
    let solvers: Vec<Json> = runs.iter().map(|r| t.run_dict(r)).collect();
    let (labels, nodes) = t.node_rows();
    let (a, b) = (&runs[0].state, &runs[1].state);
    let (ca, cb) = (contexts(a), contexts(b));
    let mut differ: Vec<String> =
        ca.keys().chain(cb.keys()).filter(|f| ca.get(f) != cb.get(f)).map(|&f| t.func(f)).collect();
    differ.sort();
    differ.dedup();
    Ok(obj! {
        "title" => title,
        "implementation" => "rust",
        "options" => obj! {
            "include_unreachable" => opts.include_unreachable,
            "max_contexts" => a.max_ctx,
            "flow_sensitive" => a.flow,
        },
        "nodes" => nodes,
        "keys" => t.key_rows(&labels),
        "solvers" => Json::List(solvers),
        "compare" => obj! {
            "same" => a.same_result(b),
            "function_edges" => func_edges(a) == func_edges(b),
            "contexts_differ" => Json::List(differ.into_iter().map(Json::from).collect()),
        },
    })
}

#[cfg(test)]
mod tests {
    use super::{SOLVERS, record, trace_program};
    use crate::analysis::trace::PhaseKind;
    use crate::analysis::{SolveOptions, solve};
    use crate::frontend::build_program;
    use crate::output::json::Json;

    /// Programs that exercise the heap, classes, closures and an unresolved decorator.
    const SOURCES: [&str; 3] = [
        "def leaf():\n    return 1\ndef mid(f):\n    return f()\nclass C:\n    def m(self):\n        return mid(leaf)\nmid(lambda: leaf())\nC().m()\n",
        "xs = []\ndef add(f):\n    xs.append(f)\ndef g(): pass\nadd(g)\nfor f in xs:\n    f()\n",
        "import nowhere\ndef g(): pass\n@nowhere.deco\ndef f():\n    g()\nf()\n",
    ];

    #[test]
    fn a_traced_solve_reaches_the_untraced_state() {
        for (i, src) in SOURCES.iter().enumerate() {
            let prog = build_program(src, "t.py").unwrap();
            for opts in [
                SolveOptions::default(),
                SolveOptions { flow_sensitive: Some(false), include_unreachable: true, ..SolveOptions::default() },
            ] {
                for solver in SOLVERS {
                    let run = record(&prog, solver, &opts).unwrap();
                    let plain = solve(&prog, None, &SolveOptions { solver, ..opts.clone() }, None).unwrap();
                    assert!(run.state.same_result(&plain), "source {i}, {solver:?}");
                    assert!(run.state.trace.is_none());
                    let t = &run.trace;
                    assert!(!t.phases.is_empty() && t.phases[0].start == 0);
                    assert!(t.visits.iter().all(|v| v.phase < t.phases.len()));
                    assert!(t.visits.iter().all(|v| v.changed == (!v.grew.is_empty() || v.edges > 0)));
                    if solver == crate::analysis::Solver::Worklist {
                        assert_eq!(t.run, 1);
                    }
                }
            }
        }
    }

    #[test]
    fn an_unresolved_decorator_gets_its_own_phase() {
        let prog = build_program(SOURCES[2], "t.py").unwrap();
        let doc = trace_program(&prog, "t", &SolveOptions::default(), false).unwrap();
        let solvers = doc.get("solvers").unwrap().items();
        let decos = |run: &Json, kind: &str| -> Vec<i64> {
            run.get("phases")
                .unwrap()
                .items()
                .iter()
                .filter(|p| p.get("kind").and_then(Json::as_str) == Some(kind))
                .map(|p| p.get("decos").and_then(Json::as_int).unwrap())
                .collect()
        };
        assert_eq!(decos(&solvers[0], "round").iter().sum::<i64>(), 1);
        assert_eq!(decos(&solvers[1], PhaseKind::Decorators.as_str()), vec![1]);
        assert_eq!(doc.get("implementation").and_then(Json::as_str), Some("rust"));
        assert_eq!(doc.get("compare").and_then(|c| c.get("same")).and_then(Json::as_bool), Some(true));
        assert!(solvers.iter().all(|s| s.get("seconds") == Some(&Json::Null)));
    }
}
