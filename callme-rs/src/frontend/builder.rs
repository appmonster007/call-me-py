//! Building a `Program` from parsed modules: ids, scopes, signatures, star imports and CFGs.
//!
//! `ProgramBuilder` takes one module at a time (`add_module`) and then links them (`finish`).
//! `build_program` uses it for a single source string; `loader` for files on disk.
//!
//! A module is parsed and walked on its own (`parse_and_walk_module`), with ids counted from 0,
//! and then merged (`ProgramBuilder::merge_module`), which shifts its ids past those of the
//! modules merged before. The loader parses the files of an import wave on several threads
//! this way and merges them in discovery order, so the ids are those of a sequential load.
//! `finish` builds the CFGs on several threads too.

use std::collections::BTreeMap;
use std::sync::Arc;

use indexmap::IndexMap;
use rustc_hash::{FxBuildHasher, FxHashMap, FxHashSet};
use sha2::{Digest, Sha256};

use crate::error::{Error, Result};
use crate::model::{CFG, ClassId, FuncId, SymId, module_name};
use crate::par;
use crate::syntax::Name;
use crate::syntax::ast::{ClassDef, Expr, FunctionDef, Lambda, Module, ScopeKey, Stmt};
use crate::syntax::parse_module;
use crate::syntax::walk::{NodeRef, walk};

use super::cfg::build_cfg;
use super::program::{
    ClassInfo, CompFrame, FuncInfo, FuncKind, MODULE_NAME, ModuleInfo, NameSet, Program, ScopeNode, Sig,
};
use super::scopes::{
    class_fields, class_known_attrs, class_match_args, class_must_attrs, comp_frame, make_sig, outer_parts,
    scope_decls, scope_def_names, scope_locals, scope_must_writes, walk_scope,
};

/// Return True if module `body` has `from __future__ import annotations`.
///
/// A future import may only come first, after the docstring, so only the leading statements
/// are read. With it, no annotation of the module is evaluated.
pub fn future_annotations(body: &[Stmt]) -> bool {
    for s in body {
        match s {
            Stmt::ImportFrom(x) if x.level == 0 && x.module.is_some_and(|m| &*m == "__future__") => {
                if x.names.iter().any(|a| &*a.name == "annotations") {
                    return true;
                }
            }
            Stmt::Expr(x) if x.value.as_str_constant().is_some() => {}
            _ => return false,
        }
    }
    false
}

/// Return the names a module lists in `__all__`, or None when it has no literal `__all__`.
///
/// Module-level `__all__ = [...]`, `__all__ += [...]`, `__all__.extend([...])` and
/// `__all__.append("x")` count, with string constants only. Any other write to `__all__`
/// makes it unknown, and None is returned.
pub fn module_all(body: &[Stmt]) -> Option<NameSet> {
    /// Return the strings of a literal list or tuple (or one string), or None.
    fn strings(e: &Expr) -> Option<Vec<Name>> {
        let elts: Vec<&Expr> = match e {
            Expr::List(x) | Expr::Tuple(x) => x.elts.iter().collect(),
            other => vec![other],
        };
        let out: Vec<Name> = elts.iter().filter_map(|x| x.as_str_constant()).map(Name::new).collect();
        (out.len() == elts.len()).then_some(out)
    }
    let is_all = |e: &Expr| matches!(e, Expr::Name(n) if &*n.id == "__all__");
    let mut names = NameSet::default();
    let mut seen = false;
    for n in walk_scope(body.iter().map(NodeRef::Stmt)) {
        let value: Option<&Expr> = match n {
            NodeRef::Stmt(Stmt::Assign(a)) if a.targets.iter().any(is_all) => Some(&a.value),
            NodeRef::Stmt(Stmt::AugAssign(a)) if is_all(&a.target) => Some(&a.value),
            NodeRef::Stmt(Stmt::AnnAssign(a)) if is_all(&a.target) => a.value.as_ref(),
            NodeRef::Expr(Expr::Call(c)) => match &*c.func {
                Expr::Attribute(at)
                    if is_all(&at.value) && matches!(&*at.attr, "extend" | "append") && c.args.len() == 1 =>
                {
                    Some(&c.args[0])
                }
                _ => continue,
            },
            _ => continue,
        };
        let found = strings(value?)?;
        seen = true;
        names.extend(found);
    }
    seen.then_some(names)
}

