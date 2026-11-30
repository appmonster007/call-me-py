"""Layer 0 of the interpreter: its fields and `__init__`, the abstract `eval` and `apply`, and
`bind_attr` and `LoopFrame`, which several layers use."""
from __future__ import annotations

import ast
from abc import ABC, abstractmethod
from collections.abc import Callable, Mapping, Sequence
from typing import final

from ...frontend import FuncInfo, Program
from ...model import (
    EMPTY,
    BoundMethod,
    Builtin,
    ClassId,
    ClassMethod,
    ClassObj,
    Closure,
    Instance,
    Node,
    Site,
    StaticMethod,
    Token,
    Vals,
    is_widen_box,
)
from ..dispatch import DispatchEntry
from ..staging import LocalEnv
from ..state import Env, State


Calls = list[tuple[Site, Node]]
End = tuple[Env, bool]  # flow mode: env where a path ends, and whether a live path gets there


@final
class LoopFrame:
    """Environments that leave one loop early: one per `break` and one per `continue`."""

    def __init__(self) -> None:
        """Start a frame with no early exits yet."""
        self.breaks: list[Env] = []
        self.continues: list[Env] = []


def bind_attr(tok: Token, owner_cls: ClassId, receiver: ClassObj | Instance) -> Token:
    """Return `tok` bound as Python binds an attribute read through `receiver`.

    A classmethod binds the owner class `owner_cls`, a staticmethod gives its function, and a
    function read through an instance becomes a bound method. `partialmethod` and
    `singledispatchmethod` tokens bind `receiver` as their first argument. Other tokens are
    unchanged.
    """
    if isinstance(tok, ClassMethod):
        return BoundMethod(tok.func, ClassObj(owner_cls))
    if isinstance(tok, StaticMethod):
        return tok.func
    if isinstance(receiver, Instance):
        if isinstance(tok, Closure) or (isinstance(tok, Builtin)
                                        and tok.name == "<dataclass_init>"):
            return BoundMethod(tok, receiver)
        if isinstance(tok, Builtin) and tok.name == "<partialmethod>":
            return Builtin("<partial>", (tok.bound[0], frozenset([receiver]), *tok.bound[1:]),
                           tok.bound_kw)
        if isinstance(tok, Builtin) and tok.name == "<partialmethod*>":
            return Builtin("<partial*>", (tok.bound[0], frozenset([receiver]) | tok.bound[1],
                                          tok.bound[2]), tok.bound_kw)
        if isinstance(tok, Builtin) and tok.name == "<singledispatchmethod>":
            return BoundMethod(Builtin("<singledispatch>", tok.bound), receiver)
    return tok


