//! Call graph: context-sensitive nodes and edges, plus the collapsed function-level view.
//!
//! `build_callgraph` formats the node labels and collects the call sites of large graphs on
//! several threads (`crate::par`); the result does not depend on the number of threads.

use std::collections::BTreeSet;
use std::sync::OnceLock;

use rustc_hash::{FxBuildHasher, FxHashMap, FxHashSet};

use crate::analysis::State;
use crate::frontend::{Program, call_sites};
use crate::model::{Edge, FuncId, IdTable, NodeId, Site, Style, Values};
use crate::par;

use super::icfg::{ICFG, build_icfg};

/// Graphs with fewer nodes than this format their labels on one thread.
const LABEL_PAR_MIN: usize = 512;
/// Number of consecutive nodes a label thread takes at a time.
const LABEL_CHUNK: usize = 64;
/// Graphs with fewer reachable functions than this collect their call sites on one thread.
const SITES_PAR_MIN: usize = 256;
/// Number of consecutive functions a call-site thread takes at a time.
const SITES_CHUNK: usize = 16;

/// Return the printable label of a node, with ids rendered in `style`.
///
/// The label is `f` for a context without function-valued parameters, `f[p={a,b}, q={c}]`
/// listing each parameter's sorted token labels, or `f[*]` for the widened context.
pub fn node_label(values: &Values, ids: &dyn IdTable, node: NodeId, style: Style) -> String {
    let d = values.node_data(node);
    let c = values.ctx_data(d.ctx);
    let f = ids.func_sym(d.func).render(style);
    if c.merged {
        return format!("{f}[*]");
    }
    if c.params.is_empty() {
        return f.to_owned();
    }
    let parts: Vec<String> = c
        .params
        .iter()
        .map(|&(n, toks)| format!("{n}={{{}}}", values.sorted_labels(ids, toks, style).join(",")))
        .collect();
    format!("{f}[{}]", parts.join(", "))
}

/// The result of an analysis: context nodes, call edges and call sites, with labels.
///
/// ```text
/// nodes   analysed (function, context) nodes, in discovery order
/// edges   context call edges, sorted by caller, position and callee
/// sites   every syntactic call site of the reachable functions, followed by the implicit
///         sites that got an edge
/// labels  unique printable label per node; labels that would collide get "#1", "#2", ...
/// state   the solver state the graph was built from, to resume or chain later passes
/// style   id style for names (see `SymId::render`)
/// ```
pub struct CallGraph {
    /// the program
    pub prog: Program,
    /// analysed nodes, in discovery order
    pub nodes: Vec<NodeId>,
    /// context call edges, sorted
    pub edges: Vec<Edge>,
    /// every syntactic call site of reachable functions, then the implicit ones with edges
    pub sites: Vec<Site>,
    /// unique printable label per node
    pub labels: FxHashMap<NodeId, String>,
    /// the solver state this graph was built from
    pub state: State,
    /// id style for names
    pub style: Style,
    /// the ICFG, built on first use
    icfg: OnceLock<ICFG>,
    /// the callee function ids of each site, sorted and deduped by rendered name, built on first use
    targets: OnceLock<FxHashMap<Site, Vec<FuncId>>>,
}

impl CallGraph {
    /// Return the id of function `f` in the graph's id style.
    pub fn name(&self, f: FuncId) -> &str {
        self.prog.func_sym(f).render(self.style)
    }

    /// Return the label of node `n`.
    pub fn label(&self, n: NodeId) -> &str {
        &self.labels[&n]
    }

    /// Return the functions that have at least one analysed node.
    pub fn reachable(&self) -> FxHashSet<FuncId> {
        self.nodes.iter().map(|&n| self.state.values.node_func(n)).collect()
    }

    /// Return whether each function is reachable, by `FuncId` index; see `reachable`.
    pub(crate) fn reachable_mask(&self) -> Vec<bool> {
        reach_mask(&self.state.values, &self.nodes, self.prog.funcs.len())
    }

