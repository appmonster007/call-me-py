"""Layer 3 of the interpreter, `CallLayer`: binding arguments, instances and wrapper tokens."""
from __future__ import annotations

from abc import ABC
from collections.abc import Mapping, Sequence

from ...model import (
    EMPTY,
    Alloc,
    BoundMethod,
    Box,
    Builtin,
    ClassId,
    ClassObj,
    Closure,
    Instance,
    Node,
    ParamState,
    Site,
    StaticMethod,
    Token,
    Vals,
)
from ...frontend import Sig
from ...stubs import STUBS, Args, union
from .modules import ModuleLayer


def _needs_cycle_guard(tok: Token) -> bool:
    """Return True if dispatching `tok` in `apply` can recursively re-enter `apply` via a cycle."""
    if isinstance(tok, (BoundMethod, StaticMethod, Instance, ClassObj)):
        return True
    return isinstance(tok, Builtin) and (bool(tok.bound) or bool(tok.bound_kw))


class CallLayer(ModuleLayer, ABC):
    """Layer 3: calls. Binding arguments to parameters (with default values), creating
    instances, and calling the tokens that wrap a function (`_dispatch_wrapper`). `apply`
    itself, which calls every callable a value may be, is layer 4 (`ApplyLayer`).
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
            n_sig = len(sig.pos)
            if n_pos < sig.min_pos or (n_pos > n_sig and sig.vararg is None):
                return None
            if n_pos >= n_sig and not sig.has_kw_defaults:
                return _bind_positional(sig, pos)
        acc = _ParamVals()
        assigned: set[str] = set()
        for i, v in enumerate(pos):
            if i < len(sig.pos):
                acc.put(sig.pos[i], v)
                assigned.add(sig.pos[i])
            elif sig.vararg:
                acc.put(sig.vararg, v)
            else:
                return None  # too many positional arguments
        if star is not None:
            for n in sig.pos[len(pos):]:
                acc.put(n, star)
            if sig.vararg:
                acc.put(sig.vararg, star)
        if (kws or kwstar is not None) and not _bind_keywords(sig, kws, kwstar, acc, assigned):
            return None
        missing_posonly = bool(sig.posonly) and any(
            n not in assigned for n in sig.pos[:sig.posonly] if n in sig.required)
        if (missing_posonly and star is None) or (
                any(n not in assigned for n in sig.required)
                and star is None and kwstar is None):
            return None  # missing required argument
        if sig.defaults:
            self._bind_read_defaults = True
            d = self.state.deps
            if d is not None:
                d.read_defaults(tok)
            for n, v in self.state.defaults_of(tok).items():
                if n not in assigned:
                    acc.put(n, v)
        return acc.state()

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
                args = self._stub_args(tok, pos, star, kws, kwstar)
                self._weak_depth += 1
                try:
                    return fn(self, args, site)
                finally:
                    self._weak_depth -= 1
            if isinstance(tok, BoundMethod):
                return self.apply(self.unwrap_widen(tok.func), [frozenset([tok.receiver]), *pos],
                                  star, kws, kwstar, site, need_value=need_value)
            if isinstance(tok, ClassObj):
                meta_calls = self._meta_calls(tok)
                if meta_calls:
                    return self.apply(meta_calls, pos, star, kws, kwstar, site,
                                      need_value=need_value)
                return self.instantiate(tok, pos, star, kws, kwstar, site)
            if isinstance(tok, StaticMethod):
                return self.apply(self.unwrap_widen(tok.func), pos, star, kws, kwstar, site,
                                  need_value=need_value)
            if isinstance(tok, Instance):
                call_fn = self.state.lookup_class_attr(tok.cls, "__call__")
                if call_fn:
                    others = frozenset(t for t in call_fn if t != tok)
                    bound_call = self.bind_all(others, tok.cls, tok)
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

    def _stub_args(self, tok: Builtin, pos: Sequence[Vals], star: Vals | None,
                   kws: Mapping[str, Vals], kwstar: Vals | None) -> Args:
        """Return the arguments of a call of builtin `tok` as its stub reads them: its bound
        arguments first, then the call's, each dereferenced to its elements."""
        d = self.state.deref
        return Args([d(v) for v in (*tok.bound, *pos)],
                    None if star is None else d(star),
                    {k: d(v) for k, v in {**dict(tok.bound_kw), **kws}.items()},
                    None if kwstar is None else d(kwstar))

    def _meta_calls(self, tok: ClassObj) -> Vals:
        """Return the `__call__` methods of the metaclasses of class `tok`, bound to it.

        Calling a class runs them in place of `type.__call__`; a function becomes a method of
        `tok`, and anything else is bound as `bind_one` binds it.
        """
        out: set[Token] = set()
        for m in self.state.get_metaclasses(tok.cls):
            for fn in self.state.lookup_class_attr(m, "__call__"):
                if isinstance(fn, Closure):
                    out.add(BoundMethod(fn, tok))
                else:
                    out.update(self.bind_one(fn, m, tok))
        return frozenset(out)

    def _enter(self, tok: Closure, params: ParamState, site: Site) -> Node:
        """Return the callee node of `tok` for `params`, analysed if it was new, with an edge.

        The node is the context `State.resolve` picks; `visit_fresh` analyses it now if no one
        did yet, and the `(site, node)` edge is recorded in `self.calls`.
        """
        target = self.state.resolve(tok.func, params, tok.parent)
        self.visit_fresh(target)
        self.calls.append((site, target))
        return target

    def _closure_attr(self, cls: ClassId, name: str) -> Vals | None:
        """Return class attribute `name` of `cls` if all its values are closures, else None.

        An attribute with no values is returned as `EMPTY`. Calls through such an attribute can
        go straight to the closures, without `_dispatch_wrapper`.
        """
        found = self.state.lookup_class_attr(cls, name)
        return found if all(type(f) is Closure for f in found) else None

    def _plain_init(self, cls: ClassId) -> Vals | None:
        """Return the `__init__` closures of `cls` if creating an instance needs only those.

        Return None when `instantiate` is needed: for a metaclass, a `__new__`, a builtin
        container base (`_fill_container`) or an `__init__` that is not only closures.
        """
        st = self.state
        if (st.get_metaclasses(cls) or st.lookup_class_attr(cls, "__new__")
                or (st.builtin_bases and st.container_kinds(cls))):
            return None
        return self._closure_attr(cls, "__init__")


