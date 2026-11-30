//! `to_dot` and `to_icfg_dot`: Graphviz DOT text of the call graph and of the ICFG.
//!
//! The node lines and the edge lines (`Part`) are written in chunks, on several threads for
//! large graphs, and then joined in order.

use rustc_hash::{FxBuildHasher, FxHashMap};

use crate::model::{EdgeKind, FuncId, PointKind};
use crate::output::callgraph::CallGraph;
use crate::output::json::push_uint;
use crate::par;

use super::{CFG_CHUNK, CHUNK, format_sections, node_labels};

/// The first lines of `to_dot`'s graph.
const CALLGRAPH_HEADER: &str = "digraph callgraph {\n  rankdir=LR;\n  node [shape=box, fontname=\"Helvetica\"];\n";
/// The first lines of `to_icfg_dot`'s graph.
const ICFG_HEADER: &str =
    "digraph icfg {\n  node [shape=box, fontname=\"Helvetica\", fontsize=10];\n  compound=true;\n";
/// The end of the line of a return edge in `to_dot`.
const RETURN_ATTRS: &str = " [style=dotted, constraint=false];\n";

/// The parts of a DOT graph that are written in chunks: the node lines, then the edge lines.
#[derive(Clone, Copy)]
enum Part {
    /// one line (or cluster) per node
    Nodes,
    /// one line (or two) per edge
    Edges,
}

/// Return the graph that starts with `header` and holds the chunk texts of `parts`, in order.
fn document(header: &str, parts: &[Vec<String>]) -> String {
    let size = header.len() + 2 + parts.iter().flatten().map(String::len).sum::<usize>();
    let mut out = String::with_capacity(size);
    out.push_str(header);
    for text in parts.iter().flatten() {
        out.push_str(text);
    }
    out.push_str("}\n");
    out
}

/// Append `s` with backslashes and double quotes escaped.
fn push_escaped(out: &mut String, s: &str) {
    let mut start = 0;
    for (i, b) in s.bytes().enumerate() {
        if b == b'\\' || b == b'"' {
            out.push_str(&s[start..i]);
            out.push('\\');
            start = i;
        }
    }
    out.push_str(&s[start..]);
}

/// Append `s` as a quoted DOT string.
fn push_quoted(out: &mut String, s: &str) {
    out.push('"');
    push_escaped(out, s);
    out.push('"');
}

/// Append `  "a" -> "b"`, the start of the line of an edge.
fn push_arrow(out: &mut String, a: &str, b: &str) {
    out.push_str("  ");
    push_quoted(out, a);
    out.push_str(" -> ");
    push_quoted(out, b);
}

/// Append the line of the edge from `a` to `b`, labelled with its call `lines` ("L12,L15"),
/// and the line of its dotted return edge if `returns`.
fn push_call(out: &mut String, a: &str, b: &str, lines: &[u32], returns: bool) {
    push_arrow(out, a, b);
    out.push_str(" [label=\"");
    for (k, &line) in lines.iter().enumerate() {
        if k > 0 {
            out.push(',');
        }
        out.push('L');
        push_uint(out, line.into());
    }
    out.push_str("\"];\n");
    if returns {
        push_arrow(out, b, a);
        out.push_str(RETURN_ATTRS);
    }
}

/// Return the call graph as Graphviz DOT text.
///
/// By default there is one box per function: unreachable functions are dashed and gray, and
/// each edge is labelled with its call lines, e.g. "L12,L15".
///
/// ```text
/// contexts  draw one box per (function, context) node and one edge per context edge
/// returns   add a dotted return edge from callee to caller for each call edge
/// ```
pub fn to_dot(cg: &CallGraph, contexts: bool, returns: bool) -> String {
    let parts = if contexts { context_parts(cg, returns) } else { function_parts(cg, returns) };
    document(CALLGRAPH_HEADER, &parts)
}

