"""The keys of the `State` that an analysis reads, and tables of who read each one.

A `DepKey` is a tagged tuple naming one part of the `State`:

    ("ret", node)               the return value of a node
    ("env", node)               the full summary environment of a node (flow-insensitive mode)
    ("env_var", node, name)     one variable in the summary environment of a node
    ("entry", node)             the entry state of a widened node
    ("writes", node)            the side-effect writes of a node
    ("contexts", func)          the set of contexts (nodes) of a function
    ("func_env", func, name)    one variable across every context of a function
    ("extern", func)            all writes from other scopes into a function
    ("extern_var", func, name)  writes from other scopes into one variable of a function
    ("defaults", closure)       the default values of a closure
    ("class", cls)              the set of attribute names defined on a class itself
    ("class_attr", cls, name)   one attribute (and must-binding) defined on a class itself
    ("hierarchy", cls)          bases, metaclasses and builtin container bases of a class
    ("builtin_bases", None)     whether any class in the program has a builtin container base
    ("inst", instance)          the set of attribute names stored on an instance token
    ("inst_attr", instance, name) one attribute stored on an instance token
    ("heap", box)               the contents (or dict keys) of a container token

`KeyTables` holds one reader table per kind. `deps.Deps` fills it with the nodes that read each
key, to queue them when the key grows; `sparse.SparseCache` with the statements, to re-run them.
A table maps a key to a `Slot`: a single reader stored inline, promoted to an insertion-ordered
dict when a second distinct reader arrives. Most keys therefore allocate nothing, and the order
in which readers are woken does not depend on the hash seed. Keys with a name are stored in two
levels, `table[cls][name]`, so that recording a read allocates no tuple.
"""
from __future__ import annotations

from collections.abc import Hashable
from typing import Any, Literal

from ..model import Box, ClassId, Closure, FuncId, Instance, Node

DepKey = (tuple[Literal["ret", "env", "entry", "writes"], Node]
          | tuple[Literal["env_var"], Node, str]
          | tuple[Literal["contexts", "extern"], FuncId]
          | tuple[Literal["func_env", "extern_var"], FuncId, str]
          | tuple[Literal["defaults"], Closure]
          | tuple[Literal["class", "hierarchy"], ClassId]
          | tuple[Literal["class_attr"], ClassId, str]
          | tuple[Literal["builtin_bases"], None]
          | tuple[Literal["inst"], Instance]
          | tuple[Literal["inst_attr"], Instance, str]
          | tuple[Literal["heap"], Box])

type Slot[R: Hashable] = R | dict[R, None]


def add_flat[K, R: Hashable](table: dict[K, Slot[R]], key: K, reader: R) -> None:
    """Record `reader` as a reader of `key` in a one-level table.

    A reader already recorded for `key` is not added again, and the first readers keep their
    places in the slot's order.
    """
    slot = table.get(key)
    if slot is None:
        table[key] = reader
    elif slot is reader:
        return
    elif isinstance(slot, dict):
        slot[reader] = None
    else:
        table[key] = {slot: None, reader: None}


def add_named[K, R: Hashable](table: dict[K, dict[str, Slot[R]]], key: K, name: str,
                              reader: R) -> None:
    """Record `reader` as a reader of `(key, name)` in a two-level table, as `add_flat` does."""
    by_name = table.get(key)
    if by_name is None:
        table[key] = {name: reader}
        return
    slot = by_name.get(name)
    if slot is None:
        by_name[name] = reader
    elif slot is reader:
        return
    elif isinstance(slot, dict):
        slot[reader] = None
    else:
        by_name[name] = {slot: None, reader: None}


