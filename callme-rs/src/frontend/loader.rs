//! Loading files: find the entry modules and every project module they import, transitively.
//!
//! Module names are resolved the way Python's path finder does: regular packages, plain
//! modules and namespace packages, searched along the search path. Paths are kept as the
//! strings `pathlib` would print, so that file names in ids match the Python version.
//!
//! The imports are followed breadth first, one wave at a time. The files found in a wave are
//! read, parsed and scanned for imports on several threads (`parse_jobs`), and then added to
//! the program in the order they were found, so ids do not depend on the threads.

use std::collections::VecDeque;
use std::path::Path;

use rustc_hash::FxHashMap;

use crate::error::{Error, Result};
use crate::par;
use crate::syntax::Name;
use crate::syntax::ast::{Expr, Module, Stmt};
use crate::syntax::lines::normalize_newlines;
use crate::syntax::tables::{BUILTIN_MODULE_NAMES, STDLIB_MODULE_NAMES};
use crate::syntax::walk::{NodeRef, walk};

use super::builder::{ParsedModule, ProgramBuilder, absolute_module, parse_and_walk_module};
use super::program::{Program, ScopeNode};

/// Return `p` normalised as `str(pathlib.PurePosixPath(p))` prints it.
///
/// Repeated slashes and `.` components are dropped; `..` is kept; "" becomes ".".
pub fn norm_path(p: &str) -> String {
    let absolute = p.starts_with('/');
    let parts: Vec<&str> = p.split('/').filter(|c| !c.is_empty() && *c != ".").collect();
    let body = parts.join("/");
    match (absolute, body.is_empty()) {
        (true, _) => format!("/{body}"),
        (false, true) => ".".into(),
        (false, false) => body,
    }
}

/// Return `dir / name` as `pathlib` prints it.
fn join(dir: &str, name: &str) -> String {
    norm_path(&format!("{dir}/{name}"))
}

/// Return `os.path.normpath(p)`: also folds `x/..` pairs.
fn normpath(p: &str) -> String {
    let absolute = p.starts_with('/');
    let mut out: Vec<&str> = Vec::new();
    for c in p.split('/') {
        match c {
            "" | "." => {}
            ".." if out.last().is_some_and(|l| *l != "..") => {
                out.pop();
            }
            ".." if absolute => {}
            c => out.push(c),
        }
    }
    let body = out.join("/");
    match (absolute, body.is_empty()) {
        (true, _) => format!("/{body}"),
        (false, true) => ".".into(),
        (false, false) => body,
    }
}

/// Return the parent of a normalised path (`PurePath.parent`).
fn parent(p: &str) -> String {
    match p.rsplit_once('/') {
        Some(("", _)) => "/".into(),
        Some((d, _)) => d.to_owned(),
        None => ".".into(),
    }
}

/// Return the last component of a path (`PurePath.name`).
fn file_name(p: &str) -> &str {
    p.rsplit('/').next().unwrap_or(p)
}

/// Return the last component without its suffix (`PurePath.stem`).
fn stem(p: &str) -> &str {
    let name = file_name(p);
    match name.rfind('.') {
        Some(i) if i > 0 && i + 1 < name.len() => &name[..i],
        _ => name,
    }
}

/// Return True if `p` is a regular file.
fn is_file(p: &str) -> bool {
    Path::new(p).is_file()
}

/// Return True if `p` is a directory.
fn is_dir(p: &str) -> bool {
    Path::new(p).is_dir()
}

/// Return the absolute, symlink-free form of `p` (`Path.resolve`), or `p` made absolute.
fn resolve(p: &str) -> String {
    match std::fs::canonicalize(p) {
        Ok(r) => r.to_string_lossy().into_owned(),
        Err(_) => std::env::current_dir().map_or_else(|_| p.to_owned(), |d| normpath(&format!("{}/{p}", d.display()))),
    }
}

/// Return True if `s` is a Python identifier (`str.isidentifier`).
fn is_identifier(s: &str) -> bool {
    let mut chars = s.chars();
    let Some(first) = chars.next() else {
        return false;
    };
    (first == '_' || first.is_alphabetic()) && chars.all(|c| c == '_' || c.is_alphanumeric())
}

/// Where a module was found on the search path.
///
/// ```text
/// file  its source file, or None for a namespace package
/// dirs  directories its submodules are searched in; empty for a module that is no package
/// ```
#[derive(Clone, Debug)]
struct Found {
    /// the source file
    file: Option<String>,
    /// directories of its submodules
    dirs: Vec<String>,
}

