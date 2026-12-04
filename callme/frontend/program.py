"""The `Program`: what step 1 builds, with the per-function, per-class and per-module records.

`FuncInfo`, `ClassInfo` and `ModuleInfo` describe one definition each; `Sig` is a
function's signature. `builder.ProgramBuilder` fills them in.
"""
from __future__ import annotations

import ast
from dataclasses import dataclass, field

from ..model import CFG, ClassId, FuncId, Site
from .sites import make_site

FUNC_NODES = (ast.FunctionDef, ast.AsyncFunctionDef)
SCOPE_NODES = FUNC_NODES + (ast.Lambda, ast.ClassDef)
COMP_NODES = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
MODULE_NAME = "<module>"

ScopeNode = ast.FunctionDef | ast.AsyncFunctionDef | ast.Lambda | ast.ClassDef
CompNode = ast.ListComp | ast.SetComp | ast.DictComp | ast.GeneratorExp


@dataclass(frozen=True)
class Sig:
    """Signature of a function, as needed to bind call arguments to parameters.

    pos       positional parameters, positional-only ones included, in order
    kwonly    keyword-only parameters
    vararg    name of the `*args` parameter, or None
    kwarg     name of the `**kwargs` parameter, or None
    defaults  (parameter, default expression) pairs; the expressions are evaluated where the
              function is defined
    required  parameters without a default
    posonly   number of leading entries of `pos` that are positional-only (before `/`)
    """

    pos: tuple[str, ...]
    kwonly: tuple[str, ...]
    vararg: str | None
    kwarg: str | None
    defaults: tuple[tuple[str, ast.expr], ...]
    required: tuple[str, ...]
    posonly: int = 0
    pos_order: tuple[int, ...] = field(init=False, compare=False, repr=False)
    pos_var_order: tuple[int, ...] = field(init=False, compare=False, repr=False)
    kw_names: frozenset[str] = field(init=False, compare=False, repr=False)
    min_pos: int = field(init=False, compare=False, repr=False)
    req_kwonly: bool = field(init=False, compare=False, repr=False)
    has_kw_defaults: bool = field(init=False, compare=False, repr=False)

    def __post_init__(self) -> None:
        """Precompute sorted parameter orders and arity bounds for fast argument binding."""
        pos = self.pos
        order = tuple(sorted(range(len(pos)), key=pos.__getitem__))
        object.__setattr__(self, "pos_order", order)
        if self.vararg is not None:
            va = self.vararg
            var_order = tuple(sorted((*range(len(pos)), -1),
                                     key=lambda i: va if i < 0 else pos[i]))
        else:
            var_order = order
        object.__setattr__(self, "pos_var_order", var_order)
        object.__setattr__(self, "kw_names", frozenset(pos[self.posonly:]) | frozenset(self.kwonly))
        req = frozenset(self.required)
        min_pos = max((i + 1 for i, n in enumerate(pos) if n in req), default=0)
        object.__setattr__(self, "min_pos", min_pos)
        kwonly_set = frozenset(self.kwonly)
        object.__setattr__(self, "req_kwonly", any(n in req for n in self.kwonly))
        object.__setattr__(self, "has_kw_defaults", any(n in kwonly_set for n, _ in self.defaults))


@dataclass(eq=False)
class FuncInfo:
    """Everything the analysis knows statically about one function.

    kind       "module", "def" or "lambda"
    node       the AST node: the module, a def or a lambda
    parent     lexically enclosing function, or None for the module body; classes in between
               are skipped, as in Python's own scoping
    locals     names bound in the function's own scope, parameters included and names
               declared `global` or `nonlocal` excluded
    body       statements to run; a lambda's body is its single expression
    owner      class whose body defines the function directly, or None
    globals    names declared `global`, which are written in the module
    nonlocals  names declared `nonlocal`, which are written in an enclosing function
    must_writes  subset of `globals | nonlocals` assigned on every normal return path
    def_names  locals that an undecorated plain `def` of this scope binds (`scope_def_names`):
               the names a call can strongly kill through (info/docs/analysis.md §6)
    comps      comprehensions run by this function, by (line, col): each target name of the
               comprehension and the key its variable is stored under in the environment,
               `name@line:col`, which no identifier can clash with
    comp_keys  for a lambda inside a comprehension: the comprehension variables of its parent
               that its body reads, and their keys
    comp_captured  the keys of `comps` that some lambda reads (its `comp_keys`), which the
               summary must keep after the comprehension ends
    """

    id: FuncId
    kind: str  # "module" | "def" | "lambda"
    node: ast.AST
    parent: FuncId | None  # lexical parent function (classes are skipped)
    sig: Sig
    locals: frozenset[str]
    body: tuple[ast.AST, ...]
    owner: ClassId | None = None  # lexically enclosing class, if defined in a class body
    globals: frozenset[str] = frozenset()  # names declared `global` (written in the module)
    nonlocals: frozenset[str] = frozenset()  # names declared `nonlocal` (written in an outer def)
    must_writes: frozenset[str] = frozenset()  # globals / nonlocals assigned on every normal return
    def_names: frozenset[str] = frozenset()  # locals bound by an undecorated plain def
    comps: dict[tuple[int, int], dict[str, str]] = field(default_factory=dict)
    comp_keys: dict[str, str] = field(default_factory=dict)
    comp_captured: frozenset[str] = frozenset()


