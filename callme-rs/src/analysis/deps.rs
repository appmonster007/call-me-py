//! Dependency tracking for the worklist solver: which nodes read which `DepKey`s of the
//! `State`.
//!
//! The keys and the tables that hold their readers are in `readers`. `Deps` records the node
//! being analysed as a reader of everything it reads, and when a key grows it moves the key's
//! readers into the stale list, from where `worklist::solve_worklist` queues them. While a
//! statement of a sparse body runs (`stmt_sub`), every read is recorded for that statement in
//! `sparse` as well.

use crate::model::{ClassId, NodeId, TokId, Vals};
use crate::syntax::Name;

use super::readers::{DepKey, KeyTables};
use super::sparse::{SparseCache, StmtSub};

/// Unseen rank sentinel in `Deps::post_order` and SCC ceiling tables.
pub const UNSEEN_RANK: u32 = u32::MAX;

/// Size of the per-visit direct-mapped cache for composite `(id, name)` reads (power of two).
const VISIT_CACHE_LEN: usize = 64;

/// Cheap slot hash for a composite `(tag, id, name)` read in the per-visit cache.
#[inline]
fn cache_slot(tag: u32, id: u32, name: Name) -> usize {
    let ptr = name.as_str().as_ptr() as usize;
    let x = (tag as usize).wrapping_mul(0x9e37_79b9)
        ^ (id as usize).wrapping_mul(0x85eb_ca6b)
        ^ (ptr >> 3).wrapping_mul(0xc2b2_ae35);
    (x ^ (x >> 16)) & (VISIT_CACHE_LEN - 1)
}

/// What the worklist solver tracks while it runs: who read which key, what grew, and DFS order.
///
/// `read` records `current` as a reader of a key; reads made while `current` is None (outside
/// the solver's visits) are not recorded. Repeated reads of a composite `(id, name)` key within
/// one visit are filtered by a small direct-mapped cache, and repeated MRO reads by an epoch
/// mark per class. `stale` is epoch-marked into a dense vector so draining and deduplicating
/// wakeups needs no hashing.
#[derive(Clone, Debug)]
pub struct Deps {
    /// the node being analysed, whose reads are recorded (set by `solver::visit_at`)
    pub current: Option<NodeId>,
    /// nodes registered since the solver last looked
    pub registered: Vec<NodeId>,
    /// first-finish DFS postorder rank per node (`UNSEEN_RANK` until first completed visit)
    post_order: Vec<u32>,
    /// next DFS finish rank to assign
    next_post: u32,
    /// current visit epoch (bumped whenever `current` changes)
    visit_epoch: u32,
    /// per-class epoch marking MROs already recorded for `current`
    seen_mro: Vec<u32>,
    /// current MRO epoch (bumped whenever `current` changes or `bases` grows)
    mro_epoch: u32,
    /// per-`Vals` epoch marking cached `deref` entries already recorded for `current`
    seen_deref: Vec<u32>,
    /// per-visit direct-mapped cache for repeated composite `(id, name)` reads
    visit_cache: [(u32, DepKey); VISIT_CACHE_LEN],
    /// optional statement-level sparse re-evaluation cache (flow-sensitive worklist only)
    pub sparse: Option<Box<SparseCache>>,
    /// active statement subscriber while executing a tracked top-level statement
    pub stmt_sub: Option<StmtSub>,
    /// readers of keys that grew since the solver last looked, in deterministic order
    stale_list: Vec<NodeId>,
    /// dense epoch mark for O(1) deduplication of `stale_list`
    stale_mark: Vec<u32>,
    /// current stale epoch (bumped when `stale_list` is drained)
    stale_epoch: u32,
    /// the readers of every key
    tables: KeyTables<NodeId>,
    /// last node that read `BuiltinBases` (O(1) repeat fast-path)
    builtin_bases_last: Option<NodeId>,
}

