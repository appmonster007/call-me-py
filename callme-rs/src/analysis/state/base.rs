//! Layer 0 of the state: the `State` struct with every table, `new`, `flush`, and `read` and
//! `grew`, through which the worklist solver learns what each node reads and what grew.

use std::sync::Arc;

use indexmap::IndexSet;
use rustc_hash::{FxBuildHasher, FxHashMap, FxHashSet};

use super::memo::DerefMemo;
use super::table::Table;
use super::{Env, Writes};
use crate::analysis::boxgraph::BoxGraph;
use crate::analysis::deps::Deps;
use crate::analysis::dispatch::DispatchCache;
use crate::analysis::mro::{Mro, Slot};
use crate::analysis::readers::DepKey;
use crate::analysis::staging::{EnvAcc, FlatAcc, PROMOTE_AT, WritesAcc};
use crate::analysis::trace::SolveTrace;
use crate::frontend::NameSet;
use crate::model::{ClassId, Edge, FuncId, NodeId, Site, TokId, Vals, Values};
use crate::syntax::Name;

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
    pub(super) mro_cache: FxHashMap<ClassId, Arc<Mro>>,
    /// memoised `container_kinds`, cleared when the hierarchy changes
    pub(super) kinds_cache: FxHashMap<ClassId, Arc<[Name]>>,
    /// memoised `deref` results
    pub(super) deref_memo: DerefMemo,
    /// incremental box-inclusion graph with online cycle collapse for `deref`
    pub(super) box_graph: BoxGraph,
    /// boxes whose direct `heap` contents were inspected by `e_binop`
    pub(super) direct_heap_boxes: FxHashSet<TokId>,
    /// cached widened `func[*]` node per widened function
    pub(super) merged_node: Table<FuncId, NodeId>,
    /// deferred mutable staging for widened `entry` slots
    pub(super) entry_acc: EnvAcc<NodeId>,
    /// deferred mutable staging for `envs`
    pub(super) envs_acc: EnvAcc<NodeId>,
    /// deferred mutable staging for `ret`
    pub(super) ret_acc: FlatAcc<NodeId>,
    /// deferred mutable staging for `defaults`
    pub(super) defaults_acc: EnvAcc<TokId>,
    /// deferred mutable staging for `class_attrs`
    pub(super) class_acc: EnvAcc<ClassId>,
    /// deferred mutable staging for `inst_attrs`
    pub(super) inst_acc: EnvAcc<TokId>,
    /// deferred mutable staging for `heap`
    pub(super) heap_acc: FlatAcc<TokId>,
    /// deferred mutable staging for `extern_`
    pub(super) extern_acc: EnvAcc<FuncId>,
    /// deferred mutable staging for `writes`
    pub(super) writes_acc: WritesAcc,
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
            deref_memo: DerefMemo::default(),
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
}
