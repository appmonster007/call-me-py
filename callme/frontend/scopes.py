"""Scope analysis: the locals, `global` / `nonlocal` declarations and must-writes of a scope.

Everything here reads syntax only. `walk_scope` visits a scope's own nodes without entering
nested functions or classes, and the other functions are built on it.
"""
from __future__ import annotations

import ast
import re
from collections.abc import Iterable, Iterator, Sequence

from .program import FUNC_NODES, SCOPE_NODES, CompNode, DataField, ScopeNode, Sig

_ANNOTATION_HEAD = re.compile(r"^(?:\s*\w+\s*\.)?\s*(\w+)")  # as dataclasses reads strings


def outer_parts(n: ScopeNode) -> list[ast.expr]:
    """Return the parts of a def, lambda or class that run in the enclosing scope.

    These are the decorators, default values and annotations (`def_annotations`), the base
    classes and class keywords: they are evaluated where the definition is, not inside it.
    Annotations are included even when `from __future__ import annotations` keeps them from
    running, so a lambda in one is always registered.
    """
    if isinstance(n, ast.ClassDef):
        return [*n.decorator_list, *n.bases, *[k.value for k in n.keywords]]
    a = n.args  # FunctionDef / AsyncFunctionDef / Lambda
    if isinstance(n, ast.Lambda):
        return [*a.defaults, *[d for d in a.kw_defaults if d is not None]]
    return [*n.decorator_list, *a.defaults, *[d for d in a.kw_defaults if d is not None],
            *def_annotations(n)]


def def_annotations(n: ast.FunctionDef | ast.AsyncFunctionDef) -> list[ast.expr]:
    """Return the annotations of def `n` in the order CPython evaluates them.

    That is the plain parameters, then the positional-only ones, `*args`, the keyword-only
    ones, `**kwargs`, and the return annotation. They run after the default values, in the
    enclosing scope, unless the module has `from __future__ import annotations`.
    """
    a = n.args
    params = [*a.args, *a.posonlyargs, *([a.vararg] if a.vararg else []), *a.kwonlyargs,
              *([a.kwarg] if a.kwarg else [])]
    out = [p.annotation for p in params if p.annotation is not None]
    return out + ([n.returns] if n.returns is not None else [])


def walk_scope(nodes: Iterable[ast.AST]) -> Iterator[ast.AST]:
    """Yield every AST node that belongs to one scope, in source order.

    Nested defs, lambdas and classes are yielded, together with their parts that run in this
    scope (`outer_parts`), but their bodies are not entered.
    """
    stack: list[ast.AST] = list(reversed(list(nodes)))
    while stack:
        n = stack.pop()
        yield n
        if isinstance(n, SCOPE_NODES):
            stack.extend(reversed(outer_parts(n)))
        else:
            stack.extend(reversed(list(ast.iter_child_nodes(n))))


def make_sig(args: ast.arguments) -> Sig:
    """Return the `Sig` of a function's argument list."""
    pos = [a.arg for a in args.posonlyargs + args.args]
    defaults: dict[str, ast.expr] = {}
    for name, d in zip(pos[len(pos) - len(args.defaults):], args.defaults):
        defaults[name] = d
    kwonly = [a.arg for a in args.kwonlyargs]
    for name, d in zip(kwonly, args.kw_defaults):
        if d is not None:
            defaults[name] = d
    required = tuple(n for n in pos + kwonly if n not in defaults)
    return Sig(
        tuple(pos), tuple(kwonly),
        args.vararg.arg if args.vararg else None,
        args.kwarg.arg if args.kwarg else None,
        tuple(defaults.items()), required, len(args.posonlyargs),
    )


def pattern_names(n: ast.AST) -> tuple[str, ...]:
    """Return the names that one `match` pattern node binds itself (not its sub-patterns)."""
    if isinstance(n, (ast.MatchAs, ast.MatchStar)):
        return (n.name,) if n.name else ()
    if isinstance(n, ast.MatchMapping):
        return (n.rest,) if n.rest else ()
    return ()


def comp_frame(e: CompNode) -> dict[str, str]:
    """Return the variables of comprehension `e`, each with the key it is stored under.

    The variables are the names its `for` targets bind, in every generator; `:=` targets are
    not among them, since they bind in the enclosing scope. The key is `name@line:col`, with
    the comprehension's position, so it cannot clash with an identifier or with the same name
    in another comprehension.
    """
    return {n.id: f"{n.id}@{e.lineno}:{e.col_offset}"
            for g in e.generators for n in ast.walk(g.target)
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}