    /// Return the call edges with contexts merged, as (caller id, callee id) pairs, sorted.
    pub fn function_edges(&self) -> BTreeSet<(String, String)> {
        self.edges
            .iter()
            .map(|e| {
                let c = self.state.values.node_func(e.caller);
                let d = self.state.values.node_func(e.callee);
                (self.name(c).to_owned(), self.name(d).to_owned())
            })
            .collect()
    }

    /// Return the interprocedural CFG of the analysed nodes, built once and then cached.
    ///
    /// Panics if a syntactic call edge has no CFG point, which would mean the CFG builder and
    /// the interpreter disagree.
    pub fn icfg(&self) -> &ICFG {
        self.icfg.get_or_init(|| {
            build_icfg(&self.prog, &self.state.values, &self.nodes, &self.edges)
                .expect("CFG and interpreter agree on call sites")
        })
    }

    /// Return the callees of each site that has an edge, built once and then cached.
    ///
    /// Each site's callees are sorted by `name`, and a callee whose name an earlier one has is
    /// left out.
    fn targets_map(&self) -> &FxHashMap<Site, Vec<FuncId>> {
        self.targets.get_or_init(|| {
            let mut m: FxHashMap<Site, Vec<FuncId>> =
                FxHashMap::with_capacity_and_hasher(self.sites.len(), FxBuildHasher);
            for e in &self.edges {
                let fid = self.state.values.node_func(e.callee);
                m.entry(e.site).or_default().push(fid);
            }
            for ts in m.values_mut() {
                if ts.len() > 1 {
                    ts.sort_unstable_by(|&a, &b| self.name(a).cmp(self.name(b)));
                    ts.dedup_by(|a, b| self.name(*a) == self.name(*b));
                }
            }
            m
        })
    }

    /// Build the map that `targets_ids` reads, so that it can be built on another thread.
    pub(crate) fn warm_targets(&self) {
        let _ = self.targets_map();
    }

    /// Return the callees of `site` sorted by name, without repeated names, if it has an edge.
    pub(crate) fn targets_ids(&self, site: &Site) -> Option<&[FuncId]> {
        self.targets_map().get(site).map(Vec::as_slice)
    }

    /// Return the ids of the functions that the call at `site` may call, sorted.
    pub fn targets(&self, site: &Site) -> BTreeSet<String> {
        self.targets_ids(site).map(|ts| ts.iter().map(|&fid| self.name(fid).to_owned()).collect()).unwrap_or_default()
    }
}

/// Return whether each of `n_funcs` functions is analysed by some node of `nodes`, by
/// `FuncId` index.
fn reach_mask(values: &Values, nodes: &[NodeId], n_funcs: usize) -> Vec<bool> {
    let mut mask = vec![false; n_funcs];
    for &n in nodes {
        mask[values.node_func(n).index()] = true;
    }
    mask
}

/// Return the label of each node of `nodes` in `style`, formatted on several threads for
/// large graphs.
fn labels_of(values: &Values, prog: &Program, nodes: &[NodeId], style: Style) -> Vec<String> {
    par::map(nodes.len(), LABEL_CHUNK, nodes.len() >= LABEL_PAR_MIN, |i| node_label(values, prog, nodes[i], style))
}

/// Return the full-style label of every node in `nodes` or at an end of `edges`, by node index
/// (None for the other indices).
fn full_labels(values: &Values, prog: &Program, nodes: &[NodeId], edges: &[Edge]) -> Vec<Option<String>> {
    let ends = || nodes.iter().copied().chain(edges.iter().flat_map(|e| [e.caller, e.callee]));
    let max_idx = ends().map(|n| n.index() + 1).max().unwrap_or(0);
    let mut seen = vec![false; max_idx];
    let mut todo = Vec::with_capacity(nodes.len());
    for n in ends() {
        if !std::mem::replace(&mut seen[n.index()], true) {
            todo.push(n);
        }
    }
    let mut out = vec![None; max_idx];
    for (n, label) in todo.iter().zip(labels_of(values, prog, &todo, Style::Full)) {
        out[n.index()] = Some(label);
    }
    out
}

