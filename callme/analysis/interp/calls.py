"""Layer 3 of the interpreter, `CallLayer`: calls."""
from __future__ import annotations

import ast
from abc import ABC
from collections.abc import Mapping, Sequence
from typing import override

from ...model import (
    EMPTY,
    Alloc,
    BoundMethod,
    Box,
    Builtin,
    ClassMethod,
    ClassObj,
    Closure,
    Ctx,
    Instance,
    Module,
    Node,
    ParamState,
    Property,
    Site,
    StaticMethod,
    Super,
    Token,
    Vals,
)
from ...stubs import STUBS, Args, union
from ..state import Env, Writes
from .modules import ModuleLayer


def _needs_cycle_guard(tok: Token) -> bool:
    """Return True if dispatching `tok` in `apply` can recursively re-enter `apply` via a cycle."""
    if isinstance(tok, (BoundMethod, StaticMethod, Instance, ClassObj)):
        return True
    return isinstance(tok, Builtin) and (bool(tok.bound) or bool(tok.bound_kw))


class CallLayer(ModuleLayer, ABC):
    """Layer 3: calls. Binding arguments to parameters (with default values),
    creating instances, and `apply`, which calls every callable a value may be.
    """

    # fields of BaseLayer that this layer assigns
    _weak_depth: int

    def default_value(self, tok: Closure, d: ast.expr) -> Vals:
        """Evaluate default value `d` of closure `tok` in read-only mode, where it was defined.

        With a known parent node, the default is evaluated in that node's summary environment;
        otherwise in the enclosing function, joined over all its contexts.
        """
        if tok.parent is not None:
            it = type(self)(self.prog, self.state, tok.parent, readonly=True)
            self.state.read(("env", tok.parent))
            it.env = dict(self.state.envs.get(tok.parent, {}))
        else:
            it = type(self)(self.prog, self.state, None, readonly=True,
                            func=self.prog.funcs[tok.func].parent)
        return it.eval(d)

    def bind_args(self, tok: Closure, pos: Sequence[Vals], star: Vals | None,
                  kws: Mapping[str, Vals], kwstar: Vals | None) -> ParamState | None:
        """Bind call arguments to the parameters of closure `tok`; return the callee's entry state.

        The result is a sorted tuple of (parameter, values) pairs, without parameters that get
        no values. With `*args` or `**kwargs` at the call, their values may fill any parameter
        that is still open. Default values that are not constants are evaluated where the
        function was defined. Return None when the call cannot match the signature: too many
        positional arguments, an unknown or repeated keyword, or a missing required argument.
        """
        sig = self.prog.funcs[tok.func].sig
        vals: Env = {}
        assigned: set[str] = set()

        def put(n: str, v: Vals) -> None:
            """Join `v` into the value bound to parameter `n`."""
            vals[n] = vals.get(n, EMPTY) | v

        for i, v in enumerate(pos):
            if i < len(sig.pos):
                put(sig.pos[i], v)
                assigned.add(sig.pos[i])
            elif sig.vararg:
                put(sig.vararg, v)
            else:
                return None  # too many positional arguments
        if star is not None:
            for n in sig.pos[len(pos):]:
                put(n, star)
            if sig.vararg:
                put(sig.vararg, star)
        names = set(sig.pos[sig.posonly:]) | set(sig.kwonly)
        for k, v in kws.items():
            if k in names:
                if k in assigned:
                    return None
                put(k, v)
                assigned.add(k)
            elif sig.kwarg:
                put(sig.kwarg, v)
            else:
                return None
        if kwstar is not None:
            for n in names - assigned:
                put(n, kwstar)
            if sig.kwarg:
                put(sig.kwarg, kwstar)
        missing_posonly = any(n not in assigned for n in sig.pos[:sig.posonly] if n in sig.required)
        if (missing_posonly and star is None) or (
                any(n not in assigned for n in sig.required)
                and star is None and kwstar is None):
            return None  # missing required argument
        for n, d in sig.defaults:
            if n not in assigned and not isinstance(d, ast.Constant):
                put(n, self.default_value(tok, d))
        return tuple(sorted(((n, frozenset(v)) for n, v in vals.items() if v),
                            key=lambda p: p[0]))

    def instantiate(self, tok: ClassObj, pos: Sequence[Vals], star: Vals | None,
                    kws: Mapping[str, Vals], kwstar: Vals | None, site: Site) -> Vals:
        """Create instances of class `tok` as `type.__call__` does, and return them.

        `__new__` is called if the class or a base defines it; otherwise a new instance is
        allocated at `site`. Each created instance of the class then has `__init__` called with
        the same arguments.
        """
        self._weak_depth += 1
        try:
            new_fn = self.state.lookup_class_attr(tok.cls, "__new__")
            if new_fn:
                bound_new = self.bind_all(new_fn, tok.cls, tok)
                created = self.apply(bound_new, [frozenset([tok]), *pos], star, kws, kwstar, site)
            else:
                created = frozenset([Instance(tok.cls, Alloc.of(site))])
            for obj in created:
                if isinstance(obj, Instance) and tok.cls in self.state.mro(obj.cls):
                    init = self.state.lookup_class_attr(obj.cls, "__init__")
                    if init:
                        bound_init = self.bind_all(init, obj.cls, obj)
                        self.apply(bound_init, pos, star, kws, kwstar, site)
            return created
        finally:
            self._weak_depth -= 1

    def _dispatch_wrapper(self, tok: Token, pos: Sequence[Vals], star: Vals | None,
                          kws: Mapping[str, Vals], kwstar: Vals | None, site: Site) -> Vals:
        """Dispatch a non-`Closure` callable token `tok`, guarding against recursive cycles.

        Widening deep nested wrappers into a heap `Box` can introduce cycles (such as recursive
        `classmethod` or `partial(staticmethod(...))` wrapping). The first time an active
        wrapper token is re-entered, its positional arguments are widened into `*args` for one
        sound pass; a subsequent re-entry stops.
        """
        guard = _needs_cycle_guard(tok)
        entered_active = False
        entered_widened = False
        if guard:
            if tok in self._active_apply:
                if tok in self._widened_apply:
                    return EMPTY
                self._widened_apply.add(tok)
                entered_widened = True
                star = ((star or EMPTY) | union(pos)) if (pos or star is not None) else None
                pos = ()
            else:
                self._active_apply.add(tok)
                entered_active = True
        try:
            if isinstance(tok, Builtin):
                fn = STUBS.get(tok.name)
                if fn is None:
                    return EMPTY
                d = self.state.deref  # stubs read their arguments as elements
                args = Args([d(v) for v in (*tok.bound, *pos)],
                            None if star is None else d(star),
                            {k: d(v) for k, v in {**dict(tok.bound_kw), **kws}.items()},
                            None if kwstar is None else d(kwstar))
                self._weak_depth += 1
                try:
                    return fn(self, args, site)
                finally:
                    self._weak_depth -= 1
            if isinstance(tok, BoundMethod):
                return self.apply(self.unwrap_widen(tok.func), [frozenset([tok.receiver]), *pos],
                                  star, kws, kwstar, site)
            if isinstance(tok, ClassObj):
                metas = self.state.get_metaclasses(tok.cls)
                meta_calls: set[Token] = set()
                for m in metas:
                    for fn in self.state.lookup_class_attr(m, "__call__"):
                        if isinstance(fn, Closure):
                            meta_calls.add(BoundMethod(fn, tok))
                        else:
                            meta_calls.update(self.bind_one(fn, m, tok))
                if meta_calls:
                    return self.apply(frozenset(meta_calls), pos, star, kws, kwstar, site)
                return self.instantiate(tok, pos, star, kws, kwstar, site)
            if isinstance(tok, StaticMethod):
                return self.apply(self.unwrap_widen(tok.func), pos, star, kws, kwstar, site)
            if isinstance(tok, Instance):
                call_fn = self.state.lookup_class_attr(tok.cls, "__call__")
                if call_fn:
                    bound_call = self.bind_all(frozenset(t for t in call_fn if t != tok), tok.cls, tok)
                    return self.apply(bound_call, pos, star, kws, kwstar, site)
            return EMPTY
        finally:
            if entered_active:
                self._active_apply.discard(tok)
                if not self._active_apply:
                    self._widened_apply.clear()
            elif entered_widened and not self._active_apply:
                self._widened_apply.clear()

    @override
    def apply(self, callee: Vals, pos: Sequence[Vals], star: Vals | None,
              kws: Mapping[str, Vals], kwstar: Vals | None, site: Site) -> Vals:
        """Call every callable in `callee` with these arguments at `site`, and return the results.

        What happens depends on the token:

        Closure      the arguments are bound (`bind_args`), the callee node is resolved (a new
                     context if needed), a (site, callee) edge is recorded, and its return value
                     so far is the result; a call that cannot match the signature is skipped
        Builtin      its stub runs, with bound arguments prepended and containers dereferenced
        BoundMethod  the receiver is passed as the first argument
        ClassObj     a metaclass `__call__` if there is one, else `instantiate`
        Instance     its class's `__call__`
        StaticMethod its function is called unbound

        Other tokens, modules among them, are not callable and are skipped. In read-only mode
        no context is registered and no edge is recorded. In flow mode, side-effect writes from
        `State.writes` are applied back to `self.env` (strongly when every matching closure
        statically must-writes the variable) and propagated to `State.writes[self.node]`.

        star    values passed through `*args`, or None when the call has no `*` argument
        kwstar  values passed through `**kwargs`, or None when the call has no `**` argument
        """
        out = EMPTY
        all_closures = bool(callee) and all(isinstance(t, Closure) for t in callee)
        can_kill = (self.flow and not self.readonly and self._weak_depth == 0
                    and self.node is not None and not self.node.ctx.merged)
        collected_writes: Writes = {}
        kills: set[str] | None = None
        guard_poly = not all_closures and len(callee) > 1
        if guard_poly:
            self._weak_depth += 1
        try:
            for tok in callee:
                if isinstance(tok, (Builtin, BoundMethod, ClassObj, StaticMethod, Instance)):
                    out |= self._dispatch_wrapper(tok, pos, star, kws, kwstar, site)
                    continue
                if isinstance(tok, (ClassMethod, Super, Property, Box, Module)):
                    continue
                params = self.bind_args(tok, pos, star, kws, kwstar)
                if params is None:
                    continue
                if self.readonly:
                    exact = Node(tok.func, Ctx(params, tok.parent))
                    self.state.read(("contexts", tok.func))
                    group = self.state.by_func.get(tok.func, ())
                    if exact in group:
                        target = exact
                    else:
                        merged = Node(tok.func, Ctx((), None, True))
                        target = merged if merged in group else exact
                else:
                    target = self.state.resolve(tok.func, params, tok.parent)
                    self.calls.append((site, target))
                    if self.flow:
                        self.state.read(("writes", target))
                        tw = self.state.writes.get(target)
                        if tw:
                            for owner, env in tw.items():
                                dst = collected_writes.setdefault(owner, {})
                                for name, vals in env.items():
                                    dst[name] = dst.get(name, EMPTY) | vals
                        if can_kill and all_closures:
                            tk = self._must_kills_for_closure(tok)
                            kills = set(tk) if kills is None else (kills & tk)
                self.state.read(("ret", target))
                out |= self.state.ret.get(target, EMPTY)
        finally:
            if guard_poly:
                self._weak_depth -= 1
        if collected_writes or kills:
            self._apply_writes(collected_writes, frozenset(kills) if kills else frozenset())
        return out
