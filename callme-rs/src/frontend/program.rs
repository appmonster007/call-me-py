//! The `Program`: what step 1 builds, with the per-function, per-class and per-module records.
//!
//! `FuncInfo`, `ClassInfo` and `ModuleInfo` describe one definition each; `Sig` is a
//! function's signature. `builder::ProgramBuilder` fills them in.

use std::sync::{Arc, Mutex};

use indexmap::{IndexMap, IndexSet};
use rustc_hash::{FxBuildHasher, FxHashMap};

use crate::model::{CFG, ClassId, FuncId, IdTable, Site, SiteKind, SymId};
use crate::syntax::Name;
use crate::syntax::ast::{Arguments, ClassDef, Expr, FunctionDef, Lambda, Module, Pattern, Pos, ScopeKey, Stmt};
use crate::syntax::walk::NodeRef;

/// The qualname of a module body.
pub const MODULE_NAME: &str = "<module>";

/// A set of names, iterated in insertion order.
pub type NameSet = IndexSet<Name, FxBuildHasher>;

/// The variables of one comprehension: each target name, with the key its variable is stored
/// under in the environment (`name@line:col`, which no identifier can clash with).
pub type CompFrame = Vec<(Name, Name)>;

/// The locals that an undecorated plain `def` of a scope binds, each with its marker key
/// `"\0" + name` (`scopes::scope_def_names`, `Interp::holds_its_def`).
pub type DefNames = IndexMap<Name, Name, FxBuildHasher>;

/// Where a parameter's default value is: in `Arguments.defaults` or `Arguments.kw_defaults`.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum DefaultRef {
    /// index into `defaults`
    Pos(usize),
    /// index into `kw_defaults`
    Kw(usize),
}

/// Signature of a function, as needed to bind call arguments to parameters.
///
/// ```text
/// pos       positional parameters, positional-only ones included, in order
/// kwonly    keyword-only parameters
/// vararg    name of the `*args` parameter, or None
/// kwarg     name of the `**kwargs` parameter, or None
/// defaults  (parameter, default expression) pairs; the expressions are evaluated where the
///           function is defined
/// required  parameters without a default
/// posonly   number of leading entries of `pos` that are positional-only (before `/`)
/// ```
#[derive(Clone, Debug, Default)]
#[allow(missing_docs)]
pub struct Sig {
    pub pos: Vec<Name>,
    pub kwonly: Vec<Name>,
    pub vararg: Option<Name>,
    pub kwarg: Option<Name>,
    pub defaults: Vec<(Name, DefaultRef)>,
    pub required: Vec<Name>,
    pub posonly: usize,
    /// `(param_name, index_in_pos)` sorted by parameter name for fast positional binding
    pub pos_order: Vec<(Name, usize)>,
    /// `pos_order` merged with `(vararg, usize::MAX)` when `vararg` is present
    pub pos_var_order: Vec<(Name, usize)>,
    /// keyword-addressable parameter names (`pos[posonly..]` and `kwonly`)
    pub kw_names: NameSet,
    /// minimum positional arguments needed when no `*`/`**`/keywords are passed
    pub min_pos: usize,
    /// whether any keyword-only parameter is required
    pub req_kwonly: bool,
    /// whether any keyword-only parameter has a default
    pub has_kw_defaults: bool,
}

/// What a function is: a module body, a def or a lambda.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum FuncKind {
    /// a module body
    Module,
    /// a def or async def
    Def,
    /// a lambda
    Lambda,
}

impl FuncKind {
    /// Return "module", "def" or "lambda".
    pub fn as_str(self) -> &'static str {
        match self {
            FuncKind::Module => "module",
            FuncKind::Def => "def",
            FuncKind::Lambda => "lambda",
        }
    }
}

/// The syntax node of a function.
#[derive(Clone, Debug)]
pub enum ScopeNode {
    /// a module body
    Module(Arc<Module>),
    /// a def or async def
    Def(Arc<FunctionDef>),
    /// a lambda
    Lambda(Arc<Lambda>),
}

/// The code a function runs: statements, or a lambda's single expression.
#[derive(Clone, Copy, Debug)]
pub enum Body<'a> {
    /// a module's or def's statements
    Stmts(&'a [Stmt]),
    /// a lambda's body
    Expr(&'a Expr),
}

impl<'a> Body<'a> {
    /// Return the body as syntax nodes.
    pub fn nodes(self) -> Vec<NodeRef<'a>> {
        match self {
            Body::Stmts(s) => s.iter().map(NodeRef::Stmt).collect(),
            Body::Expr(e) => vec![NodeRef::Expr(e)],
        }
    }
}

