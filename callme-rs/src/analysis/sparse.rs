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

use rustc_hash::{FxHashMap, FxHashSet};

use crate::model::{ClassId, FuncId, NodeId, TokId, Vals};
use crate::syntax::Name;

use super::deps::DepKey;
use super::state::{Env, Key};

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

/// Compact subscriber set for one dependency key in `SparseCache`.
///
/// Mirrors `deps::Readers`: stores a single subscriber inline, promotes to a small contiguous
/// `Vec` up to 16 entries, and adds an `FxHashSet` for O(1) deduplication above that.
#[derive(Clone, Debug)]
enum Subs {
    /// one subscriber stored inline
    One(StmtSub),
    /// 2..=16 subscribers
    Small(Vec<StmtSub>),
    /// >16 subscribers with hash set for O(1) dedup
    Large {
        /// dense iteration list
        list: Vec<StmtSub>,
        /// deduplication set
        set: FxHashSet<StmtSub>,
    },
}

impl Subs {
    /// Insert `sub` unless already present.
    #[inline]
    fn insert(&mut self, sub: StmtSub) {
        match self {
            Subs::One(s) => {
                if *s != sub {
                    *self = Subs::Small(vec![*s, sub]);
                }
            }
            Subs::Small(v) => {
                if v.last() == Some(&sub) || v.contains(&sub) {
                    return;
                }
                v.push(sub);
                if v.len() > 16 {
                    let list = std::mem::take(v);
                    let set: FxHashSet<StmtSub> = list.iter().copied().collect();
                    *self = Subs::Large { list, set };
                }
            }
            Subs::Large { list, set } => {
                if list.last() == Some(&sub) {
                    return;
                }
                if set.insert(sub) {
                    list.push(sub);
                }
            }
        }
    }

    /// Return the subscribed statements as a contiguous slice.
    #[inline]
    fn as_slice(&self) -> &[StmtSub] {
        match self {
            Subs::One(s) => std::slice::from_ref(s),
            Subs::Small(v) => v,
            Subs::Large { list, .. } => list,
        }
    }
}

/// Insert `sub` into a dense handle-indexed subscriber vector at `id`.
#[inline]
fn record_dense<K: Key>(slots: &mut Vec<Option<Subs>>, id: K, sub: StmtSub) {
    let i = id.index();
    if i >= slots.len() {
        slots.resize(i + 1, None);
    }
    match &mut slots[i] {
        Some(s) => s.insert(sub),
        slot @ None => *slot = Some(Subs::One(sub)),
    }
}