/// Return the absolute name of the module that an import in `current` names.
///
/// ```text
/// level   number of leading dots; 0 is an absolute import, which returns `module` itself
/// module  the dotted name after the dots, or None for `from . import x`
/// ```
///
/// A relative import counts from `current`'s package (`current` itself for a package).
/// Return None when it climbs above the top-level package, where Python raises `ImportError`.
pub fn absolute_module(current: &ModuleInfo, level: u32, module: Option<Name>) -> Option<Name> {
    if level == 0 {
        return module;
    }
    let pkg: &str = if current.package { &current.name } else { current.name.rsplit_once('.').map_or("", |(p, _)| p) };
    let parts: Vec<&str> = if pkg.is_empty() { Vec::new() } else { pkg.split('.').collect() };
    let up = (level - 1) as usize;
    if up >= parts.len() {
        return None;
    }
    let base = parts[..parts.len() - up].join(".");
    Some(Name::new(&match module {
        Some(m) => format!("{base}.{m}"),
        None => base,
    }))
}

/// Return a hash that is the same for two programs exactly when file names and sources match.
///
/// files  source text by file name, hashed in sorted order as `name\0source`, joined by `\0`
pub fn fingerprint(files: &BTreeMap<String, String>) -> String {
    let mut h = Sha256::new();
    for (i, (name, src)) in files.iter().enumerate() {
        if i > 0 {
            h.update(b"\0");
        }
        h.update(name.as_bytes());
        h.update(b"\0");
        h.update(src.as_bytes());
    }
    h.finalize().iter().map(|b| format!("{b:02x}")).collect()
}

/// Programs with fewer functions than this build their CFGs on one thread.
const CFG_PAR_MIN: usize = 128;

/// Number of consecutive functions a CFG thread takes at a time.
const CFG_CHUNK: usize = 16;

/// What `link_star_imports` and the loader need from a module's syntax tree, taken when the
/// module is parsed.
#[derive(Default)]
pub(crate) struct StarFacts {
    /// the module's literal `__all__`, if it has one
    pub literal_all: Option<NameSet>,
    /// `(level, module)` of each `from ... import *` in the module body
    pub star_imports: Vec<(u32, Option<Name>)>,
}

/// One parsed and walked module, with function and class ids counted from 0.
///
/// `parse_and_walk_module` builds it without a `ProgramBuilder`, so that several threads can
/// build them at once, and `ProgramBuilder::merge_module` adds it to the program.
pub(crate) struct ParsedModule {
    /// module dotted name
    pub name: Name,
    /// source file path recorded in ids
    pub filename: String,
    /// normalised source text
    pub source: String,
    /// whether this module is a package (`__init__.py`)
    pub package: bool,
    /// whether `from __future__ import annotations` is active
    pub future_annotations: bool,
    /// functions of this module, module body first, with 0-based local ids
    pub funcs: Vec<FuncInfo>,
    /// `(scope_key, local_func_id)` pairs for `by_node`
    pub by_node: Vec<(ScopeKey, FuncId)>,
    /// classes of this module, with 0-based local ids
    pub classes: Vec<ClassInfo>,
    /// `(scope_key, local_class_id)` pairs for `class_by_node`
    pub class_by_node: Vec<(ScopeKey, ClassId)>,
    /// its literal `__all__` and star imports
    pub stars: StarFacts,
}

