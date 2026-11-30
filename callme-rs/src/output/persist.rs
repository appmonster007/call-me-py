//! Save a solver state (or a whole `Facts` store) to JSON and load it back.
//!
//! The document layout is the Python version's "callme-state" format, version 7, so a state
//! saved by either implementation can be resumed by the other. Loading needs the `Program` it
//! was produced for: function and class ids are stored as uid strings and resolved against the
//! program, and the program fingerprint must match, so a state cannot be resumed on edited
//! source.
//!
//! Nodes and tokens reference each other (a closure holds its defining node, a context holds
//! tokens, a bound method holds its function and receiver), so all of them live in one table
//! `values`, written in dependency order (children first); everything else refers to table
//! indices. A row is a list tagged by its kind:
//!
//!   ["node", func uid, [[param, ids]...], parent node | null, merged]
//!   ["clo", func uid, parent node | null, depth]
//!   ["builtin", name, [ids per bound arg], [[kw, ids]...]]
//! ```text
//!   ["class", class uid]        ["inst", class uid, alloc | null]   ["box", kind, alloc]
//!   ["bound", func, receiver]   ["classmethod", func]               ["staticmethod", func]
//!   ["super", class uid, receiver]   ["property", ids, ids, ids]    ["module", name]
//! ```
//!
//! An alloc is [func uid, line, col]; ids are sorted lists of table indices.

use std::collections::BTreeMap;

use indexmap::IndexMap;
use rustc_hash::FxHashMap;

use crate::analysis::mro::Slot;
use crate::analysis::{Facts, PassState, State};
use crate::error::{Error, Result};
use crate::frontend::{NameSet, Program};
use crate::model::{Alloc, ClassId, Edge, FuncId, IdTable, NodeId, Site, SiteKind, TokId, Token, Vals};
use crate::obj;
use crate::syntax::Name;

use super::json::{Json, parse};

/// The document format name.
pub const FORMAT: &str = "callme-state";
/// The document format version (v3: flow_sensitive; v4: module tokens; v5: writes, unknown_decos;
/// v6: defaults; v7: class_must, base slots; v8: builtin_bases).
pub const VERSION: i64 = 8;

/// A node or token of the value table.
#[derive(Clone, Copy, PartialEq, Eq, Hash)]
enum Key {
    /// a node
    Node(NodeId),
    /// a token
    Tok(TokId),
}

/// Builder of the `values` table: gives each node and token one row and one index.
///
/// A value's parts are added before the value itself, so a decoder can rebuild the table in
/// one forward scan.
struct Encoder<'s> {
    /// the state being encoded
    state: &'s State,
    /// the program, for uids
    prog: &'s dyn IdTable,
    /// the rows so far
    rows: Vec<Json>,
    /// index of each node or token with a row
    ids: FxHashMap<Key, usize>,
}

