//! JSON and Graphviz DOT output for a `CallGraph`.
//!
//! `to_dict` builds the JSON document as a `Json` value; it is the reference for its layout
//! (see `info/docs/output.md`). `to_json` writes the same text directly (`stream`), and `to_dot` and
//! `to_icfg_dot` write DOT (`dot`). Both format the long lists of large graphs in chunks on
//! several threads (`format_sections`), and give the same bytes as on one thread;
//! `tests.rs` checks `to_json` against `to_dict`.

use std::collections::BTreeSet;
use std::ops::Range;

use indexmap::IndexMap;

use crate::model::{NodeId, Site};
use crate::obj;
use crate::par;

use super::callgraph::CallGraph;
use super::json::Json;

mod dot;
mod stream;
#[cfg(test)]
mod tests;

pub use dot::{to_dot, to_icfg_dot};
pub use stream::to_json;

/// Documents with fewer list items than this are written on one thread.
const PAR_MIN: usize = 512;
/// Number of consecutive list items a thread writes at a time.
const CHUNK: usize = 256;
/// Number of consecutive CFGs (which are bigger than other items) a thread writes at a time.
const CFG_CHUNK: usize = 64;

/// Return the text of each section of a document, as the texts of its chunks in order.
///
/// Each entry of `sections` is a section, its number of items and its chunk size, and
/// `write(section, range)` returns the text of the items `range` of `section`. The chunks are
/// written on several threads if there are at least `PAR_MIN` items in all.
fn format_sections<S: Copy + Sync>(
    sections: &[(S, usize, usize)],
    write: impl Fn(S, Range<usize>) -> String + Sync,
) -> Vec<Vec<String>> {
    let mut chunks: Vec<(usize, Range<usize>)> = Vec::new();
    for (k, &(_, len, size)) in sections.iter().enumerate() {
        chunks.extend((0..len).step_by(size).map(|start| (k, start..len.min(start + size))));
    }
    let total: usize = sections.iter().map(|&(_, len, _)| len).sum();
    let texts = par::map(chunks.len(), 1, total >= PAR_MIN, |c| {
        let (k, range) = &chunks[c];
        write(sections[*k].0, range.clone())
    });
    let mut out: Vec<Vec<String>> = sections.iter().map(|_| Vec::new()).collect();
    for ((k, _), text) in chunks.iter().zip(texts) {
        out[*k].push(text);
    }
    out
}

/// Return the label of each node of `cg`, by node index ("" for indices that are not nodes).
fn node_labels(cg: &CallGraph) -> Vec<&str> {
    let mut out = vec![""; cg.labels.keys().map(|n| n.index() + 1).max().unwrap_or(0)];
    for (n, label) in &cg.labels {
        out[n.index()] = label;
    }
    out
}

/// Return the JSON form of a call site: line, column, text and kind.
fn site_json(s: &Site) -> Vec<(String, Json)> {
    vec![
        ("line".into(), s.line.into()),
        ("col".into(), s.col.into()),
        ("text".into(), s.text.as_str().into()),
        ("kind".into(), s.kind.as_str().into()),
    ]
}

/// Return a node's context for JSON: token labels per parameter, or `{"*": []}` if widened.
fn ctx_json(cg: &CallGraph, node: NodeId) -> Json {
    let c = cg.state.values.node_ctx(node);
    if c.merged {
        return Json::Obj(vec![("*".into(), Json::List(Vec::new()))]);
    }
    let mut out: Vec<(String, Json)> = Vec::with_capacity(c.params.len());
    for &(n, toks) in c.params.iter() {
        let labels = cg.state.values.sorted_labels(&cg.prog, toks, cg.style);
        out.push((n.to_string(), Json::List(labels.into_iter().map(Json::Str).collect())));
    }
    Json::Obj(out)
}