/// Collects the functions, classes and modules of a program while its files are parsed.
#[derive(Default)]
pub struct ProgramBuilder {
    /// every function so far, indexed by id
    pub funcs: Vec<FuncInfo>,
    /// function id by scope key
    by_node: FxHashMap<ScopeKey, FuncId>,
    /// every class so far, indexed by id
    classes: Vec<ClassInfo>,
    /// class id by scope key
    class_by_node: FxHashMap<ScopeKey, ClassId>,
    /// module index by name; a file loaded under two names has two entries
    pub modules: IndexMap<Name, usize, FxBuildHasher>,
    /// the modules
    pub module_infos: Vec<ModuleInfo>,
    /// source by file name
    sources: BTreeMap<String, String>,
    /// the literal `__all__` and star imports of each module, by module index
    stars: Vec<StarFacts>,
}

/// The state of registering one module's functions and classes into 0-based local tables.
struct ModuleWalk<'b> {
    /// functions collected for this module, module body at index 0
    funcs: Vec<FuncInfo>,
    /// `(scope_key, local_func_id)` entries for this module
    by_node: Vec<(ScopeKey, FuncId)>,
    /// classes collected for this module
    classes: Vec<ClassInfo>,
    /// `(scope_key, local_class_id)` entries for this module
    class_by_node: Vec<(ScopeKey, ClassId)>,
    /// the module's file name, recorded in every id
    filename: &'b str,
    /// the module's dotted name, recorded in every id
    name: &'b str,
    /// names declared `global` inside class bodies of this module
    own_class_globals: NameSet,
}

