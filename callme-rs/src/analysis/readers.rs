//! The keys of the `State` that an analysis reads (`DepKey`), and tables of who read each one
//! (`KeyTables`).
//!
//! `deps::Deps` fills a `KeyTables<NodeId>` with the nodes that read each key, to queue them
//! when the key grows; `sparse::SparseCache` a `KeyTables<StmtSub>` with the statements, to
//! re-run them. Keys with one handle live in dense vectors indexed by the handle, keys with a
//! name in hash maps keyed by `(handle, name)`. Each entry is a `Slot`: its readers in insertion
//! order, so the order in which they are woken is deterministic.

use std::hash::Hash;

use rustc_hash::{FxHashMap, FxHashSet};

use crate::model::{ClassId, FuncId, NodeId, TokId};
use crate::syntax::Name;

use super::state::Key;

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

/// Most readers a `Slot::Small` holds before it adds a hash set for deduplication.
const SMALL_MAX: usize = 16;

/// The readers of one key, deduplicated, in insertion order.
///
/// Most keys have a single reader, stored inline without allocating. Up to `SMALL_MAX` readers
/// are kept in a vector searched linearly; larger sets add a hash set for O(1) deduplication,
/// keeping the vector for deterministic iteration.
#[derive(Clone, Debug)]
pub enum Slot<R> {
    /// a single reader, stored inline
    One(R),
    /// 2..=`SMALL_MAX` readers in insertion order
    Small(Vec<R>),
    /// more than `SMALL_MAX` readers in insertion order, with a hash set for O(1) dedup
    Large {
        /// readers in insertion order
        list: Vec<R>,
        /// membership index
        set: FxHashSet<R>,
    },
}

impl<R: Copy + Eq + Hash> Slot<R> {
    /// Add `r` to this reader set if not already present.
    #[inline]
    pub fn insert(&mut self, r: R) {
        match self {
            Slot::One(x) => {
                if *x != r {
                    *self = Slot::Small(vec![*x, r]);
                }
            }
            Slot::Small(v) => {
                if v.last() == Some(&r) || v.contains(&r) {
                    return;
                }
                v.push(r);
                if v.len() > SMALL_MAX {
                    let list = std::mem::take(v);
                    let set: FxHashSet<R> = list.iter().copied().collect();
                    *self = Slot::Large { list, set };
                }
            }
            Slot::Large { list, set } => {
                if list.last() == Some(&r) {
                    return;
                }
                if set.insert(r) {
                    list.push(r);
                }
            }
        }
    }

    /// Return the readers in insertion order as a contiguous slice.
    #[inline]
    pub fn as_slice(&self) -> &[R] {
        match self {
            Slot::One(x) => std::slice::from_ref(x),
            Slot::Small(v) => v,
            Slot::Large { list, .. } => list,
        }
    }

    /// Keep only the readers for which `keep` returns true, in order, and return true if none
    /// is left.
    pub fn retain(&mut self, mut keep: impl FnMut(R) -> bool) -> bool {
        match self {
            Slot::One(x) => !keep(*x),
            Slot::Small(v) => {
                v.retain(|&r| keep(r));
                v.is_empty()
            }
            Slot::Large { list, set } => {
                list.retain(|&r| {
                    let kept = keep(r);
                    if !kept {
                        set.remove(&r);
                    }
                    kept
                });
                list.is_empty()
            }
        }
    }
}

/// Insert `r` into the optional slot `slot`, creating it if empty.
#[inline]
pub fn record_slot<R: Copy + Eq + Hash>(slot: &mut Option<Slot<R>>, r: R) {
    match slot {
        Some(s) => s.insert(r),
        None => *slot = Some(Slot::One(r)),
    }
}

/// Insert `r` into a dense handle-indexed slot vector at `id`, growing it if needed.
#[inline]
pub fn record_dense<K: Key, R: Copy + Eq + Hash>(slots: &mut Vec<Option<Slot<R>>>, id: K, r: R) {
    let i = id.index();
    if i >= slots.len() {
        slots.resize(i + 1, None);
    }
    record_slot(&mut slots[i], r);
}

/// Insert `r` into a composite `(K, Name)` slot map.
#[inline]
fn record_named<K: Copy + Eq + Hash, R: Copy + Eq + Hash>(
    map: &mut FxHashMap<(K, Name), Slot<R>>,
    id: K,
    name: Name,
    r: R,
) {
    match map.get_mut(&(id, name)) {
        Some(s) => s.insert(r),
        None => {
            map.insert((id, name), Slot::One(r));
        }
    }
}

/// Return the slot of `id` in a dense slot vector, if it has one.
#[inline]
fn dense_get<K: Key, R>(slots: &[Option<Slot<R>>], id: K) -> Option<&Slot<R>> {
    slots.get(id.index()).and_then(Option::as_ref)
}

/// Return the slot of `(id, name)` in a composite slot map, without hashing when it is empty.
#[inline]
fn named_get<K: Copy + Eq + Hash, R>(map: &FxHashMap<(K, Name), Slot<R>>, id: K, name: Name) -> Option<&Slot<R>> {
    if map.is_empty() { None } else { map.get(&(id, name)) }
}

