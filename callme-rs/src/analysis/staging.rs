//! Deferred mutable staging for monotonically growing `State` tables and interpreter
//! accumulators.
//!
//! Growing an interned `Vals` one small batch at a time is O(N^2) across N writes and leaks every
//! intermediate snapshot into `Values`. The accumulators here keep small or single-write slots
//! directly in their backing `State` table as interned `Vals`, and promote a slot to a mutable
//! `FxHashSet<TokId>` once it grows past `promote_at`. Subsequent writes insert into the set in
//! O(|new|) amortized time, and dirty slots are interned back into the backing table lazily on
//! read or in bulk via `flush_all`.
//!
//! Every key written to a staged table is still inserted into the backing table immediately on
//! its first write, so membership checks (`contains_key`) stay accurate without flushing.

use std::hash::Hash;

use indexmap::IndexMap;
use rustc_hash::{FxBuildHasher, FxHashMap, FxHashSet};

use crate::model::{EMPTY, FuncId, NodeId, TokId, Vals, Values};
use crate::syntax::Name;

use super::state::{Env, Key, Table, Writes};

/// Existing token count at which a growing slot promotes to a mutable `FxHashSet<TokId>`.
pub const PROMOTE_AT: usize = 8;

/// Materialise a staged token set into an interned `Vals`.
fn intern_set(values: &mut Values, set: &FxHashSet<TokId>) -> Vals {
    let toks: Vec<TokId> = set.iter().copied().collect();
    values.of(toks)
}

/// Deferred mutable staging for a `Table<K, Vals>` (such as `heap` or `ret`).
#[derive(Clone, Debug)]
pub struct FlatAcc<K> {
    /// promoted mutable sets, allocated only for slots that grew past `promote_at`
    sets: FxHashMap<K, FxHashSet<TokId>>,
    /// keys whose staged set is ahead of the interned `Vals` in the backing table
    dirty: FxHashSet<K>,
    /// existing token count before promoting a growing slot
    promote_at: usize,
}

impl<K: Key + Eq + Hash> FlatAcc<K> {
    /// Create an empty staging buffer with promotion threshold `promote_at`.
    pub fn new(promote_at: usize) -> FlatAcc<K> {
        FlatAcc { sets: FxHashMap::default(), dirty: FxHashSet::default(), promote_at }
    }

    /// Return True if any staged slot has not been materialized into its backing table yet.
    #[inline]
    pub fn is_dirty(&self) -> bool {
        !self.dirty.is_empty()
    }

    /// Join non-empty `vals` into `table[key]`; return True if the slot grew.
    pub fn join(&mut self, table: &mut Table<K, Vals>, values: &mut Values, key: K, vals: Vals) -> bool {
        if vals == EMPTY {
            return false;
        }
        if !self.sets.is_empty()
            && let Some(set) = self.sets.get_mut(&key)
        {
            let mut grew = false;
            for &t in values.slice(vals) {
                grew |= set.insert(t);
            }
            if grew {
                self.dirty.insert(key);
            }
            return grew;
        }
        let Some(&old) = table.get(key) else {
            table.insert(key, vals);
            return true;
        };
        if vals == old {
            return false;
        }
        if values.len(old) >= self.promote_at {
            if values.subset(vals, old) {
                return false;
            }
            if values.subset(old, vals) {
                table.insert(key, vals);
                return true;
            }
            let mut set = FxHashSet::with_capacity_and_hasher(values.len(old) + values.len(vals), Default::default());
            set.extend(values.slice(old).iter().copied());
            set.extend(values.slice(vals).iter().copied());
            self.sets.insert(key, set);
            self.dirty.insert(key);
            true
        } else {
            let new = values.union(old, vals);
            if new == old {
                return false;
            }
            table.insert(key, new);
            true
        }
    }

