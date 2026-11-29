//! Scope analysis: the locals, `global` / `nonlocal` declarations and must-writes of a scope.
//!
//! Everything here reads syntax only. `walk_scope` visits a scope's own nodes without entering
//! nested functions or classes, and the other functions are built on it.

use indexmap::IndexMap;
use rustc_hash::{FxBuildHasher, FxHashSet};

use crate::name;
use crate::syntax::Name;
use crate::syntax::ast::{
    Arguments, Comprehension, Const, Constant, Ctx, Expr, FunctionDef, NameExpr, Pattern, Pos, Stmt,
};
use crate::syntax::walk::{NodeRef, walk};

use super::program::{CompFrame, DataField, DefNames, DefaultRef, NameSet, Sig};

/// Return the parts of a def, lambda or class that run in the enclosing scope.
///
/// These are the decorators, default values and annotations (`def_annotations`), the base
/// classes and class keywords: they are evaluated where the definition is, not inside it.
/// Annotations are included even when `from __future__ import annotations` keeps them from
/// running, so a lambda in one is always registered. Other nodes have none.
pub fn outer_parts(n: NodeRef<'_>) -> Vec<NodeRef<'_>> {
    let mut out = Vec::new();
    match n {
        NodeRef::Stmt(Stmt::ClassDef(c)) => {
            out.extend(c.decorator_list.iter().map(NodeRef::Expr));
            out.extend(c.bases.iter().map(NodeRef::Expr));
            out.extend(c.keywords.iter().map(|k| NodeRef::Expr(&k.value)));
        }
        NodeRef::Stmt(Stmt::FunctionDef(d)) => {
            out.extend(d.decorator_list.iter().map(NodeRef::Expr));
            defaults(&d.args, &mut out);
            out.extend(def_annotations(d).into_iter().map(NodeRef::Expr));
        }
        NodeRef::Expr(Expr::Lambda(l)) => defaults(&l.args, &mut out),
        _ => {}
    }
    out
}

/// Add the default values of `a`, positional ones first, to `out`.
fn defaults<'a>(a: &'a Arguments, out: &mut Vec<NodeRef<'a>>) {
    out.extend(a.defaults.iter().map(NodeRef::Expr));
    out.extend(a.kw_defaults.iter().flatten().map(NodeRef::Expr));
}

/// Return the annotations of def `d` in the order CPython evaluates them.
///
/// That is the plain parameters, then the positional-only ones, `*args`, the keyword-only
/// ones, `**kwargs`, and the return annotation. They run after the default values, in the
/// enclosing scope, unless the module has `from __future__ import annotations`.
pub fn def_annotations(d: &FunctionDef) -> Vec<&Expr> {
    let a = &d.args;
    let params = a.args.iter().chain(&a.posonlyargs).chain(&a.vararg).chain(&a.kwonlyargs).chain(&a.kwarg);
    params.filter_map(|p| p.annotation.as_deref()).chain(d.returns.as_deref()).collect()
}

/// Return True for a def, lambda or class (a node that opens a scope).
pub fn is_scope_node(n: NodeRef<'_>) -> bool {
    matches!(n, NodeRef::Stmt(Stmt::FunctionDef(_) | Stmt::ClassDef(_)) | NodeRef::Expr(Expr::Lambda(_)))
}

/// Iterator over the nodes of one scope; see `walk_scope`.
pub struct WalkScope<'a> {
    /// nodes still to visit, the next one last
    stack: Vec<NodeRef<'a>>,
}

impl<'a> Iterator for WalkScope<'a> {
    type Item = NodeRef<'a>;

    fn next(&mut self) -> Option<NodeRef<'a>> {
        let n = self.stack.pop()?;
        let at = self.stack.len();
        if is_scope_node(n) {
            self.stack.extend(outer_parts(n));
        } else {
            n.for_each_child(&mut |c| self.stack.push(c));
        }
        self.stack[at..].reverse();
        Some(n)
    }
}