/// Return the lines of `to_dot` with `contexts`: one box per node, one edge per context edge.
fn context_parts(cg: &CallGraph, returns: bool) -> Vec<Vec<String>> {
    let labels = node_labels(cg);
    let parts = [(Part::Nodes, cg.nodes.len(), CHUNK), (Part::Edges, cg.edges.len(), CHUNK)];
    format_sections(&parts, |part, range| {
        let mut out = String::new();
        match part {
            Part::Nodes => {
                for &n in &cg.nodes[range] {
                    out.push_str("  ");
                    push_quoted(&mut out, labels[n.index()]);
                    out.push_str(";\n");
                }
            }
            Part::Edges => {
                for e in &cg.edges[range] {
                    push_call(&mut out, labels[e.caller.index()], labels[e.callee.index()], &[e.site.line], returns);
                }
            }
        }
        out
    })
}

/// Return the lines of `to_dot` without `contexts`: one box per function, one edge per
/// (caller, callee) pair.
fn function_parts(cg: &CallGraph, returns: bool) -> Vec<Vec<String>> {
    let reach = cg.reachable_mask();
    let edges = function_edges(cg);
    let parts = [(Part::Nodes, cg.prog.funcs.len(), CHUNK), (Part::Edges, edges.len(), CHUNK)];
    format_sections(&parts, |part, range| {
        let mut out = String::new();
        match part {
            Part::Nodes => {
                for f in &cg.prog.funcs[range] {
                    out.push_str("  ");
                    push_quoted(&mut out, cg.name(f.id));
                    if !reach[f.id.index()] {
                        out.push_str(" [style=dashed, color=gray, fontcolor=gray]");
                    }
                    out.push_str(";\n");
                }
            }
            Part::Edges => {
                for (caller, callee, lines) in &edges[range] {
                    push_call(&mut out, caller, callee, lines, returns);
                }
            }
        }
        out
    })
}

/// Return the function-level edges as (caller id, callee id, call lines), sorted by the ids,
/// with the lines sorted and without duplicates.
///
/// Functions with the same id (as in the short id style) share their edges.
fn function_edges(cg: &CallGraph) -> Vec<(&str, &str, Vec<u32>)> {
    let v = &cg.state.values;
    let mut lines: Vec<Vec<u32>> = Vec::new();
    let mut slots: FxHashMap<(FuncId, FuncId), usize> =
        FxHashMap::with_capacity_and_hasher(cg.edges.len(), FxBuildHasher);
    for e in &cg.edges {
        let slot = *slots.entry((v.node_func(e.caller), v.node_func(e.callee))).or_insert_with(|| {
            lines.push(Vec::new());
            lines.len() - 1
        });
        lines[slot].push(e.site.line);
    }
    let mut pairs: Vec<(&str, &str, usize)> =
        slots.into_iter().map(|((c, d), k)| (cg.name(c), cg.name(d), k)).collect();
    par::sort_by(&mut pairs, &|a, b| (a.0, a.1).cmp(&(b.0, b.1)));
    let mut out: Vec<(&str, &str, Vec<u32>)> = Vec::with_capacity(pairs.len());
    for (c, d, slot) in pairs {
        let ls = std::mem::take(&mut lines[slot]);
        match out.last_mut() {
            Some(last) if (last.0, last.1) == (c, d) => last.2.extend(ls),
            _ => out.push((c, d, ls)),
        }
    }
    for (_, _, ls) in &mut out {
        ls.sort_unstable();
        ls.dedup();
    }
    out
}

/// Return the DOT attributes of an ICFG edge kind.
fn edge_style(kind: EdgeKind) -> &'static str {
    match kind {
        EdgeKind::Flow => "",
        EdgeKind::True => " [label=\"T\"]",
        EdgeKind::False => " [label=\"F\"]",
        EdgeKind::Exc => " [color=red, style=dashed]",
        EdgeKind::CallToReturn => " [style=dotted]",
        EdgeKind::Call => " [color=blue, penwidth=1.5]",
        EdgeKind::Return => " [color=darkgreen, style=dashed]",
    }
}