@dataclass(frozen=True)
class DataField:
    """One field that a class body declares, as `@dataclass` reads it from an annotation.

    name     the annotated name
    init     False for `field(init=False)`: the generated `__init__` takes no parameter for it
    kw_only  True after `_: KW_ONLY` or for `field(kw_only=True)`: a keyword-only parameter
    initvar  True for `InitVar[...]`: passed to `__post_init__`, never stored on the instance
    """

    name: str
    init: bool = True
    kw_only: bool = False
    initvar: bool = False


@dataclass(eq=False)
class ClassInfo:
    """Everything the analysis knows statically about one class definition.

    parent       function (or module body) whose code runs the class statement
    body         statements of the class body
    known_attrs  names annotated in the class body or assigned as `self.<name>` in its methods
    globals      names declared `global` in the class body
    nonlocals    names declared `nonlocal` in the class body
    fields       the fields the body declares if the class is a dataclass, in source order
                 (`scopes.class_fields`)
    must_attrs   the class attributes the body binds on every path through it, which hide
                 the bases' attributes of the same name (`scopes.class_must_attrs`)
    match_args   the names of a literal `__match_args__` that the body binds, or None
                 (`scopes.class_match_args`)
    """

    id: ClassId
    node: ast.ClassDef
    parent: FuncId  # lexical enclosing function (or module)
    body: tuple[ast.stmt, ...]
    known_attrs: frozenset[str] = frozenset()  # statically declared / self-assigned attrs
    globals: frozenset[str] = frozenset()  # names declared `global` in the class body
    nonlocals: frozenset[str] = frozenset()  # names declared `nonlocal` in the class body
    fields: tuple[DataField, ...] = ()
    must_attrs: frozenset[str] = frozenset()
    match_args: tuple[str, ...] | None = None


@dataclass(eq=False)
class ModuleInfo:
    """One module of the program: a source file, or a namespace package that has none.

    name            dotted module name, e.g. "pkg.util"
    file            source path, or None for a namespace package (a directory without `__init__.py`)
    func            id of the module body, or None for a namespace package
    package         True for a package; relative imports in its `__init__` resolve against itself
    exports         names that `from <name> import *` binds: the literal `__all__` when there is
                    one, otherwise every module-level name that does not start with "_"
    star_externals  external (non-program) modules whose `*` exports are re-exported by this
                    module (directly or transitively, when no literal `__all__` restricts them)
    future_annotations
                    True if the module has `from __future__ import annotations`, which keeps
                    its annotations from being evaluated
    """

    name: str
    file: str | None
    func: FuncId | None
    package: bool
    exports: frozenset[str] = frozenset()
    star_externals: frozenset[str] = frozenset()
    future_annotations: bool = False


@dataclass(eq=False)
class Program:
    """A parsed program: the functions, classes and CFGs of all its modules, keyed by id.

    file           path of the first entry file
    tree           AST of the first entry file
    module         id of the first entry's module body
    by_node        function id of each def, lambda and module node, keyed by `id(node)`
    class_by_node  class id of each class node, keyed by `id(node)`
    cfgs           one CFG per function
    fingerprint    hash of every file name and source; saved states are only valid for the
                   program with the same fingerprint
    modules        every module of the program by dotted name, namespace packages included
    entries        module bodies of the entry files, the roots of the analysis
    """

    file: str
    tree: ast.Module
    module: FuncId
    funcs: dict[FuncId, FuncInfo]
    by_node: dict[int, FuncId]
    classes: dict[ClassId, ClassInfo]
    class_by_node: dict[int, ClassId]
    cfgs: dict[FuncId, CFG] = field(default_factory=dict)  # one per function
    fingerprint: str = ""  # hash of file names + sources; identifies this program version
    modules: dict[str, ModuleInfo] = field(default_factory=dict)
    entries: tuple[FuncId, ...] = ()
    _site_cache: dict[tuple[int, str], Site] = field(default_factory=dict, repr=False)

    def site(self, caller: FuncId, node: ast.expr | ast.pattern, kind: str = "call") -> Site:
        """Return `make_site(caller, node, kind)`, computed once per AST node and kind.

        The interpreter builds the same sites (calls, attribute reads, operators, ...) on
        every visit of a function, and unparsing the AST is the costly part of a site.
        """
        key = (id(node), kind)
        cached = self._site_cache.get(key)
        if cached is None:
            cached = self._site_cache[key] = make_site(caller, node, kind)
        return cached

    def nesting_edges(self) -> list[tuple[FuncId, FuncId]]:
        """Return the function-identifier graph as (lexical parent, child) pairs."""
        return [(i.parent, i.id) for i in self.funcs.values() if i.parent is not None]

    def module_of(self, fid: FuncId | ClassId) -> ModuleInfo:
        """Return the module that defines function or class `fid`."""
        return self.modules[fid.module]

    def module_body(self, fid: FuncId | ClassId) -> FuncId:
        """Return the id of the module body that defines function or class `fid`."""
        body = self.module_of(fid).func
        assert body is not None, "a function is always defined in a module with a body"
        return body