/// Return every node that belongs to one scope, in source order.
///
/// Nested defs, lambdas and classes are yielded, together with their parts that run in this
/// scope (`outer_parts`), but their bodies are not entered.
pub fn walk_scope<'a>(nodes: impl IntoIterator<Item = NodeRef<'a>>) -> WalkScope<'a> {
    let mut stack: Vec<NodeRef<'a>> = nodes.into_iter().collect();
    stack.reverse();
    WalkScope { stack }
}

/// Return the `Sig` of a function's parameter list.
pub fn make_sig(args: &Arguments) -> Sig {
    let pos: Vec<Name> = args.posonlyargs.iter().chain(&args.args).map(|a| a.arg).collect();
    let mut defaults: Vec<(Name, DefaultRef)> = Vec::new();
    let mut set = |name: Name, d: DefaultRef| match defaults.iter_mut().find(|(n, _)| *n == name) {
        Some(slot) => slot.1 = d,
        None => defaults.push((name, d)),
    };
    let first = pos.len() - args.defaults.len().min(pos.len());
    for (i, name) in pos[first..].iter().enumerate() {
        set(*name, DefaultRef::Pos(i));
    }
    let kwonly: Vec<Name> = args.kwonlyargs.iter().map(|a| a.arg).collect();
    for (i, (name, d)) in kwonly.iter().zip(&args.kw_defaults).enumerate() {
        if d.is_some() {
            set(*name, DefaultRef::Kw(i));
        }
    }
    let required: Vec<Name> =
        pos.iter().chain(&kwonly).filter(|n| !defaults.iter().any(|(d, _)| d == *n)).copied().collect();
    let vararg = args.vararg.as_ref().map(|a| a.arg);
    let posonly = args.posonlyargs.len();
    let mut pos_order: Vec<(Name, usize)> = pos.iter().enumerate().map(|(i, &n)| (n, i)).collect();
    pos_order.sort_by_key(|p| p.0);
    let pos_var_order = if let Some(va) = vararg {
        let mut v = pos_order.clone();
        v.push((va, usize::MAX));
        v.sort_by_key(|p| p.0);
        v
    } else {
        pos_order.clone()
    };
    let kw_names: NameSet = pos[posonly..].iter().chain(&kwonly).copied().collect();
    let min_pos =
        pos.iter().enumerate().filter(|(_, n)| required.contains(n)).map(|(i, _)| i + 1).max().unwrap_or(0);
    let req_kwonly = kwonly.iter().any(|n| required.contains(n));
    let has_kw_defaults = defaults.iter().any(|(n, _)| kwonly.contains(n));
    Sig {
        pos,
        kwonly,
        vararg,
        kwarg: args.kwarg.as_ref().map(|a| a.arg),
        defaults,
        required,
        posonly,
        pos_order,
        pos_var_order,
        kw_names,
        min_pos,
        req_kwonly,
        has_kw_defaults,
    }
}

/// Return the names that one `match` pattern node binds itself (not its sub-patterns).
pub fn pattern_names(n: NodeRef<'_>) -> Vec<Name> {
    match n {
        NodeRef::Pattern(Pattern::MatchAs { name, .. } | Pattern::MatchStar { name, .. }) => {
            name.iter().copied().collect()
        }
        NodeRef::Pattern(Pattern::MatchMapping { rest, .. }) => rest.iter().copied().collect(),
        _ => Vec::new(),
    }
}

/// Return the name an import alias binds: its `asname`, or the first part of its name.
pub fn alias_binding(name: Name, asname: Option<Name>) -> Name {
    asname.unwrap_or_else(|| match name.split_once('.') {
        Some((first, _)) => Name::new(first),
        None => name,
    })
}

/// Return the variables of a comprehension at `pos`, each with the key it is stored under.
///
/// The variables are the names its `for` targets bind, in every generator; `:=` targets are
/// not among them, since they bind in the enclosing scope. The key is `name@line:col`, with
/// the comprehension's position, so it cannot clash with an identifier or with the same name
/// in another comprehension.
pub fn comp_frame(pos: Pos, gens: &[Comprehension]) -> CompFrame {
    let mut out = CompFrame::new();
    for g in gens {
        for n in walk(NodeRef::Expr(&g.target)) {
            if let NodeRef::Expr(Expr::Name(x)) = n
                && matches!(x.ctx, Ctx::Store)
                && !out.iter().any(|(m, _)| *m == x.id)
            {
                out.push((x.id, Name::new(&format!("{}@{}:{}", x.id, pos.line, pos.col))));
            }
        }
    }
    out
}

