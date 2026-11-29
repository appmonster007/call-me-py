//! The global solver state: every table the analysis fills, and the joins that grow them.
//!
//! `State` holds the value table, contexts, environments, return values, call edges, the
//! class and instance attribute tables, the heap and the writes to other scopes. An instance
//! of a class with a builtin container base, such as `class L(list)`, stands for a container
//! `Box` of that kind allocated with it (`State::container_kinds`). `mk_closure` makes the
//! closure token for a `def` or `lambda`, widening its parent past `MAX_DEPTH` nested contexts.

use std::marker::PhantomData;
use std::sync::Arc;

use indexmap::{IndexMap, IndexSet};
use rustc_hash::{FxBuildHasher, FxHashMap, FxHashSet};

pub use super::deps::{DepKey, Deps};
use super::mro::{Mro, Slot, compute_mro};
use super::trace::SolveTrace;
use crate::frontend::NameSet;
use crate::model::{
    ClassId, CtxData, EMPTY, Edge, FuncId, NodeId, Site, TokId, Token, Vals, Values, is_widen_kind, keys_box,
};
use crate::name;
use crate::stubs::defaultdict_hook;
use crate::syntax::Name;

/// Variable name -> values, in insertion order.
pub type Env = IndexMap<Name, Vals, FxBuildHasher>;

/// Owner function -> {name: values written by a node or its callees}.
pub type Writes = IndexMap<FuncId, Env, FxBuildHasher>;

/// Nesting of captured contexts before widening to "unknown parent".
pub const MAX_DEPTH: u32 = 3;

/// A handle that indexes a dense table.
pub trait Key: Copy {
    /// Return the handle's index.
    fn index(self) -> usize;
    /// Return the handle with index `i`.
    fn from_index(i: usize) -> Self;
}

/// Implement `Key` for a `u32` handle type.
macro_rules! key {
    ($t:ty) => {
        impl Key for $t {
            fn index(self) -> usize {
                self.0 as usize
            }
            fn from_index(i: usize) -> Self {
                Self(u32::try_from(i).expect("fewer than 2^32 handles"))
            }
        }
    };
}
key!(NodeId);
key!(FuncId);
key!(ClassId);
key!(TokId);

/// A map from dense handles to values, stored as a vector of slots.
#[derive(Clone, Debug)]
pub struct Table<K, V> {
    /// one slot per handle index
    slots: Vec<Option<V>>,
    /// the key type
    key: PhantomData<K>,
}

impl<K, V> Default for Table<K, V> {
    fn default() -> Table<K, V> {
        Table { slots: Vec::new(), key: PhantomData }
    }
}

impl<K: Key, V> Table<K, V> {
    /// Return the value of `k`, if any.
    pub fn get(&self, k: K) -> Option<&V> {
        self.slots.get(k.index()).and_then(Option::as_ref)
    }

    /// Return the value of `k` for writing, if any.
    pub fn get_mut(&mut self, k: K) -> Option<&mut V> {
        self.slots.get_mut(k.index()).and_then(Option::as_mut)
    }

    /// Return True if `k` has a value.
    pub fn contains(&self, k: K) -> bool {
        self.get(k).is_some()
    }

    /// Set the value of `k`.
    pub fn insert(&mut self, k: K, v: V) {
        let i = k.index();
        if i >= self.slots.len() {
            self.slots.resize_with(i + 1, || None);
        }
        self.slots[i] = Some(v);
    }

    /// Return the value of `k`, inserting `V::default()` first if it has none.
    pub fn entry(&mut self, k: K) -> &mut V
    where
        V: Default,
    {
        let i = k.index();
        if i >= self.slots.len() {
            self.slots.resize_with(i + 1, || None);
        }
        self.slots[i].get_or_insert_with(V::default)
    }

    /// Return every (key, value) pair, in handle order.
    pub fn iter(&self) -> impl Iterator<Item = (K, &V)> {
        self.slots.iter().enumerate().filter_map(|(i, v)| v.as_ref().map(|v| (K::from_index(i), v)))
    }

    /// Return True if no key has a value.
    pub fn is_empty(&self) -> bool {
        self.slots.iter().all(Option::is_none)
    }
}