def scope_locals(body: Iterable[ast.AST], params: Iterable[str]) -> frozenset[str]:
    """Return the names local to one scope: its parameters and every name the scope binds.

    Assignments, deletions, defs, classes, imports, `except ... as` and `match` captures
    count; names declared `global` or `nonlocal` are removed. A comprehension's `for` targets
    do not count, because they are local to the comprehension (`comp_frame`).
    """
    names = set(params)
    declared: set[str] = set()
    comp_targets: set[int] = set()  # ids of the Name nodes that comprehension targets bind
    for n in walk_scope(body):
        if isinstance(n, ast.comprehension):  # visited before its target
            comp_targets.update(id(x) for x in ast.walk(n.target) if isinstance(x, ast.Name))
        elif isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
            if id(n) not in comp_targets:
                names.add(n.id)
        elif isinstance(n, FUNC_NODES + (ast.ClassDef,)):
            names.add(n.name)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            for a in n.names:
                if a.name != "*":
                    names.add(a.asname or a.name.split(".")[0])
        elif isinstance(n, ast.ExceptHandler) and n.name:
            names.add(n.name)
        elif isinstance(n, (ast.Global, ast.Nonlocal)):
            declared.update(n.names)
        names.update(pattern_names(n))
    return frozenset(names - declared)


def scope_def_names(body: Iterable[ast.AST], locals_: frozenset[str]) -> frozenset[str]:
    """Return the locals of a scope that an undecorated plain `def` in that scope binds.

    Only these names can hold a closure the analysis knows exactly: the one value is the def's
    own closure until something else rebinds the name. Defs inside nested classes bind class
    attributes and are not counted.

    locals_  the scope's locals (`scope_locals`); `global` / `nonlocal` names are not included
    """
    return frozenset(n.name for n in walk_scope(body)
                     if isinstance(n, ast.FunctionDef) and not n.decorator_list
                     and n.name in locals_)


def scope_decls(body: Iterable[ast.AST]) -> tuple[frozenset[str], frozenset[str]]:
    """Return the names declared `global` and those declared `nonlocal` in one scope."""
    glob: set[str] = set()
    nonloc: set[str] = set()
    for n in walk_scope(body):
        if isinstance(n, ast.Global):
            glob.update(n.names)
        elif isinstance(n, ast.Nonlocal):
            nonloc.update(n.names)
    return frozenset(glob), frozenset(nonloc)


def _target_names(t: ast.expr, tracked: frozenset[str]) -> set[str]:
    """Return names in `tracked` directly bound by assignment target `t`."""
    if isinstance(t, ast.Name):
        return {t.id} if t.id in tracked else set()
    if isinstance(t, (ast.Tuple, ast.List)):
        out: set[str] = set()
        for elt in t.elts:
            out.update(_target_names(elt, tracked))
        return out
    if isinstance(t, ast.Starred):
        return _target_names(t.value, tracked)
    return set()


def _stmt_writes(s: ast.stmt, tracked: frozenset[str]) -> set[str]:
    """Return names in `tracked` unconditionally assigned by simple statement `s`."""
    if isinstance(s, ast.Assign):
        out: set[str] = set()
        for t in s.targets:
            out.update(_target_names(t, tracked))
        return out
    if isinstance(s, ast.AnnAssign):
        return _target_names(s.target, tracked) if s.value is not None else set()
    if isinstance(s, FUNC_NODES + (ast.ClassDef,)):
        return {s.name} if s.name in tracked else set()
    if isinstance(s, (ast.Import, ast.ImportFrom)):
        return {n for a in s.names if a.name != "*"
                and (n := a.asname or a.name.split(".")[0]) in tracked}
    return set()


def _all_deletes(stmts: Sequence[ast.stmt], tracked: frozenset[str]) -> frozenset[str]:
    """Return every name in `tracked` deleted anywhere in `stmts` (within the same scope)."""
    return frozenset(
        t.id for n in walk_scope(stmts) if isinstance(n, ast.Delete)
        for t in n.targets if isinstance(t, ast.Name) and t.id in tracked
    )


def _is_irrefutable(pat: ast.pattern) -> bool:
    """Return True if match pattern `pat` always matches any subject."""
    if isinstance(pat, ast.MatchAs):
        return pat.pattern is None
    if isinstance(pat, ast.MatchOr):
        return any(_is_irrefutable(p) for p in pat.patterns)
    return False