/// Return the import root and the dotted module name of the entry file at `path`.
///
/// The name is the file's stem, prefixed by every enclosing directory that is a package
/// (has an `__init__.py`), as pyright and mypy name a file; the first directory that is not
/// a package is the root. `main.py` is `main`, and `app/core.py` in package `app` is
/// `app.core` with root `.`.
pub fn entry_module(path: &str) -> (String, String) {
    let mut parts: Vec<String> = if stem(path) == "__init__" { Vec::new() } else { vec![stem(path).to_owned()] };
    let mut d = parent(path);
    while is_file(&join(&d, "__init__.py")) {
        let resolved = resolve(&d);
        let name = file_name(&resolved).to_owned();
        if name.is_empty() {
            break; // the file system root
        }
        parts.insert(0, name);
        d = normpath(&format!("{d}/.."));
    }
    (d, parts.join("."))
}

/// Return the module named by `__import__("m")` or `importlib.import_module("m")`, or None.
///
/// Only a string literal as the first argument counts, and relative names are skipped.
fn dynamic_import_name(e: &Expr) -> Option<Name> {
    let Expr::Call(c) = e else {
        return None;
    };
    let name = match &*c.func {
        Expr::Name(n) => n.id,
        Expr::Attribute(a) => a.attr,
        _ => return None,
    };
    if !matches!(&*name, "__import__" | "import_module") || c.args.is_empty() {
        return None;
    }
    let s = c.args[0].as_str_constant()?;
    (!s.starts_with('.')).then(|| Name::new(s))
}

/// One import statement or dynamic import found in a parsed module's syntax tree.
enum RawImport {
    /// `import name`
    Import(Name),
    /// `from <level><module> import <names>`
    ImportFrom {
        /// number of leading dots (0 for absolute imports)
        level: u32,
        /// dotted module name after the dots, if any
        module: Option<Name>,
        /// imported names (including `"*"` for star imports)
        names: Vec<Name>,
    },
    /// `__import__("name")` or `importlib.import_module("name")`
    Dynamic(Name),
}

/// Return every import in `tree`, in walk order, for `Loader::load_imports` to follow.
///
/// It runs on the thread that parsed the module, so the loader does not walk the tree again.
fn collect_imports(tree: &Module) -> Vec<RawImport> {
    let mut out = Vec::new();
    for n in walk(NodeRef::Module(tree)) {
        match n {
            NodeRef::Stmt(Stmt::Import(x)) => {
                for a in &x.names {
                    out.push(RawImport::Import(a.name));
                }
            }
            NodeRef::Stmt(Stmt::ImportFrom(x)) => {
                let names = x.names.iter().map(|a| a.name).collect();
                out.push(RawImport::ImportFrom { level: x.level, module: x.module, names });
            }
            NodeRef::Expr(e) => {
                if let Some(dyn_name) = dynamic_import_name(e) {
                    out.push(RawImport::Dynamic(dyn_name));
                }
            }
            _ => {}
        }
    }
    out
}

/// A wave with at least this many files is parsed on several threads.
const LOAD_PAR_FILES: usize = 8;

/// A wave of at least two files with at least this many bytes in all is parsed on several
/// threads.
const LOAD_PAR_BYTES: u64 = 16_384;

/// One source file to read, parse, walk and scan for imports, possibly on another thread.
struct LoadJob {
    /// filesystem path to read
    path: String,
    /// filename recorded in ids
    filename: String,
    /// dotted module name
    name: Name,
    /// whether the file is `__init__.py`
    package: bool,
}

/// The result of a `LoadJob`: the parsed module and its imports.
type LoadResult = Result<(ParsedModule, Vec<RawImport>)>;

/// Read, parse and walk the file of `job`, and collect its imports.
fn run_load_job(job: &LoadJob) -> LoadResult {
    let text = std::fs::read_to_string(&job.path).map_err(|err| Error::Io { path: job.path.clone(), err })?;
    let pm = parse_and_walk_module(normalize_newlines(&text), job.filename.clone(), job.name, job.package)?;
    let raw_imports = match &pm.funcs[0].node {
        ScopeNode::Module(tree) => collect_imports(tree),
        _ => Vec::new(),
    };
    Ok((pm, raw_imports))
}