    /// Join non-empty `vals` into `table[key]`, appending only newly added tokens to `diff`.
    ///
    /// Returns True if the slot grew (in which case `diff` is non-empty).
    pub fn join_diff(
        &mut self,
        table: &mut Table<K, Vals>,
        values: &mut Values,
        key: K,
        vals: Vals,
        diff: &mut Vec<TokId>,
    ) -> bool {
        diff.clear();
        if vals == EMPTY {
            return false;
        }
        if !self.sets.is_empty()
            && let Some(set) = self.sets.get_mut(&key)
        {
            for &t in values.slice(vals) {
                if set.insert(t) {
                    diff.push(t);
                }
            }
            if !diff.is_empty() {
                self.dirty.insert(key);
                return true;
            }
            return false;
        }
        let Some(&old) = table.get(key) else {
            table.insert(key, vals);
            diff.extend_from_slice(values.slice(vals));
            return true;
        };
        if vals == old {
            return false;
        }
        {
            let old_s = values.slice(old);
            for &t in values.slice(vals) {
                if old_s.binary_search(&t).is_err() {
                    diff.push(t);
                }
            }
        }
        if diff.is_empty() {
            return false;
        }
        if values.len(old) >= self.promote_at {
            let mut set = FxHashSet::with_capacity_and_hasher(values.len(old) + diff.len(), Default::default());
            set.extend(values.slice(old).iter().copied());
            set.extend(diff.iter().copied());
            self.sets.insert(key, set);
            self.dirty.insert(key);
        } else {
            let new = values.union(old, vals);
            table.insert(key, new);
        }
        true
    }

    /// Materialise `table[key]` if dirty and return its value (`EMPTY` when absent).
    #[inline]
    pub fn get(&mut self, table: &mut Table<K, Vals>, values: &mut Values, key: K) -> Vals {
        if !self.dirty.is_empty() && self.dirty.remove(&key) {
            let v = intern_set(values, &self.sets[&key]);
            table.insert(key, v);
            return v;
        }
        table.get(key).copied().unwrap_or(EMPTY)
    }

    /// Materialise every dirty slot into `table`; drop staging sets when `clear` is set.
    pub fn flush_all(&mut self, table: &mut Table<K, Vals>, values: &mut Values, clear: bool) {
        if !self.dirty.is_empty() {
            for key in self.dirty.drain() {
                let v = intern_set(values, &self.sets[&key]);
                table.insert(key, v);
            }
        }
        if clear {
            self.sets.clear();
        }
    }
}

/// Deferred mutable staging for a `Table<K, Env>` (`entry`, `envs`, `*_attrs`, ...).
#[derive(Clone, Debug)]
pub struct EnvAcc<K> {
    /// promoted mutable sets per `(key, name)`
    sets: FxHashMap<K, FxHashMap<Name, FxHashSet<TokId>>>,
    /// dirty names per `key`
    dirty: FxHashMap<K, FxHashSet<Name>>,
    /// existing token count before promoting a growing slot
    promote_at: usize,
}

impl<K: Key + Eq + Hash> EnvAcc<K> {
    /// Create an empty staging buffer with promotion threshold `promote_at`.
    pub fn new(promote_at: usize) -> EnvAcc<K> {
        EnvAcc { sets: FxHashMap::default(), dirty: FxHashMap::default(), promote_at }
    }

    /// Return True if any staged slot has not been materialized into its backing table yet.
    #[inline]
    pub fn is_dirty(&self) -> bool {
        !self.dirty.is_empty()
    }

