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

use super::boxgraph::BoxGraph;
pub use super::deps::{DepKey, Deps};
use super::dispatch::DispatchCache;
use super::mro::{Mro, Slot, compute_mro};
use super::staging::{EnvAcc, FlatAcc, LocalEnv, PROMOTE_AT, WritesAcc};
use super::trace::SolveTrace;
use crate::frontend::NameSet;
use crate::model::{
    ClassId, CtxData, EMPTY, Edge, FuncId, NodeId, Site, TokId, Token, ValBuilder, Vals, Values, is_widen_kind,
    keys_box,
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
    #[inline]
    pub fn is_empty(&self) -> bool {
        self.slots.is_empty()
    }
}

/// One memoised `State::deref` result and the exact heap boxes and hierarchy classes it read.
#[derive(Clone, Debug)]
struct DerefEntry {
    /// the expanded tokens
    res: Vals,
    /// every heap box transitively consulted
    boxes: Box<[TokId]>,
    /// true if the input held any `Instance` with an allocation site
    has_inst: bool,
    /// every class in the MRO of those instances when `builtin_bases` was non-empty
    hier_classes: Box<[ClassId]>,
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
    /// memoised `deref` results with targeted invalidation indices
    deref_cache: FxHashMap<Vals, DerefEntry>,
    /// reverse index from heap box to `deref_cache` keys that read it
    deref_by_box: FxHashMap<TokId, Vec<Vals>>,
    /// reverse index from hierarchy class to `deref_cache` keys whose instance MROs included it
    deref_by_hier: FxHashMap<ClassId, Vec<Vals>>,
    /// `deref_cache` keys with allocated instances cached while `builtin_bases` was empty
    deref_has_inst: FxHashSet<Vals>,
    /// incremental box-inclusion graph with online cycle collapse for `deref`
    box_graph: BoxGraph,
    /// boxes whose direct `heap` contents were inspected by `e_binop`
    direct_heap_boxes: FxHashSet<TokId>,
    /// cached widened `func[*]` node per widened function
    merged_node: Table<FuncId, NodeId>,
    /// deferred mutable staging for widened `entry` slots
    entry_acc: EnvAcc<NodeId>,
    /// deferred mutable staging for `envs`
    envs_acc: EnvAcc<NodeId>,
    /// deferred mutable staging for `ret`
    ret_acc: FlatAcc<NodeId>,
    /// deferred mutable staging for `defaults`
    defaults_acc: EnvAcc<TokId>,
    /// deferred mutable staging for `class_attrs`
    class_acc: EnvAcc<ClassId>,
    /// deferred mutable staging for `inst_attrs`
    inst_acc: EnvAcc<TokId>,
    /// deferred mutable staging for `heap`
    heap_acc: FlatAcc<TokId>,
    /// deferred mutable staging for `extern_`
    extern_acc: EnvAcc<FuncId>,
    /// deferred mutable staging for `writes`
    writes_acc: WritesAcc,
    /// set by any write that grew something
    pub changed: bool,
    /// dependency tracking, while the worklist solver runs
    pub deps: Option<Box<Deps>>,
    /// semi-naive call-dispatch cache, while a solver runs; not copied, saved or compared
    pub dispatch: Option<Box<DispatchCache>>,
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
            deref_by_box: FxHashMap::default(),
            deref_by_hier: FxHashMap::default(),
            deref_has_inst: FxHashSet::default(),
            box_graph: BoxGraph::new(),
            direct_heap_boxes: FxHashSet::default(),
            merged_node: Table::default(),
            entry_acc: EnvAcc::new(0), // widened entries grow across many calls
            envs_acc: EnvAcc::new(PROMOTE_AT),
            ret_acc: FlatAcc::new(PROMOTE_AT),
            defaults_acc: EnvAcc::new(PROMOTE_AT),
            class_acc: EnvAcc::new(PROMOTE_AT),
            inst_acc: EnvAcc::new(PROMOTE_AT),
            heap_acc: FlatAcc::new(PROMOTE_AT),
            extern_acc: EnvAcc::new(PROMOTE_AT),
            writes_acc: WritesAcc::new(PROMOTE_AT),
            changed: false,
            deps: None,
            dispatch: None,
            trace: None,
        }
    }

    /// Return True if any staged table holds un-materialized updates.
    pub fn has_dirty(&self) -> bool {
        self.entry_acc.is_dirty()
            || self.envs_acc.is_dirty()
            || self.ret_acc.is_dirty()
            || self.defaults_acc.is_dirty()
            || self.class_acc.is_dirty()
            || self.inst_acc.is_dirty()
            || self.heap_acc.is_dirty()
            || self.extern_acc.is_dirty()
            || self.writes_acc.is_dirty()
    }

    /// Materialise every staged mutable set back into the public `State` tables.
    ///
    /// ```text
    /// clear  when True, also drop the staging sets after flushing to release memory
    /// ```
    pub fn flush(&mut self, clear: bool) {
        self.entry_acc.flush_all(&mut self.entry, &mut self.values, clear);
        self.envs_acc.flush_all(&mut self.envs, &mut self.values, clear);
        self.ret_acc.flush_all(&mut self.ret, &mut self.values, clear);
        self.defaults_acc.flush_all(&mut self.defaults, &mut self.values, clear);
        self.class_acc.flush_all(&mut self.class_attrs, &mut self.values, clear);
        self.inst_acc.flush_all(&mut self.inst_attrs, &mut self.values, clear);
        self.heap_acc.flush_all(&mut self.heap, &mut self.values, clear);
        self.extern_acc.flush_all(&mut self.extern_, &mut self.values, clear);
        self.writes_acc.flush_all(&mut self.writes, &mut self.values, clear);
    }

    /// Return an independent copy that also starts with no pending decorator sites and no trace.
    pub fn copy(&self) -> State {
        let mut s = self.clone();
        s.flush(true);
        s.pending_decos.clear();
        s.trace = None;
        s.dispatch = None;
        s
    }

    // ------------------------------------------------------------ dependencies

    /// Record that the node being analysed reads `key` (only while the worklist solver runs).
    #[inline]
    pub fn read(&mut self, key: DepKey) {
        if let Some(d) = self.deps.as_deref_mut() {
            d.read(key);
        }
    }

    /// Record that `key` grew: set `changed`, and mark its current readers stale.
    #[inline]
    pub fn grew(&mut self, key: DepKey) {
        self.changed = true;
        if let Some(d) = self.deps.as_deref_mut() {
            d.mark_grew(key);
        }
        if let Some(t) = self.trace.as_deref_mut() {
            t.grew(key);
        }
    }

    /// Invalidate only the `deref_cache` entries that depended on heap box `b`.
    fn evict_deref_box(&mut self, b: TokId) {
        if let Some(affected) = self.deref_by_box.remove(&b) {
            let cache = &mut self.deref_cache;
            let mut deps = self.deps.as_deref_mut();
            for v in affected {
                cache.remove(&v);
                if let Some(d) = deps.as_deref_mut() {
                    d.clear_deref_seen(v);
                }
            }
        }
    }

    /// Invalidate only the `deref_cache` entries whose instance MROs included `cls`.
    fn evict_deref_hier(&mut self, cls: ClassId) {
        if let Some(affected) = self.deref_by_hier.remove(&cls) {
            let cache = &mut self.deref_cache;
            let mut deps = self.deps.as_deref_mut();
            for v in affected {
                cache.remove(&v);
                if let Some(d) = deps.as_deref_mut() {
                    d.clear_deref_seen(v);
                }
            }
        }
    }

    /// Invalidate `deref_cache` entries with instances cached while `builtin_bases` was empty.
    fn evict_deref_has_inst(&mut self) {
        if !self.deref_has_inst.is_empty() {
            let cache = &mut self.deref_cache;
            let mut deps = self.deps.as_deref_mut();
            for v in self.deref_has_inst.drain() {
                cache.remove(&v);
                if let Some(d) = deps.as_deref_mut() {
                    d.clear_deref_seen(v);
                }
            }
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
                if vals == old || vals == EMPTY {
                    return false;
                }
                let new = values.union(old, vals);
                if new == old {
                    false
                } else {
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
        let is_new = !self.class_attrs.get(cls).is_some_and(|e| e.contains_key(&name));
        let mut grown = self.class_acc.join(&mut self.class_attrs, &mut self.values, cls, name, vals, true);
        if must && self.class_must.entry(cls).insert(name) {
            grown = true;
        }
        if grown {
            if let Some(dc) = self.dispatch.as_deref_mut() {
                if name == name!("__call__") {
                    dc.invalidate_call(cls);
                } else if name == name!("__init__") || name == name!("__new__") {
                    dc.invalidate_init(cls);
                }
            }
            self.grew(DepKey::ClassAttr(cls, name));
            if is_new {
                self.grew(DepKey::Class(cls));
            }
        }
    }

    /// Join `vals` into attribute `name` of instance token `inst`, setting `changed` if it grew.
    pub fn add_inst_attr(&mut self, inst: TokId, name: Name, vals: Vals) {
        let is_new = !self.inst_attrs.get(inst).is_some_and(|e| e.contains_key(&name));
        if self.inst_acc.join(&mut self.inst_attrs, &mut self.values, inst, name, vals, true) {
            self.grew(DepKey::InstAttr(inst, name));
            if is_new {
                self.grew(DepKey::Inst(inst));
            }
        }
    }

    /// Join `env`, default values by parameter name, into those of closure token `tok`.
    ///
    /// A def or lambda records the values its default expressions had when it ran; calls that
    /// leave the parameter open bind them (`Interp::bind_args`). Closures whose parent was
    /// widened away share one token, so their defaults are joined.
    pub fn add_defaults(&mut self, tok: TokId, env: &Env) {
        self.defaults.entry(tok);
        let mut grown = false;
        for (&name, &vals) in env {
            grown |= self.defaults_acc.join(&mut self.defaults, &mut self.values, tok, name, vals, false);
        }
        if grown {
            if let Some(dc) = self.dispatch.as_deref_mut() {
                dc.on_defaults_grew();
            }
            self.grew(DepKey::Defaults(tok));
        }
    }

    /// Materialise and return the default values of closure token `tok`.
    pub fn defaults_of(&mut self, tok: TokId) -> Option<&Env> {
        self.defaults_acc.flush_key(&mut self.defaults, &mut self.values, tok);
        self.defaults.get(tok)
    }

    /// Return what has been stored into attribute `name` of instance token `inst` itself.
    pub fn inst_attr(&mut self, inst: TokId, name: Name) -> Vals {
        self.read(DepKey::InstAttr(inst, name));
        self.inst_acc.flush_name(&mut self.inst_attrs, &mut self.values, inst, name);
        self.inst_attrs.get(inst).and_then(|e| e.get(&name)).copied().unwrap_or(EMPTY)
    }

    /// Rebuild the incremental box-inclusion graph from `self.heap` and clear `deref` caches.
    ///
    /// Called after deserialising `State::heap` directly (e.g. `persist::state_from_json`).
    pub fn rebuild_box_graph(&mut self) {
        self.heap_acc.flush_all(&mut self.heap, &mut self.values, false);
        self.box_graph.rebuild(&self.heap, &self.values);
        self.deref_cache.clear();
        self.deref_by_box.clear();
        self.deref_by_hier.clear();
        self.deref_has_inst.clear();
    }

    /// Join `vals` into what is stored in container token `b`, updating the box-inclusion graph.
    pub fn add_heap(&mut self, b: TokId, vals: Vals) {
        let mut diff: Vec<TokId> = Vec::new();
        if !self.heap_acc.join_diff(&mut self.heap, &mut self.values, b, vals, &mut diff) {
            return;
        }
        let upd = self.box_graph.add_tokens(b, &diff, &self.values);
        if !upd.merges.is_empty() {
            for (old, rep) in upd.merges {
                if upd.grown_merged.contains(&old) {
                    self.evict_deref_box(old);
                    self.grew(DepKey::Heap(old));
                } else if let Some(aff) = self.deref_by_box.remove(&old) {
                    let dst = self.deref_by_box.entry(rep).or_default();
                    for v in aff {
                        if self.deref_cache.contains_key(&v) && dst.last() != Some(&v) {
                            dst.push(v);
                        }
                    }
                }
                if let Some(d) = self.deps.as_deref_mut() {
                    d.merge_heap(old, rep);
                }
            }
        }
        for &rep in &upd.grown_reps {
            self.evict_deref_box(rep);
            self.grew(DepKey::Heap(rep));
        }
        if !self.direct_heap_boxes.is_empty() && self.direct_heap_boxes.contains(&b) {
            let rep = self.box_graph.find(b);
            if !upd.grown_reps.contains(&rep) {
                self.grew(DepKey::Heap(rep));
            }
        }
    }

    /// Return what is stored in container token `b`, materialising any staged updates.
    #[inline]
    pub fn heap_val(&mut self, b: TokId) -> Vals {
        self.heap_acc.get(&mut self.heap, &mut self.values, b)
    }

    /// Return direct contents of `b` and record a direct-heap dependency for `b`.
    pub fn direct_heap_val(&mut self, b: TokId) -> Vals {
        self.direct_heap_boxes.insert(b);
        let rep = self.box_graph.find(b);
        self.read(DepKey::Heap(rep));
        self.heap_val(b)
    }

    /// Join `vals` into the writes to variable `name` of `func` made from other scopes.
    ///
    /// These are `global` and `nonlocal` writes, and attribute writes to a module object,
    /// which `func`, a module body, then holds as a global.
    pub fn add_extern(&mut self, func: FuncId, name: Name, vals: Vals) {
        self.extern_.entry(func); // created even when nothing grows, as in Python
        if self.extern_acc.join(&mut self.extern_, &mut self.values, func, name, vals, false) {
            self.grew(DepKey::ExternVar(func, name));
            self.grew(DepKey::Extern(func));
        }
    }

    /// Materialise and return the cross-scope writes targeting `func`.
    pub fn extern_of(&mut self, func: FuncId) -> Option<&Env> {
        self.extern_acc.flush_key(&mut self.extern_, &mut self.values, func);
        self.extern_.get(func)
    }

    /// Materialise and return the cross-scope writes targeting `(func, name)`.
    pub fn extern_val(&mut self, func: FuncId, name: Name) -> Vals {
        self.extern_acc.flush_name(&mut self.extern_, &mut self.values, func, name);
        self.extern_.get(func).and_then(|e| e.get(&name)).copied().unwrap_or(EMPTY)
    }

    /// Join `vals` into the side-effect writes of `node` to `(func, name)`.
    ///
    /// Records `global`, `nonlocal` and module-attribute writes performed directly by `node`
    /// or transitively by its callees, so callers in flow mode can apply them at call sites.
    pub fn add_write(&mut self, node: NodeId, func: FuncId, name: Name, vals: Vals) {
        if self.writes_acc.join(&mut self.writes, &mut self.values, node, func, name, vals) {
            if let Some(dc) = self.dispatch.as_deref_mut() {
                dc.on_writes_grew(node);
            }
            self.grew(DepKey::Writes(node));
        }
    }

    /// Materialise and return the side-effect writes recorded for `node`.
    pub fn writes_of(&mut self, node: NodeId) -> Option<&Writes> {
        if self.writes_acc.is_dirty() {
            self.writes_acc.flush_node(&mut self.writes, &mut self.values, node);
        }
        self.writes.get(node)
    }

    /// Materialise and return the widened entry environment of `node`.
    pub fn entry_of(&mut self, node: NodeId) -> Option<&Env> {
        self.entry_acc.flush_key(&mut self.entry, &mut self.values, node);
        self.entry.get(node)
    }

    /// Materialise and return the summary environment of `node`.
    pub fn env_of(&mut self, node: NodeId) -> Option<&Env> {
        self.envs_acc.flush_key(&mut self.envs, &mut self.values, node);
        self.envs.get(node)
    }

    /// Materialise and return local `name` from `node`'s summary.
    pub fn env_val(&mut self, node: NodeId, name: Name) -> Vals {
        self.envs_acc.flush_name(&mut self.envs, &mut self.values, node, name);
        self.envs.get(node).and_then(|e| e.get(&name)).copied().unwrap_or(EMPTY)
    }

    /// Join `vals` into `envs[node][name]`; return True if it grew.
    pub fn join_env_key(&mut self, node: NodeId, name: Name, vals: Vals) -> bool {
        self.envs_acc.join(&mut self.envs, &mut self.values, node, name, vals, false)
    }

    /// Join every binding of `env` into `envs[node]`, reporting growth; return True if any grew.
    pub fn join_env(&mut self, node: NodeId, env: &Env) -> bool {
        let mut grown = false;
        let func = self.values.node_func(node);
        for (&k, &v) in env {
            if self.envs_acc.join(&mut self.envs, &mut self.values, node, k, v, false) {
                grown = true;
                self.grew(DepKey::EnvVar(node, k));
                self.grew(DepKey::FuncEnv(func, k));
            }
        }
        if grown && !self.flow {
            self.grew(DepKey::Env(node));
        }
        grown
    }

    /// Materialise and return the return value of `node`.
    #[inline]
    pub fn ret_of(&mut self, node: NodeId) -> Vals {
        self.ret_acc.get(&mut self.ret, &mut self.values, node)
    }

    /// Join `ret` into `ret[node]`; return True if it grew.
    pub fn join_ret(&mut self, node: NodeId, ret: Vals) -> bool {
        if self.ret_acc.join(&mut self.ret, &mut self.values, node, ret) {
            if let Some(dc) = self.dispatch.as_deref_mut() {
                dc.on_ret_grew(node);
            }
            return true;
        }
        false
    }

    /// Materialise and return the attributes defined on class `cls` itself.
    pub fn class_attr_items(&mut self, cls: ClassId) -> Vec<(Name, Vals)> {
        self.class_acc.flush_key(&mut self.class_attrs, &mut self.values, cls);
        let items: Vec<(Name, Vals)> =
            self.class_attrs.get(cls).map(|e| e.iter().map(|(&n, &v)| (n, v)).collect()).unwrap_or_default();
        if let Some(d) = self.deps.as_deref_mut() {
            d.read(DepKey::Class(cls));
            for &(name, _) in &items {
                d.read(DepKey::ClassAttr(cls, name));
            }
        }
        items
    }

    /// Return `vals` plus everything stored into the containers it holds, transitively.
    ///
    /// Containers found among the stored values are read too, so a list of lists yields the
    /// elements of both. An instance of a container subclass adds the boxes it stands for
    /// (`backing_boxes`) and their contents. Internal widening boxes (`is_widen_kind`) are
    /// expanded and stripped from the result so they do not leak into user values or
    /// contexts. Results are memoised with targeted invalidation by box and by hierarchy class.
    #[allow(clippy::too_many_lines)]
    pub fn deref(&mut self, vals: Vals) -> Vals {
        if vals == EMPTY {
            return EMPTY;
        }
        // Fast-path for singleton non-box, non-allocated-instance values
        {
            let slice = self.values.slice(vals);
            if slice.len() == 1 {
                match self.values.get(slice[0]) {
                    Token::Box { .. } => {}
                    Token::Instance { alloc: Some(_), .. } => {
                        if self.builtin_bases.is_empty() {
                            if let Some(d) = self.deps.as_deref_mut() {
                                d.read_builtin_bases();
                            }
                            return vals;
                        }
                    }
                    _ => return vals,
                }
            }
        }
        if let Some(entry) = self.deref_cache.get(&vals) {
            let out = entry.res;
            if let Some(d) = self.deps.as_deref_mut()
                && (!entry.boxes.is_empty() || entry.has_inst)
                && !d.mark_deref_seen(vals)
            {
                if entry.has_inst {
                    if !entry.hier_classes.is_empty() {
                        for &c in entry.hier_classes.iter() {
                            d.read(DepKey::Hierarchy(c));
                        }
                    } else if self.builtin_bases.is_empty() {
                        d.read_builtin_bases();
                    }
                }
                if self.box_graph.has_collapsed() {
                    for &b in entry.boxes.iter() {
                        d.read(DepKey::Heap(self.box_graph.find_ro(b)));
                    }
                } else {
                    for &b in entry.boxes.iter() {
                        d.read(DepKey::Heap(b));
                    }
                }
            }
            return out;
        }
        let mut todo: Vec<TokId> = Vec::new();
        let mut has_widen = false;
        let mut insts: Vec<(ClassId, crate::model::Alloc)> = Vec::new();
        for &t in self.values.slice(vals) {
            match *self.values.get(t) {
                Token::Box { kind, .. } => {
                    todo.push(t);
                    if is_widen_kind(&kind) {
                        has_widen = true;
                    }
                }
                Token::Instance { cls, alloc: Some(alloc) } => {
                    insts.push((cls, alloc));
                }
                _ => {}
            }
        }
        let has_inst = !insts.is_empty();
        let mut backing: Vec<TokId> = Vec::new();
        let mut hier_classes: Vec<ClassId> = Vec::new();
        if has_inst {
            if !self.builtin_bases.is_empty() {
                for (cls, alloc) in insts {
                    let merged = self.mro(cls);
                    for &c in merged.iter() {
                        if !hier_classes.contains(&c) {
                            hier_classes.push(c);
                        }
                    }
                    for &kind in self.container_kinds(cls).iter() {
                        backing.push(self.values.tok(Token::Box { kind, alloc }));
                    }
                }
                todo.extend_from_slice(&backing);
            } else if let Some(d) = self.deps.as_deref_mut() {
                d.read_builtin_bases();
            }
        }
        let hier_box: Box<[ClassId]> = hier_classes.into_boxed_slice();
        if todo.is_empty() {
            if has_inst {
                if let Some(d) = self.deps.as_deref_mut() {
                    d.mark_deref_seen(vals);
                }
                if !hier_box.is_empty() {
                    for &c in hier_box.iter() {
                        let v = self.deref_by_hier.entry(c).or_default();
                        if v.last() != Some(&vals) {
                            v.push(vals);
                        }
                    }
                } else {
                    self.deref_has_inst.insert(vals);
                }
            }
            self.deref_cache.insert(
                vals,
                DerefEntry { res: vals, boxes: Box::default(), has_inst, hier_classes: hier_box },
            );
            return vals;
        }
        let mut reps: Vec<TokId> = Vec::with_capacity(todo.len());
        let out = if todo.len() == 1 {
            let b0 = todo[0];
            let r = self.box_graph.find(b0);
            reps.push(r);
            let pts_vals = self.box_graph.frozen_of(r, &mut self.values);
            if pts_vals == EMPTY {
                if !has_widen && backing.is_empty() {
                    vals
                } else {
                    let mut acc = ValBuilder::new();
                    let base = if has_widen {
                        self.values.filter(vals, |v, t| {
                            !matches!(v.get(t), Token::Box { kind, .. } if is_widen_kind(kind))
                        })
                    } else {
                        vals
                    };
                    acc.push(base);
                    if !backing.is_empty() {
                        let extra = self.values.of(backing);
                        acc.push(extra);
                    }
                    acc.finish(&mut self.values)
                }
            } else if self.values.len(vals) == 1 && backing.is_empty() {
                if has_widen || self.box_graph.contains_tok(r, b0) {
                    pts_vals
                } else {
                    self.values.union(pts_vals, vals)
                }
            } else {
                let mut acc = ValBuilder::new();
                let base = if has_widen {
                    self.values.filter(vals, |v, t| {
                        !matches!(v.get(t), Token::Box { kind, .. } if is_widen_kind(kind))
                    })
                } else {
                    vals
                };
                acc.push(base);
                if !backing.is_empty() {
                    let extra = self.values.of(backing);
                    acc.push(extra);
                }
                acc.push(pts_vals);
                acc.finish(&mut self.values)
            }
        } else {
            let mut rep_set: Option<FxHashSet<TokId>> = None;
            for b in todo {
                let r = self.box_graph.find(b);
                let already = match rep_set.as_ref() {
                    Some(s) => s.contains(&r),
                    None => reps.contains(&r),
                };
                if !already {
                    reps.push(r);
                    if let Some(s) = rep_set.as_mut() {
                        s.insert(r);
                    } else if reps.len() == 16 {
                        rep_set = Some(reps.iter().copied().collect());
                    }
                }
            }
            let mut acc = ValBuilder::new();
            let base = if has_widen {
                self.values.filter(vals, |v, t| {
                    !matches!(v.get(t), Token::Box { kind, .. } if is_widen_kind(kind))
                })
            } else {
                vals
            };
            acc.push(base);
            if !backing.is_empty() {
                let extra = self.values.of(backing);
                acc.push(extra);
            }
            for &r in &reps {
                let pts_vals = self.box_graph.frozen_of(r, &mut self.values);
                if pts_vals != EMPTY {
                    acc.push(pts_vals);
                }
            }
            acc.finish(&mut self.values)
        };
        if let Some(d) = self.deps.as_deref_mut() {
            for &r in &reps {
                d.read(DepKey::Heap(r));
            }
            d.mark_deref_seen(vals);
        }
        for &r in &reps {
            let v = self.deref_by_box.entry(r).or_default();
            if v.last() != Some(&vals) {
                v.push(vals);
            }
        }
        if has_inst {
            if !hier_box.is_empty() {
                for &c in hier_box.iter() {
                    let v = self.deref_by_hier.entry(c).or_default();
                    if v.last() != Some(&vals) {
                        v.push(vals);
                    }
                }
            } else {
                self.deref_has_inst.insert(vals);
            }
        }
        self.deref_cache.insert(
            vals,
            DerefEntry { res: out, boxes: reps.into_boxed_slice(), has_inst, hier_classes: hier_box },
        );
        out
    }

    /// Return the keys stored into the dicts in `vals`, as iterating them yields.
    ///
    /// The dicts are its dict boxes and those its instances of dict subclasses stand for
    /// (`backing_boxes`). Their contents are not looked into: a dict held by a list is an
    /// element of the list, and iterating the list yields the dict itself. Each keys box looked
    /// at is recorded as read.
    pub fn dict_keys(&mut self, vals: Vals) -> Vals {
        let mut out = ValBuilder::new();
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
            let keys = self.heap_val(kb);
            if keys != EMPTY {
                out.push(keys);
            }
        }
        out.finish(&mut self.values)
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
                if self.heap_acc.join(&mut self.heap, &mut self.values, kb, keys) {
                    self.grew(DepKey::Heap(kb));
                }
            }
        }
    }

    /// Return the container boxes that the instances in `vals` stand for.
    ///
    /// An instance of a class with builtin container bases (`container_kinds`) stands for one
    /// `Box` of each kind, allocated where the instance was; one with no known allocation site
    /// stands for none. Reads the hierarchy for those classes.
    pub fn backing_boxes(&mut self, vals: Vals) -> Vec<TokId> {
        let mut out = Vec::new();
        if self.builtin_bases.is_empty() {
            if self.deps.is_some()
                && self
                    .values
                    .slice(vals)
                    .iter()
                    .any(|&t| matches!(self.values.get(t), Token::Instance { alloc: Some(_), .. }))
                && let Some(d) = self.deps.as_deref_mut()
            {
                d.read_builtin_bases();
            }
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
            if let Some(d) = self.deps.as_deref_mut() {
                d.bump_mro_epoch();
            }
            self.evict_deref_hier(cls);
            if let Some(dc) = self.dispatch.as_deref_mut() {
                dc.invalidate_hier(cls);
            }
            self.grew(DepKey::Hierarchy(cls));
        }
    }

    /// Record that `cls` has builtin container bases, by the `Box` kinds their instances hold.
    ///
    /// Clears the caches that depend on the hierarchy, since instances of `cls` and of its
    /// subclasses now stand for containers (`backing_boxes`).
    pub fn add_builtin_bases(&mut self, cls: ClassId, kinds: &[Name]) {
        if kinds.is_empty() {
            return;
        }
        let was_empty = self.builtin_bases.is_empty();
        let own = self.builtin_bases.entry(cls);
        let mut grown = false;
        for &k in kinds {
            grown |= own.insert(k);
        }
        if grown {
            self.kinds_cache.clear();
            if was_empty {
                self.evict_deref_has_inst();
            }
            self.evict_deref_hier(cls);
            if let Some(dc) = self.dispatch.as_deref_mut() {
                dc.invalidate_hier(cls);
            }
            if was_empty {
                self.grew(DepKey::BuiltinBases);
            }
            self.grew(DepKey::Hierarchy(cls));
        }
    }

    /// Return the `Box` kinds of the builtin containers that `cls` may inherit from.
    ///
    /// These are the `builtin_bases` of every class that may be in its MRO; usually there are
    /// none. Reads the hierarchy, and is cached until it grows.
    pub fn container_kinds(&mut self, cls: ClassId) -> Arc<[Name]> {
        if self.builtin_bases.is_empty() {
            if let Some(d) = self.deps.as_deref_mut() {
                d.read_builtin_bases();
            }
            return Arc::from([]);
        }
        self.cache_mro(cls);
        if let Some(k) = self.kinds_cache.get(&cls) {
            return k.clone();
        }
        let mut found: Vec<Name> = Vec::new();
        for &c in self.mro_cache[&cls].merged.iter() {
            for &k in self.builtin_bases.get(c).into_iter().flatten() {
                if !found.contains(&k) {
                    found.push(k);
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
            if let Some(dc) = self.dispatch.as_deref_mut() {
                dc.invalidate_hier(cls);
            }
            self.grew(DepKey::Hierarchy(cls));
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

    /// Compute and cache the MROs of `cls` if needed, and record the per-class hierarchy reads.
    #[inline]
    fn cache_mro(&mut self, cls: ClassId) {
        if !self.mro_cache.contains_key(&cls) {
            let m = Arc::new(compute_mro(cls, &self.bases));
            self.mro_cache.insert(cls, m);
        }
        if let Some(d) = self.deps.as_deref_mut() {
            d.read_mro(cls, &self.mro_cache[&cls].merged);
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
    /// The results of all MROs are joined. Each `(class, name)` looked at is recorded as read.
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
            let mut out = ValBuilder::new();
            let mut end = order.len();
            for (i, &c) in order.iter().enumerate() {
                if self.class_attrs.get(c).is_some_and(|attrs| attrs.contains_key(&name)) {
                    self.class_acc.flush_name(&mut self.class_attrs, &mut self.values, c, name);
                    if let Some(&v) = self.class_attrs.get(c).and_then(|attrs| attrs.get(&name)) {
                        out.push(v);
                    }
                    if self.class_must.get(c).is_some_and(|m| m.contains(&name)) {
                        end = i + 1;
                        break;
                    }
                }
            }
            if let Some(d) = self.deps.as_deref_mut() {
                for &c in &order[..end] {
                    d.read(DepKey::ClassAttr(c, name));
                }
            }
            return out.finish(&mut self.values);
        }
        let m = self.mro_cache[&cls].clone();
        let mut out = ValBuilder::new();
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
            out.push(found);
        }
        out.finish(&mut self.values)
    }

    /// Return the values of `name` on the classes of `order`, up to one that surely binds it.
    ///
    /// ```text
    /// hide  stop at a class that binds `name` on every path; false joins every class
    /// ```
    fn lookup_in(&mut self, order: &[ClassId], name: Name, hide: bool) -> Vals {
        let mut out = ValBuilder::new();
        let mut end = order.len();
        for (i, &c) in order.iter().enumerate() {
            if self.class_attrs.get(c).is_some_and(|attrs| attrs.contains_key(&name)) {
                self.class_acc.flush_name(&mut self.class_attrs, &mut self.values, c, name);
                if let Some(&v) = self.class_attrs.get(c).and_then(|attrs| attrs.get(&name)) {
                    out.push(v);
                }
                if hide && self.class_must.get(c).is_some_and(|m| m.contains(&name)) {
                    end = i + 1;
                    break;
                }
            }
        }
        if let Some(d) = self.deps.as_deref_mut() {
            // the result depends on every (class, name) looked at
            for &c in &order[..end] {
                d.read(DepKey::ClassAttr(c, name));
            }
        }
        out.finish(&mut self.values)
    }

    /// Return True if every lookup of `name` on `cls` finds it on a class.
    ///
    /// That is the case when each MRO has a class that binds `name` on every path through its
    /// body. Every `(class, name)` looked at, up to that one, is recorded as read.
    pub fn surely_has_class_attr(&mut self, cls: ClassId, name: Name) -> bool {
        self.cache_mro(cls);
        if let Some(order) = self.mro_cache[&cls].single() {
            let pos = order.iter().position(|&c| self.class_must.get(c).is_some_and(|s| s.contains(&name)));
            if let Some(d) = self.deps.as_deref_mut() {
                for &c in &order[..pos.map_or(order.len(), |i| i + 1)] {
                    d.read(DepKey::ClassAttr(c, name));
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
        if let Some(d) = self.deps.as_deref_mut() {
            for c in looked {
                d.read(DepKey::ClassAttr(c, name));
            }
        }
        sure
    }

    /// Return True if class `cls` itself binds attribute `name` on every path through its body.
    pub fn surely_has_own_class_attr(&mut self, cls: ClassId, name: Name) -> bool {
        self.read(DepKey::ClassAttr(cls, name));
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
        let group_len = if let Some(g) = self.by_func.get(func) {
            if g.len() >= self.max_ctx {
                if let Some(existing) = self.values.find_node(func, params, parent, false)
                    && g.contains(&existing)
                {
                    return existing;
                }
                g.len()
            } else {
                g.len()
            }
        } else {
            0
        };
        if group_len < self.max_ctx {
            let node = self.node_of(func, params, parent, false);
            if self.by_func.get(func).is_some_and(|g| g.contains(&node)) {
                return node;
            }
            self.register(node);
            return node;
        }
        let merged = match self.merged_node.get(func).copied() {
            Some(m) => m,
            None => {
                let m = self.node_of(func, &[], None, true); // too many contexts: widen
                self.merged_node.insert(func, m);
                self.register(m);
                m
            }
        };
        let mut grew = false;
        for &(name, toks) in params {
            grew |= self.entry_acc.join(&mut self.entry, &mut self.values, merged, name, toks, false);
        }
        if grew {
            self.grew(DepKey::Entry(merged));
        }
        merged
    }

    /// Return the union of local `name`'s summary over every context of `func`.
    pub fn union_env(&mut self, func: FuncId, name: Name) -> Vals {
        self.read(DepKey::Contexts(func));
        self.read(DepKey::FuncEnv(func, name));
        let Some(group) = self.by_func.get(func) else {
            return EMPTY;
        };
        let nodes: Vec<NodeId> = group.clone();
        let mut out = ValBuilder::new();
        for n in nodes {
            out.push(self.env_val(n, name));
        }
        out.finish(&mut self.values)
    }

    /// Return the context data of node `n`.
    pub fn ctx_of(&self, n: NodeId) -> &CtxData {
        self.values.node_ctx(n)
    }
}

/// Return the pointwise union of environments, the join where control-flow paths meet.
pub fn join_envs<'e>(values: &mut Values, envs: impl IntoIterator<Item = &'e Env>) -> Env {
    let mut acc = LocalEnv::default();
    for env in envs {
        for (&k, &v) in env {
            if v == EMPTY {
                acc.env.entry(k).or_insert(EMPTY);
            } else {
                acc.join(values, k, v);
            }
        }
    }
    acc.finish(values)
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

#[cfg(test)]
mod tests {
    use super::State;
    use crate::frontend::build_program;
    use crate::model::{Alloc, Token};
    use crate::name;

    #[test]
    fn targeted_deref_cache_eviction() {
        let prog = build_program("class A: pass\nclass B: pass\nclass L(list): pass\n", "deref.py").unwrap();
        let cls_by_name = |want: &str| prog.classes.iter().find(|c| c.sym.name() == want).unwrap().id;
        let cls_a = cls_by_name("A");
        let cls_b = cls_by_name("B");
        let cls_l = cls_by_name("L");
        let mut st = State::new(16, Some(prog.fingerprint.clone()), true);
        let b1 = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 1, col: 0 } });
        let b2 = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 2, col: 0 } });
        let v1 = st.values.single(b1);
        let v2 = st.values.single(b2);
        let t1 = st.values.tok(Token::Builtin { name: name!("<t1>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });
        let t2 = st.values.tok(Token::Builtin { name: name!("<t2>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });
        let tok1 = st.values.single(t1);
        let tok2 = st.values.single(t2);

        assert_eq!(st.deref(v1), v1);
        assert_eq!(st.deref(v2), v2);
        assert!(st.deref_cache.contains_key(&v1) && st.deref_cache.contains_key(&v2));

        st.add_heap(b1, tok1);
        assert!(!st.deref_cache.contains_key(&v1));
        assert!(st.deref_cache.contains_key(&v2)); // unrelated box stays cached
        let expected_v1 = st.values.union(v1, tok1);
        assert_eq!(st.deref(v1), expected_v1);

        // Multi-token values holding instances with builtin_bases non-empty evict per hierarchy class
        st.add_builtin_bases(cls_l, &[name!("list")]);
        assert!(st.deref_cache.contains_key(&v2));
        let ia = st.values.tok(Token::Instance { cls: cls_a, alloc: Some(Alloc { func: prog.module, line: 3, col: 0 }) });
        let ib = st.values.tok(Token::Instance { cls: cls_b, alloc: Some(Alloc { func: prog.module, line: 4, col: 0 }) });
        let via = st.values.single(ia);
        let vib = st.values.single(ib);
        assert_eq!(st.deref(via), via);
        assert_eq!(st.deref(vib), vib);
        assert!(st.deref_cache.contains_key(&via) && st.deref_cache.contains_key(&vib));

        st.add_bases(cls_a, &[vec![Some(cls_l)]]);
        assert!(!st.deref_cache.contains_key(&via));
        assert!(st.deref_cache.contains_key(&vib));
        let ba = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 3, col: 0 } });
        st.add_heap(ba, tok2);
        let got = st.deref(via);
        assert!(st.values.subset(tok2, got));
    }

    #[test]
    fn box_graph_cycle_collapse_suppression_and_binop() {
        use super::Deps;
        use crate::analysis::{SolveOptions, Solver, solve, step};
        use crate::output::{state_from_json, state_to_json};

        let prog = build_program("def f1(): pass\ndef f2(): pass\n", "bg.py").unwrap();
        let mut st = State::new(16, Some(prog.fingerprint.clone()), true);
        st.deps = Some(Box::new(Deps::default()));

        let a = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 1, col: 0 } });
        let b = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 2, col: 0 } });
        let c = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 3, col: 0 } });
        let w = st.values.tok(Token::Box {
            kind: name!("widen:partial"),
            alloc: Alloc { func: prog.module, line: 4, col: 0 },
        });
        let t1 =
            st.values.tok(Token::Builtin { name: name!("<t1>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });
        let t2 =
            st.values.tok(Token::Builtin { name: name!("<t2>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });
        let t3 =
            st.values.tok(Token::Builtin { name: name!("<t3>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });
        let tw =
            st.values.tok(Token::Builtin { name: name!("<w>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });

        let vt1 = st.values.single(t1);
        let vt2 = st.values.single(t2);
        let vt3 = st.values.single(t3);
        let vtw = st.values.single(tw);
        let va = st.values.single(a);
        let vb = st.values.single(b);
        let vc = st.values.single(c);
        let vw = st.values.single(w);

        let ctx_a = st.values.ctx(&[(name!("k"), vt1)], None, false);
        let ctx_b = st.values.ctx(&[(name!("k"), vt2)], None, false);
        let n_a = st.values.node(prog.module, ctx_a);
        let n_b = st.values.node(prog.module, ctx_b);

        let bc = st.values.of(vec![c, t2]);
        st.add_heap(c, vt1);
        st.add_heap(b, bc);
        st.add_heap(a, vb);
        let exp_a = st.values.of(vec![a, b, c, t1, t2]);
        assert_eq!(st.deref(va), exp_a);

        // Subscribe n_a to a and n_b to b
        st.deps.as_deref_mut().unwrap().set_current(Some(n_a));
        assert_eq!(st.deref(va), exp_a);
        st.deps.as_deref_mut().unwrap().set_current(Some(n_b));
        let exp_b = st.values.of(vec![b, c, t1, t2]);
        assert_eq!(st.deref(vb), exp_b);
        let mut stale = Vec::new();
        st.deps.as_deref_mut().unwrap().take_stale(&mut stale);

        // Redundant add: storing t1 directly into a does NOT grow closure(a) -> no wakeup or eviction
        st.add_heap(a, vt1);
        st.deps.as_deref_mut().unwrap().take_stale(&mut stale);
        assert!(stale.is_empty());
        assert!(st.deref_cache.contains_key(&va));

        // Close cycle c -> a (a -> b -> c -> a): all three collapse to one rep
        st.add_heap(c, va);
        let ra = st.box_graph.find(a);
        assert_eq!(ra, st.box_graph.find(b));
        assert_eq!(ra, st.box_graph.find(c));
        assert_eq!(st.deref(va), exp_a);
        assert_eq!(st.deref(vb), exp_a);
        assert_eq!(st.deref(vc), exp_a);
        st.deps.as_deref_mut().unwrap().take_stale(&mut stale);
        assert!(stale.contains(&n_b));

        // Future growth on c wakes BOTH n_a and n_b (readers merged onto shared rep)
        st.add_heap(c, vt3);
        st.deps.as_deref_mut().unwrap().take_stale(&mut stale);
        assert!(stale.contains(&n_a) && stale.contains(&n_b));

        // Widen box contents propagate upward while widen box itself is stripped
        st.add_heap(a, vw);
        st.add_heap(w, vtw);
        let res = st.deref(vb);
        assert!(st.values.subset(vtw, res) && !st.values.subset(vw, res));

        // Persist round-trip rebuilds box graph cleanly
        st.deps = None;
        let json = state_to_json(&st, &prog);
        let mut loaded = state_from_json(&prog, &json).unwrap();
        let lb = loaded
            .values
            .tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 2, col: 0 } });
        let lvb = loaded.values.single(lb);
        let lres = loaded.deref(lvb);
        assert_eq!(loaded.values.len(lres), st.values.len(res));

        // End-to-end cyclic container + BinOp parity with rounds
        let src = r#"
def f1(): pass
def f2(): pass

a = []
b = []
a.append(b)
b.append(a)
a.append(f1)

def concat():
    c = a + []
    for x in c:
        if callable(x):
            x()
    return c

res = concat()

def mutate():
    a.append(a)
    b.append(f2)

mutate()
for x in res:
    if callable(x):
        x()
"#;
        let prog2 = build_program(src, "cycle_binop.py").unwrap();
        let wl = solve(&prog2, None, &SolveOptions { solver: Solver::Worklist, ..Default::default() }, None).unwrap();
        let rd = solve(&prog2, None, &SolveOptions { solver: Solver::Rounds, ..Default::default() }, None).unwrap();
        let mut recheck = wl.copy();
        step(&prog2, &mut recheck);
        assert!(!recheck.changed);
        assert!(wl.same_result(&rd));
    }
}
