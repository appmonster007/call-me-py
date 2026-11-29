"""Layer 3 of the interpreter, `CallLayer`: calls."""
from __future__ import annotations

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
    FuncId,
    Instance,
    Module,
    ParamState,
    Property,
    Site,
    StaticMethod,
    Super,
    Token,
    Vals,
)
from ...stubs import STUBS, Args, union
from ..staging import LocalEnv
from ..state import Writes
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

    def bind_args(self, tok: Closure, pos: Sequence[Vals], star: Vals | None,
                  kws: Mapping[str, Vals], kwstar: Vals | None) -> ParamState | None:
        """Bind call arguments to the parameters of closure `tok`; return the callee's entry state.

        The result is a sorted tuple of (parameter, values) pairs, without parameters that get
        no values. With `*args` or `**kwargs` at the call, their values may fill any parameter
        that is still open. A parameter that no argument names gets its default value, as
        evaluated where the closure was defined (`State.defaults`). Return None when the call
        cannot match the signature: too many positional arguments, an unknown or repeated
        keyword, or a missing required argument.
        """
        sig = self.prog.funcs[tok.func].sig
        if star is None and not kws and kwstar is None:
            if sig.req_kwonly:
                return None
            n_pos = len(pos)
            sig_pos = sig.pos
            n_sig = len(sig_pos)
            if n_pos < sig.min_pos or (n_pos > n_sig and sig.vararg is None):
                return None
            if n_pos >= n_sig and not sig.has_kw_defaults:
                if n_pos == n_sig:
                    if n_pos == 0:
                        return ()
                    if n_pos == 1:
                        v0 = pos[0]
                        return ((sig_pos[0], v0),) if v0 else ()
                    if n_pos == 2:
                        i0, i1 = sig.pos_order
                        v0, v1 = pos[i0], pos[i1]
                        if v0 and v1:
                            return ((sig_pos[i0], v0), (sig_pos[i1], v1))
                        if v0:
                            return ((sig_pos[i0], v0),)
                        if v1:
                            return ((sig_pos[i1], v1),)
                        return ()
                    out_pos: list[tuple[str, Vals]] = []
                    for i in sig.pos_order:
                        v = pos[i]
                        if v:
                            out_pos.append((sig_pos[i], v))
                    return tuple(out_pos)
                va = sig.vararg
                assert va is not None
                var_val = pos[n_sig] if n_pos == n_sig + 1 else union(pos[n_sig:])
                out_var: list[tuple[str, Vals]] = []
                if var_val:
                    for i in sig.pos_var_order:
                        if i < 0:
                            out_var.append((va, var_val))
                        else:
                            v = pos[i]
                            if v:
                                out_var.append((sig_pos[i], v))
                else:
                    for i in sig.pos_order:
                        v = pos[i]
                        if v:
                            out_var.append((sig_pos[i], v))
                return tuple(out_var)
        vals: dict[str, Vals] = {}
        multi: dict[str, set[Token]] | None = None
        assigned: set[str] = set()

        def put(n: str, v: Vals) -> None:
            """Join `v` into the value bound to parameter `n`."""
            nonlocal multi
            if not v:
                return
            if multi is not None and n in multi:
                multi[n].update(v)
                return
            old = vals.get(n)
            if old is None:
                vals[n] = v
            elif v is not old:
                if len(old) >= 8:
                    if multi is None:
                        multi = {}
                    s = set(old)
                    s.update(v)
                    multi[n] = s
                else:
                    vals[n] = old | v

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
        if kws or kwstar is not None:
            names = sig.kw_names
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
        missing_posonly = bool(sig.posonly) and any(
            n not in assigned for n in sig.pos[:sig.posonly] if n in sig.required)
        if (missing_posonly and star is None) or (
                any(n not in assigned for n in sig.required)
                and star is None and kwstar is None):
            return None  # missing required argument
        if sig.defaults:
            d = self.state.deps
            if d is not None:
                d.read_defaults(tok)
            for n, v in self.state.defaults_of(tok).items():
                if n not in assigned:
                    put(n, v)
        if multi is not None:
            for n, s in multi.items():
                vals[n] = frozenset(s)
        return tuple(sorted(vals.items(), key=lambda p: p[0]))

    def instantiate(self, tok: ClassObj, pos: Sequence[Vals], star: Vals | None,
                    kws: Mapping[str, Vals], kwstar: Vals | None, site: Site) -> Vals:
        """Create instances of class `tok` as `type.__call__` does, and return them.

        `__new__` is called if the class or a base defines it; otherwise a new instance is
        allocated at `site`. Each created instance of the class then has `__init__` called with
        the same arguments. An instance of a container subclass also gets the elements the
        builtin `__init__` or `__new__` would store (`_fill_container`).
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
                        self.apply(bound_init, pos, star, kws, kwstar, site, need_value=False)
                    if self.state.builtin_bases:
                        self._fill_container(obj, pos, star, kws, kwstar, site)
            return created
        finally:
            self._weak_depth -= 1

    def _fill_container(self, obj: Instance, pos: Sequence[Vals], star: Vals | None,
                        kws: Mapping[str, Vals], kwstar: Vals | None, site: Site) -> None:
        """Store the constructor arguments into the boxes of `obj`, if it is a container subclass.

        `list`, `dict`, `set` and `deque` take their elements in `__init__`, and `tuple` and
        `frozenset` in `__new__`, so this happens unless a user class surely overrides those.
        The elements are those of the first argument, plus the keyword values for a dict, which
        takes the first argument's keys as its keys (`iter_split`).
        """
        kinds = self.state.container_kinds(obj.cls)
        if not kinds or obj.alloc is None:
            return
        if (self.state.surely_has_class_attr(obj.cls, "__init__")
                and (kinds.isdisjoint(("tuple", "set"))
                     or self.state.surely_has_class_attr(obj.cls, "__new__"))):
            return
        vals, keys = self.iter_split((pos[0] if pos else EMPTY) | (star or EMPTY), site)
        extra = union(kws.values()) | (self.state.deref(kwstar) if kwstar is not None else EMPTY)
        for k in kinds:
            box = Box(k, obj.alloc)
            if k == "dict":
                self.state.add_dict_keys(frozenset([box]), vals | keys)
                added = vals | extra
            else:
                added = vals | self.state.deref(keys)
            if added:
                self.state.add_heap(box, added)

    def _dispatch_wrapper(self, tok: Token, pos: Sequence[Vals], star: Vals | None,
                          kws: Mapping[str, Vals], kwstar: Vals | None, site: Site, *,
                          need_value: bool = True) -> Vals:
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
                                  star, kws, kwstar, site, need_value=need_value)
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
                    return self.apply(frozenset(meta_calls), pos, star, kws, kwstar, site,
                                      need_value=need_value)
                return self.instantiate(tok, pos, star, kws, kwstar, site)
            if isinstance(tok, StaticMethod):
                return self.apply(self.unwrap_widen(tok.func), pos, star, kws, kwstar, site,
                                  need_value=need_value)
            if isinstance(tok, Instance):
                call_fn = self.state.lookup_class_attr(tok.cls, "__call__")
                if call_fn:
                    bound_call = self.bind_all(frozenset(t for t in call_fn if t != tok), tok.cls, tok)
                    return self.apply(bound_call, pos, star, kws, kwstar, site,
                                      need_value=need_value)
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
              kws: Mapping[str, Vals], kwstar: Vals | None, site: Site, *,
              exact: bool = False, need_value: bool = True) -> Vals:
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

        Other tokens, modules among them, are not callable and are skipped. In flow mode,
        side-effect writes from `State.writes` are applied back to `self.env` and propagated to
        `State.writes[self.node]`. They replace the old value (a strong kill) only for a
        variable that every matching closure must write, when `exact` is set and the call is
        unconditional and its caller not widened.

        star        values passed through `*args`, or None when the call has no `*` argument
        kwstar      values passed through `**kwargs`, or None when the call has no `**` argument
        exact       `callee` is every value the callee can have, each made by a def of this
                    activation (`NameLayer.holds_its_def`); without it nothing is killed
        need_value  when False, the return value is discarded so `Closure` targets skip reading
                    `State.ret` and recording a `ret` dependency
        """
        out: Vals = EMPTY
        out_last: Vals = EMPTY
        out_acc: set[Token] | None = None
        all_closures = bool(callee) and all(isinstance(t, Closure) for t in callee)
        can_kill = exact and self.flow and self._weak_depth == 0 and not self.node.ctx.merged
        collected_writes: dict[FuncId, LocalEnv] = {}
        kills: set[str] | None = None
        guard_poly = not all_closures and len(callee) > 1
        if guard_poly:
            self._weak_depth += 1
        try:
            for tok in callee:
                if isinstance(tok, (Builtin, BoundMethod, ClassObj, StaticMethod, Instance)):
                    r = self._dispatch_wrapper(tok, pos, star, kws, kwstar, site,
                                               need_value=need_value)
                elif isinstance(tok, (ClassMethod, Super, Property, Box, Module)):
                    continue
                else:
                    params = self.bind_args(tok, pos, star, kws, kwstar)
                    if params is None:
                        continue
                    target = self.state.resolve(tok.func, params, tok.parent)
                    self.visit_fresh(target)
                    self.calls.append((site, target))
                    d = self.state.deps
                    if self.flow:
                        if d is not None:
                            d.read_writes(target)
                        tw = self.state.writes_of(target)
                        if tw:
                            for owner, env in tw.items():
                                dst = collected_writes.get(owner)
                                if dst is None:
                                    dst = LocalEnv()
                                    collected_writes[owner] = dst
                                for name, vals in env.items():
                                    dst.join(name, vals)
                        if can_kill and all_closures:
                            tk = self._must_kills(tok)
                            kills = set(tk) if kills is None else (kills & tk)
                    if not need_value:
                        continue
                    if d is not None:
                        d.read_ret(target)
                    r = self.state.ret_of(target)
                if need_value and r and r is not out_last:
                    out_last = r
                    if out_acc is not None:
                        out_acc.update(r)
                    elif not out:
                        out = r
                    elif r is not out:
                        out_acc = set(out)
                        out_acc.update(r)
        finally:
            if guard_poly:
                self._weak_depth -= 1
        if collected_writes or kills:
            finished: Writes = {owner: acc.finish() for owner, acc in collected_writes.items()}
            self._apply_writes(finished, frozenset(kills) if kills else frozenset())
        if not need_value:
            return EMPTY
        return frozenset(out_acc) if out_acc is not None else out