impl Default for Deps {
    fn default() -> Deps {
        Deps {
            current: None,
            registered: Vec::new(),
            post_order: Vec::new(),
            next_post: 0,
            visit_epoch: 1,
            seen_mro: Vec::new(),
            mro_epoch: 1,
            seen_deref: Vec::new(),
            visit_cache: [(0, DepKey::BuiltinBases); VISIT_CACHE_LEN],
            sparse: None,
            stmt_sub: None,
            stale_list: Vec::new(),
            stale_mark: Vec::new(),
            stale_epoch: 1,
            tables: KeyTables::default(),
            builtin_bases_last: None,
        }
    }
}

impl Deps {
    /// Switch `current` to `node`, bumping per-visit dedup epochs, and return the previous node.
    #[inline]
    pub fn set_current(&mut self, node: Option<NodeId>) -> Option<NodeId> {
        let prev = std::mem::replace(&mut self.current, node);
        self.clear_seen();
        prev
    }

    /// Switch the active statement subscriber, bumping per-statement dedup epochs when entering
    /// a tracked statement so repeated reads across sibling statements are still recorded.
    #[inline]
    pub fn set_stmt(&mut self, sub: Option<StmtSub>) {
        self.stmt_sub = sub;
        if sub.is_some() {
            self.clear_seen();
        }
    }

    /// Forget which reads were deduplicated, so that the next ones are recorded again.
    #[inline]
    fn clear_seen(&mut self) {
        self.visit_epoch = self.visit_epoch.wrapping_add(1);
        if self.visit_epoch == 0 {
            self.seen_deref.fill(0);
            self.visit_cache.fill((0, DepKey::BuiltinBases));
            self.visit_epoch = 1;
        }
        self.bump_mro_epoch();
        self.builtin_bases_last = None;
    }

    /// Invalidate the per-visit MRO dedup cache (called when `current` changes or `bases` grows).
    #[inline]
    pub fn bump_mro_epoch(&mut self) {
        self.mro_epoch = self.mro_epoch.wrapping_add(1);
        if self.mro_epoch == 0 {
            self.seen_mro.fill(0);
            self.mro_epoch = 1;
        }
    }

    /// Assign `node` its DFS finish postorder rank on its first completed visit.
    #[inline]
    pub fn mark_post(&mut self, node: NodeId) {
        let i = node.index();
        if i >= self.post_order.len() {
            self.post_order.resize(i + 1, UNSEEN_RANK);
        }
        if self.post_order[i] == UNSEEN_RANK {
            self.post_order[i] = self.next_post;
            self.next_post += 1;
        }
    }

    /// Return `node`'s DFS finish postorder rank, or `UNSEEN_RANK` if it has not finished yet.
    #[inline]
    pub fn post_of(&self, node: NodeId) -> u32 {
        self.post_order.get(node.index()).copied().unwrap_or(UNSEEN_RANK)
    }

    /// Return True if `vals`'s cached `deref` dependencies were already recorded in this visit;
    /// otherwise mark them recorded and return False.
    #[inline]
    pub fn mark_deref_seen(&mut self, vals: Vals) -> bool {
        let i = vals.0 as usize;
        if i >= self.seen_deref.len() {
            self.seen_deref.resize(i + 1, 0);
        }
        if self.seen_deref[i] == self.visit_epoch {
            true
        } else {
            self.seen_deref[i] = self.visit_epoch;
            false
        }
    }

    /// Clear `vals` from the per-visit `deref` dedup cache when its cache entry is evicted.
    #[inline]
    pub fn clear_deref_seen(&mut self, vals: Vals) {
        if let Some(slot) = self.seen_deref.get_mut(vals.0 as usize) {
            *slot = 0;
        }
    }

    /// Record `cur`, and the running statement in `sparse`, as readers of `key`.
    #[inline]
    fn record(&mut self, key: DepKey, cur: NodeId) {
        if let Some(sub) = self.stmt_sub
            && let Some(sp) = self.sparse.as_deref_mut()
        {
            sp.tables.record(key, sub);
        }
        self.tables.record(key, cur);
    }

