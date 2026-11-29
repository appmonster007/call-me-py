//! Semi-naive (`delta`) call-dispatch cache for `Interp::apply_with`.
//!
//! During a fixpoint solve (`worklist::solve_worklist` or `solver::CallGraphPass`), many call
//! sites are re-executed on node revisits and loop fixpoint checks with identical arguments and
//! an identical or monotonically growing callee set. `DispatchCache` records one `DispatchEntry`
//! per `(caller_node, site)` holding the already-dispatched callee tokens, accumulated return
//! value, accumulated side-effect writes and strong kills, so a matching call only dispatches
//! newly arrived tokens (`callee - last_callee`), dynamic uncacheable tokens (such as `Builtin`
//! stubs), and targets whose `ret` or `writes` actually grew since the last visit.
//!
//! Entries are invalidated automatically when `State` grows `defaults`, `class_attrs` (`__call__`,
//! `__new__`, `__init__`), or class `hierarchy` (`bases`, `metaclasses`, `builtin_bases`) on any
//! class in a cached entry's MROs. The cache is transient per solve run: it is never copied by
//! `State::copy`, persisted, or compared by `State::same_result`.

use indexmap::IndexMap;
use rustc_hash::{FxBuildHasher, FxHashMap, FxHashSet};

use crate::frontend::NameSet;
use crate::model::{ClassId, EMPTY, FuncId, NodeId, Site, TokId, Vals, Values};
use crate::stubs::Kws;
use crate::syntax::Name;

use super::staging::LocalEnv;
use super::state::{Env, Key, Writes};

/// Arena handle for a `DispatchEntry` inside `DispatchCache`.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub struct EntryId(u32);

impl EntryId {
    /// Return this handle's index in `DispatchCache::entries`.
    #[inline]
    fn index(self) -> usize {
        self.0 as usize
    }
}

/// Compact subscriber list for one invalidation or dirty-notification key.
#[derive(Clone, Debug)]
enum Subs {
    /// a single subscriber, stored inline without allocating
    One(EntryId),
    /// 2..=16 subscribers
    Small(Vec<EntryId>),
    /// >16 subscribers with O(1) deduplication
    Large(FxHashSet<EntryId>),
}

impl Subs {
    /// Subscribe `id` if not already present.
    #[inline]
    fn insert(&mut self, id: EntryId) {
        match self {
            Subs::One(x) => {
                if *x != id {
                    *self = Subs::Small(vec![*x, id]);
                }
            }
            Subs::Small(v) => {
                if v.last() == Some(&id) || v.contains(&id) {
                    return;
                }
                v.push(id);
                if v.len() > 16 {
                    let set: FxHashSet<EntryId> = v.iter().copied().collect();
                    *self = Subs::Large(set);
                }
            }
            Subs::Large(s) => {
                s.insert(id);
            }
        }
    }
}

/// Insert `entry` into a dense handle-indexed subscriber vector at `id`.
#[inline]
fn sub_dense<K: Key>(slots: &mut Vec<Option<Subs>>, id: K, entry: EntryId) {
    let i = id.index();
    if i >= slots.len() {
        slots.resize(i + 1, None);
    }
    match &mut slots[i] {
        Some(s) => s.insert(entry),
        slot @ None => *slot = Some(Subs::One(entry)),
    }
}

/// Cached semi-naive dispatch state for one `(node, site)` under fixed call arguments.
#[derive(Clone, Debug)]
pub struct DispatchEntry {
    /// False once invalidated by a class metadata change or replaced at the same site
    pub alive: bool,
    /// positional arguments cached for this entry
    pos: Vec<Vals>,
    /// `*args` value cached for this entry
    star: Option<Vals>,
    /// sorted keyword arguments cached for this entry
    kws: Vec<(Name, Vals)>,
    /// `**kwargs` value cached for this entry
    kwstar: Option<Vals>,
    /// whether the caller needs the return value
    need_value: bool,
    /// whether strong kills are eligible at this call site
    can_kill: bool,
    /// the last dispatched callee `Vals` handle
    pub last_callee: Vals,
    /// uncacheable tokens that must still run on every call
    pub dynamic: Vec<TokId>,
    /// True while every token in `last_callee` is a `Closure`
    pub all_closures: bool,
    /// accumulated return value of all cached tokens
    pub ret: Vals,
    /// accumulated side-effect writes of cached targets (lazily populated)
    writes: IndexMap<FuncId, LocalEnv, FxBuildHasher>,
    /// cached materialized `Writes`, cleared whenever `writes` grows
    writes_cache: Option<Writes>,
    /// intersection of `must_kills` across matching closures when `can_kill && all_closures`
    pub kills: Option<NameSet>,
    /// targets that were still `fresh` after `visit_fresh` (hit `MAX_NEST`)
    pub fresh_pending: Vec<NodeId>,
    /// flow-insensitive uncommitted edge targets for local fixpoint retries
    pub pending_targets: Vec<NodeId>,
    /// targets whose `State::ret` grew since this entry last ran
    pub dirty_ret: Vec<NodeId>,
    /// targets whose `State::writes` grew since this entry last ran
    pub dirty_writes: Vec<NodeId>,
    /// True if any cached closure consulted `State::defaults`
    pub uses_defaults: bool,
    /// `DispatchCache::defaults_ver` snapshot when defaults were read
    pub defaults_ver: u64,
}