impl ModuleWalk<'_> {
    /// Register a def or lambda under `qualname` and return its new local id.
    fn add(&mut self, node: ScopeNode, qualname: String, parent: FuncId, owner: Option<ClassId>) -> FuncId {
        let fid = FuncId(u32::try_from(self.funcs.len()).expect("fewer than 2^32 functions"));
        let (pos, key, kind) = match &node {
            ScopeNode::Def(d) => (d.pos, d.key, FuncKind::Def),
            ScopeNode::Lambda(l) => (l.pos, l.key, FuncKind::Lambda),
            ScopeNode::Module(_) => unreachable!("module bodies are added by parse_and_walk_module"),
        };
        let info = {
            let (args, body, is_plain_def) = match &node {
                ScopeNode::Def(d) => (&d.args, d.body.iter().map(NodeRef::Stmt).collect::<Vec<_>>(), !d.is_async),
                ScopeNode::Lambda(l) => (&l.args, vec![NodeRef::Expr(&l.body)], false),
                ScopeNode::Module(_) => unreachable!(),
            };
            let sig = make_sig(args);
            let mut params: Vec<Name> = sig.pos.iter().chain(&sig.kwonly).copied().collect();
            params.extend(sig.vararg);
            params.extend(sig.kwarg);
            let (glob, nonloc) = scope_decls(body.iter().copied());
            let tracked: NameSet = glob.iter().chain(&nonloc).copied().collect();
            let must = match &node {
                ScopeNode::Def(d) => scope_must_writes(is_plain_def, &d.body, &tracked),
                _ => NameSet::default(),
            };
            let locals = scope_locals(body.iter().copied(), &params);
            let def_names = scope_def_names(body.iter().copied(), &locals);
            FuncInfo {
                id: fid,
                sym: SymId::new(qualname, self.filename.to_owned(), pos.line, pos.col, self.name),
                kind,
                node,
                parent: Some(parent),
                sig,
                locals,
                owner,
                globals: glob,
                nonlocals: nonloc,
                must_writes: must,
                def_names,
                comps: FxHashMap::default(),
                comp_keys: CompFrame::new(),
                comp_captured: NameSet::default(),
            }
        };
        self.funcs.push(info);
        self.by_node.push((key, fid));
        fid
    }

    /// Register every function and class found under `node`.
    ///
    /// Each comprehension's variables are recorded on `parent` (`FuncInfo.comps`), and a
    /// lambda inside a comprehension records the ones it reads (`FuncInfo.comp_keys`).
    ///
    /// ```text
    /// prefix  qualname prefix of the scope being walked, e.g. "Outer.make."
    /// parent  function whose code runs `node`
    /// owner   class whose body `node` is directly in, if any
    /// comps   the comprehension variables visible at `node`, with their keys
    /// ```
    fn walk(
        &mut self,
        node: NodeRef<'_>,
        prefix: &str,
        parent: FuncId,
        owner: Option<ClassId>,
        comps: &[(Name, Name)],
    ) {
        match node {
            NodeRef::Expr(e @ (Expr::ListComp(_) | Expr::SetComp(_) | Expr::GeneratorExp(_) | Expr::DictComp(_))) => {
                self.walk_comp(e, prefix, parent, owner, comps);
            }
            NodeRef::Stmt(Stmt::FunctionDef(d)) => self.walk_def(node, d, prefix, parent, owner),
            NodeRef::Expr(Expr::Lambda(l)) => self.walk_lambda(node, l, prefix, parent, comps),
            NodeRef::Stmt(Stmt::ClassDef(c)) => self.walk_class(node, c, prefix, parent),
            other => other.for_each_child(&mut |c| self.walk(c, prefix, parent, owner, comps)),
        }
    }

    /// Record comprehension `e`'s variables on `parent` and walk its parts, each with the
    /// variables it sees: the first iterable runs outside, before any of them is bound.
    fn walk_comp(&mut self, e: &Expr, prefix: &str, parent: FuncId, owner: Option<ClassId>, comps: &[(Name, Name)]) {
        let (pos, gens, parts): (_, _, Vec<&Expr>) = match e {
            Expr::ListComp(c) | Expr::SetComp(c) | Expr::GeneratorExp(c) => (c.pos, &c.generators, vec![&*c.elt]),
            Expr::DictComp(c) => (c.pos, &c.generators, vec![&*c.key, &*c.value]),
            _ => unreachable!("walk_comp takes a comprehension"),
        };
        let frame = comp_frame(pos, gens);
        let mut inner: CompFrame = comps.iter().filter(|(n, _)| !frame.iter().any(|(m, _)| m == n)).copied().collect();
        inner.extend(frame.iter().copied());
        self.funcs[parent.index()].comps.insert(pos, frame);
        for n in parts {
            // in the order of the AST's fields
            self.walk(NodeRef::Expr(n), prefix, parent, owner, &inner);
        }
        for (i, g) in gens.iter().enumerate() {
            self.walk(NodeRef::Expr(&g.target), prefix, parent, owner, &inner);
            self.walk(NodeRef::Expr(&g.iter), prefix, parent, owner, if i > 0 { &inner } else { comps });
            for c in &g.ifs {
                self.walk(NodeRef::Expr(c), prefix, parent, owner, &inner);
            }
        }
    }

    /// Register def `d` (the statement `node`) and walk its decorators and defaults (run by
    /// `parent`) and its body. Lambdas in its default values are named `def.<lambda>`.
    fn walk_def(
        &mut self,
        node: NodeRef<'_>,
        d: &Arc<FunctionDef>,
        prefix: &str,
        parent: FuncId,
        owner: Option<ClassId>,
    ) {
        let fid = self.add(ScopeNode::Def(d.clone()), format!("{prefix}{}", d.name), parent, owner);
        let inner = format!("{}.", self.funcs[fid.index()].sym.qualname);
        for n in &d.decorator_list {
            self.walk(NodeRef::Expr(n), prefix, parent, None, &[]);
        }
        for n in &outer_parts(node)[d.decorator_list.len()..] {
            self.walk(*n, &inner, parent, None, &[]);
        }
        for s in &d.body {
            self.walk(NodeRef::Stmt(s), &inner, fid, None, &[]);
        }
    }

    /// Register lambda `l` (the expression `node`), with the comprehension variables of `comps`
    /// its body reads, and walk its defaults (run by `parent`) and its body.
    fn walk_lambda(
        &mut self,
        node: NodeRef<'_>,
        l: &Arc<Lambda>,
        prefix: &str,
        parent: FuncId,
        comps: &[(Name, Name)],
    ) {
        let fid = self.add(ScopeNode::Lambda(l.clone()), format!("{prefix}<lambda>@{}", l.pos.line), parent, None);
        if !comps.is_empty() {
            // the variables its body reads (its defaults run in the parent)
            let info = &self.funcs[fid.index()];
            let mut keys = CompFrame::new();
            for n in walk(NodeRef::Expr(&l.body)) {
                if let NodeRef::Expr(Expr::Name(x)) = n
                    && !info.locals.contains(&x.id)
                    && !keys.iter().any(|(m, _)| *m == x.id)
                    && let Some(&(_, key)) = comps.iter().find(|(m, _)| *m == x.id)
                {
                    keys.push((x.id, key));
                }
            }
            self.funcs[parent.index()].comp_captured.extend(keys.iter().map(|(_, k)| *k));
            self.funcs[fid.index()].comp_keys = keys;
        }
        for n in outer_parts(node) {
            self.walk(n, prefix, parent, None, comps);
        }
        self.walk(NodeRef::Expr(&l.body), prefix, fid, None, &[]);
    }

    /// Register class `c` (the statement `node`) and walk its decorators, bases and keywords
    /// (run by `parent`) and its body, whose defs become its methods.
    fn walk_class(&mut self, node: NodeRef<'_>, c: &Arc<ClassDef>, prefix: &str, parent: FuncId) {
        let cid = ClassId(u32::try_from(self.classes.len()).expect("fewer than 2^32 classes"));
        let sym = SymId::new(format!("{prefix}{}", c.name), self.filename.to_owned(), c.pos.line, c.pos.col, self.name);
        let (c_glob, c_nonloc) = scope_decls(c.body.iter().map(NodeRef::Stmt));
        self.own_class_globals.extend(c_glob.iter().copied());
        self.classes.push(ClassInfo {
            id: cid,
            sym,
            node: c.clone(),
            parent,
            known_attrs: class_known_attrs(&c.body),
            globals: c_glob,
            nonlocals: c_nonloc,
            fields: class_fields(&c.body),
            must_attrs: class_must_attrs(&c.body),
            match_args: class_match_args(&c.body),
        });
        self.class_by_node.push((c.key, cid));
        for n in outer_parts(node) {
            self.walk(n, prefix, parent, None, &[]);
        }
        let inner = format!("{prefix}{}.", c.name);
        for s in &c.body {
            self.walk(NodeRef::Stmt(s), &inner, parent, Some(cid), &[]);
        }
    }
}