impl Encoder<'_> {
    /// Append `row` for `key` and return its index.
    fn add(&mut self, key: Key, row: Json) -> usize {
        let i = self.rows.len();
        self.ids.insert(key, i);
        self.rows.push(row);
        i
    }

    /// Return the index of node `n`, adding its context's tokens and parent first.
    fn node(&mut self, n: NodeId) -> usize {
        if let Some(&i) = self.ids.get(&Key::Node(n)) {
            return i;
        }
        let d = self.state.values.node_data(n);
        let c = self.state.values.ctx_data(d.ctx).clone();
        let params = self.params(&c.params);
        let parent = c.parent.map(|p| self.node(p));
        let row = Json::List(vec![
            "node".into(),
            self.prog.func_sym(d.func).uid().into(),
            params,
            parent.into(),
            c.merged.into(),
        ]);
        self.add(Key::Node(n), row)
    }

    /// Return the index of token `t`, adding a row for it (and the values it holds) first.
    fn tok(&mut self, t: TokId) -> usize {
        if let Some(&i) = self.ids.get(&Key::Tok(t)) {
            return i;
        }
        let tok = self.state.values.get(t).clone();
        let row = match tok {
            Token::Closure { func, parent } => {
                let p = parent.map(|p| self.node(p));
                Json::List(vec![
                    "clo".into(),
                    self.prog.func_sym(func).uid().into(),
                    p.into(),
                    self.state.values.depth(t).into(),
                ])
            }
            Token::Builtin { name, bound, bound_kw } => {
                let b: Vec<Json> = bound.iter().map(|&v| self.toks(v)).collect();
                let k: Vec<Json> =
                    bound_kw.iter().map(|&(n, v)| Json::List(vec![n.as_str().into(), self.toks(v)])).collect();
                Json::List(vec!["builtin".into(), name.as_str().into(), Json::List(b), Json::List(k)])
            }
            Token::ClassObj(c) => Json::List(vec!["class".into(), self.prog.class_sym(c).uid().into()]),
            Token::Instance { cls, alloc } => {
                Json::List(vec!["inst".into(), self.prog.class_sym(cls).uid().into(), self.alloc(alloc)])
            }
            Token::Box { kind, alloc } => Json::List(vec!["box".into(), kind.as_str().into(), self.alloc(Some(alloc))]),
            Token::BoundMethod { func, receiver } => {
                let f = self.tok(func);
                let r = self.tok(receiver);
                Json::List(vec!["bound".into(), f.into(), r.into()])
            }
            Token::ClassMethod(f) => Json::List(vec!["classmethod".into(), self.tok(f).into()]),
            Token::StaticMethod(f) => Json::List(vec!["staticmethod".into(), self.tok(f).into()]),
            Token::Super { start, receiver } => {
                let r = self.tok(receiver);
                Json::List(vec!["super".into(), self.prog.class_sym(start).uid().into(), r.into()])
            }
            Token::Module(n) => Json::List(vec!["module".into(), n.as_str().into()]),
            Token::Property { fget, fset, fdel } => {
                let g = self.toks(fget);
                let s = self.toks(fset);
                let d = self.toks(fdel);
                Json::List(vec!["property".into(), g, s, d])
            }
        };
        self.add(Key::Tok(t), row)
    }

    /// Return the sorted indices of the tokens of `v`.
    fn toks(&mut self, v: Vals) -> Json {
        let toks = self.state.values.toks(v);
        let mut ids: Vec<usize> = toks.iter().map(|&t| self.tok(t)).collect();
        ids.sort_unstable();
        Json::List(ids.into_iter().map(Json::from).collect())
    }

    /// Return a context's parameters as [name, token indices] pairs.
    fn params(&mut self, ps: &[(Name, Vals)]) -> Json {
        Json::List(ps.iter().map(|&(n, v)| Json::List(vec![n.as_str().into(), self.toks(v)])).collect())
    }

    /// Return an environment as an object of token indices, sorted by name.
    fn env(&mut self, env: &crate::analysis::Env) -> Json {
        let mut items: Vec<(Name, Vals)> = env.iter().map(|(&k, &v)| (k, v)).collect();
        items.sort_by_key(|p| p.0);
        Json::Obj(items.into_iter().map(|(k, v)| (k.to_string(), self.toks(v))).collect())
    }

    /// Return the row form of an allocation site: [function uid, line, column], or null.
    fn alloc(&self, a: Option<Alloc>) -> Json {
        a.map_or(Json::Null, |a| Json::List(vec![self.prog.func_sym(a.func).uid().into(), a.line.into(), a.col.into()]))
    }

    /// Return the row form of a call site: [caller uid, line, column, text, kind].
    fn site(&self, s: &Site) -> Json {
        Json::List(vec![
            self.prog.func_sym(s.caller).uid().into(),
            s.line.into(),
            s.col.into(),
            s.text.as_str().into(),
            s.kind.as_str().into(),
        ])
    }
}

/// A site row as a sort key that orders like Python's tuple comparison.
type SiteKey = (String, i64, i64, String, String);

/// Return the sort key of a site row.
fn site_key(s: &Json) -> SiteKey {
    let it = s.items();
    let st = |i: usize| it.get(i).and_then(Json::as_str).unwrap_or_default().to_owned();
    let n = |i: usize| it.get(i).and_then(Json::as_int).unwrap_or_default();
    (st(0), n(1), n(2), st(3), st(4))
}

/// Return the two-item row `[a, b]`.
fn pair(a: impl Into<Json>, b: Json) -> Json {
    Json::List(vec![a.into(), b])
}

/// Return the strings `items` as a sorted list.
fn sorted_strs<'s>(items: impl IntoIterator<Item = &'s str>) -> Json {
    let mut v: Vec<&str> = items.into_iter().collect();
    v.sort_unstable();
    Json::List(v.into_iter().map(Json::from).collect())
}