/// Run every job of a wave, on several threads if the wave is big enough, and return the
/// results in job order.
fn parse_jobs(jobs: &[LoadJob]) -> Vec<LoadResult> {
    let big = || jobs.iter().map(|j| std::fs::metadata(&j.path).map_or(0, |m| m.len())).sum::<u64>() >= LOAD_PAR_BYTES;
    let parallel = jobs.len() >= LOAD_PAR_FILES || (jobs.len() >= 2 && big());
    par::map(jobs.len(), 1, parallel, |i| run_load_job(&jobs[i]))
}

/// A module found in the current wave, to be added to the program in the order found once
/// the wave's files are parsed.
enum PendingItem {
    /// merge parsed job `usize` from the current wave
    Module(usize),
    /// register a namespace package
    Namespace(Name),
    /// alias `name` to the already-registered module `target`
    Alias {
        /// new module name
        name: Name,
        /// previously registered module name for the same canonical file
        target: Name,
    },
}

/// Loads entry files and, transitively, every project module they import.
///
/// Modules are searched in the entry roots, then in the extra search path, the way Python's
/// path finder searches `sys.path`: in each directory a package (`name/__init__.py`) wins over
/// `name.py`, and a directory without `__init__.py` is a namespace package only if no regular
/// module is found anywhere. Submodules are searched in their package's directories.
///
/// A module is first reserved under its name when it is found (`need`), and added to the
/// program when its wave is flushed (`flush_pending`).
struct Loader {
    /// the program being built
    b: ProgramBuilder,
    /// (path, root, module name) of each entry file
    entries: Vec<(String, String, String)>,
    /// directories searched for top-level modules, without duplicates
    roots: Vec<String>,
    /// lookup results by module name
    found: FxHashMap<Name, Option<Found>>,
    /// module name by resolved source path
    by_file: FxHashMap<String, Name>,
    /// every module name found so far, added or pending, with its file (None for a namespace)
    reserved: FxHashMap<Name, Option<String>>,
    /// the imports of each added module, by module index, until `load_imports` follows them
    imports_by_mod: Vec<Vec<RawImport>>,
    /// the modules found in the current wave, in the order found
    pending_items: Vec<PendingItem>,
    /// the files of the current wave, to parse when it is flushed
    pending_jobs: Vec<LoadJob>,
    /// loaded modules whose imports are not followed yet
    todo: VecDeque<usize>,
}

impl Loader {
    /// Prepare to load `entries`, searching their roots and then `search_path`.
    fn new(entries: &[String], search_path: &[String]) -> Loader {
        let entries: Vec<(String, String, String)> = entries
            .iter()
            .map(|p| {
                let p = norm_path(p);
                let (root, name) = entry_module(&p);
                (p, root, name)
            })
            .collect();
        let mut roots: Vec<String> = Vec::new();
        for d in entries.iter().map(|(_, r, _)| r.clone()).chain(search_path.iter().map(|d| norm_path(d))) {
            if !roots.contains(&d) {
                roots.push(d);
            }
        }
        Loader {
            b: ProgramBuilder::new(),
            entries,
            roots,
            found: FxHashMap::default(),
            by_file: FxHashMap::default(),
            reserved: FxHashMap::default(),
            imports_by_mod: Vec::new(),
            pending_items: Vec::new(),
            pending_jobs: Vec::new(),
            todo: VecDeque::new(),
        }
    }

    /// Return where module `name` is, or None when it is not a project module (cached).
    ///
    /// Names of modules built into the interpreter are never project modules, and a top-level
    /// namespace directory never shadows a standard library module, which Python would find
    /// later on `sys.path`.
    fn find(&mut self, name: Name) -> Option<Found> {
        if let Some(f) = self.found.get(&name) {
            return f.clone();
        }
        let (parent, last) = name.rsplit_once('.').unwrap_or(("", &name));
        let dirs: Vec<String> = if !is_identifier(last) {
            Vec::new()
        } else if !parent.is_empty() {
            self.find(Name::new(parent)).map(|f| f.dirs).unwrap_or_default()
        } else if !BUILTIN_MODULE_NAMES.contains(&&*name) {
            self.roots.clone()
        } else {
            Vec::new()
        };
        let mut result: Option<Found> = None;
        let mut namespace: Vec<String> = Vec::new();
        for d in &dirs {
            let pkg = join(d, last);
            let init = join(&pkg, "__init__.py");
            if is_file(&init) {
                result = Some(Found { file: Some(init), dirs: vec![pkg] });
                break;
            }
            let module = join(d, &format!("{last}.py"));
            if is_file(&module) {
                result = Some(Found { file: Some(module), dirs: Vec::new() });
                break;
            }
            if is_dir(&pkg) {
                namespace.push(pkg);
            }
        }
        if result.is_none() && !namespace.is_empty() && (!parent.is_empty() || !STDLIB_MODULE_NAMES.contains(&&*name)) {
            result = Some(Found { file: None, dirs: namespace });
        }
        self.found.insert(name, result.clone());
        result
    }