impl DispatchEntry {
    /// Create a fresh entry for `(pos, star, kws, kwstar, need_value, can_kill)`.
    #[allow(clippy::too_many_arguments)]
    fn new(
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        need_value: bool,
        can_kill: bool,
        callee: Vals,
        defaults_ver: u64,
    ) -> DispatchEntry {
        let mut kw_vec: Vec<(Name, Vals)> = kws.iter().map(|(&k, &v)| (k, v)).collect();
        if kw_vec.len() > 1 {
            kw_vec.sort_unstable_by_key(|p| p.0);
        }
        DispatchEntry {
            alive: true,
            pos: pos.to_vec(),
            star,
            kws: kw_vec,
            kwstar,
            need_value,
            can_kill,
            last_callee: callee,
            dynamic: Vec::new(),
            all_closures: true,
            ret: EMPTY,
            writes: IndexMap::default(),
            writes_cache: None,
            kills: None,
            fresh_pending: Vec::new(),
            pending_targets: Vec::new(),
            dirty_ret: Vec::new(),
            dirty_writes: Vec::new(),
            uses_defaults: false,
            defaults_ver,
        }
    }

    /// Return True if this entry is still valid and matches the given call arguments.
    #[allow(clippy::too_many_arguments)]
    pub fn matches(
        &self,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        need_value: bool,
        can_kill: bool,
        defaults_ver: u64,
    ) -> bool {
        if !self.alive
            || self.need_value != need_value
            || self.can_kill != can_kill
            || self.star != star
            || self.kwstar != kwstar
            || self.pos.as_slice() != pos
            || self.kws.len() != kws.len()
        {
            return false;
        }
        if self.uses_defaults && self.defaults_ver != defaults_ver {
            return false;
        }
        for &(k, v) in &self.kws {
            if kws.get(&k) != Some(&v) {
                return false;
            }
        }
        true
    }

    /// Return True if any cached target has recorded side-effect writes.
    #[inline]
    pub fn has_writes(&self) -> bool {
        !self.writes.is_empty()
    }

    /// Join callee side-effect writes `tw` into this entry's accumulated writes.
    pub fn add_writes(&mut self, values: &mut Values, tw: &IndexMap<FuncId, Env, FxBuildHasher>) {
        let mut changed = false;
        for (&owner, env) in tw {
            let dst = self.writes.entry(owner).or_default();
            for (&name, &vals) in env {
                if dst.join(values, name, vals) {
                    changed = true;
                }
            }
        }
        if changed {
            self.writes_cache = None;
        }
    }

    /// Materialise and return a clone of this entry's accumulated writes.
    pub fn finished_writes(&mut self, values: &mut Values) -> Writes {
        if let Some(cached) = &self.writes_cache {
            return cached.clone();
        }
        let finished: Writes = self
            .writes
            .iter_mut()
            .map(|(&owner, acc)| (owner, acc.finish_borrowed(values)))
            .collect();
        self.writes_cache = Some(finished.clone());
        finished
    }
}

/// If every token of sorted `sub` is in sorted `sup`, write `sup \ sub` into `delta` and return
/// `true`; otherwise clear `delta` and return `false`.
pub fn diff_if_superset(sub: &[TokId], sup: &[TokId], delta: &mut Vec<TokId>) -> bool {
    delta.clear();
    if sub.len() > sup.len() {
        return false;
    }
    let (mut i, mut j) = (0, 0);
    while i < sub.len() && j < sup.len() {
        match sub[i].cmp(&sup[j]) {
            std::cmp::Ordering::Equal => {
                i += 1;
                j += 1;
            }
            std::cmp::Ordering::Greater => {
                delta.push(sup[j]);
                j += 1;
            }
            std::cmp::Ordering::Less => {
                delta.clear();
                return false;
            }
        }
    }
    if i < sub.len() {
        delta.clear();
        return false;
    }
    delta.extend_from_slice(&sup[j..]);
    true
}