/// Return the `FuncInfo` of the body of module `name`, parsed as `tree`, with id 0.
fn module_func(tree: &Arc<Module>, filename: &str, name: Name) -> FuncInfo {
    let body: Vec<NodeRef<'_>> = tree.body.iter().map(NodeRef::Stmt).collect();
    let locals = scope_locals(body.iter().copied(), &[]);
    let def_names = scope_def_names(body.iter().copied(), &locals);
    FuncInfo {
        id: FuncId(0),
        sym: SymId::new(MODULE_NAME.to_owned(), filename.to_owned(), 1, 0, &name),
        kind: FuncKind::Module,
        node: ScopeNode::Module(tree.clone()),
        parent: None,
        sig: Sig::default(),
        locals,
        owner: None,
        globals: NameSet::default(),
        nonlocals: NameSet::default(),
        must_writes: NameSet::default(),
        def_names,
        comps: FxHashMap::default(),
        comp_keys: CompFrame::new(),
        comp_captured: NameSet::default(),
    }
}

/// Return the literal `__all__` and the star imports of a module whose body is `body`.
fn star_facts(body: &[Stmt]) -> StarFacts {
    let mut star_imports = Vec::new();
    for n in walk_scope(body.iter().map(NodeRef::Stmt)) {
        if let NodeRef::Stmt(Stmt::ImportFrom(f)) = n
            && f.names.iter().any(|a| &*a.name == "*")
        {
            star_imports.push((f.level, f.module));
        }
    }
    StarFacts { literal_all: module_all(body), star_imports }
}