    /// Queue module `name` and its parent packages if they are project modules.
    ///
    /// Return True if `name` is a module of the program. Newly discovered files are batched in
    /// `pending_jobs` and parsed in parallel when `flush_pending` runs.
    fn need(&mut self, name: Name) -> Result<bool> {
        if self.reserved.contains_key(&name) {
            return Ok(true);
        }
        let Some(loc) = self.find(name) else {
            return Ok(false);
        };
        if let Some((parent, _)) = name.rsplit_once('.') {
            self.need(Name::new(parent))?;
        }
        let Some(file) = loc.file else {
            self.reserved.insert(name, None);
            self.pending_items.push(PendingItem::Namespace(name));
            return Ok(true);
        };
        let key = resolve(&file);
        if let Some(&other) = self.by_file.get(&key) {
            // the same file under a second name: one module
            self.reserved.insert(name, Some(file));
            self.pending_items.push(PendingItem::Alias { name, target: other });
            return Ok(true);
        }
        let package = file_name(&file) == "__init__.py";
        self.reserve_load(&file, &file, name, package)?;
        Ok(true)
    }

    /// Reserve module `name` for the source file at `path` and queue it for the next parallel
    /// parse batch.
    ///
    /// Returns `Error::Value` if another file already is module `name`, as two entry files with
    /// the same name in different directories would be.
    fn reserve_load(&mut self, path: &str, filename: &str, name: Name, package: bool) -> Result<()> {
        if let Some(other) = self.reserved.get(&name) {
            let other_file = other.as_deref().unwrap_or("");
            return Err(Error::Value(format!("{filename} and {other_file} would both be module '{name}'")));
        }
        self.by_file.insert(resolve(path), name);
        self.reserved.insert(name, Some(filename.to_owned()));
        let job_idx = self.pending_jobs.len();
        self.pending_jobs.push(LoadJob { path: path.to_owned(), filename: filename.to_owned(), name, package });
        self.pending_items.push(PendingItem::Module(job_idx));
        Ok(())
    }

    /// Parse the files of the current wave (`pending_jobs`, see `parse_jobs`) and add its
    /// modules (`pending_items`) to the program in the order they were found.
    ///
    /// Each new module is queued in `todo` for its imports. Returns the first error of the
    /// wave's files, in that order.
    fn flush_pending(&mut self) -> Result<()> {
        if self.pending_items.is_empty() {
            return Ok(());
        }
        let items = std::mem::take(&mut self.pending_items);
        let jobs = std::mem::take(&mut self.pending_jobs);
        let mut results: Vec<Option<LoadResult>> = parse_jobs(&jobs).into_iter().map(Some).collect();
        for item in items {
            match item {
                PendingItem::Namespace(name) => {
                    let i = self.b.add_namespace(name);
                    debug_assert_eq!(i, self.imports_by_mod.len());
                    self.imports_by_mod.push(Vec::new());
                }
                PendingItem::Alias { name, target } => {
                    let i = self.b.modules[&target];
                    self.b.modules.insert(name, i);
                }
                PendingItem::Module(job_idx) => {
                    let (pm, raw_imports) = results[job_idx].take().expect("every load job ran")?;
                    let i = self.b.merge_module(pm);
                    debug_assert_eq!(i, self.imports_by_mod.len());
                    self.imports_by_mod.push(raw_imports);
                    self.todo.push_back(i);
                }
            }
        }
        Ok(())
    }