/// Everything the analysis knows statically about one function.
///
/// ```text
/// kind       module, def or lambda
/// node       the syntax node: the module, a def or a lambda
/// parent     lexically enclosing function, or None for the module body; classes in between
///            are skipped, as in Python's own scoping
/// locals     names bound in the function's own scope, parameters included and names
///            declared `global` or `nonlocal` excluded
/// owner      class whose body defines the function directly, or None
/// globals    names declared `global`, which are written in the module
/// nonlocals  names declared `nonlocal`, which are written in an enclosing function
/// must_writes  subset of `globals | nonlocals` assigned on every normal return path
/// def_names  locals that an undecorated plain `def` of this scope binds, with their marker
///            keys: the names a call can strongly kill through (info/docs/analysis.md §6)
/// comps      comprehensions run by this function, by position, with their variables
/// comp_keys  for a lambda inside a comprehension: the comprehension variables of its parent
///            that its body reads, and their keys
/// comp_captured  the keys of `comps` that some lambda reads (its `comp_keys`), which the
///            summary must keep after the comprehension ends
/// ```
#[derive(Debug)]
#[allow(missing_docs)]
pub struct FuncInfo {
    pub id: FuncId,
    pub sym: SymId,
    pub kind: FuncKind,
    pub node: ScopeNode,
    pub parent: Option<FuncId>,
    pub sig: Sig,
    pub locals: NameSet,
    pub owner: Option<ClassId>,
    pub globals: NameSet,
    pub nonlocals: NameSet,
    pub must_writes: NameSet,
    pub def_names: DefNames,
    pub comps: FxHashMap<Pos, CompFrame>,
    pub comp_keys: CompFrame,
    pub comp_captured: NameSet,
}

impl FuncInfo {
    /// Return the code the function runs.
    pub fn body(&self) -> Body<'_> {
        match &self.node {
            ScopeNode::Module(m) => Body::Stmts(&m.body),
            ScopeNode::Def(d) => Body::Stmts(&d.body),
            ScopeNode::Lambda(l) => Body::Expr(&l.body),
        }
    }

    /// Return the parameter list of a def or lambda, or None for a module body.
    pub fn args(&self) -> Option<&Arguments> {
        match &self.node {
            ScopeNode::Module(_) => None,
            ScopeNode::Def(d) => Some(&d.args),
            ScopeNode::Lambda(l) => Some(&l.args),
        }
    }

    /// Return the default value expression `d` of one of the function's parameters.
    pub fn default_expr(&self, d: DefaultRef) -> &Expr {
        let a = self.args().expect("only defs and lambdas have defaults");
        match d {
            DefaultRef::Pos(i) => &a.defaults[i],
            DefaultRef::Kw(i) => a.kw_defaults[i].as_ref().expect("a keyword default"),
        }
    }

    /// Return True for an `async def`.
    pub fn is_async(&self) -> bool {
        matches!(&self.node, ScopeNode::Def(d) if d.is_async)
    }
}

/// One field that a class body declares, as `@dataclass` reads it from an annotation.
///
/// ```text
/// name     the annotated name
/// init     False for `field(init=False)`: the generated `__init__` takes no parameter for it
/// kw_only  True after `_: KW_ONLY` or for `field(kw_only=True)`: a keyword-only parameter
/// initvar  True for `InitVar[...]`: passed to `__post_init__`, never stored on the instance
/// ```
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
#[allow(missing_docs)]
pub struct DataField {
    pub name: Name,
    pub init: bool,
    pub kw_only: bool,
    pub initvar: bool,
}

/// Everything the analysis knows statically about one class definition.
///
/// ```text
/// parent       function (or module body) whose code runs the class statement
/// known_attrs  names annotated in the class body or assigned as `self.<name>` in its methods
/// globals      names declared `global` in the class body
/// nonlocals    names declared `nonlocal` in the class body
/// fields       the fields the body declares if the class is a dataclass, in source order
///              (`scopes::class_fields`)
/// must_attrs   the class attributes the body binds on every path through it, which hide
///              the bases' attributes of the same name (`scopes::class_must_attrs`)
/// match_args   the names of a literal `__match_args__` that the body binds, or None
///              (`scopes::class_match_args`)
/// ```
#[derive(Debug)]
#[allow(missing_docs)]
pub struct ClassInfo {
    pub id: ClassId,
    pub sym: SymId,
    pub node: Arc<ClassDef>,
    pub parent: FuncId,
    pub known_attrs: NameSet,
    pub globals: NameSet,
    pub nonlocals: NameSet,
    pub fields: Vec<DataField>,
    pub must_attrs: NameSet,
    pub match_args: Option<Vec<Name>>,
}

impl ClassInfo {
    /// Return the statements of the class body.
    pub fn body(&self) -> &[Stmt] {
        &self.node.body
    }
}

/// One module of the program: a source file, or a namespace package that has none.
///
/// ```text
/// file            source path, or None for a namespace package (a directory without `__init__.py`)
/// func            id of the module body, or None for a namespace package
/// package         True for a package; relative imports in its `__init__` resolve against itself
/// exports         names that `from <name> import *` binds: the literal `__all__` when there is
///                 one, otherwise every module-level name that does not start with "_"
/// star_externals  external (non-program) modules whose `*` exports are re-exported by this
///                 module (directly or transitively, when no literal `__all__` restricts them)
/// future_annotations
///                 True if the module has `from __future__ import annotations`, which keeps
///                 its annotations from being evaluated
/// ```
#[derive(Debug, Clone)]
#[allow(missing_docs)]
pub struct ModuleInfo {
    pub name: Name,
    pub file: Option<String>,
    pub func: Option<FuncId>,
    pub package: bool,
    pub exports: NameSet,
    pub star_externals: NameSet,
    pub future_annotations: bool,
}