/// Return the names local to one scope: its parameters and every name the scope binds.
///
/// Assignments, deletions, defs, classes, imports, `except ... as` and `match` captures
/// count; names declared `global` or `nonlocal` are removed. A comprehension's `for` targets
/// do not count, because they are local to the comprehension (`comp_frame`).
pub fn scope_locals<'a>(body: impl IntoIterator<Item = NodeRef<'a>>, params: &[Name]) -> NameSet {
    let mut names: NameSet = params.iter().copied().collect();
    let mut declared = NameSet::default();
    // the Name nodes that comprehension targets bind (a comprehension is visited before them)
    let mut comp_targets: FxHashSet<*const NameExpr> = FxHashSet::default();
    for n in walk_scope(body) {
        match n {
            NodeRef::Comprehension(c) => {
                for t in walk(NodeRef::Expr(&c.target)) {
                    if let NodeRef::Expr(Expr::Name(x)) = t {
                        comp_targets.insert(std::ptr::from_ref(x));
                    }
                }
            }
            NodeRef::Expr(Expr::Name(x)) if matches!(x.ctx, Ctx::Store | Ctx::Del) => {
                if !comp_targets.contains(&std::ptr::from_ref(x)) {
                    names.insert(x.id);
                }
            }
            NodeRef::Stmt(Stmt::FunctionDef(d)) => {
                names.insert(d.name);
            }
            NodeRef::Stmt(Stmt::ClassDef(c)) => {
                names.insert(c.name);
            }
            NodeRef::Stmt(Stmt::Import(i)) => {
                names.extend(i.names.iter().filter(|a| &*a.name != "*").map(|a| alias_binding(a.name, a.asname)));
            }
            NodeRef::Stmt(Stmt::ImportFrom(i)) => {
                names.extend(i.names.iter().filter(|a| &*a.name != "*").map(|a| alias_binding(a.name, a.asname)));
            }
            NodeRef::ExceptHandler(h) => {
                if let Some(name) = h.name {
                    names.insert(name);
                }
            }
            NodeRef::Stmt(Stmt::Global(g) | Stmt::Nonlocal(g)) => declared.extend(g.names.iter().copied()),
            _ => {}
        }
        names.extend(pattern_names(n));
    }
    names.retain(|n| !declared.contains(n));
    names
}

/// Return the locals of a scope that an undecorated plain `def` in that scope binds.
///
/// Only these names can hold a closure the analysis knows exactly: the one value is the def's
/// own closure until something else rebinds the name. Defs inside nested classes bind class
/// attributes and are not counted. Each name comes with its marker key, `"\0" + name`.
///
/// ```text
/// locals  the scope's locals (`scope_locals`); `global` / `nonlocal` names are not included
/// ```
pub fn scope_def_names<'a>(body: impl IntoIterator<Item = NodeRef<'a>>, locals: &NameSet) -> DefNames {
    let mut out = DefNames::default();
    for n in walk_scope(body) {
        if let NodeRef::Stmt(Stmt::FunctionDef(d)) = n
            && !d.is_async
            && d.decorator_list.is_empty()
            && locals.contains(&d.name)
        {
            out.entry(d.name).or_insert_with(|| Name::new(&format!("\0{}", d.name)));
        }
    }
    out
}

/// Return the names declared `global` and those declared `nonlocal` in one scope.
pub fn scope_decls<'a>(body: impl IntoIterator<Item = NodeRef<'a>>) -> (NameSet, NameSet) {
    let mut glob = NameSet::default();
    let mut nonloc = NameSet::default();
    for n in walk_scope(body) {
        match n {
            NodeRef::Stmt(Stmt::Global(g)) => glob.extend(g.names.iter().copied()),
            NodeRef::Stmt(Stmt::Nonlocal(g)) => nonloc.extend(g.names.iter().copied()),
            _ => {}
        }
    }
    (glob, nonloc)
}

