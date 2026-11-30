//! Statement-level sparse incremental re-evaluation for flow-sensitive worklist visits.
//!
//! When the worklist solver revisits a flow-sensitive function or module body because one of its
//! inputs grew, most top-level statements often depend neither on the `State` keys that grew nor
//! on any local variable whose value changed earlier in the body. This module tracks, per
//! statement of eligible bodies (`stmts.len() >= SPARSE_MIN_STMTS`):
//!
//!   - which `State` dependency keys the statement read (via reverse subscriber tables mirroring
//!     `deps::Deps`, setting bits in `NodePlan::dirty` on `State::grew`),
//!   - which local environment keys (including `inexact_key` markers) the statement read or
//!     weakly/conditionally modified (`StmtRec::dep_locals`),
//!   - the exact final values (or deletions) the statement wrote to `Interp::env`
//!     (`StmtRec::effects`), plus whether control stayed live (`StmtRec::ended_live`).
//!
//! Clean statements skip re-execution and replay their cached `effects` into `Interp::env`,
//! relying on `State` monotonicity for previously emitted edges, returns, summary bindings and
//! heap/attribute writes. Statements with unresolved decorators (`always_dirty`) always
//! re-execute so `pending_decos` stays accurate.
//!
//! `SparseCache` is transient per `solve_worklist` run (owned by `Deps`); it is never copied,
//! saved or compared.

use crate::model::{NodeId, Vals};
use crate::syntax::Name;

use super::readers::{DepKey, KeyTables};
use super::state::Env;

/// Minimum top-level statement count to enable sparse statement caching for a body.
pub const SPARSE_MIN_STMTS: usize = 8;

/// Index of a `NodePlan` inside `SparseCache::plans`.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub struct PlanId(pub u32);

/// Subscriber handle identifying one statement `(plan, stmt_idx)`.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub struct StmtSub {
    /// owning node plan
    pub plan: PlanId,
    /// zero-based index into `FuncInfo::body`
    pub idx: u32,
}

/// Cached local dependencies and environment effects of one top-level statement.
#[derive(Clone, Debug)]
pub struct StmtRec {
    /// local env keys (including `inexact_key`) read or weakly/conditionally updated
    pub dep_locals: Vec<Name>,
    /// env keys written or popped by the last execution (`None` means popped)
    pub effects: Vec<(Name, Option<Vals>)>,
    /// value of `Interp::live` immediately after the statement finished
    pub ended_live: bool,
    /// true while the statement has unresolved decorators (`empty_decos`)
    pub always_dirty: bool,
}

impl Default for StmtRec {
    fn default() -> StmtRec {
        StmtRec { dep_locals: Vec::new(), effects: Vec::new(), ended_live: true, always_dirty: false }
    }
}

/// Per-node statement cache and dirty bitset for sparse incremental re-evaluation.
#[derive(Clone, Debug)]
pub struct NodePlan {
    /// initial `Interp::env` from the last visit (populated only for widened nodes)
    pub entry_env: Env,
    /// one `StmtRec` per top-level statement in `FuncInfo::body`
    pub stmts: Vec<StmtRec>,
    /// compact bitset marking statements whose subscribed `State` keys grew
    dirty: Vec<u64>,
    /// number of statements with `always_dirty` set
    pub always_dirty_count: u32,
    /// true after the node's first full pass has populated `stmts`
    pub initialized: bool,
}

impl NodePlan {
    /// Create an uninitialised plan for a body with `n_stmts` top-level statements.
    fn new(n_stmts: usize) -> NodePlan {
        let words = n_stmts.div_ceil(64);
        NodePlan {
            entry_env: Env::default(),
            stmts: vec![StmtRec::default(); n_stmts],
            dirty: vec![0; words],
            always_dirty_count: 0,
            initialized: false,
        }
    }

    /// Mark statement `idx` dirty in this plan's bitset.
    #[inline]
    pub fn mark_dirty(&mut self, idx: u32) {
        let i = idx as usize;
        self.dirty[i >> 6] |= 1u64 << (i & 63);
    }

    /// Clear statement `idx`'s dirty bit.
    #[inline]
    pub fn clear_dirty(&mut self, idx: usize) {
        self.dirty[idx >> 6] &= !(1u64 << (idx & 63));
    }

    /// Return true if statement `idx`'s dirty bit is set.
    #[inline]
    pub fn is_dirty(&self, idx: usize) -> bool {
        (self.dirty[idx >> 6] & (1u64 << (idx & 63))) != 0
    }

    /// Return true if no statement has its dirty bit set.
    #[inline]
    pub fn dirty_is_empty(&self) -> bool {
        self.dirty.iter().all(|&w| w == 0)
    }
}

/// Per-solve reverse dependency tables mapping `DepKey`s to subscribed statements.
///
/// `deps::Deps` records each read in `tables` too while a statement of a sparse body runs.
/// Subscriptions are append-only across revisits, so a statement whose reads were skipped by
/// the `DispatchCache` stays subscribed to them.
#[derive(Clone, Debug, Default)]
pub struct SparseCache {
    /// arena of node plans, addressed by `PlanId`
    plans: Vec<NodePlan>,
    /// dense map `NodeId -> PlanId`
    by_node: Vec<Option<PlanId>>,
    /// the statements that read each key
    pub(super) tables: KeyTables<StmtSub>,
}

impl SparseCache {
    /// Return the `PlanId` for `node`, allocating a new `NodePlan` with `n_stmts` records if absent.
    #[inline]
    pub fn get_or_create(&mut self, node: NodeId, n_stmts: usize) -> PlanId {
        let i = node.index();
        if i >= self.by_node.len() {
            self.by_node.resize(i + 1, None);
        }
        if let Some(pid) = self.by_node[i] {
            return pid;
        }
        let pid = PlanId(self.plans.len() as u32);
        self.plans.push(NodePlan::new(n_stmts));
        self.by_node[i] = Some(pid);
        pid
    }

    /// Return a shared reference to the plan `id`.
    #[inline]
    pub fn plan(&self, id: PlanId) -> &NodePlan {
        &self.plans[id.0 as usize]
    }

    /// Return a mutable reference to the plan `id`.
    #[inline]
    pub fn plan_mut(&mut self, id: PlanId) -> &mut NodePlan {
        &mut self.plans[id.0 as usize]
    }

    /// Mark every statement subscribed to `key` dirty in its `NodePlan`.
    #[inline]
    pub fn mark_grew(&mut self, key: DepKey) {
        if self.plans.is_empty() {
            return;
        }
        let Some(subs) = self.tables.find(key) else {
            return;
        };
        for &sub in subs.as_slice() {
            self.plans[sub.plan.0 as usize].mark_dirty(sub.idx);
        }
    }
}