def scope_must_writes(node: ast.AST, body: Sequence[ast.AST],
                      tracked: frozenset[str]) -> frozenset[str]:
    """Return names in `tracked` that `node` definitely assigns on every normal-return path.

    Async functions and generators return empty, because calling them does not execute their
    body immediately.
    """
    if not tracked or not isinstance(node, ast.FunctionDef):
        return frozenset()
    if any(isinstance(n, (ast.Yield, ast.YieldFrom)) for n in walk_scope(body)):
        return frozenset()
    return must_assigned([s for s in body if isinstance(s, ast.stmt)], tracked)


def class_must_attrs(body: Sequence[ast.stmt]) -> frozenset[str]:
    """Return the class attributes that a class body binds on every path through it.

    Such an attribute hides the bases' attributes of the same name; one bound under an `if`,
    in a loop, or deleted again, does not (`State.lookup_class_attr`). Names declared `global`
    or `nonlocal` are not class attributes.
    """
    return must_assigned(body, scope_locals(body, ()))


def must_assigned(stmts: Sequence[ast.stmt], tracked: frozenset[str]) -> frozenset[str]:
    """Return the names in `tracked` that `stmts` assign on every path that ends normally.

    A path ends normally at a `return` or by falling off the end; one that raises does not
    count. Loops, `with` blocks and `try` handlers are treated conservatively, so the result
    is always an under-approximation of the guaranteed writes. A later `del` removes a name.
    """
    returns: list[frozenset[str]] = []
    loop_breaks: list[list[frozenset[str]]] = []

    def intersect(sets: Sequence[frozenset[str]]) -> frozenset[str]:
        """Return the intersection of non-empty sequence `sets`."""
        return sets[0].intersection(*sets[1:])

    def walk(seq: Sequence[ast.stmt], cur: frozenset[str]) -> tuple[frozenset[str], bool]:
        """Return (must-written set at fallthrough, whether fallthrough is reachable)."""
        for s in seq:
            if isinstance(s, ast.Return):
                returns.append(cur)
                return cur, False
            if isinstance(s, ast.Raise):
                return cur, False
            if isinstance(s, ast.Break):
                if loop_breaks:
                    loop_breaks[-1].append(cur)
                return cur, False
            if isinstance(s, ast.Continue):
                return cur, False
            if isinstance(s, ast.If):
                m1, l1 = walk(s.body, cur)
                m2, l2 = walk(s.orelse, cur)
                live = [m for m, ok in ((m1, l1), (m2, l2)) if ok]
                if not live:
                    return cur, False
                cur = intersect(live)
            elif isinstance(s, (ast.For, ast.AsyncFor, ast.While)):
                head = cur - _all_deletes(s.body, tracked)
                loop_breaks.append([])
                walk(s.body, head)
                breaks = loop_breaks.pop()
                m_else, l_else = walk(s.orelse, head)
                exits = ([m_else] if l_else else []) + breaks
                if not exits:
                    return cur, False
                cur = intersect(exits)
            elif isinstance(s, (ast.Try, ast.TryStar)):
                ret_mark = len(returns)
                body_dels = _all_deletes(s.body, tracked)
                h_start = cur - body_dels
                m_body, l_body = walk(s.body, cur)
                if l_body:
                    m_else, l_else = walk(s.orelse, m_body)
                else:
                    m_else, l_else = m_body, False
                ends: list[tuple[frozenset[str], bool]] = [(m_else, l_else)]
                for h in s.handlers:
                    ends.append(walk(h.body, h_start))
                live = [m for m, ok in ends if ok]
                if s.finalbody:
                    fin_dels = _all_deletes(s.finalbody, tracked)
                    if fin_dels:
                        for i in range(ret_mark, len(returns)):
                            returns[i] = returns[i] - fin_dels
                    if live:
                        cur, ok = walk(s.finalbody, intersect(live))
                        if not ok:
                            return cur, False
                    else:
                        walk(s.finalbody, h_start)
                        return cur, False
                else:
                    if not live:
                        return cur, False
                    cur = intersect(live)
            elif isinstance(s, (ast.With, ast.AsyncWith)):
                base = cur - _all_deletes(s.body, tracked)
                m_body, l_body = walk(s.body, cur)
                cur = (base & m_body) if l_body else base
            elif isinstance(s, ast.Match):
                ends = [walk(c.body, cur) for c in s.cases]
                exhaustive = any(c.guard is None and _is_irrefutable(c.pattern) for c in s.cases)
                if not exhaustive:
                    ends.append((cur, True))
                live = [m for m, ok in ends if ok]
                if not live:
                    return cur, False
                cur = intersect(live)
            elif isinstance(s, ast.Delete):
                dels = {t.id for t in s.targets if isinstance(t, ast.Name) and t.id in tracked}
                if dels:
                    cur = cur - dels
            else:
                writes = _stmt_writes(s, tracked)
                if writes:
                    cur = cur | writes
        return cur, True

    end_must, falls_through = walk(stmts, frozenset())
    exits = [*returns, *([end_must] if falls_through else [])]
    return intersect(exits) if exits else frozenset()