/// Return the names in `tracked` directly bound by assignment target `t`.
fn target_names(t: &Expr, tracked: &NameSet, out: &mut NameSet) {
    match t {
        Expr::Name(x) => {
            if tracked.contains(&x.id) {
                out.insert(x.id);
            }
        }
        Expr::Tuple(x) | Expr::List(x) => {
            for e in &x.elts {
                target_names(e, tracked, out);
            }
        }
        Expr::Starred(x) => target_names(&x.value, tracked, out),
        _ => {}
    }
}

/// Return the names in `tracked` unconditionally assigned by simple statement `s`.
fn stmt_writes(s: &Stmt, tracked: &NameSet) -> NameSet {
    let mut out = NameSet::default();
    match s {
        Stmt::Assign(x) => {
            for t in &x.targets {
                target_names(t, tracked, &mut out);
            }
        }
        Stmt::AnnAssign(x) => {
            if x.value.is_some() {
                target_names(&x.target, tracked, &mut out);
            }
        }
        Stmt::FunctionDef(d) => {
            if tracked.contains(&d.name) {
                out.insert(d.name);
            }
        }
        Stmt::ClassDef(c) => {
            if tracked.contains(&c.name) {
                out.insert(c.name);
            }
        }
        Stmt::Import(i) => {
            out.extend(
                i.names
                    .iter()
                    .filter(|a| &*a.name != "*")
                    .map(|a| alias_binding(a.name, a.asname))
                    .filter(|n| tracked.contains(n)),
            );
        }
        Stmt::ImportFrom(i) => {
            out.extend(
                i.names
                    .iter()
                    .filter(|a| &*a.name != "*")
                    .map(|a| alias_binding(a.name, a.asname))
                    .filter(|n| tracked.contains(n)),
            );
        }
        _ => {}
    }
    out
}

/// Return every name in `tracked` deleted anywhere in `stmts` (within the same scope).
fn all_deletes(stmts: &[Stmt], tracked: &NameSet) -> NameSet {
    let mut out = NameSet::default();
    for n in walk_scope(stmts.iter().map(NodeRef::Stmt)) {
        if let NodeRef::Stmt(Stmt::Delete(d)) = n {
            for t in &d.targets {
                if let Expr::Name(x) = t
                    && tracked.contains(&x.id)
                {
                    out.insert(x.id);
                }
            }
        }
    }
    out
}

/// Return True if match pattern `pat` always matches any subject.
fn is_irrefutable(pat: &Pattern) -> bool {
    match pat {
        Pattern::MatchAs { pattern, .. } => pattern.is_none(),
        Pattern::MatchOr { patterns, .. } => patterns.iter().any(is_irrefutable),
        _ => false,
    }
}

/// Return the intersection of the non-empty list `sets`.
fn intersect(sets: &[NameSet]) -> NameSet {
    let mut out = sets[0].clone();
    for s in &sets[1..] {
        out.retain(|n| s.contains(n));
    }
    out
}

/// Return `a` without the names in `b`.
fn minus(a: &NameSet, b: &NameSet) -> NameSet {
    a.iter().filter(|n| !b.contains(*n)).copied().collect()
}

/// The state of `must_assigned`: the must-written sets at each `return`, and at each `break`
/// of the enclosing loops.
struct MustWrites<'t> {
    /// the names whose writes are tracked
    tracked: &'t NameSet,
    /// one set per `return` reached
    returns: Vec<NameSet>,
    /// per enclosing loop, one set per `break`
    loop_breaks: Vec<Vec<NameSet>>,
}

