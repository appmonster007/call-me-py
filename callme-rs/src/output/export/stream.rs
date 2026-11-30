//! `to_json`: the text of `to_dict(cg, icfg).pretty(indent)`, written directly with a
//! `JsonWriter` instead of through a `Json` value.
//!
//! The lists of the document (`Section`) are written in chunks, on several threads for large
//! graphs, and then joined in order.

use std::ops::Range;

use indexmap::IndexMap;
use rustc_hash::FxHashSet;

use crate::frontend::FuncInfo;
use crate::model::{Edge, FuncId, NodeId, Site};
use crate::output::callgraph::CallGraph;
use crate::output::icfg::ICFG;
use crate::output::json::JsonWriter;
use crate::par;

use super::{CFG_CHUNK, CHUNK, PAR_MIN, format_sections, node_labels};

/// The lists of the document that are written in chunks, in document order.
#[derive(Clone, Copy)]
enum Section {
    /// `functions`
    Functions,
    /// `sites`
    Sites,
    /// `edges`
    Edges,
    /// `contexts`
    Contexts,
    /// `context_edges`
    ContextEdges,
    /// `icfg.cfgs` (an object)
    Cfgs,
    /// `icfg.edges`
    IcfgEdges,
}

/// The graph and the tables that the item writers read.
struct Doc<'g> {
    /// the graph
    cg: &'g CallGraph,
    /// spaces per nesting level
    indent: usize,
    /// whether each function is reachable, by `FuncId` index
    reach: Vec<bool>,
    /// the label of each node, by node index
    labels: Vec<&'g str>,
    /// the function-level edges, from `function_edges`
    fn_edges: Vec<(&'g str, &'g str)>,
    /// the reachable functions whose CFG `icfg.cfgs` lists, by id
    cfgs: Vec<(&'g str, FuncId)>,
    /// the ICFG, if the document has the `icfg` key
    icfg: Option<&'g ICFG>,
}

/// Return the function-level edges as (caller id, callee id) pairs, sorted and without
/// duplicates: `CallGraph::function_edges`, without copying the ids.
fn function_edges(cg: &CallGraph) -> Vec<(&str, &str)> {
    let v = &cg.state.values;
    let pairs: FxHashSet<(FuncId, FuncId)> =
        cg.edges.iter().map(|e| (v.node_func(e.caller), v.node_func(e.callee))).collect();
    let mut out: Vec<(&str, &str)> = pairs.into_iter().map(|(c, d)| (cg.name(c), cg.name(d))).collect();
    par::sort_by(&mut out, &Ord::cmp);
    out.dedup();
    out
}

/// Write the keys `line`, `col`, `text` and `kind` of call site `s`.
fn site_fields(w: &mut JsonWriter, s: &Site) {
    w.key("line").uint(s.line);
    w.key("col").uint(s.col);
    w.key("text").string(s.text.as_str());
    w.key("kind").string(s.kind.as_str());
}

/// Write call site `s` as an object.
fn site_obj(w: &mut JsonWriter, s: &Site) {
    w.begin_obj();
    site_fields(w, s);
    w.end_obj();
}

