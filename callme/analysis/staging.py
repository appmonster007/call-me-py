"""Deferred mutable staging for monotonically growing `State` tables.

Growing an immutable `frozenset` one small batch at a time is O(N^2) across N writes. The
accumulators here keep small or single-write slots directly in their backing `State` dict as
immutable `Vals`, and promote a slot to a mutable `set` once it grows past `promote_at`.
Subsequent writes update the `set` in O(|new|) amortized time, and dirty slots are frozen back
into the backing dict lazily on read or in bulk via `flush_all`.

Every key written to a staged table is still inserted into the backing dict immediately on its
first write, so membership checks (`name in table[key]`) stay accurate without flushing.
"""
from __future__ import annotations

from collections.abc import Mapping

from ..model import EMPTY, FuncId, Node, Token, Vals

PROMOTE_AT = 8  # existing token count before promoting a growing slot to a mutable `set`

Env = dict[str, Vals]
Writes = dict[FuncId, Env]  # owner function -> {name: values written by a node / its callees}


class FlatAcc[K]:
    """Deferred mutable staging for a flat `dict[K, Vals]` table (such as `heap` or `ret`).

    promote_at  existing token count at which a growing slot promotes to a mutable `set`
    """

    __slots__ = ("sets", "dirty", "promote_at")

    def __init__(self, promote_at: int = PROMOTE_AT) -> None:
        """Create an empty staging buffer with promotion threshold `promote_at`."""
        self.sets: dict[K, set[Token]] = {}
        self.dirty: set[K] = set()
        self.promote_at = promote_at

    def join(self, table: dict[K, Vals], key: K, vals: Vals) -> bool:
        """Join non-empty `vals` into `table[key]`; return True if the slot grew."""
        if not vals:
            return False
        if self.sets:
            s = self.sets.get(key)
            if s is not None:
                before = len(s)
                s.update(vals)
                if len(s) > before:
                    self.dirty.add(key)
                    return True
                return False
        old = table.get(key)
        if old is None:
            table[key] = vals
            return True
        if vals is old or vals <= old:
            return False
        if old <= vals:
            table[key] = vals
            return True
        if len(old) >= self.promote_at:
            s = set(old)
            s.update(vals)
            self.sets[key] = s
            self.dirty.add(key)
        else:
            table[key] = old | vals
        return True

    def join_diff(self, table: dict[K, Vals], key: K, vals: Vals) -> Vals | set[Token] | None:
        """Join non-empty `vals` into `table[key]`; return only the newly added tokens, or None."""
        if not vals:
            return None
        if self.sets:
            s = self.sets.get(key)
            if s is not None:
                if vals <= s:
                    return None
                diff = set(vals - s)
                s.update(diff)
                self.dirty.add(key)
                return diff
        old = table.get(key)
        if old is None:
            table[key] = vals
            return vals
        if vals is old or vals <= old:
            return None
        diff = set(vals - old)
        if len(old) >= self.promote_at:
            s = set(old)
            s.update(diff)
            self.sets[key] = s
            self.dirty.add(key)
        else:
            table[key] = old | vals
        return diff

    def get(self, table: dict[K, Vals], key: K) -> Vals:
        """Materialise `table[key]` if dirty and return it (`EMPTY` when absent)."""
        if self.dirty and key in self.dirty:
            self.dirty.discard(key)
            val = frozenset(self.sets[key])
            table[key] = val
            return val
        return table.get(key, EMPTY)

    def flush_all(self, table: dict[K, Vals], *, clear: bool = False) -> None:
        """Materialise every dirty slot into `table`; drop staging sets when `clear` is set."""
        if self.dirty:
            for key in self.dirty:
                table[key] = frozenset(self.sets[key])
            self.dirty.clear()
        if clear:
            self.sets.clear()