    /// Join `vals` into `table[key][name]`; return True if the slot grew.
    ///
    /// ```text
    /// allow_empty  when True, inserting `EMPTY` for a missing `name` creates the entry and
    ///              reports growth (as `class_attrs` and `inst_attrs` require)
    /// ```
    pub fn join(
        &mut self,
        table: &mut Table<K, Env>,
        values: &mut Values,
        key: K,
        name: Name,
        vals: Vals,
        allow_empty: bool,
    ) -> bool {
        if vals == EMPTY && !allow_empty {
            return false;
        }
        let env = table.entry(key);
        if !self.sets.is_empty()
            && let Some(ksets) = self.sets.get_mut(&key)
            && let Some(set) = ksets.get_mut(&name)
        {
            if vals == EMPTY {
                return false;
            }
            let mut grew = false;
            for &t in values.slice(vals) {
                grew |= set.insert(t);
            }
            if grew {
                self.dirty.entry(key).or_default().insert(name);
            }
            return grew;
        }
        let Some(&old) = env.get(&name) else {
            env.insert(name, vals);
            return true;
        };
        if vals == EMPTY || vals == old {
            return false;
        }
        if values.len(old) >= self.promote_at {
            if values.subset(vals, old) {
                return false;
            }
            if values.subset(old, vals) {
                env.insert(name, vals);
                return true;
            }
            let mut set = FxHashSet::with_capacity_and_hasher(values.len(old) + values.len(vals), Default::default());
            set.extend(values.slice(old).iter().copied());
            set.extend(values.slice(vals).iter().copied());
            self.sets.entry(key).or_default().insert(name, set);
            self.dirty.entry(key).or_default().insert(name);
            true
        } else {
            let new = values.union(old, vals);
            if new == old {
                return false;
            }
            env.insert(name, new);
            true
        }
    }

    /// Materialise every dirty name of `key` into `table[key]`.
    #[inline]
    pub fn flush_key(&mut self, table: &mut Table<K, Env>, values: &mut Values, key: K) {
        if self.dirty.is_empty() {
            return;
        }
        if let Some(names) = self.dirty.remove(&key) {
            let env = table.entry(key);
            let ksets = &self.sets[&key];
            for name in names {
                let v = intern_set(values, &ksets[&name]);
                env.insert(name, v);
            }
        }
    }

    /// Materialise `(key, name)` into `table[key][name]` if it is dirty.
    #[inline]
    pub fn flush_name(&mut self, table: &mut Table<K, Env>, values: &mut Values, key: K, name: Name) {
        if self.dirty.is_empty() {
            return;
        }
        let Some(names) = self.dirty.get_mut(&key) else {
            return;
        };
        if names.remove(&name) {
            if names.is_empty() {
                self.dirty.remove(&key);
            }
            let v = intern_set(values, &self.sets[&key][&name]);
            table.entry(key).insert(name, v);
        }
    }

    /// Materialise every dirty slot into `table`; drop staging sets when `clear` is set.
    pub fn flush_all(&mut self, table: &mut Table<K, Env>, values: &mut Values, clear: bool) {
        if !self.dirty.is_empty() {
            for (key, names) in self.dirty.drain() {
                let env = table.entry(key);
                let ksets = &self.sets[&key];
                for name in names {
                    let v = intern_set(values, &ksets[&name]);
                    env.insert(name, v);
                }
            }
        }
        if clear {
            self.sets.clear();
        }
    }
}

/// Deferred mutable staging for `State.writes` (`Table<NodeId, Writes>`).
#[derive(Clone, Debug)]
pub struct WritesAcc {
    /// promoted mutable sets per `((node, owner), name)`
    sets: FxHashMap<(NodeId, FuncId), FxHashMap<Name, FxHashSet<TokId>>>,
    /// dirty `(owner, names)` per `node`
    dirty: FxHashMap<NodeId, FxHashMap<FuncId, FxHashSet<Name>>>,
    /// existing token count before promoting a growing slot
    promote_at: usize,
}

impl WritesAcc {
    /// Create an empty staging buffer with promotion threshold `promote_at`.
    pub fn new(promote_at: usize) -> WritesAcc {
        WritesAcc { sets: FxHashMap::default(), dirty: FxHashMap::default(), promote_at }
    }

    /// Return True if any staged write has not been materialized into `State.writes` yet.
    #[inline]
    pub fn is_dirty(&self) -> bool {
        !self.dirty.is_empty()
    }

