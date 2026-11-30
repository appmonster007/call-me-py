"""Abstract interpretation of one function body in one context.

An abstract value is a set of tokens ("which functions may this expression
be?"): `Closure`s for user code, `Builtin`s for callables modelled in `callme.stubs`,
classes and instances. Containers are collapsed to the union of their elements
plus a `Box` token (their allocation site); what is stored into a container
after it is created lives in `State.heap[box]` and is read back with `deref`.
Calls are context sensitive, with the callee's abstract entry state as context:

  entering  {param_i -> eval(arg_i)} becomes the callee's context
  returning the call evaluates to the callee's return value for that context

Flow sensitivity (`State.flow`, the default): a body is interpreted once, in
program order. Assigning a local replaces its value (strong update); branches
run on copies of the env and are joined where they meet again; a loop repeats
its body until the env at its head stops growing; `break` / `continue` /
`return` / `raise` end their path. Everything other scopes read from a node
(closures, default arguments, the docs) is its *summary*: the union of every
value each local takes anywhere in the body, stored in `State.envs`. Writes to
enclosing scopes (`global` / `nonlocal`) are summarised per node in `State.writes`
and applied back at call sites, with a strong update when every callee statically
must-writes the variable.

With `flow=False` a local is the union of all its bindings (weak updates) and
the body is re-run until that union stops changing.

The interpreter is split into layers, one class per module, each subclassing the one below
(`base.BaseLayer` documents the chain): `names`, `modules`, `calls`, `apply`,
`attributes`, `expressions`, `operators`, `statements`, `definitions`, `patterns` and
`flow`. `Interp` is the last.
"""
from __future__ import annotations

import ast
from collections.abc import Callable
from typing import final

from ...frontend import Program
from ...model import EMPTY, Node, Vals, join_vals
from ..staging import LocalEnv
from ..state import Env, State, join_envs
from .base import Calls
from .flow import FlowLayer


@final
class Interp(FlowLayer):
    """Abstract interpreter for one node: a function body run under one context.

    It evaluates expressions to `Vals`, collects the call edges it finds in `calls`, and
    writes shared facts (contexts, attributes, the heap) into `state`. In flow mode, `env` is
    the environment at the current point, `summary` collects every value each local takes,
    and `live` is False once the current path has ended.
    """


def _build_dispatch(cls: type[Interp], prefix: str) -> dict[type[ast.AST], Callable[..., object]]:
    """Build an AST-class dispatch table for every `<prefix><NodeName>` method on `cls`."""
    table: dict[type[ast.AST], Callable[..., object]] = {}
    for base in reversed(cls.__mro__):
        for name, val in base.__dict__.items():
            if name.startswith(prefix) and callable(val):
                ast_cls = ast.__dict__.get(name[len(prefix):])
                if isinstance(ast_cls, type) and issubclass(ast_cls, ast.AST):
                    table[ast_cls] = val
    return table


Interp._expr_dispatch = _build_dispatch(Interp, "e_")  # type: ignore[assignment]
Interp._discard_dispatch = _build_dispatch(Interp, "d_")  # type: ignore[assignment]
Interp._stmt_dispatch = _build_dispatch(Interp, "s_")  # type: ignore[assignment]


def analyze(node: Node, state: State, prog: Program, env: Env | None = None,
            nest: Callable[[Node], None] | None = None) -> tuple[Env, Vals, Calls]:
    """Analyse one node to its local fixpoint, and return (environment, return value, call edges).

    The call edges are (site, callee node) pairs. In flow mode (`state.flow`) the body runs
    once in program order from the entry state. The returned environment is the node's
    summary: every value each local takes, joined with `env`. Otherwise the body re-runs from
    the entry state joined with `env` until the environment stops growing. Either way, the
    returned environment can be passed back in: with the same `state`,
    `analyze(n, s, p, analyze(n, s, p)[0])` returns the same result.

    Side effects: new callee contexts are registered in `state` (`State.resolve`), and
    widened contexts may grow their entry state. The class and instance attribute tables,
    the heap, the closures' default values and `extern` (writes through `global` and
    `nonlocal`) may grow too. The
    environment, return value and edges are not written back; `solver.step` joins them.
    Pass `state.copy()` to keep a state untouched.

    env   environment to start from and join; defaults to the one stored for `node` in `state`
    nest  called with each `fresh` callee as soon as it is found, after the environment so far
          is joined into `state.envs[node]` (`BaseLayer.visit_fresh`); `solver.visit` passes
          one that analyses the callee at once
    """
    it = Interp(prog, state, node)
    it.nest = nest
    it._allow_sparse = env is None
    d = state.deps
    if d is not None:
        if node.ctx.merged:
            d.read_entry(node)
        if not state.flow:
            d.read_env(node)
        d.read_extern(node.func)
    it.env = dict(state.entry_of(node)) if node.ctx.merged else dict(node.ctx.params)
    ext = state.extern_of(node.func)
    known = state.env_of(node) if env is None else env
    it._dirty_env = set(it.env) | set(ext)
    if env is not None:
        it._dirty_env |= set(known)
    if state.flow:  # callee writes are applied at call sites; `known` only joins the summary
        it.summary = LocalEnv(join_envs([it.env, ext, known]), copy=False)
        it.run()
        if it.empty_decos:
            pending = {site for site in it.empty_decos if (node, site) not in state.unknown_decos}
            if pending:
                state.pending_decos.setdefault(node, set()).update(pending)
        return it.summary.finish(), it.finish_ret(), it.calls
    for name, vals in ext.items():  # global / nonlocal writes
        old = it.env.get(name)
        it.env[name] = vals if old is None else join_vals(old, vals)
    for name, vals in known.items():
        old = it.env.get(name)
        it.env[name] = vals if old is None else join_vals(old, vals)
    while True:
        snapshot = dict(it.env)
        it.ret, it._ret_acc, it.calls, it.empty_decos = EMPTY, None, [], set()
        it.run()
        if it.env == snapshot:
            if it.empty_decos:
                pending = {site for site in it.empty_decos
                           if (node, site) not in state.unknown_decos}
                if pending:
                    state.pending_decos.setdefault(node, set()).update(pending)
            for tok, defaults in it.pending_defaults.items():
                state.add_defaults(tok, defaults)
            return it.env, it.finish_ret(), it.calls