class EnvAcc[K]:
    """Deferred mutable staging for a `dict[K, Env]` table (`entry`, `envs`, `*_attrs`, ...).

    promote_at  existing token count at which a growing slot promotes to a mutable `set`
    """

    __slots__ = ("sets", "dirty", "promote_at")

    def __init__(self, promote_at: int = PROMOTE_AT) -> None:
        """Create an empty staging buffer with promotion threshold `promote_at`."""
        self.sets: dict[K, dict[str, set[Token]]] = {}
        self.dirty: dict[K, set[str]] = {}
        self.promote_at = promote_at

    def join(self, table: dict[K, Env], key: K, name: str, vals: Vals, *,
             allow_empty: bool = False) -> bool:
        """Join `vals` into `table[key][name]`; return True if the slot grew.

        allow_empty  when True, inserting `EMPTY` for a missing `name` creates the entry and
                     reports growth (as `class_attrs` and `inst_attrs` require)
        """
        if not vals and not allow_empty:
            return False
        env = table.get(key)
        if env is None:
            table[key] = {name: vals}
            return True
        if self.sets:
            ksets = self.sets.get(key)
            if ksets is not None:
                s = ksets.get(name)
                if s is not None:
                    if not vals:
                        return False
                    before = len(s)
                    s.update(vals)
                    if len(s) > before:
                        self.dirty.setdefault(key, set()).add(name)
                        return True
                    return False
        old = env.get(name)
        if old is None:
            env[name] = vals
            return True
        if not vals or vals is old or vals <= old:
            return False
        if old <= vals:
            env[name] = vals
            return True
        if len(old) >= self.promote_at:
            s = set(old)
            s.update(vals)
            self.sets.setdefault(key, {})[name] = s
            self.dirty.setdefault(key, set()).add(name)
        else:
            env[name] = old | vals
        return True

    def flush_key(self, table: dict[K, Env], key: K) -> None:
        """Materialise every dirty name of `key` into `table[key]`."""
        if not self.dirty:
            return
        names = self.dirty.pop(key, None)
        if names is not None:
            env = table[key]
            ksets = self.sets[key]
            for name in names:
                env[name] = frozenset(ksets[name])

    def flush_name(self, table: dict[K, Env], key: K, name: str) -> None:
        """Materialise `(key, name)` into `table[key][name]` if it is dirty."""
        if not self.dirty:
            return
        names = self.dirty.get(key)
        if names is not None and name in names:
            names.discard(name)
            if not names:
                del self.dirty[key]
            table[key][name] = frozenset(self.sets[key][name])

    def flush_all(self, table: dict[K, Env], *, clear: bool = False) -> None:
        """Materialise every dirty slot into `table`; drop staging sets when `clear` is set."""
        if self.dirty:
            for key, names in self.dirty.items():
                env = table[key]
                ksets = self.sets[key]
                for name in names:
                    env[name] = frozenset(ksets[name])
            self.dirty.clear()
        if clear:
            self.sets.clear()


class WritesAcc:
    """Deferred mutable staging for `State.writes` (`dict[Node, dict[FuncId, Env]]`)."""

    __slots__ = ("sets", "dirty", "promote_at")

    def __init__(self, promote_at: int = PROMOTE_AT) -> None:
        """Create an empty staging buffer with promotion threshold `promote_at`."""
        self.sets: dict[tuple[Node, FuncId], dict[str, set[Token]]] = {}
        self.dirty: dict[Node, dict[FuncId, set[str]]] = {}
        self.promote_at = promote_at

    def join(self, table: dict[Node, Writes], node: Node, func: FuncId,
             name: str, vals: Vals) -> bool:
        """Join non-empty `vals` into `table[node][func][name]`; return True if it grew."""
        if not vals:
            return False
        ws = table.get(node)
        if ws is None:
            table[node] = {func: {name: vals}}
            return True
        env = ws.get(func)
        if env is None:
            ws[func] = {name: vals}
            return True
        if self.sets:
            pair = (node, func)
            ksets = self.sets.get(pair)
            if ksets is not None:
                s = ksets.get(name)
                if s is not None:
                    before = len(s)
                    s.update(vals)
                    if len(s) > before:
                        self.dirty.setdefault(node, {}).setdefault(func, set()).add(name)
                        return True
                    return False
        old = env.get(name)
        if old is None:
            env[name] = vals
            return True
        if vals is old or vals <= old:
            return False
        if old <= vals:
            env[name] = vals
            return True
        if len(old) >= self.promote_at:
            s = set(old)
            s.update(vals)
            self.sets.setdefault((node, func), {})[name] = s
            self.dirty.setdefault(node, {}).setdefault(func, set()).add(name)
        else:
            env[name] = old | vals
        return True

    def flush_node(self, table: dict[Node, Writes], node: Node) -> None:
        """Materialise every dirty write of `node` into `table[node]`."""
        if not self.dirty:
            return
        by_owner = self.dirty.pop(node, None)
        if by_owner is not None:
            ws = table[node]
            for func, names in by_owner.items():
                env = ws[func]
                ksets = self.sets[(node, func)]
                for name in names:
                    env[name] = frozenset(ksets[name])

    def flush_all(self, table: dict[Node, Writes], *, clear: bool = False) -> None:
        """Materialise every dirty write into `table`; drop staging sets when `clear` is set."""
        if self.dirty:
            for node, by_owner in self.dirty.items():
                ws = table[node]
                for func, names in by_owner.items():
                    env = ws[func]
                    ksets = self.sets[(node, func)]
                    for name in names:
                        env[name] = frozenset(ksets[name])
            self.dirty.clear()
        if clear:
            self.sets.clear()