/// Encode `state` as a "callme-state" document.
///
/// prog  the program, which names the functions and classes by uid
pub fn state_to_json(state: &State, prog: &Program) -> Json {
    if state.has_dirty() {
        return state_to_json(&state.copy(), prog);
    }
    let mut enc = Encoder { state, prog, rows: Vec::new(), ids: FxHashMap::default() };
    let cuid = |c: ClassId| prog.class_sym(c).uid();
    let fuid = |f: FuncId| prog.func_sym(f).uid();
    // The tables are encoded in the order of the document, which numbers the values.
    let order: Vec<Json> = state.order.iter().map(|&n| enc.node(n).into()).collect();
    let envs: Vec<Json> = state.envs.iter().map(|(n, e)| pair(enc.node(n), enc.env(e))).collect();
    let ret: Vec<Json> = state.ret.iter().map(|(n, &v)| pair(enc.node(n), enc.toks(v))).collect();
    let entry: Vec<Json> = state.entry.iter().map(|(n, e)| pair(enc.node(n), enc.env(e))).collect();
    let defaults: Vec<Json> = state.defaults.iter().map(|(t, e)| pair(enc.tok(t), enc.env(e))).collect();
    let mut edges: Vec<(usize, SiteKey, usize, Json)> = state
        .edges
        .iter()
        .map(|e| {
            let c = enc.node(e.caller);
            let s = enc.site(&e.site);
            let t = enc.node(e.callee);
            (c, site_key(&s), t, s)
        })
        .collect();
    edges.sort_by(|a, b| (a.0, &a.1, a.2).cmp(&(b.0, &b.1, b.2)));
    let edges: Vec<Json> = edges.into_iter().map(|(c, _, t, s)| Json::List(vec![c.into(), s, t.into()])).collect();
    let class_attrs: Vec<Json> = state.class_attrs.iter().map(|(c, e)| pair(cuid(c), enc.env(e))).collect();
    let class_must: Vec<Json> =
        state.class_must.iter().map(|(c, m)| pair(cuid(c), sorted_strs(m.iter().map(|n| n.as_str())))).collect();
    let inst_attrs: Vec<Json> = state.inst_attrs.iter().map(|(i, e)| pair(enc.tok(i), enc.env(e))).collect();
    let heap: Vec<Json> = state.heap.iter().map(|(b, &v)| pair(enc.tok(b), enc.toks(v))).collect();
    let extern_: Vec<Json> = state.extern_.iter().map(|(f, e)| pair(fuid(f), enc.env(e))).collect();
    let writes: Vec<Json> = state
        .writes
        .iter()
        .map(|(n, ws)| {
            let mut owners: Vec<(&FuncId, &crate::analysis::Env)> = ws.iter().collect();
            owners.sort_by(|a, b| fuid(*a.0).cmp(fuid(*b.0)));
            let items: Vec<Json> = owners.into_iter().map(|(&f, e)| pair(fuid(f), enc.env(e))).collect();
            pair(enc.node(n), Json::List(items))
        })
        .collect();
    let slot_row = |slot: &Slot| Json::List(slot.iter().map(|b| b.map_or(Json::Null, |b| cuid(b).into())).collect());
    let bases: Vec<Json> =
        state.bases.iter().map(|(c, bs)| pair(cuid(c), Json::List(bs.iter().map(slot_row).collect()))).collect();
    let metaclasses: Vec<Json> =
        state.metaclasses.iter().map(|(c, ms)| pair(cuid(c), sorted_strs(ms.iter().map(|&m| cuid(m))))).collect();
    let builtin_bases: Vec<Json> =
        state.builtin_bases.iter().map(|(c, ks)| pair(cuid(c), sorted_strs(ks.iter().map(|k| k.as_str())))).collect();
    let mut decos: Vec<(usize, SiteKey, Json)> = state
        .unknown_decos
        .iter()
        .map(|(n, s)| {
            let i = enc.node(*n);
            let row = enc.site(s);
            (i, site_key(&row), row)
        })
        .collect();
    decos.sort_by(|a, b| (a.0, &a.1).cmp(&(b.0, &b.1)));
    let unknown_decos: Vec<Json> = decos.into_iter().map(|(i, _, s)| pair(i, s)).collect();
    obj! {
        "format" => FORMAT,
        "version" => Json::Int(VERSION),
        "program" => state.program.clone(),
        "max_ctx" => state.max_ctx,
        "flow_sensitive" => state.flow,
        "values" => Json::List(enc.rows),
        "order" => Json::List(order),
        "envs" => Json::List(envs),
        "ret" => Json::List(ret),
        "entry" => Json::List(entry),
        "defaults" => Json::List(defaults),
        "edges" => Json::List(edges),
        "class_attrs" => Json::List(class_attrs),
        "class_must" => Json::List(class_must),
        "inst_attrs" => Json::List(inst_attrs),
        "heap" => Json::List(heap),
        "extern" => Json::List(extern_),
        "writes" => Json::List(writes),
        "bases" => Json::List(bases),
        "metaclasses" => Json::List(metaclasses),
        "builtin_bases" => Json::List(builtin_bases),
        "unknown_decos" => Json::List(unknown_decos),
    }
}