/// Per-solve semi-naive call-dispatch cache with targeted invalidation from `State`.
#[derive(Clone, Debug, Default)]
pub struct DispatchCache {
    /// arena of all `DispatchEntry` values created in this solve
    entries: Vec<DispatchEntry>,
    /// per-node `(Site -> EntryId)` table, densely indexed by `NodeId::index()`
    by_node: Vec<FxHashMap<Site, EntryId>>,
    /// reverse subscriber index for `State::ret` growth
    ret_subs: Vec<Option<Subs>>,
    /// reverse subscriber index for `State::writes` growth
    writes_subs: Vec<Option<Subs>>,
    /// reverse subscriber index for `class_attr(_, "__call__")` invalidation
    call_subs: Vec<Option<Subs>>,
    /// reverse subscriber index for `class_attr(_, "__new__" | "__init__")` invalidation
    init_subs: Vec<Option<Subs>>,
    /// reverse subscriber index for `hierarchy` (`bases`, `metaclasses`, `builtin_bases`)
    hier_subs: Vec<Option<Subs>>,
    /// entries with uncommitted flow-insensitive edge targets per caller node
    pending_by_node: FxHashMap<NodeId, Vec<EntryId>>,
    /// version counter bumped whenever `State::add_defaults` grows any closure's defaults
    pub defaults_ver: u64,
}

impl DispatchCache {
    /// Create an empty dispatch cache for one solver run.
    pub fn new() -> DispatchCache {
        DispatchCache::default()
    }

    /// Return the current cached `EntryId` for `(node, site)`, if any.
    #[inline]
    pub fn get(&self, node: NodeId, site: Site) -> Option<EntryId> {
        self.by_node.get(node.index()).and_then(|m| m.get(&site).copied())
    }

    /// Store `id` as the active entry for `(node, site)`.
    #[inline]
    pub fn set(&mut self, node: NodeId, site: Site, id: EntryId) {
        let i = node.index();
        if i >= self.by_node.len() {
            self.by_node.resize_with(i + 1, FxHashMap::default);
        }
        self.by_node[i].insert(site, id);
    }

    /// Remove the active entry mapping for `(node, site)`, if any.
    #[inline]
    pub fn remove(&mut self, node: NodeId, site: Site) {
        if let Some(m) = self.by_node.get_mut(node.index()) {
            m.remove(&site);
        }
    }

    /// Allocate a new `DispatchEntry` in the arena and return its handle.
    #[allow(clippy::too_many_arguments)]
    pub fn alloc_entry(
        &mut self,
        pos: &[Vals],
        star: Option<Vals>,
        kws: &Kws,
        kwstar: Option<Vals>,
        need_value: bool,
        can_kill: bool,
        callee: Vals,
    ) -> EntryId {
        let id = EntryId(u32::try_from(self.entries.len()).expect("fewer than 2^32 dispatch entries"));
        self.entries.push(DispatchEntry::new(pos, star, kws, kwstar, need_value, can_kill, callee, self.defaults_ver));
        id
    }

    /// Return an immutable reference to entry `id`.
    #[inline]
    pub fn entry(&self, id: EntryId) -> &DispatchEntry {
        &self.entries[id.index()]
    }

    /// Return a mutable reference to entry `id`.
    #[inline]
    pub fn entry_mut(&mut self, id: EntryId) -> &mut DispatchEntry {
        &mut self.entries[id.index()]
    }

    /// Subscribe `entry` to growth of `State::ret[target]`.
    #[inline]
    pub fn sub_ret(&mut self, target: NodeId, entry: EntryId) {
        sub_dense(&mut self.ret_subs, target, entry);
    }

    /// Subscribe `entry` to growth of `State::writes[target]`.
    #[inline]
    pub fn sub_writes(&mut self, target: NodeId, entry: EntryId) {
        sub_dense(&mut self.writes_subs, target, entry);
    }

    /// Subscribe `entry` to `__call__` and hierarchy changes on every class in `mro`.
    pub fn sub_call(&mut self, mro: &[ClassId], entry: EntryId) {
        for &c in mro {
            sub_dense(&mut self.call_subs, c, entry);
            sub_dense(&mut self.hier_subs, c, entry);
        }
    }

    /// Subscribe `entry` to `__new__`, `__init__` and hierarchy changes on every class in `mro`.
    pub fn sub_init(&mut self, mro: &[ClassId], entry: EntryId) {
        for &c in mro {
            sub_dense(&mut self.init_subs, c, entry);
            sub_dense(&mut self.hier_subs, c, entry);
        }
    }

    /// Record an uncommitted edge target for flow-insensitive local fixpoint retries.
    pub fn add_pending(&mut self, node: NodeId, entry: EntryId, target: NodeId) {
        let e = &mut self.entries[entry.index()];
        if e.pending_targets.is_empty() {
            self.pending_by_node.entry(node).or_default().push(entry);
        }
        e.pending_targets.push(target);
    }