/// Global analysis state: contexts, environments, return values, call edges and object tables.
///
/// One `State` holds the result of the whole fixpoint. Every table only grows, because each
/// write is a join, and `changed` records whether anything grew since it was last reset.
/// `solver::step` resets it once per round. The `Values` table that every handle in the state
/// refers to is part of it.
///
/// ```text
/// max_ctx   contexts per function before calls are widened to one shared context
/// program   fingerprint of the `Program` the state describes, checked when resuming
/// flow      True for flow-sensitive locals; False makes each local the union of its bindings
/// ```
#[derive(Clone)]
#[allow(missing_docs)]
pub struct State {
    pub max_ctx: usize,
    pub program: Option<String>,
    pub flow: bool,
    /// every token, value, context and node the state refers to
    pub values: Values,
    /// every registered node, in registration order
    pub order: Vec<NodeId>,
    /// the registered nodes of each function
    pub by_func: Table<FuncId, Vec<NodeId>>,
    /// per node, every value each local takes (its summary)
    pub envs: Table<NodeId, Env>,
    /// return value per node
    pub ret: Table<NodeId, Vals>,
    /// call edges found so far
    pub edges: FxHashSet<Edge>,
    /// entry states of widened contexts
    pub entry: Table<NodeId, Env>,
    /// default values per closure token, evaluated where its def or lambda ran
    pub defaults: Table<TokId, Env>,
    /// class namespace per class: methods, class attributes, attributes set on the class
    pub class_attrs: Table<ClassId, Env>,
    /// per class, the attributes its body binds on every path, which hide the bases'
    pub class_must: Table<ClassId, NameSet>,
    /// attributes of each abstract object (an `Instance` token)
    pub inst_attrs: Table<TokId, Env>,
    /// what was stored into each container (a `Box` token) after its creation
    pub heap: Table<TokId, Vals>,
    /// writes from other scopes: `global`, `nonlocal`, and `module.attr = v` into a module body
    pub extern_: Table<FuncId, Env>,
    /// per-node `global` / `nonlocal` / module-attribute writes, its callees' included
    pub writes: Table<NodeId, Writes>,
    /// per class and base expression, the classes it may be (`mro::Slot`)
    pub bases: Table<ClassId, Vec<Slot>>,
    /// direct user metaclasses per class
    pub metaclasses: Table<ClassId, IndexSet<ClassId, FxBuildHasher>>,
    /// per class, the box kinds of its builtin container bases
    pub builtin_bases: Table<ClassId, NameSet>,
    /// decorator sites confirmed unresolved after convergence, treated as the identity
    pub unknown_decos: FxHashSet<(NodeId, Site)>,
    /// transient: empty decorator sites seen per node in the current round
    pub pending_decos: FxHashMap<NodeId, FxHashSet<Site>>,
    /// registered nodes not analysed yet (`solver::visit_at` analyses them nested); copied,
    /// but neither saved nor compared
    pub fresh: FxHashSet<NodeId>,
    /// memoised MROs, cleared when bases change
    mro_cache: FxHashMap<ClassId, Arc<Mro>>,
    /// memoised `container_kinds`, cleared when the hierarchy changes
    kinds_cache: FxHashMap<ClassId, Arc<[Name]>>,
    /// memoised `deref` results with the boxes they read and whether they read the hierarchy,
    /// cleared when the heap grows or the container classes change
    deref_cache: FxHashMap<Vals, (Vals, Arc<[TokId]>, bool)>,
    /// set by any write that grew something
    pub changed: bool,
    /// dependency tracking, while the worklist solver runs
    pub deps: Option<Box<Deps>>,
    /// a record of every node visit, when the solvers are traced (`analysis::trace`); it is
    /// not part of the result, and `copy` leaves it out
    pub trace: Option<Box<SolveTrace>>,
}

impl State {
    /// Create an empty state.
    pub fn new(max_ctx: usize, program: Option<String>, flow: bool) -> State {
        State {
            max_ctx,
            program,
            flow,
            values: Values::new(),
            order: Vec::new(),
            by_func: Table::default(),
            envs: Table::default(),
            ret: Table::default(),
            edges: FxHashSet::default(),
            entry: Table::default(),
            defaults: Table::default(),
            class_attrs: Table::default(),
            class_must: Table::default(),
            inst_attrs: Table::default(),
            heap: Table::default(),
            extern_: Table::default(),
            writes: Table::default(),
            bases: Table::default(),
            metaclasses: Table::default(),
            builtin_bases: Table::default(),
            unknown_decos: FxHashSet::default(),
            pending_decos: FxHashMap::default(),
            fresh: FxHashSet::default(),
            mro_cache: FxHashMap::default(),
            kinds_cache: FxHashMap::default(),
            deref_cache: FxHashMap::default(),
            changed: false,
            deps: None,
            trace: None,
        }
    }