/// A decoded entry of the value table.
#[derive(Clone, Copy)]
enum Decoded {
    /// a node
    Node(NodeId),
    /// a token
    Tok(TokId),
}

/// Return a malformed-document error.
fn bad(msg: impl Into<String>) -> Error {
    Error::Value(msg.into())
}

/// The state of decoding one document.
struct Decoder<'p> {
    /// the program the document is decoded for
    prog: &'p Program,
    /// function id by uid
    funcs: FxHashMap<&'p str, FuncId>,
    /// class id by uid
    classes: FxHashMap<&'p str, ClassId>,
    /// the decoded value table
    vals: Vec<Decoded>,
}

impl Decoder<'_> {
    /// Return the function with uid `uid`.
    fn func(&self, uid: &Json) -> Result<FuncId> {
        let s = uid.as_str().ok_or_else(|| bad("a function uid must be a string"))?;
        self.funcs.get(s).copied().ok_or_else(|| bad(format!("unknown function {s}")))
    }

    /// Return the class with uid `uid`.
    fn cls(&self, uid: &Json) -> Result<ClassId> {
        let s = uid.as_str().ok_or_else(|| bad("a class uid must be a string"))?;
        self.classes.get(s).copied().ok_or_else(|| bad(format!("unknown class {s}")))
    }

    /// Return value index `i` of a document.
    fn index(&self, i: &Json) -> Result<usize> {
        let i = i.as_int().ok_or_else(|| bad("a value index must be an integer"))?;
        let i = usize::try_from(i).map_err(|_| bad("negative value index"))?;
        if i >= self.vals.len() {
            return Err(bad(format!("value {i} is not defined yet")));
        }
        Ok(i)
    }

    /// Return decoded node `i`.
    fn node(&self, i: &Json) -> Result<NodeId> {
        let k = self.index(i)?;
        match self.vals[k] {
            Decoded::Node(n) => Ok(n),
            Decoded::Tok(_) => Err(bad(format!("value {k} is a token, expected a Node"))),
        }
    }

    /// Return decoded node `i`, or None for null.
    fn opt_node(&self, i: &Json) -> Result<Option<NodeId>> {
        if *i == Json::Null { Ok(None) } else { self.node(i).map(Some) }
    }

    /// Return decoded token `i`.
    fn tok(&self, i: &Json) -> Result<TokId> {
        let k = self.index(i)?;
        match self.vals[k] {
            Decoded::Tok(t) => Ok(t),
            Decoded::Node(_) => Err(bad(format!("value {k} is a context node, expected a token"))),
        }
    }

    /// Return decoded token `i` if it has the kind `want` checks, else an error naming `what`.
    fn tok_of(&self, state: &State, i: &Json, what: &str, want: fn(&Token) -> bool) -> Result<TokId> {
        let t = self.tok(i)?;
        if want(state.values.get(t)) { Ok(t) } else { Err(bad(format!("value {i:?} is not a {what}"))) }
    }

    /// Return the value holding decoded tokens `ids`.
    fn toks(&self, state: &mut State, ids: &Json) -> Result<Vals> {
        let toks = ids.items().iter().map(|i| self.tok(i)).collect::<Result<Vec<TokId>>>()?;
        Ok(state.values.of(toks))
    }

    /// Decode an allocation site row.
    fn alloc(&self, a: &Json) -> Result<Option<Alloc>> {
        if *a == Json::Null {
            return Ok(None);
        }
        let it = a.items();
        let n = |i: usize| -> Result<u32> {
            it.get(i)
                .and_then(Json::as_int)
                .and_then(|x| u32::try_from(x).ok())
                .ok_or_else(|| bad("malformed allocation site"))
        };
        Ok(Some(Alloc { func: self.func(it.first().unwrap_or(&Json::Null))?, line: n(1)?, col: n(2)? }))
    }

    /// Decode a call site row.
    fn site(&self, s: &Json) -> Result<Site> {
        let it = s.items();
        let n = |i: usize| -> Result<u32> {
            it.get(i).and_then(Json::as_int).and_then(|x| u32::try_from(x).ok()).ok_or_else(|| bad("malformed site"))
        };
        let text = it.get(3).and_then(Json::as_str).ok_or_else(|| bad("malformed site"))?;
        let kind =
            it.get(4).and_then(Json::as_str).and_then(SiteKind::parse).ok_or_else(|| bad("malformed site kind"))?;
        Ok(Site {
            caller: self.func(it.first().unwrap_or(&Json::Null))?,
            line: n(1)?,
            col: n(2)?,
            text: Name::new(text),
            kind,
        })
    }

    /// Decode an environment object.
    fn env(&self, state: &mut State, e: &Json) -> Result<crate::analysis::Env> {
        let Json::Obj(items) = e else {
            return Err(bad("an environment must be an object"));
        };
        let mut out = crate::analysis::Env::default();
        for (k, ids) in items {
            let v = self.toks(state, ids)?;
            out.insert(Name::new(k), v);
        }
        Ok(out)
    }
    /// Decode one row of the `values` table into `state`, whose parts are decoded already.
    fn value(&self, state: &mut State, row: &Json) -> Result<Decoded> {
        let r = row.items();
        let kind = r.first().and_then(Json::as_str).unwrap_or_default();
        if row_len(kind) != Some(r.len()) {
            return Err(bad(format!("unknown or malformed value row {}", row.compact())));
        }
        let is_receiver = |t: &Token| matches!(t, Token::ClassObj(_) | Token::Instance { .. });
        Ok(match kind {
            "node" => {
                let mut params: Vec<(Name, Vals)> = Vec::new();
                for p in r[2].items() {
                    let pi = p.items();
                    let name = pi.first().and_then(Json::as_str).ok_or_else(|| bad("malformed parameter"))?;
                    params.push((Name::new(name), self.toks(state, pi.get(1).unwrap_or(&Json::Null))?));
                }
                let parent = self.opt_node(&r[3])?;
                let merged = r[4].as_bool().ok_or_else(|| bad("malformed merged flag"))?;
                Decoded::Node(state.node_of(self.func(&r[1])?, &params, parent, merged))
            }
            "clo" => {
                let depth = r[3].as_int().and_then(|x| u32::try_from(x).ok()).ok_or_else(|| bad("malformed depth"))?;
                Decoded::Tok(state.values.closure(self.func(&r[1])?, self.opt_node(&r[2])?, depth))
            }
            "builtin" => {
                let name = r[1].as_str().ok_or_else(|| bad("malformed builtin"))?;
                let bound = r[2].items().iter().map(|b| self.toks(state, b)).collect::<Result<Vec<Vals>>>()?;
                let mut bound_kw = Vec::new();
                for kv in r[3].items() {
                    let it = kv.items();
                    let k = it.first().and_then(Json::as_str).ok_or_else(|| bad("malformed keyword"))?;
                    bound_kw.push((Name::new(k), self.toks(state, it.get(1).unwrap_or(&Json::Null))?));
                }
                Decoded::Tok(state.values.tok(Token::Builtin {
                    name: Name::new(name),
                    bound: bound.into(),
                    bound_kw: bound_kw.into(),
                }))
            }
            "class" => Decoded::Tok(state.values.tok(Token::ClassObj(self.cls(&r[1])?))),
            "inst" => {
                Decoded::Tok(state.values.tok(Token::Instance { cls: self.cls(&r[1])?, alloc: self.alloc(&r[2])? }))
            }
            "box" => {
                let alloc = self.alloc(&r[2])?.ok_or_else(|| bad("container token without an allocation site"))?;
                let kind = r[1].as_str().ok_or_else(|| bad("malformed box kind"))?;
                Decoded::Tok(state.values.tok(Token::Box { kind: Name::new(kind), alloc }))
            }
            "bound" => {
                let f = self.tok(&r[1])?;
                let recv = self.tok_of(state, &r[2], "receiver", is_receiver)?;
                Decoded::Tok(state.values.tok(Token::BoundMethod { func: f, receiver: recv }))
            }
            "classmethod" => Decoded::Tok(state.values.tok(Token::ClassMethod(self.tok(&r[1])?))),
            "staticmethod" => Decoded::Tok(state.values.tok(Token::StaticMethod(self.tok(&r[1])?))),
            "super" => {
                let recv = self.tok_of(state, &r[2], "receiver", is_receiver)?;
                Decoded::Tok(state.values.tok(Token::Super { start: self.cls(&r[1])?, receiver: recv }))
            }
            "property" => {
                let fget = self.toks(state, &r[1])?;
                let fset = self.toks(state, &r[2])?;
                let fdel = self.toks(state, &r[3])?;
                Decoded::Tok(state.values.tok(Token::Property { fget, fset, fdel }))
            }
            _ => {
                // "module"
                let name = r[1].as_str().ok_or_else(|| bad("malformed module"))?;
                let name = Name::new(name);
                if self.prog.module(name).is_none() {
                    return Err(bad(format!("unknown module '{name}'")));
                }
                Decoded::Tok(state.values.tok(Token::Module(name)))
            }
        })
    }
}

