"""Layer 1 of the state: `TableLayer`, the tables kept per node, closure, instance and scope:
summaries, entry states, return values, default values, instance attributes and the writes to
other scopes."""
from __future__ import annotations

from ...model import EMPTY, Closure, FuncId, Instance, Node, Vals
from ..staging import Env, Writes
from .base import EMPTY_ENV, StateBase


class TableLayer(StateBase):
    """Layer 1 of `State`: joins into and reads of the per-node, per-closure, per-instance and
    per-scope tables, each reporting what grew (`grew`)."""

    def add_defaults(self, tok: Closure, env: Env) -> None:
        """Join `env`, default values by parameter name, into those of closure `tok`.

        A def or lambda records the values its default expressions had when it ran; calls that
        leave the parameter open bind them (`Interp.bind_args`). Closures whose parent was
        widened away share one token, so their defaults are joined.
        """
        self.defaults.setdefault(tok, {})
        grown = False
        for name, vals in env.items():
            if self._defaults_acc.join(self.defaults, tok, name, vals):
                grown = True
        if grown:
            if self.dispatch is not None:
                self.dispatch.on_defaults_grew()
            self.grew(("defaults", tok))

    def defaults_of(self, tok: Closure) -> Env:
        """Return the materialized default values of closure `tok`."""
        self._defaults_acc.flush_key(self.defaults, tok)
        return self.defaults.get(tok, EMPTY_ENV)

    def add_inst_attr(self, inst: Instance, name: str, vals: Vals) -> None:
        """Join `vals` into attribute `name` of instance `inst`, setting `changed` if it grew."""
        existing = self.inst_attrs.get(inst)
        is_new = existing is None or name not in existing
        if self._inst_acc.join(self.inst_attrs, inst, name, vals, allow_empty=True):
            self.grew(("inst_attr", inst, name))
            if is_new:
                self.grew(("inst", inst))

    def inst_attr(self, inst: Instance, name: str) -> Vals:
        """Return what has been stored into attribute `name` of instance `inst` itself."""
        d = self.deps
        if d is not None:
            d.read_inst_attr(inst, name)
        if self._inst_acc.dirty:
            self._inst_acc.flush_name(self.inst_attrs, inst, name)
        return self.inst_attrs.get(inst, EMPTY_ENV).get(name, EMPTY)

    def add_extern(self, func: FuncId, name: str, vals: Vals) -> None:
        """Join `vals` into the writes to variable `name` of `func` made from other scopes.

        These are `global` and `nonlocal` writes, and attribute writes to a module object,
        which `func`, a module body, then holds as a global.
        """
        self.extern.setdefault(func, {})
        if self._extern_acc.join(self.extern, func, name, vals):
            self.grew(("extern_var", func, name))
            self.grew(("extern", func))

    def extern_of(self, func: FuncId) -> Env:
        """Return the materialized cross-scope writes targeting `func`."""
        self._extern_acc.flush_key(self.extern, func)
        return self.extern.get(func, EMPTY_ENV)

    def extern_val(self, func: FuncId, name: str) -> Vals:
        """Return the materialized cross-scope writes targeting `(func, name)`."""
        self._extern_acc.flush_name(self.extern, func, name)
        return self.extern.get(func, EMPTY_ENV).get(name, EMPTY)

    def add_write(self, node: Node, func: FuncId, name: str, vals: Vals) -> None:
        """Join `vals` into the side-effect writes of `node` to `(func, name)`.

        Records `global`, `nonlocal` and module-attribute writes performed directly by `node`
        or transitively by its callees, so callers in flow mode can apply them at call sites.
        """
        if self._writes_acc.join(self.writes, node, func, name, vals):
            if self.dispatch is not None:
                self.dispatch.on_writes_grew(node)
            self.grew(("writes", node))

    def writes_of(self, node: Node) -> Writes | None:
        """Return the materialized side-effect writes recorded for `node`, or None."""
        if self._writes_acc.dirty:
            self._writes_acc.flush_node(self.writes, node)
        return self.writes.get(node) if self.writes else None

    def entry_of(self, node: Node) -> Env:
        """Return the materialized widened entry environment of `node`."""
        self._entry_acc.flush_key(self.entry, node)
        return self.entry.get(node, EMPTY_ENV)

    def env_of(self, node: Node) -> Env:
        """Return the materialized summary environment of `node`."""
        self._envs_acc.flush_key(self.envs, node)
        return self.envs.get(node, EMPTY_ENV)

    def env_val(self, node: Node, name: str) -> Vals:
        """Return the materialized value of local `name` in `node`'s summary."""
        if self._envs_acc.dirty:
            self._envs_acc.flush_name(self.envs, node, name)
        return self.envs.get(node, EMPTY_ENV).get(name, EMPTY)

    def join_env_key(self, node: Node, name: str, vals: Vals) -> bool:
        """Join `vals` into `envs[node][name]`; return True if it grew."""
        return self._envs_acc.join(self.envs, node, name, vals)

    def join_env(self, node: Node, env: Env) -> bool:
        """Join every binding of `env` into `envs[node]`, reporting growth; return True if any
        grew."""
        grown = False
        func = node.func
        for k, v in env.items():
            if self._envs_acc.join(self.envs, node, k, v):
                grown = True
                self.grew(("env_var", node, k))
                self.grew(("func_env", func, k))
        if grown and not self.flow:
            self.grew(("env", node))
        return grown

    def ret_of(self, node: Node) -> Vals:
        """Return the materialized return value of `node`."""
        if self._ret_acc.dirty:
            return self._ret_acc.get(self.ret, node)
        return self.ret.get(node, EMPTY)

    def join_ret(self, node: Node, ret: Vals) -> bool:
        """Join `ret` into `ret[node]`; return True if it grew."""
        if self._ret_acc.join(self.ret, node, ret):
            if self.dispatch is not None:
                self.dispatch.on_ret_grew(node)
            return True
        return False