    /// Return an independent copy that also starts with no pending decorator sites and no trace.
    pub fn copy(&self) -> State {
        let mut s = self.clone();
        s.pending_decos.clear();
        s.trace = None;
        s
    }

    // ------------------------------------------------------------ dependencies

    /// Record that the node being analysed reads `key` (only while the worklist solver runs).
    #[inline]
    pub fn read(&mut self, key: DepKey) {
        if let Some(d) = self.deps.as_deref_mut()
            && let Some(cur) = d.current
        {
            d.readers.entry(key).or_default().insert(cur);
        }
    }

    /// Record that `key` grew: set `changed`, and mark its current readers stale.
    #[inline]
    pub fn grew(&mut self, key: DepKey) {
        self.changed = true;
        if let Some(d) = self.deps.as_deref_mut()
            && let Some(readers) = d.readers.get(&key)
        {
            d.stale.extend(readers.iter().copied());
        }
        if let Some(t) = self.trace.as_deref_mut() {
            t.grew(key);
        }
    }

    // ------------------------------------------------------------ joins

    /// Join `vals` into `env[name]`; return True if it grew.
    pub fn join_into(values: &mut Values, env: &mut Env, name: Name, vals: Vals) -> bool {
        match env.get(&name).copied() {
            None => {
                env.insert(name, vals);
                true
            }
            Some(old) => {
                if values.subset(vals, old) {
                    false
                } else {
                    let new = values.union(old, vals);
                    env.insert(name, new);
                    true
                }
            }
        }
    }

    /// Join `vals` into attribute `name` of class `cls`, setting `changed` if it grew.
    ///
    /// ```text
    /// must  the class body binds `name` on every path through it, or a decorator always
    ///       sets it, so it hides the attribute of the same name on the bases
    /// ```
    pub fn add_class_attr(&mut self, cls: ClassId, name: Name, vals: Vals, must: bool) {
        let env = self.class_attrs.entry(cls);
        let mut grown = State::join_into(&mut self.values, env, name, vals);
        if must && self.class_must.entry(cls).insert(name) {
            grown = true;
        }
        if grown {
            self.grew(DepKey::Class(cls));
        }
    }

    /// Join `vals` into attribute `name` of instance token `inst`, setting `changed` if it grew.
    pub fn add_inst_attr(&mut self, inst: TokId, name: Name, vals: Vals) {
        let env = self.inst_attrs.entry(inst);
        if State::join_into(&mut self.values, env, name, vals) {
            self.grew(DepKey::Inst(inst));
        }
    }

    /// Join `env`, default values by parameter name, into those of closure token `tok`.
    ///
    /// A def or lambda records the values its default expressions had when it ran; calls that
    /// leave the parameter open bind them (`Interp::bind_args`). Closures whose parent was
    /// widened away share one token, so their defaults are joined.
    pub fn add_defaults(&mut self, tok: TokId, env: &Env) {
        let own = self.defaults.entry(tok);
        let mut grown = false;
        for (&name, &vals) in env {
            grown |= State::join_into(&mut self.values, own, name, vals);
        }
        if grown {
            self.grew(DepKey::Defaults(tok));
        }
    }

    /// Return what has been stored into attribute `name` of instance token `inst` itself.
    pub fn inst_attr(&mut self, inst: TokId, name: Name) -> Vals {
        self.read(DepKey::Inst(inst));
        self.inst_attrs.get(inst).and_then(|e| e.get(&name)).copied().unwrap_or(EMPTY)
    }

    /// Join `vals` into what is stored in container token `b`, setting `changed` if it grew.
    pub fn add_heap(&mut self, b: TokId, vals: Vals) {
        let old = self.heap.get(b).copied().unwrap_or(EMPTY);
        if !self.values.subset(vals, old) {
            let new = self.values.union(old, vals);
            self.heap.insert(b, new);
            self.deref_cache.clear();
            self.grew(DepKey::Heap(b));
        }
    }

    /// Join `vals` into the writes to variable `name` of `func` made from other scopes.
    ///
    /// These are `global` and `nonlocal` writes, and attribute writes to a module object,
    /// which `func`, a module body, then holds as a global.
    pub fn add_extern(&mut self, func: FuncId, name: Name, vals: Vals) {
        let env = self.extern_.entry(func); // created even when nothing grows, as in Python
        let old = env.get(&name).copied().unwrap_or(EMPTY);
        if !self.values.subset(vals, old) {
            let new = self.values.union(old, vals);
            env.insert(name, new);
            self.grew(DepKey::Extern(func));
        }
    }