/// Return the length a row of kind `kind` must have, or None for an unknown kind.
fn row_len(kind: &str) -> Option<usize> {
    match kind {
        "node" => Some(5),
        "clo" | "builtin" | "property" => Some(4),
        "inst" | "box" | "bound" | "super" => Some(3),
        "class" | "classmethod" | "staticmethod" | "module" => Some(2),
        _ => None,
    }
}

/// Decode a `state_to_json` document for `prog`.
///
/// Function and class uids are resolved against `prog`. Returns `Error::Value` if the header
/// is not "callme-state" version `VERSION`, if the document was produced for another program
/// or version of it (the fingerprints differ), or if a row is malformed or names an unknown id.
pub fn state_from_json(prog: &Program, doc: &Json) -> Result<State> {
    if doc.get("format").and_then(Json::as_str) != Some(FORMAT)
        || doc.get("version").and_then(Json::as_int) != Some(VERSION)
    {
        return Err(bad(format!("not a {FORMAT} v{VERSION} document")));
    }
    if doc.get("program").and_then(Json::as_str) != Some(prog.fingerprint.as_str()) {
        return Err(bad("state was produced for a different program (or another version of it)"));
    }
    let max_ctx = doc
        .get("max_ctx")
        .and_then(Json::as_int)
        .and_then(|m| usize::try_from(m).ok())
        .ok_or_else(|| bad("missing max_ctx"))?;
    let flow = doc.get("flow_sensitive").and_then(Json::as_bool).ok_or_else(|| bad("missing flow_sensitive"))?;
    let mut state = State::new(max_ctx, Some(prog.fingerprint.clone()), flow);
    let mut d = Decoder {
        prog,
        funcs: prog.funcs.iter().map(|f| (f.sym.uid(), f.id)).collect(),
        classes: prog.classes.iter().map(|c| (c.sym.uid(), c.id)).collect(),
        vals: Vec::new(),
    };
    for row in field(doc, "values") {
        let decoded = d.value(&mut state, row)?;
        d.vals.push(decoded);
    }
    decode_tables(&d, &mut state, doc)?;
    state.changed = false;
    Ok(state)
}