/// Parse `source` as module `name` and register its functions and classes in a `ParsedModule`,
/// with ids counted from 0; see `ProgramBuilder::add_module`.
///
/// It needs no `ProgramBuilder`, so several threads can parse modules at once. Returns
/// `Error::Syntax` for invalid source.
pub(crate) fn parse_and_walk_module(
    source: String,
    filename: String,
    name: Name,
    package: bool,
) -> Result<ParsedModule> {
    let tree = Arc::new(parse_module(&source).map_err(|err| Error::Syntax { file: filename.clone(), err })?);
    let mod_id = FuncId(0);
    let mut w = ModuleWalk {
        funcs: vec![module_func(&tree, &filename, name)],
        by_node: vec![(tree.key, mod_id)],
        classes: Vec::new(),
        class_by_node: Vec::new(),
        filename: &filename,
        name: &name,
        own_class_globals: NameSet::default(),
    };
    for s in &tree.body {
        w.walk(NodeRef::Stmt(s), "", mod_id, None, &[]);
    }
    let ModuleWalk { mut funcs, by_node, classes, class_by_node, own_class_globals, .. } = w;
    // `global x` makes x a module variable even if the module itself never assigns it
    let globals: Vec<Name> = funcs.iter().flat_map(|f| f.globals.iter().copied()).collect();
    funcs[0].locals.extend(globals);
    funcs[0].locals.extend(own_class_globals);
    Ok(ParsedModule {
        name,
        future_annotations: future_annotations(&tree.body),
        stars: star_facts(&tree.body),
        filename,
        source,
        package,
        funcs,
        by_node,
        classes,
        class_by_node,
    })
}

/// Return the CFG of each function in `funcs` and the fingerprint of `sources`.
///
/// `runs[i]` tells whether `funcs[i]` evaluates its annotations. Large programs build the CFGs
/// on several threads, and the fingerprint on one more.
fn build_cfgs_and_fingerprint(
    funcs: &[FuncInfo],
    runs: &[bool],
    sources: &BTreeMap<String, String>,
) -> (Vec<CFG>, String) {
    let parallel = funcs.len() >= CFG_PAR_MIN;
    let (fp, cfgs) = par::join(
        parallel,
        || fingerprint(sources),
        || par::map(funcs.len(), CFG_CHUNK, parallel, |i| build_cfg(&funcs[i], runs[i])),
    );
    (cfgs, fp)
}

impl ProgramBuilder {
    /// Start with no modules.
    pub fn new() -> ProgramBuilder {
        ProgramBuilder::default()
    }

    /// Return the module record at index `i`.
    pub fn module_info(&self, i: usize) -> &ModuleInfo {
        &self.module_infos[i]
    }

    /// Register namespace package `name`, which has no source of its own, and return its index.
    pub fn add_namespace(&mut self, name: Name) -> usize {
        let i = self.module_infos.len();
        self.module_infos.push(ModuleInfo {
            name,
            file: None,
            func: None,
            package: true,
            exports: NameSet::default(),
            star_externals: NameSet::default(),
            future_annotations: false,
        });
        self.stars.push(StarFacts::default());
        self.modules.insert(name, i);
        i
    }

    /// Return the literal `__all__` of module `i`, if it has one.
    pub(crate) fn literal_all(&self, i: usize) -> Option<&NameSet> {
        self.stars[i].literal_all.as_ref()
    }

