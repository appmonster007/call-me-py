//! Step 2: abstract interpretation and the fixpoint.
//!
//! `state` holds the global `State` and `staging` its deferred mutable accumulators; `interp`
//! interprets one function in one context; `solver` runs the call graph pass to a fixpoint
//! (round by round), `worklist` does the same visiting only the nodes whose inputs changed,
//! and `pipeline` runs several passes to a joint fixpoint. `deps` holds the worklist's
//! dependency keys, `compare` the structural comparison of two states, and `trace` the
//! optional record of every node visit.

pub mod boxgraph;
pub mod compare;
pub mod deps;
pub mod dispatch;
pub mod interp;
pub mod mro;
pub mod pipeline;
pub mod solver;
pub mod sparse;
pub mod staging;
pub mod state;
pub mod trace;
pub mod worklist;

pub use interp::{Interp, analyze};
pub use pipeline::{Facts, Pass, PassState, run_passes};
pub use solver::{CallGraphPass, DEFAULT_MAX_CONTEXTS, SolveOptions, Solver, init_state, solve, step};
pub use state::{Env, MAX_DEPTH, State, Writes, join_envs, mk_closure};