    /// Join `vals` into the side-effect writes of `node` to `(func, name)`.
    ///
    /// Records `global`, `nonlocal` and module-attribute writes performed directly by `node`
    /// or transitively by its callees, so callers in flow mode can apply them at call sites.
    pub fn add_write(&mut self, node: NodeId, func: FuncId, name: Name, vals: Vals) {
        if vals == EMPTY {
            return;
        }
        let old = self.writes.get(node).and_then(|w| w.get(&func)).and_then(|e| e.get(&name)).copied().unwrap_or(EMPTY);
        if !self.values.subset(vals, old) {
            let new = self.values.union(old, vals);
            self.writes.entry(node).entry(func).or_default().insert(name, new);
            self.grew(DepKey::Writes(node));
        }
    }

    /// Return `vals` plus everything stored into the containers it holds, transitively.
    ///
    /// Containers found among the stored values are read too, so a list of lists yields the
    /// elements of both. An instance of a container subclass adds the boxes it stands for
    /// (`backing_boxes`) and their contents. Internal widening boxes (`is_widen_kind`) are
    /// expanded and stripped from the result so they do not leak into user values or
    /// contexts. Results are memoised until the heap or the hierarchy next grows.
    pub fn deref(&mut self, vals: Vals) -> Vals {
        if vals == EMPTY {
            return EMPTY;
        }
        if let Some((out, read, hier)) = self.deref_cache.get(&vals).cloned() {
            if hier {
                self.read(DepKey::Hierarchy);
            }
            for &b in read.iter() {
                self.read(DepKey::Heap(b));
            }
            return out;
        }
        let mut todo: Vec<TokId> = Vec::new();
        let mut has_widen = false;
        for &t in self.values.slice(vals) {
            if let Token::Box { kind, .. } = *self.values.get(t) {
                todo.push(t);
                if is_widen_kind(&kind) {
                    has_widen = true;
                }
            }
        }
        let mut backing: Vec<TokId> = Vec::new();
        let mut hier = false;
        if !self.builtin_bases.is_empty() || self.deps.is_some() {
            hier = self.values.slice(vals).iter().any(|&t| matches!(self.values.get(t), Token::Instance { .. }));
            if hier {
                backing = self.backing_boxes(vals);
                todo.extend_from_slice(&backing);
            }
        }
        if todo.is_empty() || (self.heap.is_empty() && self.deps.is_none() && !has_widen && backing.is_empty()) {
            return vals;
        }
        let mut seen: Vec<TokId> = Vec::new();
        let mut out = if has_widen {
            self.values.filter(vals, |v, t| !matches!(v.get(t), Token::Box { kind, .. } if is_widen_kind(kind)))
        } else {
            vals
        };
        if !backing.is_empty() {
            let extra = self.values.of(backing);
            out = self.values.union(out, extra);
        }
        while let Some(b) = todo.pop() {
            if seen.contains(&b) {
                continue;
            }
            seen.push(b);
            let Some(&stored) = self.heap.get(b) else {
                continue;
            };
            let mut stored_has_widen = false;
            for &t in self.values.slice(stored) {
                if let Token::Box { kind, .. } = *self.values.get(t) {
                    if !seen.contains(&t) {
                        todo.push(t);
                    }
                    if is_widen_kind(&kind) {
                        stored_has_widen = true;
                    }
                }
            }
            let add = if stored_has_widen {
                self.values.filter(stored, |v, t| !matches!(v.get(t), Token::Box { kind, .. } if is_widen_kind(kind)))
            } else {
                stored
            };
            out = self.values.union(out, add);
        }
        for &b in &seen {
            self.read(DepKey::Heap(b));
        }
        if !hier && self.deps.is_none() && self.builtin_bases.is_empty() {
            // keep the cache sound if the worklist solver runs later on this state
            hier = self.values.slice(vals).iter().any(|&t| matches!(self.values.get(t), Token::Instance { .. }));
        }
        self.deref_cache.insert(vals, (out, Arc::from(seen), hier));
        out
    }