impl MustWrites<'_> {
    /// Return (must-written set at fallthrough, whether fallthrough is reachable).
    fn walk(&mut self, seq: &[Stmt], cur: NameSet) -> (NameSet, bool) {
        let mut cur = cur;
        for s in seq {
            match s {
                Stmt::Return(_) => {
                    self.returns.push(cur.clone());
                    return (cur, false);
                }
                Stmt::Raise(_) | Stmt::Continue(_) => return (cur, false),
                Stmt::Break(_) => {
                    if let Some(b) = self.loop_breaks.last_mut() {
                        b.push(cur.clone());
                    }
                    return (cur, false);
                }
                Stmt::If(x) => {
                    let (m1, l1) = self.walk(&x.body, cur.clone());
                    let (m2, l2) = self.walk(&x.orelse, cur.clone());
                    let live: Vec<NameSet> =
                        [(m1, l1), (m2, l2)].into_iter().filter(|(_, ok)| *ok).map(|(m, _)| m).collect();
                    if live.is_empty() {
                        return (cur, false);
                    }
                    cur = intersect(&live);
                }
                Stmt::For(_) | Stmt::While(_) => {
                    let (body, orelse) = match s {
                        Stmt::For(f) => (&f.body, &f.orelse),
                        Stmt::While(w) => (&w.body, &w.orelse),
                        _ => unreachable!(),
                    };
                    let head = minus(&cur, &all_deletes(body, self.tracked));
                    self.loop_breaks.push(Vec::new());
                    self.walk(body, head.clone());
                    let breaks = self.loop_breaks.pop().unwrap_or_default();
                    let (m_else, l_else) = self.walk(orelse, head);
                    let mut exits: Vec<NameSet> = if l_else { vec![m_else] } else { Vec::new() };
                    exits.extend(breaks);
                    if exits.is_empty() {
                        return (cur, false);
                    }
                    cur = intersect(&exits);
                }
                Stmt::Try(t) => {
                    let ret_mark = self.returns.len();
                    let body_dels = all_deletes(&t.body, self.tracked);
                    let h_start = minus(&cur, &body_dels);
                    let (m_body, l_body) = self.walk(&t.body, cur.clone());
                    let (m_else, l_else) = if l_body { self.walk(&t.orelse, m_body) } else { (m_body, false) };
                    let mut ends: Vec<(NameSet, bool)> = vec![(m_else, l_else)];
                    for h in &t.handlers {
                        ends.push(self.walk(&h.body, h_start.clone()));
                    }
                    let live: Vec<NameSet> = ends.into_iter().filter(|(_, ok)| *ok).map(|(m, _)| m).collect();
                    if t.finalbody.is_empty() {
                        if live.is_empty() {
                            return (cur, false);
                        }
                        cur = intersect(&live);
                    } else {
                        let fin_dels = all_deletes(&t.finalbody, self.tracked);
                        if !fin_dels.is_empty() {
                            for r in &mut self.returns[ret_mark..] {
                                *r = minus(r, &fin_dels);
                            }
                        }
                        if live.is_empty() {
                            self.walk(&t.finalbody, h_start);
                            return (cur, false);
                        }
                        let (c, ok) = self.walk(&t.finalbody, intersect(&live));
                        cur = c;
                        if !ok {
                            return (cur, false);
                        }
                    }
                }
                Stmt::With(w) => {
                    let base = minus(&cur, &all_deletes(&w.body, self.tracked));
                    let (m_body, l_body) = self.walk(&w.body, cur.clone());
                    cur = if l_body { base.iter().filter(|n| m_body.contains(*n)).copied().collect() } else { base };
                }
                Stmt::Match(m) => {
                    let mut ends: Vec<(NameSet, bool)> =
                        m.cases.iter().map(|c| self.walk(&c.body, cur.clone())).collect();
                    let exhaustive = m.cases.iter().any(|c| c.guard.is_none() && is_irrefutable(&c.pattern));
                    if !exhaustive {
                        ends.push((cur.clone(), true));
                    }
                    let live: Vec<NameSet> = ends.into_iter().filter(|(_, ok)| *ok).map(|(m, _)| m).collect();
                    if live.is_empty() {
                        return (cur, false);
                    }
                    cur = intersect(&live);
                }
                Stmt::Delete(d) => {
                    let dels: NameSet = d
                        .targets
                        .iter()
                        .filter_map(|t| match t {
                            Expr::Name(x) if self.tracked.contains(&x.id) => Some(x.id),
                            _ => None,
                        })
                        .collect();
                    if !dels.is_empty() {
                        cur = minus(&cur, &dels);
                    }
                }
                _ => {
                    let writes = stmt_writes(s, self.tracked);
                    if !writes.is_empty() {
                        cur.extend(writes);
                    }
                }
            }
        }
        (cur, true)
    }
}