/// Sort `edges` by caller, site position and kind, callee and caller label, site text and
/// node ids; `full` holds the full-style label of each node, by node index.
fn sort_edges(prog: &Program, values: &Values, full: &[Option<String>], edges: &mut [Edge]) {
    let mut uids = vec![""; full.len()];
    for e in edges.iter() {
        uids[e.caller.index()] = prog.func_sym(values.node_func(e.caller)).uid();
    }
    let label = |n: NodeId| full[n.index()].as_deref().unwrap_or("");
    let key = |e: &Edge| {
        let s = &e.site;
        let site = (s.line, s.col, s.kind.as_str());
        (uids[e.caller.index()], site, label(e.callee), label(e.caller), s.text.as_str(), e.caller.0, e.callee.0)
    };
    par::sort_by(edges, &|a, b| key(a).cmp(&key(b)));
}

/// Return the call sites of the graph: those of the CFGs of the reachable functions (`reach`,
/// by `FuncId` index), in function order, and then the other sites of `edges`, sorted.
fn graph_sites(prog: &Program, reach: &[bool], edges: &[Edge]) -> Vec<Site> {
    let funcs: Vec<FuncId> = prog.funcs.iter().map(|f| f.id).filter(|f| reach[f.index()]).collect();
    let per_func = par::map(funcs.len(), SITES_CHUNK, funcs.len() >= SITES_PAR_MIN, |i| call_sites(prog, funcs[i]));
    let mut sites: Vec<Site> = per_func.into_iter().flatten().collect();
    let syntactic: FxHashSet<Site> = sites.iter().copied().collect();
    let implicit: FxHashSet<Site> = edges.iter().map(|e| e.site).filter(|s| !syntactic.contains(s)).collect();
    let mut implicit: Vec<Site> = implicit.into_iter().collect();
    implicit.sort_by(|a, b| {
        let ka = (prog.func_sym(a.caller).uid(), a.line, a.col, a.kind.as_str(), a.text.as_str());
        let kb = (prog.func_sym(b.caller).uid(), b.line, b.col, b.kind.as_str(), b.text.as_str());
        ka.cmp(&kb)
    });
    sites.extend(implicit);
    sites
}

/// Return a unique label per node of `nodes`, given their `labels` in the same order: nodes
/// that share a label get "#1", "#2", ... appended, in node order.
fn unique_labels(nodes: &[NodeId], labels: Vec<String>) -> FxHashMap<NodeId, String> {
    let mut by_label: FxHashMap<String, Vec<NodeId>> = FxHashMap::with_capacity_and_hasher(nodes.len(), FxBuildHasher);
    for (&n, label) in nodes.iter().zip(labels) {
        by_label.entry(label).or_default().push(n);
    }
    let mut out = FxHashMap::with_capacity_and_hasher(nodes.len(), FxBuildHasher);
    for (label, group) in by_label {
        if let [n] = group[..] {
            out.insert(n, label);
        } else {
            for (i, n) in group.into_iter().enumerate() {
                out.insert(n, format!("{label}#{}", i + 1));
            }
        }
    }
    out
}

/// Build the `CallGraph` of a solved `state`, naming functions in id style `style`.
///
/// Edges are sorted by caller, site position and callee. Syntactic sites come from the
/// reachable functions' CFGs, so a call with no known target is listed too; implicit sites are
/// listed only when they got an edge.
pub fn build_callgraph(prog: Program, state: State, style: Style) -> CallGraph {
    let v = &state.values;
    let nodes = state.order.clone();
    let mut edges: Vec<Edge> = state.edges.iter().copied().collect();
    let mut full = full_labels(v, &prog, &nodes, &edges);
    sort_edges(&prog, v, &full, &mut edges);
    let sites = graph_sites(&prog, &reach_mask(v, &nodes, prog.funcs.len()), &edges);
    let styled = if style == Style::Full {
        nodes.iter().map(|n| full[n.index()].take().expect("every node has a label")).collect()
    } else {
        labels_of(v, &prog, &nodes, style)
    };
    let labels = unique_labels(&nodes, styled);
    CallGraph { prog, nodes, edges, sites, labels, state, style, icfg: OnceLock::new(), targets: OnceLock::new() }
}