impl<'g> Doc<'g> {
    /// Gather what the item writers of `cg`'s document read.
    ///
    /// The site targets, the ICFG (if `icfg`) and the function-level edges are built at the
    /// same time on large graphs.
    fn new(cg: &'g CallGraph, indent: usize, icfg: bool) -> Doc<'g> {
        let parallel = cg.edges.len() >= PAR_MIN;
        let ((), (graph, fn_edges)) = par::join(
            parallel,
            || cg.warm_targets(),
            || par::join(parallel, || icfg.then(|| cg.icfg()), || function_edges(cg)),
        );
        let reach = cg.reachable_mask();
        let mut cfgs: IndexMap<&str, FuncId> = IndexMap::default();
        if icfg {
            for f in cg.prog.funcs.iter().filter(|f| reach[f.id.index()]) {
                cfgs.insert(cg.name(f.id), f.id);
            }
        }
        let cfgs = cfgs.into_iter().collect();
        Doc { cg, indent, reach, labels: node_labels(cg), fn_edges, cfgs, icfg: graph }
    }

    /// Return the sections of the document, each with its number of items and chunk size.
    fn sections(&self) -> Vec<(Section, usize, usize)> {
        let cg = self.cg;
        let mut out = vec![
            (Section::Functions, cg.prog.funcs.len(), CHUNK),
            (Section::Sites, cg.sites.len(), CHUNK),
            (Section::Edges, self.fn_edges.len(), CHUNK),
            (Section::Contexts, cg.nodes.len(), CHUNK),
            (Section::ContextEdges, cg.edges.len(), CHUNK),
        ];
        if let Some(g) = self.icfg {
            out.push((Section::Cfgs, self.cfgs.len(), CFG_CHUNK));
            out.push((Section::IcfgEdges, 2 * g.calls.len(), CHUNK));
        }
        out
    }

    /// Return the text of the items `range` of `section`.
    fn write_chunk(&self, section: Section, range: Range<usize>) -> String {
        let cg = self.cg;
        // the root object and the `icfg` object enclose these lists
        let level = if matches!(section, Section::Cfgs | Section::IcfgEdges) { 3 } else { 2 };
        let mut w = JsonWriter::items_at(self.indent, level, range.start == 0);
        for i in range {
            match section {
                Section::Functions => self.function(&mut w, &cg.prog.funcs[i]),
                Section::Sites => self.site(&mut w, &cg.sites[i]),
                Section::Edges => {
                    let (caller, callee) = self.fn_edges[i];
                    w.begin_obj();
                    w.key("caller").string(caller);
                    w.key("callee").string(callee);
                    w.end_obj();
                }
                Section::Contexts => self.context(&mut w, cg.nodes[i]),
                Section::ContextEdges => self.context_edge(&mut w, &cg.edges[i]),
                Section::Cfgs => self.cfg(&mut w, self.cfgs[i]),
                Section::IcfgEdges => self.icfg_edge(&mut w, i),
            }
        }
        w.finish()
    }

    /// Write the `functions` item of `f`.
    fn function(&self, w: &mut JsonWriter, f: &FuncInfo) {
        let cg = self.cg;
        w.begin_obj();
        w.key("id").string(cg.name(f.id));
        w.key("kind").string(f.kind.as_str());
        w.key("module").string(f.sym.module.as_str());
        w.key("file").string(f.sym.file.as_str());
        w.key("line").uint(f.sym.lineno);
        w.key("parent").opt_string(f.parent.map(|p| cg.name(p)));
        w.key("name").string(f.sym.qualname.as_str());
        w.key("col").uint(f.sym.col);
        w.key("reachable").boolean(self.reach[f.id.index()]);
        w.end_obj();
    }

    /// Write the `sites` item of `s`, with its targets.
    fn site(&self, w: &mut JsonWriter, s: &Site) {
        let cg = self.cg;
        w.begin_obj();
        w.key("caller").string(cg.name(s.caller));
        site_fields(w, s);
        w.key("targets").begin_list();
        for &f in cg.targets_ids(s).unwrap_or_default() {
            w.string(cg.name(f));
        }
        w.end_list();
        w.end_obj();
    }

    /// Write the `contexts` item of node `n`: its label, function and context.
    fn context(&self, w: &mut JsonWriter, n: NodeId) {
        let cg = self.cg;
        let v = &cg.state.values;
        let c = v.node_ctx(n);
        w.begin_obj();
        w.key("id").string(self.labels[n.index()]);
        w.key("function").string(cg.name(v.node_func(n)));
        w.key("context").begin_obj();
        if c.merged {
            w.key("*").begin_list();
            w.end_list();
        } else {
            for &(param, toks) in c.params.iter() {
                w.key(param.as_str()).begin_list();
                for label in v.sorted_labels(&cg.prog, toks, cg.style) {
                    w.string(&label);
                }
                w.end_list();
            }
        }
        w.end_obj();
        w.end_obj();
    }

    /// Write the `context_edges` item of `e`.
    fn context_edge(&self, w: &mut JsonWriter, e: &Edge) {
        w.begin_obj();
        w.key("caller").string(self.labels[e.caller.index()]);
        w.key("callee").string(self.labels[e.callee.index()]);
        site_obj(w.key("site"), &e.site);
        w.end_obj();
    }

    /// Write the `icfg.cfgs` item of the function `fid`, whose id is `name`.
    fn cfg(&self, w: &mut JsonWriter, (name, fid): (&str, FuncId)) {
        let c = self.cg.prog.cfg(fid);
        w.key(name).begin_obj();
        w.key("entry").uint(c.entry);
        w.key("exit").uint(c.exit);
        w.key("nodes").begin_list();
        for p in &c.nodes {
            w.begin_obj();
            w.key("id").uint(p.idx);
            w.key("kind").string(p.kind.as_str());
            w.key("line").uint(p.line);
            w.key("col").uint(p.col);
            w.key("text").string(p.text.as_str());
            w.end_obj();
        }
        w.end_list();
        w.key("edges").begin_list();
        for e in &c.edges {
            w.begin_obj();
            w.key("src").uint(e.src);
            w.key("dst").uint(e.dst);
            w.key("kind").string(e.kind.as_str());
            w.end_obj();
        }
        w.end_list();
        w.end_obj();
    }

    /// Write the `i`-th `icfg.edges` item (see `ICFG::call_or_return_edge`).
    fn icfg_edge(&self, w: &mut JsonWriter, i: usize) {
        let g = self.icfg.expect("the ICFG sections exist only with an ICFG");
        let e = g.call_or_return_edge(&self.cg.prog, &self.cg.state.values, i);
        w.begin_obj();
        w.key("kind").string(e.kind.as_str());
        self.point(w.key("src"), e.src, e.src_pt);
        self.point(w.key("dst"), e.dst, e.dst_pt);
        match &e.site {
            Some(s) => site_obj(w.key("site"), s),
            None => w.key("site").null(),
        }
        w.end_obj();
    }

    /// Write ICFG program point `pt` of `node`: the node's label and the point index.
    fn point(&self, w: &mut JsonWriter, node: NodeId, pt: u32) {
        w.begin_obj();
        w.key("context").string(self.labels[node.index()]);
        w.key("point").uint(pt);
        w.end_obj();
    }
}

/// Return `to_dict(cg, icfg)` as JSON text, indented by `indent` spaces.
///
/// The text is written directly, and its long lists on several threads for large graphs; it
/// is the same as `to_dict(cg, icfg).pretty(indent)`.
pub fn to_json(cg: &CallGraph, indent: usize, icfg: bool) -> String {
    let doc = Doc::new(cg, indent, icfg);
    let texts = format_sections(&doc.sections(), |section, range| doc.write_chunk(section, range));
    let size: usize = texts.iter().flatten().map(String::len).sum();
    let mut w = JsonWriter::new(indent, size + 128 * (cg.prog.modules.len() + 8));
    let append = |w: &mut JsonWriter, section: Section| {
        for text in &texts[section as usize] {
            w.append_items(text);
        }
    };
    w.begin_obj();
    w.key("file").string(cg.prog.file.as_str());
    w.key("modules").begin_list();
    for (name, m) in cg.prog.modules_by_name() {
        w.begin_obj();
        w.key("name").string(name.as_str());
        w.key("file").opt_string(m.file.as_deref());
        w.end_obj();
    }
    w.end_list();
    let lists = [
        ("functions", Section::Functions),
        ("sites", Section::Sites),
        ("edges", Section::Edges),
        ("contexts", Section::Contexts),
        ("context_edges", Section::ContextEdges),
    ];
    for (key, section) in lists {
        w.key(key).begin_list();
        append(&mut w, section);
        w.end_list();
    }
    if icfg {
        w.key("icfg").begin_obj();
        w.key("cfgs").begin_obj();
        append(&mut w, Section::Cfgs);
        w.end_obj();
        w.key("edges").begin_list();
        append(&mut w, Section::IcfgEdges);
        w.end_list();
        w.end_obj();
    }
    w.end_obj();
    w.finish()
}
