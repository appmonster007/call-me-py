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

use rustc_hash::FxHashMap;

use crate::frontend::NameSet;
use crate::model::{ClassId, EMPTY, NodeId, Site, TokId, Token, Vals, Values};
use crate::stubs::CallArgs;
use crate::syntax::Name;

use super::readers::{Slot, record_dense};
use super::staging::WritesJoin;
use super::state::Writes;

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

/// Append `target` to the dirty list that `dirty` selects of every alive entry subscribed to
/// `target` in `subs`, and unsubscribe the dead ones.
fn notify(
    subs: &mut [Option<Slot<EntryId>>],
    entries: &mut [DispatchEntry],
    target: NodeId,
    dirty: fn(&mut DispatchEntry) -> &mut Vec<NodeId>,
) {
    let Some(slot) = subs.get_mut(target.index()) else {
        return;
    };
    let Some(ids) = slot.as_mut() else {
        return;
    };
    let empty = ids.retain(|id| {
        let e = &mut entries[id.index()];
        if e.alive {
            let d = dirty(e);
            if d.last() != Some(&target) {
                d.push(target);
            }
        }
        e.alive
    });
    if empty {
        *slot = None;
    }
}

/// Mark every entry subscribed to `cls` in `subs` dead, and drop the subscriptions of `cls`.
fn kill(subs: &mut [Option<Slot<EntryId>>], entries: &mut [DispatchEntry], cls: ClassId) {
    if let Some(ids) = subs.get_mut(cls.index()).and_then(Option::take) {
        for &id in ids.as_slice() {
            entries[id.index()].alive = false;
        }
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
    writes: WritesJoin,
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
    /// Create a fresh entry for a call with `args`, `need_value` and `can_kill`.
    fn new(args: &CallArgs, need_value: bool, can_kill: bool, callee: Vals, defaults_ver: u64) -> DispatchEntry {
        let mut kw_vec: Vec<(Name, Vals)> = args.kws.iter().map(|(&k, &v)| (k, v)).collect();
        if kw_vec.len() > 1 {
            kw_vec.sort_unstable_by_key(|p| p.0);
        }
        DispatchEntry {
            alive: true,
            pos: args.pos.to_vec(),
            star: args.star,
            kws: kw_vec,
            kwstar: args.kwstar,
            need_value,
            can_kill,
            last_callee: callee,
            dynamic: Vec::new(),
            all_closures: true,
            ret: EMPTY,
            writes: WritesJoin::default(),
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
    pub fn matches(&self, args: &CallArgs, need_value: bool, can_kill: bool, defaults_ver: u64) -> bool {
        if !self.alive
            || self.need_value != need_value
            || self.can_kill != can_kill
            || self.star != args.star
            || self.kwstar != args.kwstar
            || self.pos.as_slice() != args.pos
            || self.kws.len() != args.kws.len()
        {
            return false;
        }
        if self.uses_defaults && self.defaults_ver != defaults_ver {
            return false;
        }
        for &(k, v) in &self.kws {
            if args.kws.get(&k) != Some(&v) {
                return false;
            }
        }
        true
    }

    /// Write into `delta` the tokens of `callee` this entry has not dispatched; return false
    /// if it cannot serve the call.
    ///
    /// The entry serves a call with the same arguments (`matches`) whose callee is the callee
    /// set it dispatched last, or a superset of it. For a superset, `callee` becomes the last
    /// callee set.
    #[allow(clippy::too_many_arguments)]
    pub fn delta(
        &mut self,
        values: &Values,
        callee: Vals,
        args: &CallArgs,
        need_value: bool,
        can_kill: bool,
        defaults_ver: u64,
        delta: &mut Vec<TokId>,
    ) -> bool {
        delta.clear();
        if !self.matches(args, need_value, can_kill, defaults_ver) {
            return false;
        }
        if callee == self.last_callee {
            return true;
        }
        if !diff_if_superset(values.slice(self.last_callee), values.slice(callee), delta) {
            return false;
        }
        if !delta.is_empty() {
            self.last_callee = callee;
        }
        true
    }

    /// Return True if replaying the cached result is all a matching call needs to do.
    ///
    /// That is when no token must run on every call and no target is still fresh or has a
    /// result or writes that grew since they were cached.
    pub fn is_clean(&self) -> bool {
        self.dynamic.is_empty()
            && self.dirty_ret.is_empty()
            && self.dirty_writes.is_empty()
            && self.fresh_pending.is_empty()
    }

    /// Clear `all_closures`, and the kills that rely on it, if `delta` has a non-closure.
    pub fn note_kinds(&mut self, values: &Values, delta: &[TokId]) {
        if self.all_closures && delta.iter().any(|&t| !matches!(values.get(t), Token::Closure { .. })) {
            self.all_closures = false;
            self.kills = None;
        }
    }

    /// Return True if applying this entry changes the caller's variables: it has writes, or
    /// kills that a call with `can_kill` may apply.
    pub fn has_effects(&self, can_kill: bool) -> bool {
        self.has_writes() || (can_kill && self.all_closures && self.kills.as_ref().is_some_and(|k| !k.is_empty()))
    }

    /// Return True if any cached target has recorded side-effect writes.
    #[inline]
    pub fn has_writes(&self) -> bool {
        !self.writes.is_empty()
    }

    /// Join callee side-effect writes `tw` into this entry's accumulated writes.
    pub fn add_writes(&mut self, values: &mut Values, tw: &Writes) {
        if self.writes.join(values, tw) {
            self.writes_cache = None;
        }
    }

    /// Materialise and return a clone of this entry's accumulated writes.
    pub fn finished_writes(&mut self, values: &mut Values) -> Writes {
        if let Some(cached) = &self.writes_cache {
            return cached.clone();
        }
        let finished = self.writes.finish_borrowed(values);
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
    ret_subs: Vec<Option<Slot<EntryId>>>,
    /// reverse subscriber index for `State::writes` growth
    writes_subs: Vec<Option<Slot<EntryId>>>,
    /// reverse subscriber index for `class_attr(_, "__call__")` invalidation
    call_subs: Vec<Option<Slot<EntryId>>>,
    /// reverse subscriber index for `class_attr(_, "__new__" | "__init__")` invalidation
    init_subs: Vec<Option<Slot<EntryId>>>,
    /// reverse subscriber index for `hierarchy` (`bases`, `metaclasses`, `builtin_bases`)
    hier_subs: Vec<Option<Slot<EntryId>>>,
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

    /// Allocate a new `DispatchEntry` for a call with `args` and return its handle.
    pub fn alloc_entry(&mut self, args: &CallArgs, need_value: bool, can_kill: bool, callee: Vals) -> EntryId {
        let id = EntryId(u32::try_from(self.entries.len()).expect("fewer than 2^32 dispatch entries"));
        self.entries.push(DispatchEntry::new(args, need_value, can_kill, callee, self.defaults_ver));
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
        record_dense(&mut self.ret_subs, target, entry);
    }

    /// Subscribe `entry` to growth of `State::writes[target]`.
    #[inline]
    pub fn sub_writes(&mut self, target: NodeId, entry: EntryId) {
        record_dense(&mut self.writes_subs, target, entry);
    }

    /// Subscribe `entry` to `__call__` and hierarchy changes on every class in `mro`.
    pub fn sub_call(&mut self, mro: &[ClassId], entry: EntryId) {
        for &c in mro {
            record_dense(&mut self.call_subs, c, entry);
            record_dense(&mut self.hier_subs, c, entry);
        }
    }

    /// Subscribe `entry` to `__new__`, `__init__` and hierarchy changes on every class in `mro`.
    pub fn sub_init(&mut self, mro: &[ClassId], entry: EntryId) {
        for &c in mro {
            record_dense(&mut self.init_subs, c, entry);
            record_dense(&mut self.hier_subs, c, entry);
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
        notify(&mut self.ret_subs, &mut self.entries, target, |e| &mut e.dirty_ret);
    }

    /// Notify every alive entry subscribed to `target`'s side-effect writes.
    pub fn on_writes_grew(&mut self, target: NodeId) {
        notify(&mut self.writes_subs, &mut self.entries, target, |e| &mut e.dirty_writes);
    }

    /// Bump the defaults version so entries that read closure defaults rebuild.
    #[inline]
    pub fn on_defaults_grew(&mut self) {
        self.defaults_ver += 1;
    }

    /// Invalidate every entry whose cached `Instance` dispatch depended on `cls.__call__`.
    pub fn invalidate_call(&mut self, cls: ClassId) {
        kill(&mut self.call_subs, &mut self.entries, cls);
    }

    /// Invalidate every entry whose cached `ClassObj` dispatch depended on `cls.__new__` or
    /// `cls.__init__`.
    pub fn invalidate_init(&mut self, cls: ClassId) {
        kill(&mut self.init_subs, &mut self.entries, cls);
    }

    /// Invalidate every entry whose cached class or instance dispatch depended on `cls`'s
    /// hierarchy.
    pub fn invalidate_hier(&mut self, cls: ClassId) {
        kill(&mut self.hier_subs, &mut self.entries, cls);
    }
}