def annotation_head(e: ast.expr) -> str | None:
    """Return the last name of annotation `e` without its subscript, as `dataclasses` matches it.

    `ClassVar[int]`, `typing.ClassVar` and the string `"typing.ClassVar[int]"` all give
    "ClassVar". Other expressions give None.
    """
    if isinstance(e, ast.Subscript):
        return annotation_head(e.value)
    if isinstance(e, ast.Attribute):
        return e.attr
    if isinstance(e, ast.Name):
        return e.id
    if isinstance(e, ast.Constant) and isinstance(e.value, str):
        m = _ANNOTATION_HEAD.match(e.value)
        return m.group(1) if m else None
    return None


def class_fields(body: Sequence[ast.stmt]) -> tuple[DataField, ...]:
    """Return the dataclass fields that class body `body` declares, in source order.

    Every `name: T` of the class scope is a field, as `__annotations__` lists it, except
    `ClassVar` ones and the `_: KW_ONLY` marker, which makes the fields after it keyword-only.
    A value `field(...)` (or `dataclasses.field(...)`) sets `init` and `kw_only` from literal
    keywords; other values leave the defaults. A name annotated twice keeps its first place.
    """
    out: dict[str, DataField] = {}
    kw_only = False
    for n in walk_scope(body):
        if not (isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name) and n.simple):
            continue
        head = annotation_head(n.annotation)
        if head == "ClassVar":
            continue
        if head == "KW_ONLY":
            kw_only = True
            continue
        init, kw = True, kw_only
        v = n.value
        if isinstance(v, ast.Call) and annotation_head(v.func) == "field":
            for k in v.keywords:
                if isinstance(k.value, ast.Constant) and isinstance(k.value.value, bool):
                    if k.arg == "init":
                        init = k.value.value
                    elif k.arg == "kw_only":
                        kw = k.value.value
        out[n.target.id] = DataField(n.target.id, init, kw, head == "InitVar")
    return tuple(out.values())


def class_match_args(body: Sequence[ast.stmt]) -> tuple[str, ...] | None:
    """Return the names of the literal `__match_args__` that a class body binds, or None.

    The body must bind `__match_args__` once, at its top level, to a tuple or list of string
    constants. Any other binding, or none, gives None: the names are then unknown statically.
    """
    target = "__match_args__"
    count = 0
    for n in walk_scope(body):
        if ((isinstance(n, ast.Name) and n.id == target and not isinstance(n.ctx, ast.Load))
                or (isinstance(n, (*FUNC_NODES, ast.ClassDef)) and n.name == target)
                or (isinstance(n, ast.alias) and (n.asname or n.name) == target)):
            count += 1
    if count != 1:
        return None
    for s in body:
        value = None
        if (isinstance(s, ast.Assign) and len(s.targets) == 1
                and isinstance(s.targets[0], ast.Name) and s.targets[0].id == target):
            value = s.value
        elif (isinstance(s, ast.AnnAssign) and isinstance(s.target, ast.Name)
                and s.target.id == target):
            value = s.value
        if isinstance(value, (ast.Tuple, ast.List)):
            names = [x.value for x in value.elts
                     if isinstance(x, ast.Constant) and isinstance(x.value, str)]
            return tuple(names) if len(names) == len(value.elts) else None
    return None


def class_known_attrs(body: Sequence[ast.stmt]) -> frozenset[str]:
    """Return the names annotated in a class body or assigned as `self.<name>` in its methods."""
    names: set[str] = set()
    for n in walk_scope(body):
        if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name):
            names.add(n.target.id)
        elif isinstance(n, FUNC_NODES):
            pos = [a.arg for a in n.args.posonlyargs + n.args.args]
            if not pos:
                continue
            self_name = pos[0]
            for inner in walk_scope(n.body):
                if (isinstance(inner, ast.Attribute) and isinstance(inner.ctx, ast.Store)
                        and isinstance(inner.value, ast.Name) and inner.value.id == self_name):
                    names.add(inner.attr)
    return frozenset(names)