/// Return the items of list field `k` of `doc`, or none when it is missing.
fn field<'j>(doc: &'j Json, k: &str) -> &'j [Json] {
    doc.get(k).map(Json::items).unwrap_or_default()
}

/// Call `f` with the two items of each `[a, b]` pair in list field `k` of `doc`, in order.
///
/// A missing item is passed as null, which every decoder rejects where a value is needed.
fn each_pair(doc: &Json, k: &str, mut f: impl FnMut(&Json, &Json) -> Result<()>) -> Result<()> {
    for x in field(doc, k) {
        let it = x.items();
        f(it.first().unwrap_or(&Json::Null), it.get(1).unwrap_or(&Json::Null))?;
    }
    Ok(())
}

/// Return the names in list `ns`, each of which must be a string (`what` names it otherwise).
fn names(ns: &Json, what: &str) -> Result<NameSet> {
    ns.items().iter().map(|n| n.as_str().map(Name::new).ok_or_else(|| bad(format!("malformed {what}")))).collect()
}

/// Fill the tables of the new `state` from `doc`, whose values `d` has decoded.
///
/// The nodes of `order` are registered as analysed (not fresh), and the box graph is rebuilt
/// from the decoded heap. The tables are decoded in a fixed order, as the values they intern
/// are numbered in that order.
fn decode_tables(d: &Decoder, state: &mut State, doc: &Json) -> Result<()> {
    for i in field(doc, "order") {
        let n = d.node(i)?;
        state.register(n);
    }
    state.fresh.clear(); // a saved state's nodes have been analysed
    each_pair(doc, "envs", |i, e| {
        let env = d.env(state, e)?;
        state.envs.insert(d.node(i)?, env);
        Ok(())
    })?;
    each_pair(doc, "ret", |i, t| {
        let v = d.toks(state, t)?;
        state.ret.insert(d.node(i)?, v);
        Ok(())
    })?;
    each_pair(doc, "entry", |i, e| {
        let env = d.env(state, e)?;
        state.entry.insert(d.node(i)?, env);
        Ok(())
    })?;
    each_pair(doc, "defaults", |i, e| {
        let env = d.env(state, e)?;
        let t = d.tok_of(state, i, "Closure", |t| matches!(t, Token::Closure { .. }))?;
        state.defaults.insert(t, env);
        Ok(())
    })?;
    for x in field(doc, "edges") {
        let it = x.items();
        if it.len() != 3 {
            return Err(bad("malformed edge"));
        }
        state.edges.insert(Edge { caller: d.node(&it[0])?, site: d.site(&it[1])?, callee: d.node(&it[2])? });
    }
    each_pair(doc, "class_attrs", |c, e| {
        let env = d.env(state, e)?;
        state.class_attrs.insert(d.cls(c)?, env);
        Ok(())
    })?;
    each_pair(doc, "class_must", |c, ns| {
        state.class_must.insert(d.cls(c)?, names(ns, "name")?);
        Ok(())
    })?;
    each_pair(doc, "inst_attrs", |i, e| {
        let env = d.env(state, e)?;
        let t = d.tok_of(state, i, "Instance", |t| matches!(t, Token::Instance { .. }))?;
        state.inst_attrs.insert(t, env);
        Ok(())
    })?;
    each_pair(doc, "heap", |i, t| {
        let v = d.toks(state, t)?;
        let b = d.tok_of(state, i, "Box", |t| matches!(t, Token::Box { .. }))?;
        state.heap.insert(b, v);
        Ok(())
    })?;
    state.rebuild_box_graph();
    each_pair(doc, "extern", |f, e| {
        let env = d.env(state, e)?;
        state.extern_.insert(d.func(f)?, env);
        Ok(())
    })?;
    each_pair(doc, "writes", |i, ws| {
        let mut w = crate::analysis::Writes::default();
        for fe in ws.items() {
            let it = fe.items();
            let env = d.env(state, it.get(1).unwrap_or(&Json::Null))?;
            w.insert(d.func(it.first().unwrap_or(&Json::Null))?, env);
        }
        state.writes.insert(d.node(i)?, w);
        Ok(())
    })?;
    each_pair(doc, "bases", |c, bs| {
        let slot = |slot: &Json| {
            slot.items()
                .iter()
                .map(|b| if matches!(b, Json::Null) { Ok(None) } else { d.cls(b).map(Some) })
                .collect::<Result<Slot>>()
        };
        let slots = bs.items().iter().map(slot).collect::<Result<Vec<Slot>>>()?;
        state.bases.insert(d.cls(c)?, slots);
        Ok(())
    })?;
    each_pair(doc, "metaclasses", |c, ms| {
        let metas = ms.items().iter().map(|m| d.cls(m)).collect::<Result<Vec<ClassId>>>()?;
        state.metaclasses.insert(d.cls(c)?, metas.into_iter().collect());
        Ok(())
    })?;
    each_pair(doc, "builtin_bases", |c, ks| {
        state.builtin_bases.insert(d.cls(c)?, names(ks, "box kind")?);
        Ok(())
    })?;
    each_pair(doc, "unknown_decos", |n, s| {
        state.unknown_decos.insert((d.node(n)?, d.site(s)?));
        Ok(())
    })
}