class LocalEnv:
    """Mutable environment accumulator for flow-mode `summary` and `try` accumulators.

    First and small bindings stay directly in `env` as immutable `Vals`; keys that grow past
    `PROMOTE_AT` promote to a mutable `set` and freeze lazily on `get()` or `finish()`.
    """

    __slots__ = ("env", "_sets", "_dirty")

    def __init__(self, initial: Env | None = None, *, copy: bool = True) -> None:
        """Start an accumulator from `initial`, copying it unless `copy` is False."""
        if initial is None:
            self.env: Env = {}
        else:
            self.env = dict(initial) if copy else initial
        self._sets: dict[str, set[Token]] | None = None
        self._dirty: set[str] | None = None

    def join(self, name: str, vals: Vals) -> bool:
        """Join non-empty `vals` into `name`; return True if the slot grew."""
        if not vals:
            return False
        if self._sets is not None:
            s = self._sets.get(name)
            if s is not None:
                before = len(s)
                s.update(vals)
                if len(s) > before:
                    assert self._dirty is not None
                    self._dirty.add(name)
                    return True
                return False
        old = self.env.get(name)
        if old is None:
            self.env[name] = vals
            return True
        if vals is old or vals <= old:
            return False
        if old <= vals:
            self.env[name] = vals
            return True
        if len(old) >= PROMOTE_AT:
            s = set(old)
            s.update(vals)
            if self._sets is None:
                self._sets = {}
                self._dirty = set()
            self._sets[name] = s
            assert self._dirty is not None
            self._dirty.add(name)
        else:
            self.env[name] = old | vals
        return True

    def set_val(self, name: str, vals: Vals) -> None:
        """Store `vals` directly under `name` (for marker keys such as `inexact_key`)."""
        self.env[name] = vals

    def get(self, name: str) -> Vals:
        """Materialise `name` if dirty and return its value (`EMPTY` when absent)."""
        if self._dirty and name in self._dirty:
            self._dirty.discard(name)
            assert self._sets is not None
            val = frozenset(self._sets[name])
            self.env[name] = val
            return val
        return self.env.get(name, EMPTY)

    def finish(self) -> Env:
        """Materialise every dirty key and return the resulting `Env`."""
        if self._dirty:
            assert self._sets is not None
            for name in self._dirty:
                self.env[name] = frozenset(self._sets[name])
            self._dirty.clear()
        return self.env


class WritesJoin:
    """Mutable join of the side-effect `Writes` of several callees, one `LocalEnv` per owner.

    `apply` joins what every dispatched closure writes and applies the union once, and a
    `DispatchEntry` keeps the writes of the targets it dispatched so far.
    """

    __slots__ = ("envs",)

    def __init__(self) -> None:
        """Start with no writes."""
        self.envs: dict[FuncId, LocalEnv] = {}

    def __bool__(self) -> bool:
        return bool(self.envs)

    def join(self, writes: Mapping[FuncId, Env]) -> bool:
        """Join `writes` into the accumulated writes; return True if any variable grew."""
        envs = self.envs
        grew = False
        for owner, env in writes.items():
            dst = envs.get(owner)
            if dst is None:
                dst = envs[owner] = LocalEnv()
            for name, vals in env.items():
                if dst.join(name, vals):
                    grew = True
        return grew

    def finish(self) -> Writes:
        """Return the accumulated writes as a plain `Writes`."""
        return {owner: acc.finish() for owner, acc in self.envs.items()}