    /// Return true if `current` already read the composite key `key` in this visit (or
    /// statement), and mark it read otherwise. Keys without a name always return false.
    #[inline]
    fn seen_this_visit(&mut self, key: DepKey) -> bool {
        let (tag, id, name) = match key {
            DepKey::ClassAttr(c, name) => (1, c.0, name),
            DepKey::InstAttr(t, name) => (2, t.0, name),
            DepKey::EnvVar(n, name) => (3, n.0, name),
            DepKey::FuncEnv(f, name) => (4, f.0, name),
            DepKey::ExternVar(f, name) => (5, f.0, name),
            _ => return false,
        };
        let s = cache_slot(tag, id, name);
        if self.visit_cache[s] == (self.visit_epoch, key) {
            return true;
        }
        self.visit_cache[s] = (self.visit_epoch, key);
        false
    }

    /// Record that `current` reads `key`.
    #[inline]
    pub fn read(&mut self, key: DepKey) {
        let Some(cur) = self.current else {
            return;
        };
        if matches!(key, DepKey::BuiltinBases) {
            self.read_builtin_bases();
        } else if !self.seen_this_visit(key) {
            self.record(key, cur);
        }
    }

    /// Record that `current` read the MRO of `cls`, deduplicated per visit (or statement).
    ///
    /// `merged` is every class that some MRO of `cls` may contain; each one's hierarchy is read.
    #[inline]
    pub fn read_mro(&mut self, cls: ClassId, merged: &[ClassId]) {
        let Some(cur) = self.current else {
            return;
        };
        let ci = cls.index();
        if ci >= self.seen_mro.len() {
            self.seen_mro.resize(ci + 1, 0);
        }
        if self.seen_mro[ci] == self.mro_epoch {
            return;
        }
        self.seen_mro[ci] = self.mro_epoch;
        if let Some(sub) = self.stmt_sub
            && let Some(sp) = self.sparse.as_deref_mut()
        {
            sp.tables.record_mro(merged, sub);
        }
        self.tables.record_mro(merged, cur);
    }

    /// Record that `current` observed whether any class has a builtin container base.
    #[inline]
    pub fn read_builtin_bases(&mut self) {
        let Some(cur) = self.current else {
            return;
        };
        if self.builtin_bases_last != Some(cur) {
            self.builtin_bases_last = Some(cur);
            self.record(DepKey::BuiltinBases, cur);
        }
    }

    /// Move all recorded readers of collapsed container `old` onto representative `rep`.
    pub fn merge_heap(&mut self, old: TokId, rep: TokId) {
        if let Some(sp) = self.sparse.as_deref_mut() {
            sp.tables.merge_heap(old, rep);
        }
        self.tables.merge_heap(old, rep);
    }

    /// Snapshot every current reader of `key` into the stale list and dirty subscribed statements.
    ///
    /// Every statement that `sparse` records as reading `key` also made its node a reader of
    /// `key` here, so `sparse` is only consulted when `key` has readers.
    #[inline]
    pub fn mark_grew(&mut self, key: DepKey) {
        let Some(readers) = self.tables.find(key) else {
            return;
        };
        let epoch = self.stale_epoch;
        for &r in readers.as_slice() {
            let i = r.index();
            if i >= self.stale_mark.len() {
                self.stale_mark.resize(i + 1, 0);
            }
            if self.stale_mark[i] != epoch {
                self.stale_mark[i] = epoch;
                self.stale_list.push(r);
            }
        }
        if let Some(sp) = self.sparse.as_deref_mut() {
            sp.mark_grew(key);
        }
    }

    /// Take every node marked stale since the last call, resetting the stale buffer in O(1).
    #[inline]
    pub fn take_stale(&mut self, out: &mut Vec<NodeId>) {
        out.clear();
        if self.stale_list.is_empty() {
            return;
        }
        std::mem::swap(out, &mut self.stale_list);
        self.stale_epoch = self.stale_epoch.wrapping_add(1);
        if self.stale_epoch == 0 {
            self.stale_mark.fill(0);
            self.stale_epoch = 1;
        }
    }
}