/// Return the call graph as a JSON value, laid out as documented in `info/docs/output.md`.
///
/// The keys are `file` (the first entry), `modules` (every loaded module and its file),
/// `functions` (every function, reachable or not), `sites` (each with its possible targets),
/// `edges` (function level, without duplicates), `contexts` and `context_edges`.
///
/// icfg  also add the `icfg` key from `icfg_dict`
pub fn to_dict(cg: &CallGraph, icfg: bool) -> Json {
    let prog = &cg.prog;
    let reach = cg.reachable_mask();
    let modules =
        prog.modules_by_name().map(|(name, m)| obj! {"name" => name.as_str(), "file" => m.file.clone()}).collect();
    let functions = prog
        .funcs
        .iter()
        .map(|i| {
            obj! {
                "id" => cg.name(i.id),
                "kind" => i.kind.as_str(),
                "module" => i.sym.module.as_str(),
                "file" => i.sym.file.as_str(),
                "line" => i.sym.lineno,
                "parent" => i.parent.map(|p| cg.name(p).to_owned()),
                "name" => i.sym.qualname.as_str(),
                "col" => i.sym.col,
                "reachable" => reach[i.id.index()],
            }
        })
        .collect();
    let sites = cg
        .sites
        .iter()
        .map(|s| {
            let mut items = vec![("caller".to_owned(), Json::from(cg.name(s.caller)))];
            items.extend(site_json(s));
            let targets = cg
                .targets_ids(s)
                .map(|ts| ts.iter().map(|&fid| Json::Str(cg.name(fid).to_owned())).collect())
                .unwrap_or_default();
            items.push(("targets".into(), Json::List(targets)));
            Json::Obj(items)
        })
        .collect();
    let fn_edges: BTreeSet<(&str, &str)> = cg
        .edges
        .iter()
        .map(|e| (cg.name(cg.state.values.node_func(e.caller)), cg.name(cg.state.values.node_func(e.callee))))
        .collect();
    let edges = fn_edges.into_iter().map(|(c, d)| obj! {"caller" => c, "callee" => d}).collect();
    let contexts = cg
        .nodes
        .iter()
        .map(|&n| obj! {"id" => cg.label(n), "function" => cg.name(cg.state.values.node_func(n)), "context" => ctx_json(cg, n)})
        .collect();
    let context_edges = cg
        .edges
        .iter()
        .map(|e| obj! {"caller" => cg.label(e.caller), "callee" => cg.label(e.callee), "site" => Json::Obj(site_json(&e.site))})
        .collect();
    let mut out = vec![
        ("file".to_owned(), Json::from(prog.file.as_str())),
        ("modules".into(), Json::List(modules)),
        ("functions".into(), Json::List(functions)),
        ("sites".into(), Json::List(sites)),
        ("edges".into(), Json::List(edges)),
        ("contexts".into(), Json::List(contexts)),
        ("context_edges".into(), Json::List(context_edges)),
    ];
    if icfg {
        out.push(("icfg".into(), icfg_dict(cg)));
    }
    Json::Obj(out)
}

/// Return the JSON form of an ICFG program point: the node's label and the point index.
fn point(cg: &CallGraph, node: NodeId, pt: u32) -> Json {
    obj! {"context" => cg.label(node), "point" => pt}
}

/// Return the ICFG as a JSON value with keys `cfgs` and `edges`.
///
/// `cfgs` holds the CFG of each reachable function once, since its contexts share it. `edges`
/// holds the call and return edges between context nodes: a call goes from a CALL point to the
/// callee's entry, a return from the callee's exit to the AFTER_CALL point.
pub fn icfg_dict(cg: &CallGraph) -> Json {
    let g = cg.icfg();
    let reach = cg.reachable_mask();
    let mut cfgs: IndexMap<String, Json> = IndexMap::new();
    for (fid, c) in cg.prog.funcs.iter().map(|f| (f.id, cg.prog.cfg(f.id))) {
        if !reach[fid.index()] {
            continue;
        }
        let nodes = c
            .nodes
            .iter()
            .map(|n| obj! {"id" => n.idx, "kind" => n.kind.as_str(), "line" => n.line, "col" => n.col, "text" => n.text.as_str()})
            .collect();
        let edges = c.edges.iter().map(|e| obj! {"src" => e.src, "dst" => e.dst, "kind" => e.kind.as_str()}).collect();
        cfgs.insert(
            cg.name(fid).to_owned(),
            obj! {"entry" => c.entry, "exit" => c.exit, "nodes" => Json::List(nodes), "edges" => Json::List(edges)},
        );
    }
    let v = &cg.state.values;
    let mut edges = g.call_edges(&cg.prog, v);
    edges.extend(g.return_edges(&cg.prog, v));
    let edges = edges
        .iter()
        .map(|e| {
            obj! {
                "kind" => e.kind.as_str(),
                "src" => point(cg, e.src, e.src_pt),
                "dst" => point(cg, e.dst, e.dst_pt),
                "site" => e.site.map_or(Json::Null, |s| Json::Obj(site_json(&s))),
            }
        })
        .collect();
    obj! {"cfgs" => Json::Obj(cfgs.into_iter().collect()), "edges" => Json::List(edges)}
}