    /// Return the keys stored into the dicts in `vals`, as iterating them yields.
    ///
    /// The dicts are its dict boxes and those its instances of dict subclasses stand for
    /// (`backing_boxes`). Their contents are not looked into: a dict held by a list is an
    /// element of the list, and iterating the list yields the dict itself. Each keys box looked
    /// at is recorded as read.
    pub fn dict_keys(&mut self, vals: Vals) -> Vals {
        let mut out = EMPTY;
        let subclasses = !self.builtin_bases.is_empty() || self.deps.is_some();
        let dict = name!("dict");
        for i in 0..self.values.slice(vals).len() {
            let t = self.values.slice(vals)[i];
            let alloc = match *self.values.get(t) {
                Token::Box { kind, alloc } if kind == dict => alloc,
                Token::Instance { cls, alloc: Some(alloc) } if subclasses => {
                    if !self.container_kinds(cls).contains(&dict) {
                        continue;
                    }
                    alloc // keys_box of its backing dict box
                }
                _ => continue,
            };
            let kb = self.values.tok(keys_box(alloc));
            self.read(DepKey::Heap(kb));
            if let Some(&keys) = self.heap.get(kb) {
                out = self.values.union(out, keys);
            }
        }
        out
    }

    /// Return what iterating `vals` may yield: `deref(vals)` and its dicts' keys, dereferenced.
    ///
    /// A collapsed container stands for its elements, but a dict's elements are its keys,
    /// which only this adds (`dict_keys`).
    pub fn elements(&mut self, vals: Vals) -> Vals {
        let out = self.deref(vals);
        let keys = self.dict_keys(vals);
        if keys == EMPTY {
            return out;
        }
        let keys = self.deref(keys);
        self.values.union(out, keys)
    }

    /// Join `keys` into the keys of every dict `Box` in `recv` (`keys_box`).
    ///
    /// A defaultdict's hook (`stubs::defaultdict_hook`) is left out of `keys`. It stands only
    /// for a defaultdict, which is unhashable, and the collapse puts it in values such as
    /// `sorted(d)`, whose elements would then yield it and call its factory. Unlike `add_heap`,
    /// this keeps the `deref` cache, which never reads a keys box.
    pub fn add_dict_keys(&mut self, recv: Vals, keys: Vals) {
        let hook = defaultdict_hook();
        let is_hook = |t: &Token| matches!(t, Token::Builtin { name, .. } if *name == hook);
        let mut keys = keys;
        if self.values.slice(keys).iter().any(|&t| is_hook(self.values.get(t))) {
            let kept: Vec<TokId> =
                self.values.slice(keys).iter().copied().filter(|&t| !is_hook(self.values.get(t))).collect();
            keys = self.values.of(kept);
        }
        if keys == EMPTY {
            return;
        }
        let dict = name!("dict");
        for i in 0..self.values.slice(recv).len() {
            let t = self.values.slice(recv)[i];
            if let Token::Box { kind, alloc } = *self.values.get(t)
                && kind == dict
            {
                let kb = self.values.tok(keys_box(alloc));
                let old = self.heap.get(kb).copied().unwrap_or(EMPTY);
                if !self.values.subset(keys, old) {
                    let new = self.values.union(old, keys);
                    self.heap.insert(kb, new);
                    self.grew(DepKey::Heap(kb));
                }
            }
        }
    }

    /// Return the container boxes that the instances in `vals` stand for.
    ///
    /// An instance of a class with builtin container bases (`container_kinds`) stands for one
    /// `Box` of each kind, allocated where the instance was; one with no known allocation site
    /// stands for none. Reads the hierarchy.
    pub fn backing_boxes(&mut self, vals: Vals) -> Vec<TokId> {
        self.read(DepKey::Hierarchy);
        let mut out = Vec::new();
        if self.builtin_bases.is_empty() {
            return out;
        }
        for i in 0..self.values.slice(vals).len() {
            let t = self.values.slice(vals)[i];
            if let Token::Instance { cls, alloc: Some(alloc) } = *self.values.get(t) {
                for &kind in self.container_kinds(cls).iter() {
                    out.push(self.values.tok(Token::Box { kind, alloc }));
                }
            }
        }
        out
    }

    /// Join the alternatives of each base slot of `cls` into those known, and clear the MRO cache.
    ///
    /// ```text
    /// slots  per base expression, in order, the classes it may evaluate to; None stands for a
    ///        value that is no user class (`object`, say), so the slot may add no base
    /// ```
    pub fn add_bases(&mut self, cls: ClassId, slots: &[Slot]) {
        let old = self.bases.get(cls).cloned().unwrap_or_default();
        let mut merged = old.clone();
        if merged.len() < slots.len() {
            merged.resize(slots.len(), Vec::new());
        }
        for (alts, slot) in merged.iter_mut().zip(slots) {
            for &b in slot {
                if b != Some(cls) && !alts.contains(&b) {
                    alts.push(b);
                }
            }
        }
        if merged != old {
            self.bases.insert(cls, merged);
            self.mro_cache.clear();
            self.kinds_cache.clear();
            if !self.builtin_bases.is_empty() {
                self.deref_cache.clear();
            }
            self.grew(DepKey::Hierarchy);
        }
    }