def merge_into[K, R: Hashable](table: dict[K, Slot[R]], old: K, rep: K) -> None:
    """Move every reader of `old` onto `rep` in a one-level table, dropping the entry of `old`.

    The readers of `rep` come first, followed by those of `old` that `rep` did not have.
    """
    slot = table.pop(old, None)
    if slot is None:
        return
    dst = table.get(rep)
    if dst is None:
        table[rep] = slot
    elif isinstance(slot, dict):
        if isinstance(dst, dict):
            dst.update(slot)
        else:
            merged: dict[R, None] = {dst: None}
            merged.update(slot)
            table[rep] = merged
    elif dst is not slot:
        if isinstance(dst, dict):
            dst[slot] = None
        else:
            table[rep] = {dst: None, slot: None}


class KeyTables[R: Hashable]:
    """One reader table per `DepKey` kind, each mapping a key to the `Slot` of its readers.

    `tables` maps each kind to its table, for `record` and `find`, which take a whole `DepKey`.
    The attributes are the same tables, for the fast paths of callers that know the kind. The
    readers of `("builtin_bases", None)` are stored under the key `None`, like a one-level kind.
    """

    __slots__ = (
        "ret",
        "env",
        "env_var",
        "entry",
        "writes",
        "contexts",
        "func_env",
        "extern",
        "extern_var",
        "defaults",
        "cls_all",
        "class_attr",
        "hierarchy",
        "builtin_bases",
        "inst_all",
        "inst_attr",
        "heap",
        "tables",
    )

    ret: dict[Node, Slot[R]]
    env: dict[Node, Slot[R]]
    env_var: dict[Node, dict[str, Slot[R]]]
    entry: dict[Node, Slot[R]]
    writes: dict[Node, Slot[R]]
    contexts: dict[FuncId, Slot[R]]
    func_env: dict[FuncId, dict[str, Slot[R]]]
    extern: dict[FuncId, Slot[R]]
    extern_var: dict[FuncId, dict[str, Slot[R]]]
    defaults: dict[Closure, Slot[R]]
    cls_all: dict[ClassId, Slot[R]]
    class_attr: dict[ClassId, dict[str, Slot[R]]]
    hierarchy: dict[ClassId, Slot[R]]
    builtin_bases: dict[None, Slot[R]]
    inst_all: dict[Instance, Slot[R]]
    inst_attr: dict[Instance, dict[str, Slot[R]]]
    heap: dict[Box, Slot[R]]
    tables: dict[str, dict[Any, Any]]

    def __init__(self) -> None:
        """Create an empty table for every kind."""
        self.ret = {}
        self.env = {}
        self.env_var = {}
        self.entry = {}
        self.writes = {}
        self.contexts = {}
        self.func_env = {}
        self.extern = {}
        self.extern_var = {}
        self.defaults = {}
        self.cls_all = {}
        self.class_attr = {}
        self.hierarchy = {}
        self.builtin_bases = {}
        self.inst_all = {}
        self.inst_attr = {}
        self.heap = {}
        self.tables = {
            "ret": self.ret,
            "env": self.env,
            "env_var": self.env_var,
            "entry": self.entry,
            "writes": self.writes,
            "contexts": self.contexts,
            "func_env": self.func_env,
            "extern": self.extern,
            "extern_var": self.extern_var,
            "defaults": self.defaults,
            "class": self.cls_all,
            "class_attr": self.class_attr,
            "hierarchy": self.hierarchy,
            "builtin_bases": self.builtin_bases,
            "inst": self.inst_all,
            "inst_attr": self.inst_attr,
            "heap": self.heap,
        }

    def record(self, key: DepKey, reader: R) -> None:
        """Record `reader` as a reader of `key`."""
        if len(key) == 2:
            add_flat(self.tables[key[0]], key[1], reader)
        else:
            add_named(self.tables[key[0]], key[1], key[2], reader)

    def find(self, key: DepKey) -> Slot[R] | None:
        """Return the readers recorded for `key`, or None when nothing read it."""
        table = self.tables[key[0]]
        if len(key) == 2:
            return table.get(key[1])
        by_name = table.get(key[1])
        return None if by_name is None else by_name.get(key[2])
