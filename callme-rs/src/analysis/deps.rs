//! Dependency tracking for the worklist solver: the keys of the state a node's analysis
//! reads, and who read them.

use rustc_hash::{FxHashMap, FxHashSet};

use crate::model::{ClassId, FuncId, NodeId, TokId, Vals};
use crate::syntax::Name;

use super::sparse::{SparseCache, StmtSub};
use super::state::Key;

/// Unseen rank sentinel in `Deps::post_order` and SCC ceiling tables.
pub const UNSEEN_RANK: u32 = u32::MAX;

/// A part of the state that a node's analysis may read.
///
/// The worklist solver records, while a node is analysed, which keys it reads; when a join
/// grows a key, the nodes that read it are analysed again.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub enum DepKey {
    /// the return value of a node
    Ret(NodeId),
    /// the full summary environment of a node (flow-insensitive mode)
    Env(NodeId),
    /// one variable in the summary environment of a node
    EnvVar(NodeId, Name),
    /// the entry state of a widened node
    Entry(NodeId),
    /// the side-effect writes of a node
    Writes(NodeId),
    /// the set of contexts (nodes) of a function
    Contexts(FuncId),
    /// one variable across every context of a function
    FuncEnv(FuncId, Name),
    /// all writes from other scopes into a function
    Extern(FuncId),
    /// writes from other scopes into one variable of a function
    ExternVar(FuncId, Name),
    /// the default values of a closure token
    Defaults(TokId),
    /// the set of attribute names defined on a class itself
    Class(ClassId),
    /// one attribute (and must-binding) defined on a class itself
    ClassAttr(ClassId, Name),
    /// bases, metaclasses and builtin container bases of a class
    Hierarchy(ClassId),
    /// whether any class in the program has a builtin container base
    BuiltinBases,
    /// the set of attribute names stored on an instance token
    Inst(TokId),
    /// one attribute stored on an instance token
    InstAttr(TokId, Name),
    /// the contents (or dict keys) of a container token
    Heap(TokId),
}

impl DepKey {
    /// Return the key's kind as Python spells it: "ret", "env_var", "class_attr", ...
    pub fn kind(self) -> &'static str {
        match self {
            DepKey::Ret(_) => "ret",
            DepKey::Env(_) => "env",
            DepKey::EnvVar(_, _) => "env_var",
            DepKey::Entry(_) => "entry",
            DepKey::Writes(_) => "writes",
            DepKey::Contexts(_) => "contexts",
            DepKey::FuncEnv(_, _) => "func_env",
            DepKey::Extern(_) => "extern",
            DepKey::ExternVar(_, _) => "extern_var",
            DepKey::Defaults(_) => "defaults",
            DepKey::Class(_) => "class",
            DepKey::ClassAttr(_, _) => "class_attr",
            DepKey::Hierarchy(_) => "hierarchy",
            DepKey::BuiltinBases => "builtin_bases",
            DepKey::Inst(_) => "inst",
            DepKey::InstAttr(_, _) => "inst_attr",
            DepKey::Heap(_) => "heap",
        }
    }
}

/// Compact, deterministic reader set for one dependency key.
///
/// Most keys have a single reader, which is stored inline without allocating. Keys with up to
/// 16 readers use a contiguous `Vec`; larger sets add an `FxHashSet` for O(1) deduplication
/// while keeping a dense slice for fast deterministic wakeups.
#[derive(Clone, Debug)]
enum Readers {
    /// a single reader, stored inline
    One(NodeId),
    /// 2..=16 readers in insertion order
    Small(Vec<NodeId>),
    /// >16 readers in insertion order, with a hash set for O(1) dedup
    Large {
        /// readers in insertion order
        list: Vec<NodeId>,
        /// membership index
        set: FxHashSet<NodeId>,
    },
}

impl Readers {
    /// Add `cur` to this reader set if not already present.
    #[inline]
    fn insert(&mut self, cur: NodeId) {
        match self {
            Readers::One(n) => {
                if *n != cur {
                    *self = Readers::Small(vec![*n, cur]);
                }
            }
            Readers::Small(v) => {
                if v.last() == Some(&cur) || v.contains(&cur) {
                    return;
                }
                v.push(cur);
                if v.len() > 16 {
                    let list = std::mem::take(v);
                    let set: FxHashSet<NodeId> = list.iter().copied().collect();
                    *self = Readers::Large { list, set };
                }
            }
            Readers::Large { list, set } => {
                if list.last() == Some(&cur) {
                    return;
                }
                if set.insert(cur) {
                    list.push(cur);
                }
            }
        }
    }