    /// Record that `cls` has builtin container bases, by the `Box` kinds their instances hold.
    ///
    /// Clears the caches that depend on the hierarchy, since instances of `cls` and of its
    /// subclasses now stand for containers (`backing_boxes`).
    pub fn add_builtin_bases(&mut self, cls: ClassId, kinds: &[Name]) {
        let own = self.builtin_bases.entry(cls);
        let mut grown = false;
        for &k in kinds {
            grown |= own.insert(k);
        }
        if grown {
            self.kinds_cache.clear();
            self.deref_cache.clear();
            self.grew(DepKey::Hierarchy);
        }
    }

    /// Return the `Box` kinds of the builtin containers that `cls` may inherit from.
    ///
    /// These are the `builtin_bases` of every class that may be in its MRO; usually there are
    /// none. Reads the hierarchy, and is cached until it grows.
    pub fn container_kinds(&mut self, cls: ClassId) -> Arc<[Name]> {
        self.read(DepKey::Hierarchy);
        if let Some(k) = self.kinds_cache.get(&cls) {
            return k.clone();
        }
        let mut found: Vec<Name> = Vec::new();
        if !self.builtin_bases.is_empty() {
            let merged = self.mro(cls);
            for &c in merged.iter() {
                for &k in self.builtin_bases.get(c).into_iter().flatten() {
                    if !found.contains(&k) {
                        found.push(k);
                    }
                }
            }
        }
        let k: Arc<[Name]> = Arc::from(found);
        self.kinds_cache.insert(cls, k.clone());
        k
    }

    /// Record `meta` as a metaclass of `cls`; a class is never its own metaclass.
    pub fn add_metaclass(&mut self, cls: ClassId, meta: ClassId) {
        if meta == cls {
            return;
        }
        if self.metaclasses.entry(cls).insert(meta) {
            self.grew(DepKey::Hierarchy);
        }
    }

    /// Return the metaclasses of `cls`: in each MRO, those of the first class that has any.
    pub fn get_metaclasses(&mut self, cls: ClassId) -> Vec<ClassId> {
        let m = self.mro_info(cls);
        let mut out: Vec<ClassId> = Vec::new();
        for order in &m.orders {
            for &c in order.iter() {
                if let Some(ms) = self.metaclasses.get(c)
                    && !ms.is_empty()
                {
                    for &x in ms {
                        if !out.contains(&x) {
                            out.push(x);
                        }
                    }
                    if m.exact {
                        break;
                    }
                }
            }
        }
        out
    }

    /// Return the MROs of `cls` from the bases known so far (cached until the bases grow).
    fn mro_info(&mut self, cls: ClassId) -> Arc<Mro> {
        self.cache_mro(cls);
        self.mro_cache[&cls].clone()
    }

    /// Record that the hierarchy is read, and compute and cache the MROs of `cls` if needed.
    #[inline]
    fn cache_mro(&mut self, cls: ClassId) {
        self.read(DepKey::Hierarchy);
        if !self.mro_cache.contains_key(&cls) {
            let m = Arc::new(compute_mro(cls, &self.bases));
            self.mro_cache.insert(cls, m);
        }
    }

    /// Return every class that may be in the MRO of `cls`, `cls` first, each once.
    ///
    /// This is the C3 linearisation, unless a base expression may be one of several classes:
    /// then it merges the MROs of `mros`. It suits membership tests.
    pub fn mro(&mut self, cls: ClassId) -> Arc<[ClassId]> {
        self.cache_mro(cls);
        self.mro_cache[&cls].merged.clone()
    }

    /// Return false if `cls` would have more than `mro::MAX_ORDERS` MROs.
    ///
    /// `mros` then gives the merged order, in which a class does not hide the classes after it.
    pub fn mro_exact(&mut self, cls: ClassId) -> bool {
        self.mro_info(cls).exact
    }

    /// Return the C3 MROs that `cls` may have, one per choice among alternative bases.
    ///
    /// An ordinary class has one. When there would be more than `mro::MAX_ORDERS`, this is the
    /// merged order of `mro`.
    pub fn mros(&mut self, cls: ClassId) -> Vec<Arc<[ClassId]>> {
        self.mro_info(cls).orders.clone()
    }