/// Write `state` to the file at `path` as a "callme-state" JSON document.
pub fn save_state(state: &State, prog: &Program, path: &str) -> Result<()> {
    std::fs::write(path, state_to_json(state, prog).compact()).map_err(|err| Error::Io { path: path.into(), err })
}

/// Read a state saved by `save_state` (or by the Python version) from `path`, for `prog`.
///
/// The state keeps its own `max_ctx` and flow mode. Returns `Error::Value` as
/// `state_from_json` does, e.g. when the source changed since the state was saved.
pub fn load_state(prog: &Program, path: &str) -> Result<State> {
    let text = std::fs::read_to_string(path).map_err(|err| Error::Io { path: path.into(), err })?;
    let doc = parse(&text).map_err(|e| bad(format!("{path}: {e}")))?;
    state_from_json(prog, &doc)
}

/// An (encode, decode) pair for one pass's state.
pub struct Codec {
    /// encode a pass state
    pub encode: fn(&dyn PassState, &Program) -> Result<Json>,
    /// decode a pass state for a program
    pub decode: fn(&Program, &Json) -> Result<Box<dyn PassState>>,
}

/// Encode the call graph pass state; an `Error::Type` if it is not a `State`.
fn encode_callgraph(state: &dyn PassState, prog: &Program) -> Result<Json> {
    let s = state
        .as_any()
        .downcast_ref::<State>()
        .ok_or_else(|| Error::Type(format!("callgraph state must be a State, not a {}", state.type_name())))?;
    Ok(state_to_json(s, prog))
}