    /// Return the readers in insertion order as a contiguous slice.
    #[inline]
    fn as_slice(&self) -> &[NodeId] {
        match self {
            Readers::One(n) => std::slice::from_ref(n),
            Readers::Small(v) => v,
            Readers::Large { list, .. } => list,
        }
    }
}

/// Insert `cur` into a dense handle-indexed reader vector at `id`.
#[inline]
fn record_dense<K: Key>(slots: &mut Vec<Option<Readers>>, id: K, cur: NodeId) {
    let i = id.index();
    if i >= slots.len() {
        slots.resize(i + 1, None);
    }
    match &mut slots[i] {
        Some(r) => r.insert(cur),
        slot @ None => *slot = Some(Readers::One(cur)),
    }
}

/// Insert `cur` into a composite `(K, Name)` reader map.
#[inline]
fn record_named<K: Copy + Eq + std::hash::Hash>(
    map: &mut FxHashMap<(K, Name), Readers>,
    id: K,
    name: Name,
    cur: NodeId,
) {
    match map.get_mut(&(id, name)) {
        Some(r) => r.insert(cur),
        None => {
            map.insert((id, name), Readers::One(cur));
        }
    }
}

/// Insert `cur` into a singleton `Option<Readers>` slot.
#[inline]
fn record_slot(slot: &mut Option<Readers>, cur: NodeId) {
    match slot {
        Some(r) => r.insert(cur),
        None => *slot = Some(Readers::One(cur)),
    }
}

/// Size of the per-visit direct-mapped cache for composite `(id, name)` reads (power of two).
const VISIT_CACHE_LEN: usize = 64;

/// Cheap slot hash for a composite `(tag, id, name)` read in the per-visit cache.
#[inline]
fn cache_slot(tag: u32, id: u32, name: Name) -> usize {
    let ptr = name.as_str().as_ptr() as usize;
    let x = (tag as usize)
        .wrapping_mul(0x9e37_79b9)
        ^ (id as usize).wrapping_mul(0x85eb_ca6b)
        ^ (ptr >> 3).wrapping_mul(0xc2b2_ae35);
    (x ^ (x >> 16)) & (VISIT_CACHE_LEN - 1)
}

/// What the worklist solver tracks while it runs: who read which key, what grew, and DFS order.
///
/// Single-id keys are stored in dense vectors indexed directly by handle (`NodeId`, `FuncId`,
/// `ClassId`, `TokId`); composite `(id, name)` keys use per-kind hash maps fronted by a small
/// per-visit direct-mapped cache. `stale` is epoch-marked into a dense vector so draining and
/// deduplicating wakeups needs no hashing.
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
    /// dense reader tables for single-id keys
    ret: Vec<Option<Readers>>,
    /// dense reader table for full-env FI reads
    env: Vec<Option<Readers>>,
    /// dense reader table for widened entry reads
    entry: Vec<Option<Readers>>,
    /// dense reader table for side-effect write reads
    writes: Vec<Option<Readers>>,
    /// dense reader table for function context-set reads
    contexts: Vec<Option<Readers>>,
    /// dense reader table for whole-function extern reads
    extern_: Vec<Option<Readers>>,
    /// dense reader table for closure default reads
    defaults: Vec<Option<Readers>>,
    /// dense reader table for whole-class attribute-set reads
    cls_all: Vec<Option<Readers>>,
    /// dense reader table for per-class hierarchy reads
    hierarchy: Vec<Option<Readers>>,
    /// dense reader table for whole-instance attribute-set reads
    inst_all: Vec<Option<Readers>>,
    /// dense reader table for heap box reads
    heap: Vec<Option<Readers>>,
    /// readers of whether any class has builtin container bases
    builtin_bases: Option<Readers>,
    /// last node that read `builtin_bases` (O(1) repeat fast-path)
    builtin_bases_last: Option<NodeId>,
    /// composite `(NodeId, Name)` reader table for `EnvVar`
    env_var: FxHashMap<(NodeId, Name), Readers>,
    /// composite `(FuncId, Name)` reader table for `FuncEnv`
    func_env: FxHashMap<(FuncId, Name), Readers>,
    /// composite `(FuncId, Name)` reader table for `ExternVar`
    extern_var: FxHashMap<(FuncId, Name), Readers>,
    /// composite `(ClassId, Name)` reader table for `ClassAttr`
    class_attr: FxHashMap<(ClassId, Name), Readers>,
    /// composite `(TokId, Name)` reader table for `InstAttr`
    inst_attr: FxHashMap<(TokId, Name), Readers>,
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
            ret: Vec::new(),
            env: Vec::new(),
            entry: Vec::new(),
            writes: Vec::new(),
            contexts: Vec::new(),
            extern_: Vec::new(),
            defaults: Vec::new(),
            cls_all: Vec::new(),
            hierarchy: Vec::new(),
            inst_all: Vec::new(),
            heap: Vec::new(),
            builtin_bases: None,
            builtin_bases_last: None,
            env_var: FxHashMap::default(),
            func_env: FxHashMap::default(),
            extern_var: FxHashMap::default(),
            class_attr: FxHashMap::default(),
            inst_attr: FxHashMap::default(),
        }
    }
}