/// A parsed program: the functions, classes and CFGs of all its modules.
///
/// ```text
/// file           path of the first entry file
/// module         id of the first entry's module body
/// by_node        function id of each def, lambda and module node, by scope key
/// class_by_node  class id of each class node, by scope key
/// cfgs           one CFG per function, indexed like `funcs`
/// fingerprint    hash of every file name and source; saved states are only valid for the
///                program with the same fingerprint
/// modules        every module of the program by dotted name, namespace packages included;
///                a file imported under two names is one module with two names
/// entries        module bodies of the entry files, the roots of the analysis
/// site_cache     the `Site` of each (expression or pattern, kind) the interpreter made, by
///                the node's address, which is stable while the program lives
/// ```
#[derive(Debug)]
#[allow(missing_docs)]
pub struct Program {
    pub file: String,
    pub module: FuncId,
    pub funcs: Vec<FuncInfo>,
    pub by_node: FxHashMap<ScopeKey, FuncId>,
    pub classes: Vec<ClassInfo>,
    pub class_by_node: FxHashMap<ScopeKey, ClassId>,
    pub cfgs: Vec<CFG>,
    pub fingerprint: String,
    pub modules: IndexMap<Name, usize, FxBuildHasher>,
    pub module_infos: Vec<ModuleInfo>,
    pub entries: Vec<FuncId>,
    pub site_cache: Mutex<FxHashMap<(usize, SiteKind), Site>>,
}

impl Program {
    /// Return `make_site(caller, e, kind)`, computed once per expression and kind.
    ///
    /// The interpreter makes the same implicit sites (attribute reads, operators, ...) every
    /// time it evaluates an expression, and unparsing is the costly part of a site.
    pub fn site(&self, caller: FuncId, e: &Expr, kind: SiteKind) -> Site {
        let key = (std::ptr::from_ref(e) as usize, kind);
        let mut cache = self.site_cache.lock().unwrap_or_else(std::sync::PoisonError::into_inner);
        *cache.entry(key).or_insert_with(|| super::sites::make_site(caller, e, kind))
    }

    /// Return `make_pattern_site(caller, p, kind)`, computed once per pattern and kind.
    pub fn pattern_site(&self, caller: FuncId, p: &Pattern, kind: SiteKind) -> Site {
        let key = (std::ptr::from_ref(p) as usize, kind);
        let mut cache = self.site_cache.lock().unwrap_or_else(std::sync::PoisonError::into_inner);
        *cache.entry(key).or_insert_with(|| super::sites::make_pattern_site(caller, p, kind))
    }

    /// Return the record of function `f`.
    pub fn func(&self, f: FuncId) -> &FuncInfo {
        &self.funcs[f.index()]
    }

    /// Return the record of class `c`.
    pub fn class(&self, c: ClassId) -> &ClassInfo {
        &self.classes[c.index()]
    }

    /// Return the CFG of function `f`.
    pub fn cfg(&self, f: FuncId) -> &CFG {
        &self.cfgs[f.index()]
    }

    /// Return the module named `name`, if the program has it.
    pub fn module(&self, name: Name) -> Option<&ModuleInfo> {
        self.modules.get(&name).map(|&i| &self.module_infos[i])
    }

    /// Return every (name, module) pair, alias names included, in load order.
    pub fn modules_by_name(&self) -> impl Iterator<Item = (Name, &ModuleInfo)> {
        self.modules.iter().map(|(n, &i)| (*n, &self.module_infos[i]))
    }

    /// Return the function-identifier graph as (lexical parent, child) pairs.
    pub fn nesting_edges(&self) -> Vec<(FuncId, FuncId)> {
        self.funcs.iter().filter_map(|i| i.parent.map(|p| (p, i.id))).collect()
    }

    /// Return the module that defines a function or class with identity `sym`.
    pub fn module_of(&self, sym: &SymId) -> &ModuleInfo {
        self.module(Name::new(&sym.module)).expect("every definition is in a module of the program")
    }

    /// Return the id of the module body that defines a function or class with identity `sym`.
    pub fn module_body(&self, sym: &SymId) -> FuncId {
        self.module_of(sym).func.expect("a function is always defined in a module with a body")
    }

    /// Return the function whose `full` id is `uid`, if any.
    pub fn func_by_uid(&self, uid: &str) -> Option<FuncId> {
        self.funcs.iter().find(|f| f.sym.uid() == uid).map(|f| f.id)
    }

    /// Return the class whose `full` id is `uid`, if any.
    pub fn class_by_uid(&self, uid: &str) -> Option<ClassId> {
        self.classes.iter().find(|c| c.sym.uid() == uid).map(|c| c.id)
    }
}

impl IdTable for Program {
    fn func_sym(&self, f: FuncId) -> &SymId {
        &self.funcs[f.index()].sym
    }

    fn class_sym(&self, c: ClassId) -> &SymId {
        &self.classes[c.index()].sym
    }
}