def _bind_positional(sig: Sig, pos: Sequence[Vals]) -> ParamState:
    """Return the entry state of a call that passes only positional arguments, at least as many
    as `sig` has positional parameters, to a function without keyword-only defaults.

    The extra arguments go to `*args`, which the caller has checked exists. This is the most
    common call shape, so the result is built without the general path's bookkeeping.
    """
    n_pos = len(pos)
    sig_pos = sig.pos
    n_sig = len(sig_pos)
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
        return tuple((sig_pos[i], pos[i]) for i in sig.pos_order if pos[i])
    va = sig.vararg
    assert va is not None
    var_val = pos[n_sig] if n_pos == n_sig + 1 else union(pos[n_sig:])
    if not var_val:
        return tuple((sig_pos[i], pos[i]) for i in sig.pos_order if pos[i])
    out: list[tuple[str, Vals]] = []
    for i in sig.pos_var_order:
        if i < 0:
            out.append((va, var_val))
        else:
            v = pos[i]
            if v:
                out.append((sig_pos[i], v))
    return tuple(out)


def _bind_keywords(sig: Sig, kws: Mapping[str, Vals], kwstar: Vals | None, acc: _ParamVals,
                   assigned: set[str]) -> bool:
    """Bind the keyword arguments `kws` and the `**kwargs` values `kwstar` of a call to the
    parameters of `sig`, and return False when a keyword is unknown or given twice.

    A keyword that names no parameter goes to `**kwargs`; `kwstar` may fill every parameter
    that no argument has named yet, and `**kwargs`.

    acc       the values bound so far, joined into
    assigned  the parameters already named by an argument, updated
    """
    names = sig.kw_names
    for k, v in kws.items():
        if k in names:
            if k in assigned:
                return False
            acc.put(k, v)
            assigned.add(k)
        elif sig.kwarg:
            acc.put(sig.kwarg, v)
        else:
            return False
    if kwstar is not None:
        for n in names - assigned:
            acc.put(n, kwstar)
        if sig.kwarg:
            acc.put(sig.kwarg, kwstar)
    return True


class _ParamVals:
    """The values bound to each parameter while `bind_args` matches a call, joined as they come.

    A parameter whose value reaches 8 tokens collects the next values in a mutable set, so that
    binding many arguments to one parameter (`*args`, `**kwargs`) is not quadratic.
    """

    __slots__ = ("vals", "multi")

    def __init__(self) -> None:
        """Start with no parameter bound."""
        self.vals: dict[str, Vals] = {}
        self.multi: dict[str, set[Token]] | None = None

    def put(self, n: str, v: Vals) -> None:
        """Join `v` into the value bound to parameter `n`; an empty `v` binds nothing."""
        if not v:
            return
        multi = self.multi
        if multi is not None and n in multi:
            multi[n].update(v)
            return
        vals = self.vals
        old = vals.get(n)
        if old is None:
            vals[n] = v
        elif v is not old:
            if len(old) >= 8:
                if multi is None:
                    multi = self.multi = {}
                s = set(old)
                s.update(v)
                multi[n] = s
            else:
                vals[n] = old | v

    def state(self) -> ParamState:
        """Return the bound values as a `ParamState`, sorted by parameter name."""
        vals = self.vals
        if self.multi is not None:
            for n, s in self.multi.items():
                vals[n] = frozenset(s)
        return tuple(sorted(vals.items(), key=lambda p: p[0]))