impl Deps {
    /// Switch `current` to `node`, bumping per-visit dedup epochs, and return the previous node.
    #[inline]
    pub fn set_current(&mut self, node: Option<NodeId>) -> Option<NodeId> {
        let prev = std::mem::replace(&mut self.current, node);
        self.visit_epoch = self.visit_epoch.wrapping_add(1);
        if self.visit_epoch == 0 {
            self.seen_deref.fill(0);
            self.visit_cache.fill((0, DepKey::BuiltinBases));
            self.visit_epoch = 1;
        }
        self.bump_mro_epoch();
        self.builtin_bases_last = None;
        prev
    }

    /// Switch the active statement subscriber, bumping per-statement dedup epochs when entering
    /// a tracked statement so repeated reads across sibling statements are still recorded.
    #[inline]
    pub fn set_stmt(&mut self, sub: Option<StmtSub>) {
        self.stmt_sub = sub;
        if sub.is_some() {
            self.visit_epoch = self.visit_epoch.wrapping_add(1);
            if self.visit_epoch == 0 {
                self.seen_deref.fill(0);
                self.visit_cache.fill((0, DepKey::BuiltinBases));
                self.visit_epoch = 1;
            }
            self.bump_mro_epoch();
            self.builtin_bases_last = None;
        }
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

    /// Record that `current` read the MRO of `cls` (`merged` classes), deduplicated per visit.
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
            sp.read_mro(merged, sub);
        }
        for &c in merged {
            record_dense(&mut self.hierarchy, c, cur);
        }
    }

    /// Record that `current` observed whether any class has a builtin container base.
    #[inline]
    pub fn read_builtin_bases(&mut self) {
        let Some(cur) = self.current else {
            return;
        };
        if self.builtin_bases_last == Some(cur) {
            return;
        }
        self.builtin_bases_last = Some(cur);
        if let Some(sub) = self.stmt_sub
            && let Some(sp) = self.sparse.as_deref_mut()
        {
            sp.read_builtin_bases(sub);
        }
        record_slot(&mut self.builtin_bases, cur);
    }

    /// Record that `current` reads `key`.
    #[inline]
    pub fn read(&mut self, key: DepKey) {
        let Some(cur) = self.current else {
            return;
        };
        match key {
            DepKey::Ret(n) => {
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_dense(&mut self.ret, n, cur);
            }
            DepKey::Env(n) => {
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_dense(&mut self.env, n, cur);
            }
            DepKey::Entry(n) => {
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_dense(&mut self.entry, n, cur);
            }
            DepKey::Writes(n) => {
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_dense(&mut self.writes, n, cur);
            }
            DepKey::Contexts(f) => {
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_dense(&mut self.contexts, f, cur);
            }
            DepKey::Extern(f) => {
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_dense(&mut self.extern_, f, cur);
            }
            DepKey::Defaults(t) => {
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_dense(&mut self.defaults, t, cur);
            }
            DepKey::Class(c) => {
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_dense(&mut self.cls_all, c, cur);
            }
            DepKey::Hierarchy(c) => {
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_dense(&mut self.hierarchy, c, cur);
            }
            DepKey::Inst(t) => {
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_dense(&mut self.inst_all, t, cur);
            }
            DepKey::Heap(b) => {
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_dense(&mut self.heap, b, cur);
            }
            DepKey::BuiltinBases => self.read_builtin_bases(),
            DepKey::ClassAttr(c, name) => {
                let s = cache_slot(1, c.0, name);
                if self.visit_cache[s] == (self.visit_epoch, key) {
                    return;
                }
                self.visit_cache[s] = (self.visit_epoch, key);
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_named(&mut self.class_attr, c, name, cur);
            }
            DepKey::InstAttr(t, name) => {
                let s = cache_slot(2, t.0, name);
                if self.visit_cache[s] == (self.visit_epoch, key) {
                    return;
                }
                self.visit_cache[s] = (self.visit_epoch, key);
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_named(&mut self.inst_attr, t, name, cur);
            }
            DepKey::EnvVar(n, name) => {
                let s = cache_slot(3, n.0, name);
                if self.visit_cache[s] == (self.visit_epoch, key) {
                    return;
                }
                self.visit_cache[s] = (self.visit_epoch, key);
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_named(&mut self.env_var, n, name, cur);
            }
            DepKey::FuncEnv(f, name) => {
                let s = cache_slot(4, f.0, name);
                if self.visit_cache[s] == (self.visit_epoch, key) {
                    return;
                }
                self.visit_cache[s] = (self.visit_epoch, key);
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_named(&mut self.func_env, f, name, cur);
            }
            DepKey::ExternVar(f, name) => {
                let s = cache_slot(5, f.0, name);
                if self.visit_cache[s] == (self.visit_epoch, key) {
                    return;
                }
                self.visit_cache[s] = (self.visit_epoch, key);
                if let Some(sub) = self.stmt_sub
                    && let Some(sp) = self.sparse.as_deref_mut()
                {
                    sp.read(key, sub);
                }
                record_named(&mut self.extern_var, f, name, cur);
            }
        }
    }

    /// Move all recorded readers of collapsed container `old` onto representative `rep`.
    pub fn merge_heap(&mut self, old: TokId, rep: TokId) {
        if let Some(sp) = self.sparse.as_deref_mut() {
            sp.merge_heap(old, rep);
        }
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
                for &n in slot.as_slice() {
                    dst.insert(n);
                }
            }
        }
    }

    /// Snapshot every current reader of `key` into the stale list and dirty subscribed statements.
    #[inline]
    pub fn mark_grew(&mut self, key: DepKey) {
        let readers = match key {
            DepKey::Ret(n) => self.ret.get(n.index()).and_then(Option::as_ref),
            DepKey::Env(n) => self.env.get(n.index()).and_then(Option::as_ref),
            DepKey::EnvVar(n, name) => self.env_var.get(&(n, name)),
            DepKey::Entry(n) => self.entry.get(n.index()).and_then(Option::as_ref),
            DepKey::Writes(n) => self.writes.get(n.index()).and_then(Option::as_ref),
            DepKey::Contexts(f) => self.contexts.get(f.index()).and_then(Option::as_ref),
            DepKey::FuncEnv(f, name) => self.func_env.get(&(f, name)),
            DepKey::Extern(f) => self.extern_.get(f.index()).and_then(Option::as_ref),
            DepKey::ExternVar(f, name) => self.extern_var.get(&(f, name)),
            DepKey::Defaults(t) => self.defaults.get(t.index()).and_then(Option::as_ref),
            DepKey::Class(c) => self.cls_all.get(c.index()).and_then(Option::as_ref),
            DepKey::ClassAttr(c, name) => self.class_attr.get(&(c, name)),
            DepKey::Hierarchy(c) => self.hierarchy.get(c.index()).and_then(Option::as_ref),
            DepKey::BuiltinBases => self.builtin_bases.as_ref(),
            DepKey::Inst(t) => self.inst_all.get(t.index()).and_then(Option::as_ref),
            DepKey::InstAttr(t, name) => self.inst_attr.get(&(t, name)),
            DepKey::Heap(b) => self.heap.get(b.index()).and_then(Option::as_ref),
        };
        let Some(readers) = readers else {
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
