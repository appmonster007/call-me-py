"""Dependency tracking for the worklist solver: the keys of the state a node's analysis reads,
and who read them.

A `DepKey` is a tagged tuple naming one part of the `State`:

    ("ret", node)        the return value of a node
    ("env", node)        the summary environment of a node
    ("entry", node)      the entry state of a widened node
    ("writes", node)     the side-effect writes of a node
    ("contexts", func)   the set of contexts (nodes) of a function
    ("func_env", func)   the summary environments of all the nodes of a function
    ("extern", func)     the writes from other scopes into a function
    ("defaults", closure)  the default values of a closure
    ("class", cls)       the attributes defined on a class itself
    ("hierarchy", None)  every base and metaclass relation, which the MROs follow
    ("inst", instance)   the attributes of an instance token
    ("heap", box)        the contents of a container token
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

from ..model import Box, ClassId, Closure, FuncId, Instance, Node

DepKey = (tuple[Literal["ret", "env", "entry", "writes"], Node]
          | tuple[Literal["contexts", "func_env", "extern"], FuncId]
          | tuple[Literal["defaults"], Closure]
          | tuple[Literal["class"], ClassId]
          | tuple[Literal["hierarchy"], None]
          | tuple[Literal["inst"], Instance]
          | tuple[Literal["heap"], Box])


@dataclass
class Deps:
    """What the worklist solver tracks while it runs: who read which key, and what grew.

    The readers of a key are kept in an insertion-ordered dict, so the order in which they
    are queued does not depend on the hash seed.

    current     the node being analysed, whose reads are recorded (set by `solver.visit`)
    readers     the nodes that read each key
    stale       readers of keys that grew since the solver last looked, snapshotted when the
                key grew so a caller that reads a fresh callee's result afterwards is not queued
    registered  nodes registered since the solver last looked
    """

    current: Node | None = None
    readers: dict[DepKey, dict[Node, None]] = field(default_factory=dict[DepKey, dict[Node, None]])
    stale: dict[Node, None] = field(default_factory=dict[Node, None])
    registered: list[Node] = field(default_factory=list[Node])