    /// Load every module that module `i` may import, in source order.
    ///
    /// Every scope counts: imports inside functions, `try` blocks and `if TYPE_CHECKING:`.
    /// `from X import n` also needs `X.n`, which may be a submodule, and a star import of a
    /// package needs the submodules its `__all__` lists. Dynamic imports count when they name
    /// the module with a string literal.
    fn load_imports(&mut self, i: usize) -> Result<()> {
        let imports = std::mem::take(&mut self.imports_by_mod[i]);
        if imports.is_empty() {
            return Ok(());
        }
        let info = self.b.module_info(i).clone();
        for imp in imports {
            match imp {
                RawImport::Import(name) | RawImport::Dynamic(name) => {
                    self.need(name)?;
                }
                RawImport::ImportFrom { level, module, names } => {
                    let Some(base) = absolute_module(&info, level, module) else {
                        continue;
                    };
                    self.need(base)?;
                    for attr in names {
                        if &*attr != "*" {
                            self.need(Name::new(&format!("{base}.{attr}")))?;
                        } else if self.need(base)? {
                            self.need_all(base)?;
                        }
                    }
                }
            }
        }
        Ok(())
    }

    /// Load the submodules of program module `base` that its literal `__all__` lists, in
    /// sorted order, for `from base import *`.
    ///
    /// If `base` was found in the current wave, the wave is flushed first, so that its
    /// `__all__` is known and the modules are found in the order of a sequential load.
    fn need_all(&mut self, base: Name) -> Result<()> {
        if !self.b.modules.contains_key(&base) {
            self.flush_pending()?;
        }
        let Some(all) = self.b.modules.get(&base).and_then(|&m| self.b.literal_all(m)) else {
            return Ok(());
        };
        let mut exported: Vec<Name> = all.iter().copied().collect();
        exported.sort();
        for x in exported {
            self.need(Name::new(&format!("{base}.{x}")))?;
        }
        Ok(())
    }

    /// Load the entries and every module they import, and return the `Program`.
    fn run(mut self) -> Result<Program> {
        let mut entry_names: Vec<Name> = Vec::with_capacity(self.entries.len());
        for (path, _, name) in self.entries.clone() {
            let key = resolve(&path);
            if let Some(&existing) = self.by_file.get(&key) {
                entry_names.push(existing);
                continue;
            }
            let name = Name::new(&name);
            if let Some((parent, _)) = name.rsplit_once('.') {
                self.need(Name::new(parent))?;
            }
            let package = file_name(&path) == "__init__.py";
            self.reserve_load(&path, &path, name, package)?;
            entry_names.push(name);
        }
        self.flush_pending()?;
        let entries: Vec<usize> = entry_names.iter().map(|n| self.b.modules[n]).collect();
        while !self.todo.is_empty() {
            let wave: Vec<usize> = self.todo.drain(..).collect();
            for i in wave {
                self.load_imports(i)?;
            }
            self.flush_pending()?;
        }
        Ok(self.b.finish(&entries))
    }
}

/// Read the UTF-8 Python entry files at `paths` and every project module they import.
///
/// Return one `Program` whose roots are the entries' module bodies. A module is named by its
/// dotted path relative to its import root (`entry_module`), and each file keeps the path it
/// was found under. Imports that name no file under the search path, such as the standard
/// library, stay external. Returns `Error::Syntax` for invalid source in any loaded file, and
/// `Error::Value` when `paths` is empty.
///
/// ```text
/// search_path  more directories to search for imported modules, after the entries' own
///              roots, as `PYTHONPATH` adds to `sys.path`
/// ```
pub fn parse_files(paths: &[String], search_path: &[String]) -> Result<Program> {
    if paths.is_empty() {
        return Err(Error::Value("parse_files needs at least one entry file".into()));
    }
    Loader::new(paths, search_path).run()
}

/// Read the file at `path` and every project module it imports; see `parse_files`.
pub fn parse_file(path: &str, search_path: &[String]) -> Result<Program> {
    parse_files(&[path.to_owned()], search_path)
}

#[cfg(test)]
mod tests {
    use super::{norm_path, normpath, parent, stem};

    #[test]
    fn paths_print_like_pathlib() {
        assert_eq!(norm_path("./a//b/./c.py"), "a/b/c.py");
        assert_eq!(norm_path(""), ".");
        assert_eq!(norm_path("../x"), "../x");
        assert_eq!(normpath("a/b/.."), "a");
        assert_eq!(normpath("./.."), "..");
        assert_eq!(normpath("../.."), "../..");
        assert_eq!(parent("main.py"), ".");
        assert_eq!(parent("a/b/main.py"), "a/b");
        assert_eq!(stem("a/__init__.py"), "__init__");
    }
}
