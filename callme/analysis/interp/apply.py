"""Layer 4 of the interpreter, `ApplyLayer`: `apply`, which calls every callable a value may be."""
from __future__ import annotations

from abc import ABC
from collections.abc import Mapping, Sequence
from typing import override

from ...model import (
    EMPTY,
    Alloc,
    BoundMethod,
    Builtin,
    ClassId,
    ClassObj,
    Closure,
    Instance,
    Site,
    StaticMethod,
    Token,
    ValAcc,
    Vals,
)
from ..dispatch import DispatchCache, DispatchEntry
from ..staging import WritesJoin
from .calls import CallLayer


class ApplyLayer(CallLayer, ABC):
    """Layer 4: `apply`. Calling every callable a value may be, in one of three ways:

    `_apply_cached`  through the dispatch cache (`State.dispatch`), which remembers what the
                     call at this site dispatched before, so only what changed is done again
    `_apply_one`     for a single callee token, straight at the closures it runs
    `_apply_each`    token by token, with every wrapper token going through
                     `_dispatch_wrapper`; this is the only way inside a wrapper's dispatch,
                     where the cycle guard (`_active_apply`) is active

    The first two reach the closures behind a bound or static method, an instance's
    `__call__` or a class's `__init__` directly, where `_apply_each` would call
    `_dispatch_wrapper`, which calls `apply` again.
    """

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
        if self._active_apply:
            return self._apply_each(callee, pos, star, kws, kwstar, site,
                                    exact=exact, need_value=need_value)
        dc = self.state.dispatch
        if len(callee) == 1:
            (tok,) = callee
            if type(tok) is Builtin:
                r = self._dispatch_wrapper(tok, pos, star, kws, kwstar, site,
                                           need_value=need_value)
                return r if need_value else EMPTY
            # The worklist solver revisits only nodes whose inputs grew, so a single callee
            # there gains little from the cache; the rounds solver re-runs every call.
            if dc is None or self.state.deps is not None:
                r = self._apply_one(tok, pos, star, kws, kwstar, site,
                                    exact=exact, need_value=need_value)
                if r is not None:
                    return r
                return self._apply_each(callee, pos, star, kws, kwstar, site,
                                        exact=exact, need_value=need_value)
        if dc is not None:
            return self._apply_cached(dc, callee, pos, star, kws, kwstar, site,
                                      exact=exact, need_value=need_value)
        return self._apply_each(callee, pos, star, kws, kwstar, site,
                                exact=exact, need_value=need_value)

    def _can_kill(self, exact: bool) -> bool:
        """Return True if a call through an `exact` callee may kill: flow mode, not weak."""
        return exact and self.flow and self._weak_depth == 0 and not self.node.ctx.merged

    def _call_closure(self, tok: Closure, pos: Sequence[Vals], star: Vals | None,
                      kws: Mapping[str, Vals], kwstar: Vals | None, site: Site,
                      need_value: bool, writes: WritesJoin) -> Vals | None:
        """Call closure `tok`, joining its side-effect writes into `writes`; return its result.

        Return None when the call does not match the signature, and EMPTY when `need_value` is
        False.
        """
        params = self.bind_args(tok, pos, star, kws, kwstar)
        if params is None:
            return None
        target = self._enter(tok, params, site)
        d = self.state.deps
        if self.flow:
            if d is not None:
                d.read_writes(target)
            tw = self.state.writes_of(target)
            if tw:
                writes.join(tw)
        if not need_value:
            return EMPTY
        if d is not None:
            d.read_ret(target)
        return self.state.ret_of(target)

    def _apply_one(self, tok: Token, pos: Sequence[Vals], star: Vals | None,
                   kws: Mapping[str, Vals], kwstar: Vals | None, site: Site, *,
                   exact: bool, need_value: bool) -> Vals | None:
        """Call the single callee `tok` straight at the closures it runs, without the cache.

        A closure is called directly, killing what it must write when `exact` allows it
        (`_can_kill`). A bound or static method of a closure, an instance whose `__call__` is
        only closures and a class whose instances need only `__init__` closures (`_plain_init`)
        call those closures. Return None for any other callable, which needs `_apply_each`.
        """
        tt = type(tok)
        if tt is Closure:
            assert isinstance(tok, Closure)
            params = self.bind_args(tok, pos, star, kws, kwstar)
            if params is None:
                return EMPTY
            target = self._enter(tok, params, site)
            d = self.state.deps
            if self.flow:
                if d is not None:
                    d.read_writes(target)
                tw = self.state.writes_of(target)
                kills = self._must_kills(tok) if self._can_kill(exact) else frozenset()
                if tw or kills:
                    self._apply_writes(tw or {}, kills)
            if not need_value:
                return EMPTY
            if d is not None:
                d.read_ret(target)
            return self.state.ret_of(target)
        writes = WritesJoin()
        if isinstance(tok, (BoundMethod, StaticMethod)):
            fn = tok.func
            if not isinstance(fn, Closure):
                return None
            args = [frozenset([tok.receiver]), *pos] if isinstance(tok, BoundMethod) else pos
            out = self._call_closure(fn, args, star, kws, kwstar, site, need_value, writes)
        elif isinstance(tok, ClassObj):
            init = self._plain_init(tok.cls)
            if init is None:
                return None
            out = frozenset([Instance(tok.cls, Alloc.of(site))])
            init_pos = [out, *pos]
            for f in init:
                assert isinstance(f, Closure)
                self._call_closure(f, init_pos, star, kws, kwstar, site, False, writes)
        elif isinstance(tok, Instance):
            call_fn = self._closure_attr(tok.cls, "__call__")
            if call_fn is None:
                return None
            acc = ValAcc()
            inst_pos = [frozenset([tok]), *pos]
            for f in call_fn:
                assert isinstance(f, Closure)
                r = self._call_closure(f, inst_pos, star, kws, kwstar, site, need_value, writes)
                if r:
                    acc.add(r)
            out = acc.finish()
        else:
            return EMPTY
        if writes:
            self._apply_writes(writes.finish(), frozenset())
        return (out or EMPTY) if need_value else EMPTY

    def _apply_each(self, callee: Vals, pos: Sequence[Vals], star: Vals | None,
                    kws: Mapping[str, Vals], kwstar: Vals | None, site: Site, *,
                    exact: bool, need_value: bool) -> Vals:
        """Call each token of `callee` in turn, without the cache, and return the results.

        Closures are called here; every other callable goes through `_dispatch_wrapper`. With
        more than one callee and not only closures, the calls are weak (`_weak_depth`).
        """
        all_closures = all(type(t) is Closure for t in callee)
        record_kill = self._can_kill(exact) and all_closures
        out = ValAcc()
        writes = WritesJoin()
        kills: frozenset[str] | None = None
        guard_poly = not all_closures and len(callee) > 1
        if guard_poly:
            self._weak_depth += 1
        try:
            for tok in callee:
                if isinstance(tok, Closure):
                    r = self._call_closure(tok, pos, star, kws, kwstar, site, need_value, writes)
                    if r is None:
                        continue
                    if record_kill:
                        tk = self._must_kills(tok)
                        kills = tk if kills is None else kills & tk
                elif isinstance(tok, (Builtin, BoundMethod, ClassObj, StaticMethod, Instance)):
                    r = self._dispatch_wrapper(tok, pos, star, kws, kwstar, site,
                                               need_value=need_value)
                else:
                    continue  # ClassMethod, Super, Property, Box and Module are not callable
                if need_value:
                    out.add(r)
        finally:
            if guard_poly:
                self._weak_depth -= 1
        if writes or kills:
            self._apply_writes(writes.finish(), kills or frozenset())
        return out.finish() if need_value else EMPTY

    def _apply_cached(self, dc: DispatchCache, callee: Vals, pos: Sequence[Vals],
                      star: Vals | None, kws: Mapping[str, Vals], kwstar: Vals | None,
                      site: Site, *, exact: bool, need_value: bool) -> Vals:
        """Call `callee` as `apply` does, through this site's entry in the dispatch cache `dc`.

        The entry for `(self.node, site)` remembers the last call made there with the same
        arguments: the callee tokens it dispatched, the union of their results, their writes
        and the variables they all kill. When `callee` is that callee set or a superset of it
        (`DispatchEntry.delta`), only the new tokens are dispatched (`_dispatch_delta`), the
        tokens the cache cannot summarise (`entry.dynamic`) run again, and only the targets
        whose result or writes grew since are read again. Any other call replaces the entry.
        """
        can_kill = exact and self.flow and self._weak_depth == 0 and not self.node.ctx.merged
        sites = self._dispatch_sites
        if sites is None:
            sites = self._dispatch_sites = dc.for_node(self.node)
        entry = sites.get(site)
        delta = None if entry is None else entry.delta(callee, pos, star, kws, kwstar,
                                                        need_value, can_kill, dc.defaults_ver)
        if entry is not None and delta is not None and not delta and entry.is_clean():
            # The hot path: replay the cached edges, writes and result.
            if not self.flow and entry.pending_targets:
                self.calls.extend([(site, t) for t in entry.pending_targets])
            if entry.writes is not None or entry.kills:
                self._apply_entry_writes(entry, can_kill)
            return entry.ret if need_value else EMPTY
        snap_def = dc.defaults_ver
        hit = entry is not None and delta is not None
        if entry is not None and delta is not None:
            self._refresh_entry(entry, site)
            rerun = tuple(entry.dynamic)
        else:
            if entry is not None:
                entry.alive = False
            entry = DispatchEntry(pos, star, kws, kwstar, need_value, can_kill, callee, snap_def)
            delta = callee
            rerun = ()
        entry.note_kinds(delta)
        guard_poly = not entry.all_closures and len(callee) > 1
        out = ValAcc(entry.ret if (hit and need_value) else EMPTY)
        if hit and need_value and entry.dirty_ret:
            dirty, entry.dirty_ret = entry.dirty_ret, None
            for t in dirty:
                out.add(self.state.ret_of(t))
        dyn = ValAcc()
        if guard_poly:
            self._weak_depth += 1
        try:
            for tok in rerun:
                r = self._dispatch_wrapper(tok, pos, star, kws, kwstar, site,
                                           need_value=need_value)
                if need_value:
                    dyn.add(r)
            if delta:
                self._dispatch_delta(dc, entry, delta, pos, star, kws, kwstar, site,
                                     need_value=need_value,
                                     record_kill=can_kill and entry.all_closures,
                                     snap_def=snap_def, out=out, dyn=dyn)
        finally:
            if guard_poly:
                self._weak_depth -= 1
        ret = out.finish()
        if need_value:
            entry.ret = ret
        if not hit:
            # Keep a new entry only if some token is not dynamic: otherwise it saves nothing.
            if entry.alive and len(entry.dynamic) < len(callee):
                sites[site] = entry
            else:
                entry.alive = False
                sites.pop(site, None)
        elif not entry.alive:
            sites.pop(site, None)
        if entry.writes is not None or entry.kills:
            self._apply_entry_writes(entry, can_kill)
        if not need_value:
            return EMPTY
        dyn.add(ret)
        return dyn.finish()

    def _refresh_entry(self, entry: DispatchEntry, site: Site) -> None:
        """Bring the reused cache `entry` up to date before new tokens are dispatched into it.

        In flow-insensitive mode, the edges it dispatched are recorded again. Its targets that
        are still fresh are analysed now (`visit_fresh`), and in flow mode the writes of its
        targets whose writes grew are joined in again.
        """
        if not self.flow and entry.pending_targets:
            self.calls.extend([(site, t) for t in entry.pending_targets])
        if entry.fresh_pending and self.nest is not None:
            pending, entry.fresh_pending = entry.fresh_pending, None
            still = []
            for t in pending:
                self.visit_fresh(t)
                if t in self.state.fresh:
                    still.append(t)
            if still:
                entry.fresh_pending = still
        if self.flow and entry.dirty_writes:
            dirty, entry.dirty_writes = entry.dirty_writes, None
            for t in dirty:
                tw = self.state.writes_of(t)
                if tw:
                    entry.add_writes(tw)

    def _dispatch_delta(self, dc: DispatchCache, entry: DispatchEntry, delta: Vals,
                        pos: Sequence[Vals], star: Vals | None, kws: Mapping[str, Vals],
                        kwstar: Vals | None, site: Site, *, need_value: bool, record_kill: bool,
                        snap_def: int, out: ValAcc, dyn: ValAcc) -> None:
        """Dispatch the callee tokens `delta` that `entry` has not dispatched yet.

        Each token's closures are dispatched into `entry` (`_dispatch_static`) and their
        results join `out`. A token the cache cannot summarise becomes one of the entry's
        `dynamic` tokens, which run through `_dispatch_wrapper` now and on every later call;
        their results join `dyn`.

        record_kill  every callee is a closure and the call may kill (`_can_kill`)
        snap_def     `dc.defaults_ver` when the call started, kept by entries that read defaults
        """
        inst_calls: dict[ClassId, Vals | None] = {}
        for tok in delta:
            r = self._dispatch_static(dc, entry, tok, pos, star, kws, kwstar, site,
                                      need_value, record_kill, snap_def, inst_calls)
            if r is None:
                entry.dynamic.append(tok)
                r = self._dispatch_wrapper(tok, pos, star, kws, kwstar, site,
                                           need_value=need_value)
                if need_value:
                    dyn.add(r)
            elif need_value:
                out.add(r)

    def _dispatch_static(self, dc: DispatchCache, entry: DispatchEntry, tok: Token,
                         pos: Sequence[Vals], star: Vals | None, kws: Mapping[str, Vals],
                         kwstar: Vals | None, site: Site, need_value: bool, record_kill: bool,
                         snap_def: int, inst_calls: dict[ClassId, Vals | None]) -> Vals | None:
        """Dispatch the closures that callee `tok` runs into `entry`; return their results.

        These are the token itself for a closure, the function of a bound or static method,
        the `__call__` of an instance (`_closure_attr`) and the `__init__` of a class
        (`_plain_init`), when those are closures. The entry subscribes to the classes whose
        attributes chose them. Return None if `tok` must be dispatched dynamically.

        inst_calls  the `__call__` closures found for each instance class during this call
        """
        call = self._dispatch_closure_cached
        if isinstance(tok, Closure):
            return call(dc, entry, tok, pos, star, kws, kwstar, site, need_value=need_value,
                        record_kill=record_kill, snap_def=snap_def)
        if isinstance(tok, (BoundMethod, StaticMethod)):
            fn = tok.func
            if not isinstance(fn, Closure):
                return None
            args = [frozenset([tok.receiver]), *pos] if isinstance(tok, BoundMethod) else pos
            return call(dc, entry, fn, args, star, kws, kwstar, site, need_value=need_value,
                        record_kill=False, snap_def=snap_def)
        if isinstance(tok, Instance):
            if not entry.alive:
                inst_calls.clear()  # the entry was invalidated: a class may have changed
            cls = tok.cls
            if cls in inst_calls:
                call_fn = inst_calls[cls]
            else:
                call_fn = inst_calls[cls] = self._closure_attr(cls, "__call__")
                if call_fn is not None:
                    dc.sub_call(self.state.mro(cls), entry)
            if call_fn is None:
                return None
            acc = ValAcc()
            inst_pos = [frozenset([tok]), *pos]
            for f in call_fn:
                assert isinstance(f, Closure)
                acc.add(call(dc, entry, f, inst_pos, star, kws, kwstar, site,
                             need_value=need_value, record_kill=False, snap_def=snap_def))
            return acc.finish()
        if isinstance(tok, ClassObj):
            init = self._plain_init(tok.cls)
            if init is None:
                return None
            dc.sub_init(self.state.mro(tok.cls), entry)
            inst = frozenset([Instance(tok.cls, Alloc.of(site))])
            init_pos = [inst, *pos]
            for f in init:
                assert isinstance(f, Closure)
                call(dc, entry, f, init_pos, star, kws, kwstar, site, need_value=False,
                     record_kill=False, snap_def=snap_def)
            return inst
        if isinstance(tok, Builtin):
            return None
        return EMPTY  # ClassMethod, Super, Property, Box and Module are not callable

    def _dispatch_closure_cached(self, dc: DispatchCache, entry: DispatchEntry, tok: Closure,
                                 pos: Sequence[Vals], star: Vals | None, kws: Mapping[str, Vals],
                                 kwstar: Vals | None, site: Site, *, need_value: bool,
                                 record_kill: bool, snap_def: int) -> Vals:
        """Dispatch closure `tok` into `entry`, subscribing `entry` to its result and writes.

        The entry notes whether binding read default values (it is then stale once defaults
        grow), which targets are still fresh, and in flow-insensitive mode the edges it made.
        In flow mode it joins the target's writes, and with `record_kill` the kills.
        """
        self._bind_read_defaults = False
        params = self.bind_args(tok, pos, star, kws, kwstar)
        if self._bind_read_defaults and not entry.uses_defaults:
            entry.uses_defaults = True
            entry.defaults_ver = snap_def
        if params is None:
            return EMPTY
        target = self._enter(tok, params, site)
        if target in self.state.fresh:
            if entry.fresh_pending is None:
                entry.fresh_pending = [target]
            else:
                entry.fresh_pending.append(target)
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
        """Apply the accumulated writes and strong kills of `entry` to `self.env`."""
        kills = entry.kills if (can_kill and entry.all_closures and entry.kills) else frozenset()
        if entry.writes is not None:
            self._apply_writes(entry.finished_writes(), kills)
        elif kills:
            self._apply_writes({}, kills)