/// Decode the call graph pass state.
fn decode_callgraph(prog: &Program, doc: &Json) -> Result<Box<dyn PassState>> {
    Ok(Box::new(state_from_json(prog, doc)?))
}

/// Return the codecs of the built-in passes, by pass name.
pub fn codecs() -> BTreeMap<String, Codec> {
    let mut m = BTreeMap::new();
    m.insert("callgraph".to_owned(), Codec { encode: encode_callgraph, decode: decode_callgraph });
    m
}

/// Encode a `Facts` store as a "callme-facts" document, each pass through its codec.
///
/// Returns `Error::Value` if a pass has no codec.
pub fn facts_to_json(facts: &Facts, prog: &Program, codecs: &BTreeMap<String, Codec>) -> Result<Json> {
    let mut missing: Vec<&String> = facts.states.keys().filter(|k| !codecs.contains_key(*k)).collect();
    if !missing.is_empty() {
        missing.sort();
        let names: Vec<String> = missing.iter().map(|m| format!("'{m}'")).collect();
        return Err(bad(format!("no codec for passes [{}]", names.join(", "))));
    }
    let mut states: IndexMap<String, Json> = IndexMap::new();
    for (k, v) in &facts.states {
        states.insert(k.clone(), (codecs[k].encode)(v.as_ref(), prog)?);
    }
    Ok(obj! {
        "format" => "callme-facts",
        "version" => Json::Int(VERSION),
        "program" => facts.program.as_str(),
        "states" => Json::Obj(states.into_iter().collect()),
    })
}

/// Decode a `facts_to_json` document for `prog`, each pass through its codec.
///
/// Returns `Error::Value` if it is not a "callme-facts" document for this program.
pub fn facts_from_json(prog: &Program, doc: &Json, codecs: &BTreeMap<String, Codec>) -> Result<Facts> {
    if doc.get("format").and_then(Json::as_str) != Some("callme-facts")
        || doc.get("program").and_then(Json::as_str) != Some(prog.fingerprint.as_str())
    {
        return Err(bad("not a callme-facts document for this program"));
    }
    let mut facts = Facts::new(prog.fingerprint.clone());
    if let Some(Json::Obj(states)) = doc.get("states") {
        for (k, v) in states {
            let codec = codecs.get(k).ok_or_else(|| bad(format!("no codec for pass '{k}'")))?;
            facts.states.insert(k.clone(), (codec.decode)(prog, v)?);
        }
    }
    Ok(facts)
}