    /// Return the values that attribute `name` of class `cls` may have, or `EMPTY`.
    ///
    /// Along each MRO, the classes that define `name` are joined up to the first that binds
    /// it on every path through its body (`ClassInfo::must_attrs`), which hides the others.
    /// The results of all MROs are joined. Each class looked at is recorded as read.
    ///
    /// ```text
    /// after  search each MRO after this class, as `super()` does; an MRO without it gives
    ///        `EMPTY`
    /// ```
    pub fn lookup_class_attr(&mut self, cls: ClassId, name: Name, after: Option<ClassId>) -> Vals {
        self.cache_mro(cls);
        if after.is_none()
            && let Some(order) = self.mro_cache[&cls].single()
        {
            // the common case, without cloning the cached orders
            let mut out: Option<Vals> = None;
            let mut end = order.len();
            for (i, &c) in order.iter().enumerate() {
                if let Some(&v) = self.class_attrs.get(c).and_then(|attrs| attrs.get(&name)) {
                    out = Some(match out {
                        None => v,
                        Some(o) => self.values.union(o, v),
                    });
                    if self.class_must.get(c).is_some_and(|m| m.contains(&name)) {
                        end = i + 1;
                        break;
                    }
                }
            }
            if self.deps.is_some() {
                let looked: Vec<ClassId> = order[..end].to_vec();
                for c in looked {
                    self.read(DepKey::Class(c));
                }
            }
            return out.unwrap_or(EMPTY);
        }
        let m = self.mro_cache[&cls].clone();
        let mut out = EMPTY;
        for order in &m.orders {
            let found = match after {
                None => self.lookup_in(order, name, m.exact),
                Some(a) => {
                    let Some(i) = order.iter().position(|&c| c == a) else { continue };
                    if m.exact {
                        self.lookup_in(&order[i + 1..], name, true)
                    } else {
                        // in the merged order, any other class but `cls` may come after it
                        let rest: Vec<ClassId> = order.iter().copied().filter(|&c| c != a && c != cls).collect();
                        self.lookup_in(&rest, name, false)
                    }
                }
            };
            out = self.values.union(out, found);
        }
        out
    }

    /// Return the values of `name` on the classes of `order`, up to one that surely binds it.
    ///
    /// ```text
    /// hide  stop at a class that binds `name` on every path; false joins every class
    /// ```
    fn lookup_in(&mut self, order: &[ClassId], name: Name, hide: bool) -> Vals {
        let mut out: Option<Vals> = None;
        let mut end = order.len();
        for (i, &c) in order.iter().enumerate() {
            if let Some(&v) = self.class_attrs.get(c).and_then(|attrs| attrs.get(&name)) {
                out = Some(match out {
                    None => v,
                    Some(o) => self.values.union(o, v),
                });
                if hide && self.class_must.get(c).is_some_and(|m| m.contains(&name)) {
                    end = i + 1;
                    break;
                }
            }
        }
        if self.deps.is_some() {
            // the result depends on every class looked at
            for &c in &order[..end] {
                self.read(DepKey::Class(c));
            }
        }
        out.unwrap_or(EMPTY)
    }

    /// Return True if every lookup of `name` on `cls` finds it on a class.
    ///
    /// That is the case when each MRO has a class that binds `name` on every path through its
    /// body. Every class looked at, up to that one, is recorded as read.
    pub fn surely_has_class_attr(&mut self, cls: ClassId, name: Name) -> bool {
        self.cache_mro(cls);
        if let Some(order) = self.mro_cache[&cls].single() {
            let pos = order.iter().position(|&c| self.class_must.get(c).is_some_and(|s| s.contains(&name)));
            if self.deps.is_some() {
                let looked: Vec<ClassId> = order[..pos.map_or(order.len(), |i| i + 1)].to_vec();
                for c in looked {
                    self.read(DepKey::Class(c));
                }
            }
            return pos.is_some();
        }
        let m = self.mro_cache[&cls].clone();
        let own: [Arc<[ClassId]>; 1];
        let orders: &[Arc<[ClassId]>] = if m.exact {
            &m.orders
        } else {
            own = [Arc::from([cls])];
            &own
        };
        let mut looked: Vec<ClassId> = Vec::new();
        let mut sure = true;
        for order in orders {
            let pos = order.iter().position(|&c| self.class_must.get(c).is_some_and(|s| s.contains(&name)));
            if self.deps.is_some() {
                looked.extend_from_slice(&order[..pos.map_or(order.len(), |i| i + 1)]);
            }
            if pos.is_none() {
                sure = false;
                break;
            }
        }
        for c in looked {
            self.read(DepKey::Class(c));
        }
        sure
    }