    /// Join non-empty `vals` into `table[node][func][name]`; return True if it grew.
    pub fn join(
        &mut self,
        table: &mut Table<NodeId, Writes>,
        values: &mut Values,
        node: NodeId,
        func: FuncId,
        name: Name,
        vals: Vals,
    ) -> bool {
        if vals == EMPTY {
            return false;
        }
        let env = table.entry(node).entry(func).or_default();
        let pair = (node, func);
        if !self.sets.is_empty()
            && let Some(ksets) = self.sets.get_mut(&pair)
            && let Some(set) = ksets.get_mut(&name)
        {
            let mut grew = false;
            for &t in values.slice(vals) {
                grew |= set.insert(t);
            }
            if grew {
                self.dirty.entry(node).or_default().entry(func).or_default().insert(name);
            }
            return grew;
        }
        let Some(&old) = env.get(&name) else {
            env.insert(name, vals);
            return true;
        };
        if vals == old {
            return false;
        }
        if values.len(old) >= self.promote_at {
            if values.subset(vals, old) {
                return false;
            }
            if values.subset(old, vals) {
                env.insert(name, vals);
                return true;
            }
            let mut set = FxHashSet::with_capacity_and_hasher(values.len(old) + values.len(vals), Default::default());
            set.extend(values.slice(old).iter().copied());
            set.extend(values.slice(vals).iter().copied());
            self.sets.entry(pair).or_default().insert(name, set);
            self.dirty.entry(node).or_default().entry(func).or_default().insert(name);
            true
        } else {
            let new = values.union(old, vals);
            if new == old {
                return false;
            }
            env.insert(name, new);
            true
        }
    }

    /// Materialise every dirty write of `node` into `table[node]`.
    #[inline]
    pub fn flush_node(&mut self, table: &mut Table<NodeId, Writes>, values: &mut Values, node: NodeId) {
        if self.dirty.is_empty() {
            return;
        }
        if let Some(by_owner) = self.dirty.remove(&node) {
            let ws = table.entry(node);
            for (func, names) in by_owner {
                let env = ws.entry(func).or_default();
                let ksets = &self.sets[&(node, func)];
                for name in names {
                    let v = intern_set(values, &ksets[&name]);
                    env.insert(name, v);
                }
            }
        }
    }

    /// Materialise every dirty write into `table`; drop staging sets when `clear` is set.
    pub fn flush_all(&mut self, table: &mut Table<NodeId, Writes>, values: &mut Values, clear: bool) {
        if !self.dirty.is_empty() {
            for (node, by_owner) in self.dirty.drain() {
                let ws = table.entry(node);
                for (func, names) in by_owner {
                    let env = ws.entry(func).or_default();
                    let ksets = &self.sets[&(node, func)];
                    for name in names {
                        let v = intern_set(values, &ksets[&name]);
                        env.insert(name, v);
                    }
                }
            }
        }
        if clear {
            self.sets.clear();
        }
    }
}

/// Mutable environment accumulator for flow-mode `summary`, `try` blocks and `collected_writes`.
///
/// Small and single-binding variables stay directly in `env` as interned `Vals`; variables that
/// grow past `PROMOTE_AT` promote to a mutable `FxHashSet<TokId>` and intern lazily on `get` or
/// `finish`.
#[derive(Clone, Debug, Default)]
pub struct LocalEnv {
    /// backing environment
    pub env: Env,
    /// promoted mutable sets (None while no variable has promoted)
    sets: Option<FxHashMap<Name, FxHashSet<TokId>>>,
    /// variables whose staged set is ahead of `env`
    dirty: Option<FxHashSet<Name>>,
}

impl LocalEnv {
    /// Start an accumulator initialized with `env`.
    pub fn from_env(env: Env) -> LocalEnv {
        LocalEnv { env, sets: None, dirty: None }
    }