/// Insert `sub` into a composite `(K, Name)` subscriber map.
#[inline]
fn record_named<K: Copy + Eq + std::hash::Hash>(
    map: &mut FxHashMap<(K, Name), Subs>,
    id: K,
    name: Name,
    sub: StmtSub,
) {
    match map.get_mut(&(id, name)) {
        Some(s) => s.insert(sub),
        None => {
            map.insert((id, name), Subs::One(sub));
        }
    }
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
/// Mirrors the layout of `deps::Deps` so `Deps::read`, `Deps::read_mro`, `Deps::merge_heap` and
/// `Deps::mark_grew` can forward statement-level reads and invalidations with minimal overhead.
/// Subscriptions are append-only across revisits, keeping skipped `DispatchCache` reads subscribed.
#[derive(Clone, Debug, Default)]
pub struct SparseCache {
    /// arena of node plans, addressed by `PlanId`
    plans: Vec<NodePlan>,
    /// dense map `NodeId -> PlanId`
    by_node: Vec<Option<PlanId>>,
    /// dense subscriber tables for single-id keys
    ret: Vec<Option<Subs>>,
    /// full-env FI subscribers
    env: Vec<Option<Subs>>,
    /// widened entry subscribers
    entry: Vec<Option<Subs>>,
    /// side-effect write subscribers
    writes: Vec<Option<Subs>>,
    /// function context-set subscribers
    contexts: Vec<Option<Subs>>,
    /// whole-function extern subscribers
    extern_: Vec<Option<Subs>>,
    /// closure default subscribers
    defaults: Vec<Option<Subs>>,
    /// whole-class attribute-set subscribers
    cls_all: Vec<Option<Subs>>,
    /// per-class hierarchy subscribers
    hierarchy: Vec<Option<Subs>>,
    /// whole-instance attribute-set subscribers
    inst_all: Vec<Option<Subs>>,
    /// heap box subscribers
    heap: Vec<Option<Subs>>,
    /// builtin-container-base presence subscribers
    builtin_bases: Option<Subs>,
    /// composite `(NodeId, Name)` subscribers for `EnvVar`
    env_var: FxHashMap<(NodeId, Name), Subs>,
    /// composite `(FuncId, Name)` subscribers for `FuncEnv`
    func_env: FxHashMap<(FuncId, Name), Subs>,
    /// composite `(FuncId, Name)` subscribers for `ExternVar`
    extern_var: FxHashMap<(FuncId, Name), Subs>,
    /// composite `(ClassId, Name)` subscribers for `ClassAttr`
    class_attr: FxHashMap<(ClassId, Name), Subs>,
    /// composite `(TokId, Name)` subscribers for `InstAttr`
    inst_attr: FxHashMap<(TokId, Name), Subs>,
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

    /// Record that statement `sub` read the merged MRO classes `merged`.
    #[inline]
    pub fn read_mro(&mut self, merged: &[ClassId], sub: StmtSub) {
        for &c in merged {
            record_dense(&mut self.hierarchy, c, sub);
        }
    }

    /// Record that statement `sub` observed whether any class has a builtin container base.
    #[inline]
    pub fn read_builtin_bases(&mut self, sub: StmtSub) {
        match &mut self.builtin_bases {
            Some(s) => s.insert(sub),
            slot @ None => *slot = Some(Subs::One(sub)),
        }
    }

    /// Record that statement `sub` reads `key`.
    #[inline]
    pub fn read(&mut self, key: DepKey, sub: StmtSub) {
        match key {
            DepKey::Ret(n) => record_dense(&mut self.ret, n, sub),
            DepKey::Env(n) => record_dense(&mut self.env, n, sub),
            DepKey::Entry(n) => record_dense(&mut self.entry, n, sub),
            DepKey::Writes(n) => record_dense(&mut self.writes, n, sub),
            DepKey::Contexts(f) => record_dense(&mut self.contexts, f, sub),
            DepKey::Extern(f) => record_dense(&mut self.extern_, f, sub),
            DepKey::Defaults(t) => record_dense(&mut self.defaults, t, sub),
            DepKey::Class(c) => record_dense(&mut self.cls_all, c, sub),
            DepKey::Hierarchy(c) => record_dense(&mut self.hierarchy, c, sub),
            DepKey::Inst(t) => record_dense(&mut self.inst_all, t, sub),
            DepKey::Heap(b) => record_dense(&mut self.heap, b, sub),
            DepKey::BuiltinBases => self.read_builtin_bases(sub),
            DepKey::ClassAttr(c, name) => record_named(&mut self.class_attr, c, name, sub),
            DepKey::InstAttr(t, name) => record_named(&mut self.inst_attr, t, name, sub),
            DepKey::EnvVar(n, name) => record_named(&mut self.env_var, n, name, sub),
            DepKey::FuncEnv(f, name) => record_named(&mut self.func_env, f, name, sub),
            DepKey::ExternVar(f, name) => record_named(&mut self.extern_var, f, name, sub),
        }
    }

    /// Move all statement subscribers of collapsed container `old` onto representative `rep`.
    pub fn merge_heap(&mut self, old: TokId, rep: TokId) {
        let Some(slot) = self.heap.get_mut(old.index()).and_then(Option::take) else {
            return;
        };
        let i = rep.index();
        if i >= self.heap.len() {
            self.heap.resize(i + 1, None);
        }
        match &mut self.heap[i] {
            None => self.heap[i] = Some(slot),
            Some(dst) => {
                for &sub in slot.as_slice() {
                    dst.insert(sub);
                }
            }
        }
    }

    /// Mark every statement subscribed to `key` dirty in its `NodePlan`.
    #[inline]
    pub fn mark_grew(&mut self, key: DepKey) {
        if self.plans.is_empty() {
            return;
        }
        let subs = match key {
            DepKey::Ret(n) => self.ret.get(n.index()).and_then(Option::as_ref),
            DepKey::Env(n) => self.env.get(n.index()).and_then(Option::as_ref),
            DepKey::EnvVar(n, name) => (!self.env_var.is_empty()).then(|| self.env_var.get(&(n, name))).flatten(),
            DepKey::Entry(n) => self.entry.get(n.index()).and_then(Option::as_ref),
            DepKey::Writes(n) => self.writes.get(n.index()).and_then(Option::as_ref),
            DepKey::Contexts(f) => self.contexts.get(f.index()).and_then(Option::as_ref),
            DepKey::FuncEnv(f, name) => (!self.func_env.is_empty()).then(|| self.func_env.get(&(f, name))).flatten(),
            DepKey::Extern(f) => self.extern_.get(f.index()).and_then(Option::as_ref),
            DepKey::ExternVar(f, name) => {
                (!self.extern_var.is_empty()).then(|| self.extern_var.get(&(f, name))).flatten()
            }
            DepKey::Defaults(t) => self.defaults.get(t.index()).and_then(Option::as_ref),
            DepKey::Class(c) => self.cls_all.get(c.index()).and_then(Option::as_ref),
            DepKey::ClassAttr(c, name) => {
                (!self.class_attr.is_empty()).then(|| self.class_attr.get(&(c, name))).flatten()
            }
            DepKey::Hierarchy(c) => self.hierarchy.get(c.index()).and_then(Option::as_ref),
            DepKey::BuiltinBases => self.builtin_bases.as_ref(),
            DepKey::Inst(t) => self.inst_all.get(t.index()).and_then(Option::as_ref),
            DepKey::InstAttr(t, name) => {
                (!self.inst_attr.is_empty()).then(|| self.inst_attr.get(&(t, name))).flatten()
            }
            DepKey::Heap(b) => self.heap.get(b.index()).and_then(Option::as_ref),
        };
        let Some(subs) = subs else {
            return;
        };
        for &sub in subs.as_slice() {
            self.plans[sub.plan.0 as usize].mark_dirty(sub.idx);
        }
    }
}