    /// Add module `pm` to the program and return its index.
    ///
    /// Its function and class ids, counted from 0, are shifted past those already registered.
    pub(crate) fn merge_module(&mut self, pm: ParsedModule) -> usize {
        let f_base = u32::try_from(self.funcs.len()).expect("fewer than 2^32 functions");
        let c_base = u32::try_from(self.classes.len()).expect("fewer than 2^32 classes");
        let mod_id = FuncId(f_base);
        self.funcs.reserve(pm.funcs.len());
        for mut f in pm.funcs {
            f.id = FuncId(f.id.0 + f_base);
            f.parent = f.parent.map(|p| FuncId(p.0 + f_base));
            f.owner = f.owner.map(|c| ClassId(c.0 + c_base));
            self.funcs.push(f);
        }
        self.by_node.reserve(pm.by_node.len());
        for (k, fid) in pm.by_node {
            self.by_node.insert(k, FuncId(fid.0 + f_base));
        }
        self.classes.reserve(pm.classes.len());
        for mut c in pm.classes {
            c.id = ClassId(c.id.0 + c_base);
            c.parent = FuncId(c.parent.0 + f_base);
            self.classes.push(c);
        }
        self.class_by_node.reserve(pm.class_by_node.len());
        for (k, cid) in pm.class_by_node {
            self.class_by_node.insert(k, ClassId(cid.0 + c_base));
        }
        let i = self.module_infos.len();
        self.module_infos.push(ModuleInfo {
            name: pm.name,
            file: Some(pm.filename.clone()),
            func: Some(mod_id),
            package: pm.package,
            exports: NameSet::default(),
            star_externals: NameSet::default(),
            future_annotations: pm.future_annotations,
        });
        self.stars.push(pm.stars);
        self.modules.insert(pm.name, i);
        self.sources.insert(pm.filename, pm.source);
        i
    }

    /// Parse `source` as module `name` and register its functions and classes; return the
    /// module's index.
    ///
    /// Every def, async def and lambda gets a `FuncInfo`, and every class a `ClassInfo`. A
    /// qualname is the dotted path of enclosing defs and classes. A lambda is named
    /// `<lambda>@<line>`, and a lambda in a def's default values is put under that def.
    /// `filename` and `name` are recorded in every id. Returns `Error::Syntax` for invalid
    /// source.
    pub fn add_module(&mut self, source: &str, filename: &str, name: Name, package: bool) -> Result<usize> {
        let pm = parse_and_walk_module(source.to_owned(), filename.to_owned(), name, package)?;
        Ok(self.merge_module(pm))
    }

