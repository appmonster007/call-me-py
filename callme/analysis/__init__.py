"""Step 2: abstract interpretation of every (function, context) node to a global fixpoint.

The modules: `state` (`State`, the global tables), `mro` (the MROs a class may have, used by
`State`), `interp` (`Interp`, which runs one node,
and `analyze`), `pipeline` (the generic multi-pass driver), `solver` (the call graph pass,
`solve`, round by round), `worklist` (the same fixpoint, visiting only the nodes whose inputs
changed) and `deps` (the worklist's dependency keys). Import the names from this package.
"""
from __future__ import annotations

from .deps import DepKey, Deps
from .interp import Interp, analyze
from .pipeline import Facts, Pass, PassState, run_passes
from .solver import (DEFAULT_MAX_CONTEXTS, CallGraphPass, SolverKind, confirm_decorators,
                     init_state, solve, step, visit)
from .state import MAX_DEPTH, Env, State, Writes, join_envs, mk_closure
from .worklist import solve_worklist

__all__ = [
    "DepKey", "Deps",
    "Interp", "analyze",
    "Facts", "Pass", "PassState", "run_passes",
    "DEFAULT_MAX_CONTEXTS", "CallGraphPass", "SolverKind", "confirm_decorators", "init_state",
    "solve", "step", "visit",
    "MAX_DEPTH", "Env", "State", "Writes", "join_envs", "mk_closure",
    "solve_worklist",
]