    /// Join non-empty `vals` into `name`; return True if the slot grew.
    pub fn join(&mut self, values: &mut Values, name: Name, vals: Vals) -> bool {
        if vals == EMPTY {
            return false;
        }
        if let Some(sets) = self.sets.as_mut()
            && let Some(set) = sets.get_mut(&name)
        {
            let mut grew = false;
            for &t in values.slice(vals) {
                grew |= set.insert(t);
            }
            if grew {
                self.dirty.get_or_insert_with(FxHashSet::default).insert(name);
            }
            return grew;
        }
        let Some(&old) = self.env.get(&name) else {
            self.env.insert(name, vals);
            return true;
        };
        if vals == old {
            return false;
        }
        if values.len(old) >= PROMOTE_AT {
            if values.subset(vals, old) {
                return false;
            }
            if values.subset(old, vals) {
                self.env.insert(name, vals);
                return true;
            }
            let mut set = FxHashSet::with_capacity_and_hasher(values.len(old) + values.len(vals), Default::default());
            set.extend(values.slice(old).iter().copied());
            set.extend(values.slice(vals).iter().copied());
            self.sets.get_or_insert_with(FxHashMap::default).insert(name, set);
            self.dirty.get_or_insert_with(FxHashSet::default).insert(name);
            true
        } else {
            let new = values.union(old, vals);
            if new == old {
                return false;
            }
            self.env.insert(name, new);
            true
        }
    }

    /// Store `vals` directly under `name` (for marker keys such as `inexact_key`).
    pub fn set_val(&mut self, name: Name, vals: Vals) {
        self.env.insert(name, vals);
    }

    /// Materialise `name` if dirty and return its value (`EMPTY` when absent).
    pub fn get(&mut self, values: &mut Values, name: Name) -> Vals {
        if let Some(dirty) = self.dirty.as_mut()
            && dirty.remove(&name)
            && let Some(sets) = self.sets.as_ref()
        {
            let v = intern_set(values, &sets[&name]);
            self.env.insert(name, v);
            return v;
        }
        self.env.get(&name).copied().unwrap_or(EMPTY)
    }

    /// Materialise every dirty variable in place and return a clone of `self.env`.
    pub fn finish_borrowed(&mut self, values: &mut Values) -> Env {
        if let Some(mut dirty) = self.dirty.take()
            && let Some(sets) = self.sets.as_ref()
        {
            for name in dirty.drain() {
                let v = intern_set(values, &sets[&name]);
                self.env.insert(name, v);
            }
        }
        self.env.clone()
    }

    /// Materialise every dirty variable and return the finished `Env`.
    pub fn finish(mut self, values: &mut Values) -> Env {
        if let Some(mut dirty) = self.dirty.take()
            && let Some(sets) = self.sets.as_ref()
        {
            for name in dirty.drain() {
                let v = intern_set(values, &sets[&name]);
                self.env.insert(name, v);
            }
        }
        self.env
    }
}

/// Mutable join of the side-effect `Writes` of several callees, one `LocalEnv` per owner.
///
/// `apply` joins what every dispatched closure writes and applies the union once, and a
/// `DispatchEntry` keeps the writes of the targets it dispatched so far.
#[derive(Clone, Debug, Default)]
pub struct WritesJoin {
    /// the joined writes of each owner function, in first-write order
    envs: IndexMap<FuncId, LocalEnv, FxBuildHasher>,
}

impl WritesJoin {
    /// Return True if nothing was joined yet.
    #[inline]
    pub fn is_empty(&self) -> bool {
        self.envs.is_empty()
    }

    /// Join `writes` into the accumulated writes; return True if any variable grew.
    pub fn join(&mut self, values: &mut Values, writes: &Writes) -> bool {
        let mut grew = false;
        for (&owner, env) in writes {
            let dst = self.envs.entry(owner).or_default();
            for (&name, &vals) in env {
                if dst.join(values, name, vals) {
                    grew = true;
                }
            }
        }
        grew
    }

    /// Return the accumulated writes as a plain `Writes`, keeping the accumulators.
    pub fn finish_borrowed(&mut self, values: &mut Values) -> Writes {
        self.envs.iter_mut().map(|(&owner, acc)| (owner, acc.finish_borrowed(values))).collect()
    }

    /// Return the accumulated writes as a plain `Writes`.
    pub fn finish(self, values: &mut Values) -> Writes {
        self.envs.into_iter().map(|(owner, acc)| (owner, acc.finish(values))).collect()
    }
}