class BaseLayer(ABC):
    """The interpreter's fields, and the two methods that lower layers call before they are defined.

    The interpreter is a chain of layers, one class per module, each subclassing the one below:
    names, modules, calls, apply, attributes, expressions, operators, statements, definitions,
    patterns and flow. A layer may call any method of the layers below it. Evaluating an
    expression and calling a value are needed everywhere, so `eval` (`ExprLayer`) and `apply`
    (`ApplyLayer`) are declared here as abstract methods; the layers below `ExprLayer` are
    therefore abstract too. `Interp` is the top of the chain.
    """

    prog: Program
    state: State
    node: Node
    info: FuncInfo
    env: Env  # flow mode: the locals at the current program point
    ret: Vals
    _ret_acc: set[Token] | None
    calls: Calls
    class_stack: list[tuple[ClassId, Env]]
    comp_stack: list[dict[str, str]]  # comprehensions being run, innermost last: name -> key
    flow: bool
    summary: LocalEnv  # flow mode: every value each local takes anywhere (what State.envs stores)
    live: bool  # flow mode: False after return / raise / break / continue (until a live path joins)
    loops: list[LoopFrame]  # enclosing loops, innermost last
    tries: list[LocalEnv]  # enclosing try / with bodies: every state seen inside (may raise)
    empty_decos: set[Site]  # decorator sites that evaluated to EMPTY in this run
    pending_defaults: dict[Closure, Env]  # fi mode: defaults kept until the body is stable
    nest: Callable[[Node], None] | None  # analyses a fresh callee at once (`analyze`'s `nest`)
    _dirty_env: set[str]  # locals changed since the last `visit_fresh` flush into `State.envs`
    _weak_depth: int  # > 0 in conditional expressions, stubs or implicit calls: no strong kills
    _active_apply: set[Token]  # wrapper tokens currently being dispatched in `apply` (cycle guard)
    _widened_apply: set[Token]  # wrapper tokens that already ran a widened cycle-breaking pass
    _dispatch_sites: dict[Site, DispatchEntry] | None  # cached per-site entries for `self.node`
    _bind_read_defaults: bool  # set by `bind_args` when `State.defaults` was consulted
    _allow_sparse: bool  # True when `analyze` was called without an explicit `env` override
    _stmt_deps: set[str] | None  # local env keys read/weakly updated by the active top-level stmt
    _stmt_writes: set[str] | None  # local env keys written/popped by the active top-level stmt
    _stmt_weak_writes: bool  # True while recording a compound statement whose writes may merge

    def __init__(self, prog: Program, state: State, node: Node) -> None:
        """Prepare to interpret `node`, a function body under one context, against `state`."""
        self.prog, self.state, self.node = prog, state, node
        self.info = prog.funcs[node.func]
        self.env = {}
        self.ret = EMPTY
        self._ret_acc = None
        self.calls = []
        self.class_stack = []
        self.comp_stack = []
        self.flow = state.flow
        self.summary = LocalEnv()
        self.live = True
        self.loops = []
        self.tries = []
        self.empty_decos = set()
        self.pending_defaults = {}
        self.nest = None
        self._dirty_env = set()
        self._weak_depth = 0
        self._active_apply = set()
        self._widened_apply = set()
        self._dispatch_sites = None
        self._bind_read_defaults = False
        self._allow_sparse = False
        self._stmt_deps = None
        self._stmt_writes = None
        self._stmt_weak_writes = False

    def add_ret(self, vals: Vals) -> None:
        """Join `vals` into the return value accumulated for this visit."""
        if not vals:
            return
        if self._ret_acc is not None:
            self._ret_acc.update(vals)
        elif not self.ret:
            self.ret = vals
        elif vals is not self.ret:
            s = set(self.ret)
            s.update(vals)
            self._ret_acc = s

    def finish_ret(self) -> Vals:
        """Return the immutable return value accumulated for this visit."""
        return frozenset(self._ret_acc) if self._ret_acc is not None else self.ret

    def visit_fresh(self, node: Node) -> None:
        """Have `nest` analyse callee `node` now if it was never analysed, so its results show here.

        A caller run before its callees would otherwise call further functions with partial
        values, and the contexts made from those stay for good. First any locals that grew since
        the last flush are joined into `State.envs` for this node, where a closure defined here
        reads them. Every value in it is one the finished run reports too: in flow-insensitive
        mode, comprehension variables are only flushed when a lambda reads them
        (`FuncInfo.comp_captured`). The callers further out need no such join, since they are
        paused at their own calls.
        """
        st = self.state
        if self.nest is None or node not in st.fresh:
            return
        if self._dirty_env:
            grew = False
            func = self.node.func
            if self.flow:
                for k in self._dirty_env:
                    if st.join_env_key(self.node, k, self.summary.get(k)):
                        grew = True
                        st.grew(("env_var", self.node, k))
                        st.grew(("func_env", func, k))
            else:
                for k in self._dirty_env:
                    v = self.env.get(k)
                    if v and st.join_env_key(self.node, k, v):
                        grew = True
                        st.grew(("env_var", self.node, k))
                        st.grew(("func_env", func, k))
                if grew:
                    st.grew(("env", self.node))
            self._dirty_env.clear()
        self.nest(node)

    def unwrap_widen(self, tok: Token) -> Vals:
        """Return the tokens widened into `tok` if it is a widening `Box`, else `{tok}`."""
        if is_widen_box(tok):
            return self.state.deref(frozenset([tok]))
        return frozenset([tok])

    def bind_one(self, tok: Token, owner_cls: ClassId, receiver: ClassObj | Instance) -> Vals:
        """Bind `tok` through `receiver` (`bind_attr`), unwrapping any widened `StaticMethod`."""
        return self.unwrap_widen(bind_attr(tok, owner_cls, receiver))

    def bind_all(self, toks: Vals, owner_cls: ClassId, receiver: ClassObj | Instance) -> Vals:
        """Bind every token in `toks` through `receiver`, unwrapping widened `StaticMethod`s."""
        out: set[Token] = set()
        for t in toks:
            out.update(self.bind_one(t, owner_cls, receiver))
        return frozenset(out)

    def site(self, node: ast.expr | ast.pattern, kind: str = "call") -> Site:
        """Return the cached `Site` of `node` as made by `make_site`, for the current function."""
        return self.prog.site(self.info.id, node, kind)

    @abstractmethod
    def eval(self, e: ast.expr | None) -> Vals:
        """Evaluate expression `e` to the values it may have (defined by `ExprLayer.eval`)."""

    @abstractmethod
    def apply(self, callee: Vals, pos: Sequence[Vals], star: Vals | None,
              kws: Mapping[str, Vals], kwstar: Vals | None, site: Site, *,
              exact: bool = False, need_value: bool = True) -> Vals:
        """Call every callable in `callee` at `site`; return the results (`ApplyLayer.apply`)."""