    /// Clear uncommitted edge targets for `node` once `solver::visit_at` adds them to `State::edges`.
    pub fn commit_node(&mut self, node: NodeId) {
        if let Some(list) = self.pending_by_node.remove(&node) {
            for id in list {
                self.entries[id.index()].pending_targets.clear();
            }
        }
    }

    /// Notify every alive entry subscribed to `target`'s return value.
    pub fn on_ret_grew(&mut self, target: NodeId) {
        let Some(slot) = self.ret_subs.get_mut(target.index()) else {
            return;
        };
        let Some(subs) = slot.as_mut() else {
            return;
        };
        let mut empty = false;
        match subs {
            Subs::One(id) => {
                let e = &mut self.entries[id.index()];
                if e.alive {
                    if e.dirty_ret.last() != Some(&target) {
                        e.dirty_ret.push(target);
                    }
                } else {
                    empty = true;
                }
            }
            Subs::Small(v) => {
                v.retain(|id| {
                    let e = &mut self.entries[id.index()];
                    if e.alive {
                        if e.dirty_ret.last() != Some(&target) {
                            e.dirty_ret.push(target);
                        }
                        true
                    } else {
                        false
                    }
                });
                empty = v.is_empty();
            }
            Subs::Large(s) => {
                s.retain(|id| {
                    let e = &mut self.entries[id.index()];
                    if e.alive {
                        if e.dirty_ret.last() != Some(&target) {
                            e.dirty_ret.push(target);
                        }
                        true
                    } else {
                        false
                    }
                });
                empty = s.is_empty();
            }
        }
        if empty {
            *slot = None;
        }
    }

    /// Notify every alive entry subscribed to `target`'s side-effect writes.
    pub fn on_writes_grew(&mut self, target: NodeId) {
        let Some(slot) = self.writes_subs.get_mut(target.index()) else {
            return;
        };
        let Some(subs) = slot.as_mut() else {
            return;
        };
        let mut empty = false;
        match subs {
            Subs::One(id) => {
                let e = &mut self.entries[id.index()];
                if e.alive {
                    if e.dirty_writes.last() != Some(&target) {
                        e.dirty_writes.push(target);
                    }
                } else {
                    empty = true;
                }
            }
            Subs::Small(v) => {
                v.retain(|id| {
                    let e = &mut self.entries[id.index()];
                    if e.alive {
                        if e.dirty_writes.last() != Some(&target) {
                            e.dirty_writes.push(target);
                        }
                        true
                    } else {
                        false
                    }
                });
                empty = v.is_empty();
            }
            Subs::Large(s) => {
                s.retain(|id| {
                    let e = &mut self.entries[id.index()];
                    if e.alive {
                        if e.dirty_writes.last() != Some(&target) {
                            e.dirty_writes.push(target);
                        }
                        true
                    } else {
                        false
                    }
                });
                empty = s.is_empty();
            }
        }
        if empty {
            *slot = None;
        }
    }

    /// Bump the defaults version so entries that read closure defaults rebuild.
    #[inline]
    pub fn on_defaults_grew(&mut self) {
        self.defaults_ver += 1;
    }

    /// Mark all entries in `subs` dead (`alive = false`).
    fn kill_subs(&mut self, subs: Subs) {
        match subs {
            Subs::One(id) => self.entries[id.index()].alive = false,
            Subs::Small(v) => {
                for id in v {
                    self.entries[id.index()].alive = false;
                }
            }
            Subs::Large(s) => {
                for id in s {
                    self.entries[id.index()].alive = false;
                }
            }
        }
    }

    /// Invalidate every entry whose cached `Instance` dispatch depended on `cls.__call__`.
    pub fn invalidate_call(&mut self, cls: ClassId) {
        if let Some(subs) = self.call_subs.get_mut(cls.index()).and_then(Option::take) {
            self.kill_subs(subs);
        }
    }

    /// Invalidate every entry whose cached `ClassObj` dispatch depended on `cls.__new__`/`__init__`.
    pub fn invalidate_init(&mut self, cls: ClassId) {
        if let Some(subs) = self.init_subs.get_mut(cls.index()).and_then(Option::take) {
            self.kill_subs(subs);
        }
    }

    /// Invalidate every entry whose cached class/instance dispatch depended on `cls`'s hierarchy.
    pub fn invalidate_hier(&mut self, cls: ClassId) {
        if let Some(subs) = self.hier_subs.get_mut(cls.index()).and_then(Option::take) {
            self.kill_subs(subs);
        }
    }
}