    /// Return True if class `cls` itself binds attribute `name` on every path through its body.
    pub fn surely_has_own_class_attr(&mut self, cls: ClassId, name: Name) -> bool {
        self.read(DepKey::Class(cls));
        self.class_must.get(cls).is_some_and(|s| s.contains(&name))
    }

    // ------------------------------------------------------------ nodes

    /// Return the node `(func, ctx)` for these parts, interned.
    pub fn node_of(&mut self, func: FuncId, params: &[(Name, Vals)], parent: Option<NodeId>, merged: bool) -> NodeId {
        let ctx = self.values.ctx(params, parent, merged);
        self.values.node(func, ctx)
    }

    /// Add `node` to the nodes to analyse, if it is new, and set `changed`.
    ///
    /// A new node is `fresh` until its first analysis. While the worklist solver runs, it is
    /// also queued.
    pub fn register(&mut self, node: NodeId) {
        let func = self.values.node_func(node);
        let group = self.by_func.entry(func);
        if !group.contains(&node) {
            group.push(node);
            self.order.push(node);
            self.fresh.insert(node);
            self.grew(DepKey::Contexts(func));
            if let Some(d) = self.deps.as_deref_mut() {
                d.registered.push(node);
            }
        }
    }

    /// Return the node entered by calling `func` with entry state `params` and closure `parent`.
    ///
    /// A new context is registered while `func` has fewer than `max_ctx` of them. After that,
    /// every new context is widened: the call goes to the single `func[*]` node, whose context is
    /// merged, and `params` are joined into its entry state in `entry`.
    pub fn resolve(&mut self, func: FuncId, params: &[(Name, Vals)], parent: Option<NodeId>) -> NodeId {
        let node = self.node_of(func, params, parent, false);
        let group_len = match self.by_func.get(func) {
            Some(g) if g.contains(&node) => return node,
            Some(g) => g.len(),
            None => 0,
        };
        if group_len < self.max_ctx {
            self.register(node);
            return node;
        }
        let merged = self.node_of(func, &[], None, true); // too many contexts: widen
        self.register(merged);
        let mut new = self.entry.get(merged).cloned().unwrap_or_default();
        let mut grew = false;
        for &(name, toks) in params {
            grew |= State::join_into(&mut self.values, &mut new, name, toks);
        }
        if grew {
            self.entry.insert(merged, new);
            self.grew(DepKey::Entry(merged));
        }
        merged
    }

    /// Return the union of local `name`'s summary over every context of `func`.
    pub fn union_env(&mut self, func: FuncId, name: Name) -> Vals {
        self.read(DepKey::Contexts(func));
        self.read(DepKey::FuncEnv(func));
        let Some(group) = self.by_func.get(func) else {
            return EMPTY;
        };
        let vs: Vec<Vals> =
            group.iter().filter_map(|n| self.envs.get(*n).and_then(|e| e.get(&name)).copied()).collect();
        self.values.union_all(vs)
    }

    /// Return the context data of node `n`.
    pub fn ctx_of(&self, n: NodeId) -> &CtxData {
        self.values.node_ctx(n)
    }
}

/// Return the pointwise union of environments, the join where control-flow paths meet.
pub fn join_envs<'e>(values: &mut Values, envs: impl IntoIterator<Item = &'e Env>) -> Env {
    let mut out = Env::default();
    for env in envs {
        for (&k, &v) in env {
            State::join_into(values, &mut out, k, v);
        }
    }
    out
}

/// Return the closure token for `func` defined while `node` was running.
///
/// The parent is dropped (set to None) when `node` is None, or when the closure would nest
/// contexts deeper than `MAX_DEPTH`; its free variables are then read from every context of
/// the enclosing function.
pub fn mk_closure(values: &mut Values, func: FuncId, node: Option<NodeId>) -> TokId {
    let Some(node) = node else {
        return values.closure(func, None, 0);
    };
    let params = values.node_ctx(node).params.clone();
    let depth =
        1 + params.iter().flat_map(|&(_, ts)| values.slice(ts).iter().map(|&t| values.depth(t))).max().unwrap_or(0);
    if depth > MAX_DEPTH {
        return values.closure(func, None, 0);
    }
    values.closure(func, Some(node), depth)
}