/// Return the DOT shape of an ICFG point kind.
fn node_shape(kind: PointKind) -> &'static str {
    match kind {
        PointKind::Entry | PointKind::Exit => "oval",
        PointKind::Branch => "diamond",
        PointKind::Loop => "hexagon",
        PointKind::Call => "box, style=filled, fillcolor=lightblue",
        PointKind::AfterCall => "box, style=filled, fillcolor=honeydew",
        PointKind::Stmt | PointKind::Handler => "box",
    }
}

/// Append `n<cluster>_<pt>`, the DOT id of point `pt` in cluster number `cluster`.
fn push_point(out: &mut String, cluster: usize, pt: u32) {
    out.push('n');
    push_uint(out, cluster as u64);
    out.push('_');
    push_uint(out, pt.into());
}

/// Append cluster number `i`: the copy of its function's CFG of node `cg.nodes[i]`, whose label
/// is `label`.
fn push_cluster(out: &mut String, cg: &CallGraph, i: usize, label: &str) {
    let c = cg.prog.cfg(cg.state.values.node_func(cg.nodes[i]));
    out.push_str("  subgraph cluster_");
    push_uint(out, i as u64);
    out.push_str(" {\n    label=");
    push_quoted(out, label);
    out.push_str(";\n");
    for p in &c.nodes {
        out.push_str("    ");
        push_point(out, i, p.idx);
        out.push_str(" [label=\"");
        if matches!(p.kind, PointKind::Entry | PointKind::Exit) {
            push_escaped(out, p.kind.as_str());
        } else {
            out.push('L');
            push_uint(out, p.line.into());
            out.push_str(": ");
            push_escaped(out, p.text.as_str());
        }
        out.push_str("\", shape=");
        out.push_str(node_shape(p.kind));
        out.push_str("];\n");
    }
    for e in &c.edges {
        out.push_str("    ");
        push_point(out, i, e.src);
        out.push_str(" -> ");
        push_point(out, i, e.dst);
        out.push_str(edge_style(e.kind));
        out.push_str(";\n");
    }
    out.push_str("  }\n");
}

/// Return the ICFG as Graphviz DOT text.
///
/// Each (function, context) node is a cluster holding its function's CFG, and call and return
/// edges link the clusters. Point kinds get their own shapes and edge kinds their own styles;
/// edges at implicit sites have no CFG point and are not drawn.
pub fn to_icfg_dot(cg: &CallGraph) -> String {
    let g = cg.icfg();
    let v = &cg.state.values;
    let labels = node_labels(cg);
    // cluster number by node index
    let mut cluster = vec![0; cg.nodes.iter().map(|n| n.index() + 1).max().unwrap_or(0)];
    for (i, &n) in cg.nodes.iter().enumerate() {
        cluster[n.index()] = i;
    }
    let parts = [(Part::Nodes, cg.nodes.len(), CFG_CHUNK), (Part::Edges, 2 * g.calls.len(), CHUNK)];
    let parts = format_sections(&parts, |part, range| {
        let mut out = String::new();
        match part {
            Part::Nodes => {
                for i in range {
                    push_cluster(&mut out, cg, i, labels[cg.nodes[i].index()]);
                }
            }
            Part::Edges => {
                for i in range {
                    let e = g.call_or_return_edge(&cg.prog, v, i);
                    out.push_str("  ");
                    push_point(&mut out, cluster[e.src.index()], e.src_pt);
                    out.push_str(" -> ");
                    push_point(&mut out, cluster[e.dst.index()], e.dst_pt);
                    out.push_str(edge_style(e.kind));
                    out.push_str(";\n");
                }
            }
        }
        out
    });
    document(ICFG_HEADER, &parts)
}