/// Return the names in `tracked` that a function definitely assigns on every normal-return
/// path.
///
/// Only a plain (not async) def counts, and not a generator, because calling those does not
/// run their body right away.
///
/// is_plain_def  True for a def that is not async
pub fn scope_must_writes(is_plain_def: bool, body: &[Stmt], tracked: &NameSet) -> NameSet {
    if tracked.is_empty() || !is_plain_def {
        return NameSet::default();
    }
    let yields = walk_scope(body.iter().map(NodeRef::Stmt))
        .any(|n| matches!(n, NodeRef::Expr(Expr::Yield(_) | Expr::YieldFrom(_))));
    if yields {
        return NameSet::default();
    }
    must_assigned(body, tracked)
}

/// Return the class attributes that a class body binds on every path through it.
///
/// Such an attribute hides the bases' attributes of the same name; one bound under an `if`,
/// in a loop, or deleted again, does not (`State::lookup_class_attr`). Names declared `global`
/// or `nonlocal` are not class attributes.
pub fn class_must_attrs(body: &[Stmt]) -> NameSet {
    must_assigned(body, &scope_locals(body.iter().map(NodeRef::Stmt), &[]))
}

/// Return the names in `tracked` that `stmts` assign on every path that ends normally.
///
/// A path ends normally at a `return` or by falling off the end; one that raises does not
/// count. Loops, `with` blocks and `try` handlers are treated conservatively, so the result
/// is always an under-approximation of the guaranteed writes. A later `del` removes a name.
pub fn must_assigned(stmts: &[Stmt], tracked: &NameSet) -> NameSet {
    let mut w = MustWrites { tracked, returns: Vec::new(), loop_breaks: Vec::new() };
    let (end_must, falls_through) = w.walk(stmts, NameSet::default());
    let mut exits = w.returns;
    if falls_through {
        exits.push(end_must);
    }
    if exits.is_empty() { NameSet::default() } else { intersect(&exits) }
}

/// Return the last name of annotation `e` without its subscript, as `dataclasses` matches it.
///
/// `ClassVar[int]`, `typing.ClassVar` and the string `"typing.ClassVar[int]"` all give
/// "ClassVar". Other expressions give None.
pub fn annotation_head(e: &Expr) -> Option<Name> {
    match e {
        Expr::Subscript(s) => annotation_head(&s.value),
        Expr::Attribute(a) => Some(a.attr),
        Expr::Name(n) => Some(n.id),
        Expr::Constant(Constant { value: Const::Str(s), .. }) => string_head(s).map(Name::new),
        _ => None,
    }
}

/// Return the name a string annotation starts with, after an optional `module.` prefix.
///
/// This is the match `dataclasses` makes with `^(?:\s*(\w+)\s*\.)?\s*(\w+)`.
fn string_head(s: &str) -> Option<&str> {
    fn word(s: &str) -> &str {
        let end = s.find(|c: char| !(c.is_alphanumeric() || c == '_')).unwrap_or(s.len());
        &s[..end]
    }
    let s = s.trim_start();
    let first = word(s);
    if first.is_empty() {
        return None;
    }
    let rest = s[first.len()..].trim_start();
    if let Some(after) = rest.strip_prefix('.') {
        let second = word(after.trim_start());
        if !second.is_empty() {
            return Some(second);
        }
    }
    Some(first)
}