/// One reader table per `DepKey` kind, each mapping a key to the `Slot` of its readers.
#[derive(Clone, Debug)]
pub struct KeyTables<R> {
    /// readers of `Ret`
    ret: Vec<Option<Slot<R>>>,
    /// readers of `Env`
    env: Vec<Option<Slot<R>>>,
    /// readers of `Entry`
    entry: Vec<Option<Slot<R>>>,
    /// readers of `Writes`
    writes: Vec<Option<Slot<R>>>,
    /// readers of `Contexts`
    contexts: Vec<Option<Slot<R>>>,
    /// readers of `Extern`
    extern_: Vec<Option<Slot<R>>>,
    /// readers of `Defaults`
    defaults: Vec<Option<Slot<R>>>,
    /// readers of `Class`
    cls_all: Vec<Option<Slot<R>>>,
    /// readers of `Hierarchy`
    hierarchy: Vec<Option<Slot<R>>>,
    /// readers of `Inst`
    inst_all: Vec<Option<Slot<R>>>,
    /// readers of `Heap`
    heap: Vec<Option<Slot<R>>>,
    /// readers of `BuiltinBases`
    builtin_bases: Option<Slot<R>>,
    /// readers of `EnvVar`
    env_var: FxHashMap<(NodeId, Name), Slot<R>>,
    /// readers of `FuncEnv`
    func_env: FxHashMap<(FuncId, Name), Slot<R>>,
    /// readers of `ExternVar`
    extern_var: FxHashMap<(FuncId, Name), Slot<R>>,
    /// readers of `ClassAttr`
    class_attr: FxHashMap<(ClassId, Name), Slot<R>>,
    /// readers of `InstAttr`
    inst_attr: FxHashMap<(TokId, Name), Slot<R>>,
}

impl<R> Default for KeyTables<R> {
    fn default() -> KeyTables<R> {
        KeyTables {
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
            env_var: FxHashMap::default(),
            func_env: FxHashMap::default(),
            extern_var: FxHashMap::default(),
            class_attr: FxHashMap::default(),
            inst_attr: FxHashMap::default(),
        }
    }
}

impl<R: Copy + Eq + Hash> KeyTables<R> {
    /// Record `r` as a reader of `key`.
    #[inline]
    pub fn record(&mut self, key: DepKey, r: R) {
        match key {
            DepKey::Ret(n) => record_dense(&mut self.ret, n, r),
            DepKey::Env(n) => record_dense(&mut self.env, n, r),
            DepKey::Entry(n) => record_dense(&mut self.entry, n, r),
            DepKey::Writes(n) => record_dense(&mut self.writes, n, r),
            DepKey::Contexts(f) => record_dense(&mut self.contexts, f, r),
            DepKey::Extern(f) => record_dense(&mut self.extern_, f, r),
            DepKey::Defaults(t) => record_dense(&mut self.defaults, t, r),
            DepKey::Class(c) => record_dense(&mut self.cls_all, c, r),
            DepKey::Hierarchy(c) => record_dense(&mut self.hierarchy, c, r),
            DepKey::Inst(t) => record_dense(&mut self.inst_all, t, r),
            DepKey::Heap(b) => record_dense(&mut self.heap, b, r),
            DepKey::BuiltinBases => record_slot(&mut self.builtin_bases, r),
            DepKey::EnvVar(n, name) => record_named(&mut self.env_var, n, name, r),
            DepKey::FuncEnv(f, name) => record_named(&mut self.func_env, f, name, r),
            DepKey::ExternVar(f, name) => record_named(&mut self.extern_var, f, name, r),
            DepKey::ClassAttr(c, name) => record_named(&mut self.class_attr, c, name, r),
            DepKey::InstAttr(t, name) => record_named(&mut self.inst_attr, t, name, r),
        }
    }

    /// Record `r` as a reader of the hierarchy of every class in `merged` (an MRO's classes).
    #[inline]
    pub fn record_mro(&mut self, merged: &[ClassId], r: R) {
        for &c in merged {
            record_dense(&mut self.hierarchy, c, r);
        }
    }

    /// Return the readers recorded for `key`, or None when nothing read it.
    #[inline]
    pub fn find(&self, key: DepKey) -> Option<&Slot<R>> {
        match key {
            DepKey::Ret(n) => dense_get(&self.ret, n),
            DepKey::Env(n) => dense_get(&self.env, n),
            DepKey::Entry(n) => dense_get(&self.entry, n),
            DepKey::Writes(n) => dense_get(&self.writes, n),
            DepKey::Contexts(f) => dense_get(&self.contexts, f),
            DepKey::Extern(f) => dense_get(&self.extern_, f),
            DepKey::Defaults(t) => dense_get(&self.defaults, t),
            DepKey::Class(c) => dense_get(&self.cls_all, c),
            DepKey::Hierarchy(c) => dense_get(&self.hierarchy, c),
            DepKey::Inst(t) => dense_get(&self.inst_all, t),
            DepKey::Heap(b) => dense_get(&self.heap, b),
            DepKey::BuiltinBases => self.builtin_bases.as_ref(),
            DepKey::EnvVar(n, name) => named_get(&self.env_var, n, name),
            DepKey::FuncEnv(f, name) => named_get(&self.func_env, f, name),
            DepKey::ExternVar(f, name) => named_get(&self.extern_var, f, name),
            DepKey::ClassAttr(c, name) => named_get(&self.class_attr, c, name),
            DepKey::InstAttr(t, name) => named_get(&self.inst_attr, t, name),
        }
    }

    /// Move every reader of heap box `old` onto `rep`, after the two boxes were merged.
    ///
    /// The readers of `rep` come first, followed by those of `old` that `rep` did not have.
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
                for &r in slot.as_slice() {
                    dst.insert(r);
                }
            }
        }
    }
}
