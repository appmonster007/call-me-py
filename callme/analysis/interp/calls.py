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
    ClassId,
    ClassMethod,
    ClassObj,
    Closure,
    FuncId,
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
from ..dispatch import DispatchCache, DispatchEntry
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
            self._bind_read_defaults = True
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

    def _dispatch_closure_cached(self, dc: DispatchCache, entry: DispatchEntry, tok: Closure,
                                 pos: Sequence[Vals], star: Vals | None, kws: Mapping[str, Vals],
                                 kwstar: Vals | None, site: Site, *, need_value: bool,
                                 record_kill: bool, snap_def: int) -> Vals:
        """Dispatch one `Closure` token into `entry`, subscribing `entry` to its ret/writes."""
        self._bind_read_defaults = False
        params = self.bind_args(tok, pos, star, kws, kwstar)
        if self._bind_read_defaults and not entry.uses_defaults:
            entry.uses_defaults = True
            entry.defaults_ver = snap_def
        if params is None:
            return EMPTY
        target = self.state.resolve(tok.func, params, tok.parent)
        self.visit_fresh(target)
        if target in self.state.fresh:
            fp = entry.fresh_pending
            if fp is None:
                entry.fresh_pending = [target]
            else:
                fp.append(target)
        self.calls.append((site, target))
        if not self.flow:
            dc.add_pending(self.node, entry, target)
        d = self.state.deps
        if self.flow:
            if d is not None:
                d.read_writes(target)
            dc.sub_writes(target, entry)
            tw = self.state.writes_of(target)
            if tw:
                entry.add_writes(tw)
            if record_kill:
                tk = self._must_kills(tok)
                entry.kills = tk if entry.kills is None else (entry.kills & tk)
        if not need_value:
            return EMPTY
        if d is not None:
            d.read_ret(target)
        dc.sub_ret(target, entry)
        return self.state.ret_of(target)

    def _apply_entry_writes(self, entry: DispatchEntry, can_kill: bool) -> None:
        """Apply accumulated side-effect writes and strong kills of `entry` to `self.env`."""
        kills = entry.kills if (can_kill and entry.all_closures and entry.kills) else frozenset()
        if entry.writes is not None:
            self._apply_writes(entry.finished_writes(), kills)
        elif kills:
            self._apply_writes({}, kills)

    def _apply_cached(self, dc: DispatchCache, callee: Vals, pos: Sequence[Vals],
                      star: Vals | None, kws: Mapping[str, Vals], kwstar: Vals | None,
                      site: Site, *, exact: bool, need_value: bool) -> Vals:
        """Execute `apply` semi-naively using `dc`, dispatching only new/dynamic/dirty targets."""
        can_kill = exact and self.flow and self._weak_depth == 0 and not self.node.ctx.merged
        sites = self._dispatch_sites
        if sites is None:
            sites = self._dispatch_sites = dc.for_node(self.node)
        entry = sites.get(site)
        hit = False
        delta: Vals | tuple[Token, ...] = ()
        if entry is not None and entry.matches(pos, star, kws, kwstar, need_value, can_kill,
                                               dc.defaults_ver):
            last = entry.last_callee
            if callee is last or callee == last:
                hit = True
            elif len(last) < len(callee) and last <= callee:
                hit = True
                delta = callee - last
                entry.last_callee = callee
        if (hit and not delta and not entry.dynamic and not entry.dirty_ret
                and not entry.dirty_writes and not entry.fresh_pending):
            assert entry is not None
            if not self.flow and entry.pending_targets:
                calls = self.calls
                for t in entry.pending_targets:
                    calls.append((site, t))
            if entry.writes is not None or (can_kill and entry.all_closures and entry.kills):
                self._apply_entry_writes(entry, can_kill)
            return entry.ret if need_value else EMPTY
        snap_def = dc.defaults_ver
        if hit:
            assert entry is not None
            if not self.flow and entry.pending_targets:
                calls = self.calls
                for t in entry.pending_targets:
                    calls.append((site, t))
            if entry.fresh_pending and self.nest is not None:
                fp = entry.fresh_pending
                entry.fresh_pending = None
                still: list[Node] = []
                for t in fp:
                    self.visit_fresh(t)
                    if t in self.state.fresh:
                        still.append(t)
                if still:
                    entry.fresh_pending = still
            if self.flow and entry.dirty_writes:
                dw = entry.dirty_writes
                entry.dirty_writes = None
                for t in dw:
                    tw = self.state.writes_of(t)
                    if tw:
                        entry.add_writes(tw)
            prev_dyn_len = len(entry.dynamic)
        else:
            if entry is not None:
                entry.alive = False
            entry = DispatchEntry(pos, star, kws, kwstar, need_value, can_kill, callee, snap_def)
            delta = callee
            prev_dyn_len = 0
        if delta and entry.all_closures:
            for t in delta:
                if type(t) is not Closure:
                    entry.all_closures = False
                    entry.kills = None
                    break
        record_kill = can_kill and entry.all_closures
        guard_poly = not entry.all_closures and len(callee) > 1
        out: Vals = entry.ret if (hit and need_value) else EMPTY
        out_last: Vals = out
        out_acc: set[Token] | None = None
        if hit and need_value and entry.dirty_ret:
            dr = entry.dirty_ret
            entry.dirty_ret = None
            for t in dr:
                r = self.state.ret_of(t)
                if r and r is not out_last:
                    out_last = r
                    if out_acc is not None:
                        out_acc.update(r)
                    elif not out:
                        out = r
                    elif r is not out and not (len(r) <= len(out) and r <= out):
                        out_acc = set(out)
                        out_acc.update(r)
        dyn_out: Vals = EMPTY
        dyn_acc: set[Token] | None = None
        if guard_poly:
            self._weak_depth += 1
        try:
            if prev_dyn_len:
                dyn_list = entry.dynamic
                for i in range(prev_dyn_len):
                    r = self._dispatch_wrapper(dyn_list[i], pos, star, kws, kwstar, site,
                                               need_value=need_value)
                    if need_value and r:
                        if dyn_acc is not None:
                            dyn_acc.update(r)
                        elif not dyn_out:
                            dyn_out = r
                        elif r is not dyn_out:
                            dyn_acc = set(dyn_out)
                            dyn_acc.update(r)
            if delta:
                inst_call_cache: dict[ClassId, Vals | None] | None = None
                for tok in delta:
                    tt = type(tok)
                    run_dyn = False
                    if tt is Closure:
                        assert isinstance(tok, Closure)
                        r = self._dispatch_closure_cached(
                            dc, entry, tok, pos, star, kws, kwstar, site,
                            need_value=need_value, record_kill=record_kill, snap_def=snap_def)
                    elif tt is BoundMethod:
                        assert isinstance(tok, BoundMethod)
                        fn = tok.func
                        if type(fn) is Closure:
                            assert isinstance(fn, Closure)
                            r = self._dispatch_closure_cached(
                                dc, entry, fn, [frozenset([tok.receiver]), *pos], star, kws,
                                kwstar, site, need_value=need_value, record_kill=False,
                                snap_def=snap_def)
                        else:
                            run_dyn = True
                            r = EMPTY
                    elif tt is Instance:
                        assert isinstance(tok, Instance)
                        if not entry.alive and inst_call_cache is not None:
                            inst_call_cache.clear()
                        cls = tok.cls
                        call_fn: Vals | None
                        if inst_call_cache is not None and cls in inst_call_cache:
                            call_fn = inst_call_cache[cls]
                        else:
                            found = self.state.lookup_class_attr(cls, "__call__")
                            if not found or all(type(f) is Closure for f in found):
                                dc.sub_call(self.state.mro(cls), entry)
                                call_fn = found
                            else:
                                call_fn = None
                            if inst_call_cache is None:
                                inst_call_cache = {cls: call_fn}
                            else:
                                inst_call_cache[cls] = call_fn
                        if call_fn is None:
                            run_dyn = True
                            r = EMPTY
                        elif not call_fn:
                            continue
                        else:
                            inst_pos = [frozenset([tok]), *pos]
                            for f in call_fn:
                                assert isinstance(f, Closure)
                                r = self._dispatch_closure_cached(
                                    dc, entry, f, inst_pos, star, kws, kwstar, site,
                                    need_value=need_value, record_kill=False, snap_def=snap_def)
                                if need_value and r and r is not out_last:
                                    out_last = r
                                    if out_acc is not None:
                                        out_acc.update(r)
                                    elif not out:
                                        out = r
                                    elif r is not out and not (len(r) <= len(out) and r <= out):
                                        out_acc = set(out)
                                        out_acc.update(r)
                            continue
                    elif tt is ClassObj:
                        assert isinstance(tok, ClassObj)
                        cls = tok.cls
                        if (self.state.get_metaclasses(cls)
                                or self.state.lookup_class_attr(cls, "__new__")
                                or (self.state.builtin_bases and self.state.container_kinds(cls))):
                            run_dyn = True
                            r = EMPTY
                        else:
                            init = self.state.lookup_class_attr(cls, "__init__")
                            if init and not all(type(f) is Closure for f in init):
                                run_dyn = True
                                r = EMPTY
                            else:
                                dc.sub_init(self.state.mro(cls), entry)
                                inst_val = frozenset([Instance(cls, Alloc.of(site))])
                                if init:
                                    init_pos = [inst_val, *pos]
                                    for f in init:
                                        assert isinstance(f, Closure)
                                        self._dispatch_closure_cached(
                                            dc, entry, f, init_pos, star, kws, kwstar, site,
                                            need_value=False, record_kill=False, snap_def=snap_def)
                                r = inst_val if need_value else EMPTY
                    elif tt is StaticMethod:
                        assert isinstance(tok, StaticMethod)
                        fn = tok.func
                        if type(fn) is Closure:
                            assert isinstance(fn, Closure)
                            r = self._dispatch_closure_cached(
                                dc, entry, fn, pos, star, kws, kwstar, site,
                                need_value=need_value, record_kill=False, snap_def=snap_def)
                        else:
                            run_dyn = True
                            r = EMPTY
                    elif tt is Builtin:
                        run_dyn = True
                        r = EMPTY
                    else:
                        continue
                    if run_dyn:
                        entry.dynamic.append(tok)
                        r = self._dispatch_wrapper(tok, pos, star, kws, kwstar, site,
                                                   need_value=need_value)
                        if need_value and r:
                            if dyn_acc is not None:
                                dyn_acc.update(r)
                            elif not dyn_out:
                                dyn_out = r
                            elif r is not dyn_out:
                                dyn_acc = set(dyn_out)
                                dyn_acc.update(r)
                        continue
                    if need_value and r and r is not out_last:
                        out_last = r
                        if out_acc is not None:
                            out_acc.update(r)
                        elif not out:
                            out = r
                        elif r is not out and not (len(r) <= len(out) and r <= out):
                            out_acc = set(out)
                            out_acc.update(r)
        finally:
            if guard_poly:
                self._weak_depth -= 1
        cached_ret = frozenset(out_acc) if out_acc is not None else out
        if need_value:
            entry.ret = cached_ret
        if not hit:
            if entry.alive and len(entry.dynamic) < len(callee):
                sites[site] = entry
            else:
                entry.alive = False
                sites.pop(site, None)
        elif not entry.alive:
            sites.pop(site, None)
        if entry.writes is not None or (record_kill and entry.kills):
            self._apply_entry_writes(entry, can_kill)
        if not need_value:
            return EMPTY
        if dyn_acc is not None:
            if cached_ret:
                dyn_acc.update(cached_ret)
            return frozenset(dyn_acc)
        if dyn_out:
            if not cached_ret:
                return dyn_out
            return cached_ret | dyn_out
        return cached_ret

    def _dispatch_closure_direct(self, tok: Closure, pos: Sequence[Vals], star: Vals | None,
                                 kws: Mapping[str, Vals], kwstar: Vals | None, site: Site, *,
                                 need_value: bool,
                                 collected_writes: dict[FuncId, LocalEnv] | None
                                 ) -> tuple[Vals, dict[FuncId, LocalEnv] | None]:
        """Dispatch one `Closure` token without the `DispatchCache`, lazily collecting its writes."""
        params = self.bind_args(tok, pos, star, kws, kwstar)
        if params is None:
            return EMPTY, collected_writes
        target = self.state.resolve(tok.func, params, tok.parent)
        self.visit_fresh(target)
        self.calls.append((site, target))
        d = self.state.deps
        if self.flow:
            if d is not None:
                d.read_writes(target)
            tw = self.state.writes_of(target)
            if tw:
                if collected_writes is None:
                    collected_writes = {}
                for owner, env in tw.items():
                    dst = collected_writes.get(owner)
                    if dst is None:
                        dst = LocalEnv()
                        collected_writes[owner] = dst
                    for name, vals in env.items():
                        dst.join(name, vals)
        if not need_value:
            return EMPTY, collected_writes
        if d is not None:
            d.read_ret(target)
        return self.state.ret_of(target), collected_writes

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
        if not callee:
            return EMPTY
        dc = self.state.dispatch
        if dc is not None and not self._active_apply:
            n_callee = len(callee)
            if n_callee >= 2 or self.state.deps is None:
                if n_callee == 1:
                    (t0,) = callee
                    if type(t0) is Builtin:
                        r = self._dispatch_wrapper(t0, pos, star, kws, kwstar, site,
                                                   need_value=need_value)
                        return r if need_value else EMPTY
                return self._apply_cached(dc, callee, pos, star, kws, kwstar, site,
                                          exact=exact, need_value=need_value)
        if len(callee) == 1 and not self._active_apply:
            (tok,) = callee
            tt = type(tok)
            if tt is Closure:
                assert isinstance(tok, Closure)
                params = self.bind_args(tok, pos, star, kws, kwstar)
                if params is None:
                    return EMPTY
                target = self.state.resolve(tok.func, params, tok.parent)
                self.visit_fresh(target)
                self.calls.append((site, target))
                d = self.state.deps
                if self.flow:
                    if d is not None:
                        d.read_writes(target)
                    tw = self.state.writes_of(target)
                    kills = (self._must_kills(tok)
                             if exact and self._weak_depth == 0 and not self.node.ctx.merged
                             else frozenset())
                    if tw or kills:
                        self._apply_writes(tw or {}, kills)
                if not need_value:
                    return EMPTY
                if d is not None:
                    d.read_ret(target)
                return self.state.ret_of(target)
            if tt is Builtin:
                r = self._dispatch_wrapper(tok, pos, star, kws, kwstar, site,
                                           need_value=need_value)
                return r if need_value else EMPTY
            if tt is BoundMethod:
                assert isinstance(tok, BoundMethod)
                fn = tok.func
                if type(fn) is Closure:
                    assert isinstance(fn, Closure)
                    r, cw = self._dispatch_closure_direct(
                        fn, [frozenset([tok.receiver]), *pos], star, kws, kwstar, site,
                        need_value=need_value, collected_writes=None)
                    if cw is not None:
                        self._apply_writes({o: a.finish() for o, a in cw.items()}, frozenset())
                    return r if need_value else EMPTY
            elif tt is ClassObj:
                assert isinstance(tok, ClassObj)
                cls = tok.cls
                if not self.state.get_metaclasses(cls):
                    if (not self.state.lookup_class_attr(cls, "__new__")
                            and not (self.state.builtin_bases and self.state.container_kinds(cls))):
                        init = self.state.lookup_class_attr(cls, "__init__")
                        if not init or all(type(f) is Closure for f in init):
                            inst_val = frozenset([Instance(cls, Alloc.of(site))])
                            if init:
                                cw: dict[FuncId, LocalEnv] | None = None
                                init_pos = [inst_val, *pos]
                                for f in init:
                                    assert isinstance(f, Closure)
                                    _, cw = self._dispatch_closure_direct(
                                        f, init_pos, star, kws, kwstar, site,
                                        need_value=False, collected_writes=cw)
                                if cw is not None:
                                    self._apply_writes({o: a.finish() for o, a in cw.items()},
                                                       frozenset())
                            return inst_val if need_value else EMPTY
            elif tt is StaticMethod:
                assert isinstance(tok, StaticMethod)
                fn = tok.func
                if type(fn) is Closure:
                    assert isinstance(fn, Closure)
                    r, cw = self._dispatch_closure_direct(
                        fn, pos, star, kws, kwstar, site,
                        need_value=need_value, collected_writes=None)
                    if cw is not None:
                        self._apply_writes({o: a.finish() for o, a in cw.items()}, frozenset())
                    return r if need_value else EMPTY
            elif tt is Instance:
                assert isinstance(tok, Instance)
                call_fn = self.state.lookup_class_attr(tok.cls, "__call__")
                if not call_fn:
                    return EMPTY
                if all(type(f) is Closure for f in call_fn):
                    cw = None
                    inst_pos = [callee, *pos]
                    out_i: Vals = EMPTY
                    acc_i: set[Token] | None = None
                    for f in call_fn:
                        assert isinstance(f, Closure)
                        r, cw = self._dispatch_closure_direct(
                            f, inst_pos, star, kws, kwstar, site,
                            need_value=need_value, collected_writes=cw)
                        if need_value and r:
                            if acc_i is not None:
                                acc_i.update(r)
                            elif not out_i:
                                out_i = r
                            elif r is not out_i:
                                acc_i = set(out_i)
                                acc_i.update(r)
                    if cw is not None:
                        self._apply_writes({o: a.finish() for o, a in cw.items()}, frozenset())
                    if not need_value:
                        return EMPTY
                    return frozenset(acc_i) if acc_i is not None else out_i
            else:
                return EMPTY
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