    /// Bind the names of every `from m import *` of a program module, and set `exports`.
    ///
    /// A star import makes the exported names module-level locals of the importer, so that
    /// `bind` and `lookup` see them. Star imports of star imports are followed until nothing
    /// is added. External (non-program) star imports are recorded on `ModuleInfo.star_externals`
    /// and propagated transitively so the interpreter can re-export stub module names.
    pub fn link_star_imports(&mut self) {
        let mut bodies: IndexMap<Name, FuncId, FxBuildHasher> = IndexMap::default();
        let mut literal: FxHashMap<Name, Option<&NameSet>> = FxHashMap::default();
        let mut stars: IndexMap<Name, Vec<Name>, FxBuildHasher> = IndexMap::default();
        let mut ext_stars: IndexMap<Name, NameSet, FxBuildHasher> = IndexMap::default();
        for (&name, &i) in &self.modules {
            let info = &self.module_infos[i];
            let Some(func) = info.func else {
                continue;
            };
            bodies.insert(name, func);
            literal.insert(name, self.stars[i].literal_all.as_ref());
            let mut bases = Vec::new();
            let mut exts = NameSet::default();
            for &(level, module) in &self.stars[i].star_imports {
                if let Some(base) = absolute_module(info, level, module)
                    && self.modules.contains_key(&base)
                {
                    bases.push(base);
                } else if level == 0
                    && let Some(m) = module
                {
                    exts.insert(m);
                }
            }
            stars.insert(name, bases);
            ext_stars.insert(name, exts);
        }
        let exports = |funcs: &[FuncInfo], name: Name| -> NameSet {
            let Some(&func) = bodies.get(&name) else {
                return NameSet::default(); // a namespace package
            };
            if let Some(Some(lit)) = literal.get(&name) {
                return (*lit).clone();
            }
            funcs[func.index()].locals.iter().filter(|n| !n.starts_with('_')).copied().collect()
        };
        let mut changed = true;
        while changed {
            changed = false;
            for (&name, bases) in &stars {
                let body = bodies[&name];
                let mut new = NameSet::default();
                for &b in bases {
                    new.extend(exports(&self.funcs, b));
                }
                let locals = &self.funcs[body.index()].locals;
                new.retain(|n| !locals.contains(n));
                if !new.is_empty() {
                    self.funcs[body.index()].locals.extend(new);
                    changed = true;
                }
                let mut new_ext = NameSet::default();
                for &b in bases {
                    if literal.get(&b).is_none_or(Option::is_none)
                        && let Some(es) = ext_stars.get(&b)
                    {
                        new_ext.extend(es.iter().copied());
                    }
                }
                let cur = ext_stars.entry(name).or_default();
                let before = cur.len();
                cur.extend(new_ext);
                if cur.len() > before {
                    changed = true;
                }
            }
        }
        let names: Vec<(Name, usize)> = self.modules.iter().map(|(n, i)| (*n, *i)).collect();
        for (name, i) in names {
            let e = exports(&self.funcs, name);
            self.module_infos[i].exports = e;
            self.module_infos[i].star_externals = if literal.get(&name).is_some_and(Option::is_some) {
                NameSet::default()
            } else {
                ext_stars.get(&name).cloned().unwrap_or_default()
            };
        }
    }

    /// Return, for each function, whether it evaluates its annotations: whether its module
    /// lacks `from __future__ import annotations`.
    fn annotation_runs(&self) -> Vec<bool> {
        let future: FxHashSet<&str> = self
            .modules
            .iter()
            .filter_map(|(&name, &i)| self.module_infos[i].future_annotations.then_some(name.as_str()))
            .collect();
        if future.is_empty() {
            return vec![true; self.funcs.len()];
        }
        self.funcs.iter().map(|f| !future.contains(f.sym.module.as_str())).collect()
    }

    /// Link star imports, build every CFG, and return the `Program` rooted at `entries`
    /// (module indices).
    pub fn finish(mut self, entries: &[usize]) -> Program {
        self.link_star_imports();
        let (cfgs, fp) = build_cfgs_and_fingerprint(&self.funcs, &self.annotation_runs(), &self.sources);
        let first = &self.module_infos[entries[0]];
        let file = first.file.clone().expect("entries are files");
        let module = first.func.expect("entries have bodies");
        let entry_funcs = entries.iter().filter_map(|&i| self.module_infos[i].func).collect();
        Program {
            file,
            module,
            funcs: self.funcs,
            by_node: self.by_node,
            classes: self.classes,
            class_by_node: self.class_by_node,
            cfgs,
            fingerprint: fp,
            modules: self.modules,
            module_infos: self.module_infos,
            entries: entry_funcs,
            site_cache: std::sync::Mutex::default(),
        }
    }
}

/// Parse `source` and return its `Program`, with ids, scopes, signatures and CFGs.
///
/// The program has one module, named after `filename` (`model::module_name`); its imports are
/// not followed. `filename` is recorded in every id and in the fingerprint. Returns
/// `Error::Syntax` for invalid source.
pub fn build_program(source: &str, filename: &str) -> Result<Program> {
    let mut b = ProgramBuilder::new();
    let stem = filename.rsplit('/').next().unwrap_or(filename);
    let stem = stem.rsplit_once('.').map_or(stem, |(s, _)| if s.is_empty() { stem } else { s });
    let i = b.add_module(source, filename, Name::new(&module_name(filename)), stem == "__init__")?;
    Ok(b.finish(&[i]))
}