/// Return the dataclass fields that class body `body` declares, in source order.
///
/// Every `name: T` of the class scope is a field, as `__annotations__` lists it, except
/// `ClassVar` ones and the `_: KW_ONLY` marker, which makes the fields after it keyword-only.
/// A value `field(...)` (or `dataclasses.field(...)`) sets `init` and `kw_only` from literal
/// keywords; other values leave the defaults. A name annotated twice keeps its first place.
pub fn class_fields(body: &[Stmt]) -> Vec<DataField> {
    let mut out: IndexMap<Name, DataField, FxBuildHasher> = IndexMap::default();
    let mut kw_only = false;
    for n in walk_scope(body.iter().map(NodeRef::Stmt)) {
        let NodeRef::Stmt(Stmt::AnnAssign(a)) = n else {
            continue;
        };
        let Expr::Name(target) = &a.target else {
            continue;
        };
        if !a.simple {
            continue;
        }
        let head = annotation_head(&a.annotation);
        if head == Some(name!("ClassVar")) {
            continue;
        }
        if head == Some(name!("KW_ONLY")) {
            kw_only = true;
            continue;
        }
        let (mut init, mut kw) = (true, kw_only);
        if let Some(Expr::Call(c)) = &a.value
            && annotation_head(&c.func) == Some(name!("field"))
        {
            for k in &c.keywords {
                if let Expr::Constant(Constant { value: Const::Bool(b), .. }) = k.value {
                    if k.arg == Some(name!("init")) {
                        init = b;
                    } else if k.arg == Some(name!("kw_only")) {
                        kw = b;
                    }
                }
            }
        }
        let field = DataField { name: target.id, init, kw_only: kw, initvar: head == Some(name!("InitVar")) };
        out.insert(target.id, field);
    }
    out.into_values().collect()
}

/// Return the names of the literal `__match_args__` that a class body binds, or None.
///
/// The body must bind `__match_args__` once, at its top level, to a tuple or list of string
/// constants. Any other binding, or none, gives None: the names are then unknown statically.
pub fn class_match_args(body: &[Stmt]) -> Option<Vec<Name>> {
    let target = name!("__match_args__");
    let mut count = 0;
    for n in walk_scope(body.iter().map(NodeRef::Stmt)) {
        let binds = match n {
            NodeRef::Expr(Expr::Name(x)) => x.id == target && x.ctx != Ctx::Load,
            NodeRef::Stmt(Stmt::FunctionDef(d)) => d.name == target,
            NodeRef::Stmt(Stmt::ClassDef(c)) => c.name == target,
            NodeRef::Alias(a) => a.asname.unwrap_or(a.name) == target,
            _ => false,
        };
        if binds {
            count += 1;
        }
    }
    if count != 1 {
        return None;
    }
    for s in body {
        let value = match s {
            Stmt::Assign(a) if matches!(a.targets.as_slice(), [Expr::Name(x)] if x.id == target) => Some(&a.value),
            Stmt::AnnAssign(a) if matches!(&a.target, Expr::Name(x) if x.id == target) => a.value.as_ref(),
            _ => None,
        };
        if let Some(Expr::Tuple(x) | Expr::List(x)) = value {
            let names: Vec<Name> = x
                .elts
                .iter()
                .filter_map(|e| match e {
                    Expr::Constant(Constant { value: Const::Str(s), .. }) => Some(Name::new(s)),
                    _ => None,
                })
                .collect();
            return (names.len() == x.elts.len()).then_some(names);
        }
    }
    None
}

/// Return the names annotated in a class body or assigned as `self.<name>` in its methods.
pub fn class_known_attrs(body: &[Stmt]) -> NameSet {
    let mut names = NameSet::default();
    for n in walk_scope(body.iter().map(NodeRef::Stmt)) {
        match n {
            NodeRef::Stmt(Stmt::AnnAssign(a)) => {
                if let Expr::Name(x) = &a.target {
                    names.insert(x.id);
                }
            }
            NodeRef::Stmt(Stmt::FunctionDef(d)) => {
                let Some(self_name) = d.args.posonlyargs.iter().chain(&d.args.args).next().map(|a| a.arg) else {
                    continue;
                };
                for inner in walk_scope(d.body.iter().map(NodeRef::Stmt)) {
                    if let NodeRef::Expr(Expr::Attribute(at)) = inner
                        && at.ctx == Ctx::Store
                        && let Expr::Name(v) = &*at.value
                        && v.id == self_name
                    {
                        names.insert(at.attr);
                    }
                }
            }
            _ => {}
        }
    }
    names
}
