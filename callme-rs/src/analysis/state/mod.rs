//! The global solver state: every table the analysis fills, and the joins that grow them.
//!
//! `State` holds the value table, contexts, environments, return values, call edges, the
//! class and instance attribute tables, the heap and the writes to other scopes. An instance
//! of a class with a builtin container base, such as `class L(list)`, stands for a container
//! `Box` of that kind allocated with it (`State::container_kinds`). `mk_closure` makes the
//! closure token for a `def` or `lambda`, widening its parent past `MAX_DEPTH` nested contexts.
//!
//! The tables are split by concern, each module adding its methods to `State`: `base` (the
//! struct, `new`, `read`, `grew`), `tables`, `classes` and `heap`, with the contexts here.
//! `deref` memoises its results in a `DerefMemo` (`memo`); `table` holds the dense `Table`
//! most tables are.

mod base;
mod classes;
mod heap;
mod memo;
mod table;
mod tables;
#[cfg(test)]
mod tests;

use indexmap::IndexMap;
use rustc_hash::FxBuildHasher;

pub use super::deps::Deps;
pub use super::readers::DepKey;
use super::staging::LocalEnv;
use crate::model::{CtxData, EMPTY, FuncId, NodeId, TokId, ValBuilder, Vals, Values};
use crate::syntax::Name;
pub use base::State;
pub use table::{Key, Table};

/// Variable name -> values, in insertion order.
pub type Env = IndexMap<Name, Vals, FxBuildHasher>;

/// Owner function -> {name: values written by a node or its callees}.
pub type Writes = IndexMap<FuncId, Env, FxBuildHasher>;

/// Nesting of captured contexts before widening to "unknown parent".
pub const MAX_DEPTH: u32 = 3;

impl State {
    /// Return an independent copy that also starts with no pending decorator sites and no trace.
    pub fn copy(&self) -> State {
        let mut s = self.clone();
        s.flush(true);
        s.pending_decos.clear();
        s.trace = None;
        s.dispatch = None;
        s
    }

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
