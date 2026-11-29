//! Incremental box-inclusion graph with online cycle collapse for container dereferencing.
//!
//! Container tokens (`Token::Box`) may store other `Box`es, forming a directed inclusion graph
//! whose transitive closure defines `State::deref`. Maintaining that closure incrementally lets
//! `deref` read each root box's contents in O(1) instead of running a DFS on every cache miss,
//! and lets `State::add_heap` suppress cache evictions and worklist wakeups when a newly stored
//! token or box edge adds nothing new to a box's transitive closure.
//!
//! Whenever a new `Box -> Box` edge closes a directed cycle, the entire strongly connected
//! component is immediately collapsed into one representative via Union-Find so the condensed
//! graph (`fwd` / `rev`) stays a DAG at every step.

use rustc_hash::{FxHashMap, FxHashSet};

use crate::model::{EMPTY, TokId, Token, Vals, Values, is_widen_kind};

/// Result of updating `BoxGraph` with newly stored tokens.
#[derive(Default)]
pub struct BoxUpdate {
    /// Active SCC representatives whose transitive closure grew.
    pub grown_reps: Vec<TokId>,
    /// `(old_rep, new_rep)` pairs collapsed in order during cycle contraction.
    pub merges: Vec<(TokId, TokId)>,
    /// Collapsed representatives whose transitive closure grew during contraction.
    pub grown_merged: FxHashSet<TokId>,
}

/// Maintains the transitive stored contents of container `Box`es over a condensed DAG.
///
/// Each active SCC representative `r` owns:
/// - `pts[r]`: mutable set of every non-widen token transitively stored inside `r`'s SCC
/// - `frozen[r]`: lazily interned `Vals` of `pts[r]`, cleared whenever `pts[r]` grows
/// - `fwd[r]` / `rev[r]`: outgoing / incoming edges to other active SCC representatives
///
/// Collapsed boxes map through `parent` (Union-Find with path compression) to their active
/// representative. Because every newly formed cycle is collapsed immediately, `fwd` and `rev`
/// are always acyclic and satisfy `pts[v] <= pts[u]` for every edge `u -> v`.
#[derive(Clone, Debug, Default)]
pub struct BoxGraph {
    /// Union-Find parent pointers for collapsed boxes (active reps are absent).
    parent: FxHashMap<TokId, TokId>,
    /// Outgoing DAG edges between active representatives.
    fwd: FxHashMap<TokId, FxHashSet<TokId>>,
    /// Incoming DAG edges between active representatives (exact transpose of `fwd`).
    rev: FxHashMap<TokId, FxHashSet<TokId>>,
    /// Transitive stored non-widen tokens per active representative.
    pts: FxHashMap<TokId, FxHashSet<TokId>>,
    /// Lazily interned `Vals` cache of `pts[r]`.
    frozen: FxHashMap<TokId, Vals>,
}

impl BoxGraph {
    /// Create an empty box-inclusion graph.
    pub fn new() -> BoxGraph {
        BoxGraph::default()
    }

    /// Clear and rebuild the inclusion graph from a direct `State::heap` table.
    pub fn rebuild(&mut self, heap: &super::state::Table<TokId, Vals>, values: &Values) {
        self.parent.clear();
        self.fwd.clear();
        self.rev.clear();
        self.pts.clear();
        self.frozen.clear();
        let dict_keys = crate::name!("dict:keys");
        for (b, &vals) in heap.iter() {
            if vals == EMPTY {
                continue;
            }
            if matches!(*values.get(b), Token::Box { kind, .. } if kind == dict_keys) {
                continue;
            }
            self.add_tokens(b, values.slice(vals), values);
        }
    }

    /// Return True if any box cycle has been collapsed.
    #[inline]
    pub fn has_collapsed(&self) -> bool {
        !self.parent.is_empty()
    }

    /// Return the active SCC representative of `b` without mutating `parent`.
    #[inline]
    pub fn find_ro(&self, mut b: TokId) -> TokId {
        if self.parent.is_empty() {
            return b;
        }
        while let Some(&p) = self.parent.get(&b) {
            b = p;
        }
        b
    }

    /// Return the active SCC representative of `b`, compressing the Union-Find path.
    #[inline]
    pub fn find(&mut self, b: TokId) -> TokId {
        if self.parent.is_empty() {
            return b;
        }
        let Some(&p) = self.parent.get(&b) else {
            return b;
        };
        let mut root = p;
        while let Some(&nxt) = self.parent.get(&root) {
            root = nxt;
        }
        let mut cur = b;
        while cur != root {
            let nxt = self.parent[&cur];
            self.parent.insert(cur, root);
            cur = nxt;
        }
        root
    }

    /// Return True if active representative `rep` already holds `tok` in its transitive closure.
    #[inline]
    pub fn contains_tok(&self, rep: TokId, tok: TokId) -> bool {
        self.pts.get(&rep).is_some_and(|s| s.contains(&tok))
    }

    /// Return the transitive stored contents of active representative `rep` as interned `Vals`.
    pub fn frozen_of(&mut self, rep: TokId, values: &mut Values) -> Vals {
        if let Some(&v) = self.frozen.get(&rep) {
            return v;
        }
        let Some(p) = self.pts.get(&rep) else {
            return EMPTY;
        };
        if p.is_empty() {
            return EMPTY;
        }
        let toks: Vec<TokId> = p.iter().copied().collect();
        let val = values.of(toks);
        self.frozen.insert(rep, val);
        val
    }

    /// Record newly stored tokens `diff` in `box_tok` and propagate transitive closure growth.
    pub fn add_tokens(&mut self, box_tok: TokId, diff: &[TokId], values: &Values) -> BoxUpdate {
        let has_box = diff.iter().any(|&t| matches!(values.get(t), Token::Box { .. }));
        if !has_box {
            return self.add_plain(box_tok, diff);
        }
        self.add_with_boxes(box_tok, diff, values)
    }

    /// Fast path for `add_tokens` when `diff` contains no `Box` tokens.
    fn add_plain(&mut self, box_tok: TokId, diff: &[TokId]) -> BoxUpdate {
        let u = self.find(box_tok);
        let mut added: Vec<TokId> = Vec::new();
        if let Some(u_pts) = self.pts.get_mut(&u) {
            for &t in diff {
                if u_pts.insert(t) {
                    added.push(t);
                }
            }
            if added.is_empty() {
                return BoxUpdate::default();
            }
        } else {
            let mut set = FxHashSet::with_capacity_and_hasher(diff.len(), Default::default());
            for &t in diff {
                if set.insert(t) {
                    added.push(t);
                }
            }
            if added.is_empty() {
                return BoxUpdate::default();
            }
            self.pts.insert(u, set);
        }
        self.frozen.remove(&u);
        let Some(u_rev) = self.rev.get(&u) else {
            return BoxUpdate { grown_reps: vec![u], merges: Vec::new(), grown_merged: FxHashSet::default() };
        };
        if u_rev.is_empty() {
            return BoxUpdate { grown_reps: vec![u], merges: Vec::new(), grown_merged: FxHashSet::default() };
        }
        let mut grown_set: FxHashSet<TokId> = FxHashSet::default();
        grown_set.insert(u);
        let mut queue: Vec<(TokId, Vec<TokId>)> = u_rev.iter().map(|&p| (p, added.clone())).collect();
        self.propagate(&mut queue, &mut grown_set);
        BoxUpdate {
            grown_reps: grown_set.into_iter().collect(),
            merges: Vec::new(),
            grown_merged: FxHashSet::default(),
        }
    }

    /// Full path for `add_tokens` when `diff` contains one or more `Box` tokens.
    #[allow(clippy::too_many_lines)]
    fn add_with_boxes(&mut self, box_tok: TokId, diff: &[TokId], values: &Values) -> BoxUpdate {
        let mut direct_toks: Vec<TokId> = Vec::with_capacity(diff.len());
        let mut edge_boxes: Vec<TokId> = Vec::new();
        for &t in diff {
            if let Token::Box { kind, .. } = *values.get(t) {
                edge_boxes.push(t);
                if !is_widen_kind(&kind) {
                    direct_toks.push(t);
                }
            } else {
                direct_toks.push(t);
            }
        }

        let mut grown_set: FxHashSet<TokId> = FxHashSet::default();
        let mut merges: Vec<(TokId, TokId)> = Vec::new();
        let mut grown_merged: FxHashSet<TokId> = FxHashSet::default();
        let mut new_children: Vec<TokId> = Vec::new();
        let mut collapse_pulls: Vec<(TokId, TokId)> = Vec::new();

        // Step 1: insert every new Box -> Box edge, collapsing cycles immediately.
        let mut u = self.find(box_tok);
        for child_box in edge_boxes {
            let v = self.find(child_box);
            if u == v {
                continue;
            }
            if self.fwd.get(&u).is_some_and(|s| s.contains(&v)) {
                continue;
            }
            if self.add_edge(u, v, &mut grown_set, &mut merges, &mut grown_merged, &mut collapse_pulls) {
                new_children.push(v);
            } else {
                u = self.find(box_tok);
            }
        }

        // Step 2: add direct non-widen tokens and newly linked children's closures into u.
        let mut delta_u: Vec<TokId> = Vec::new();
        let mut child_toks: Vec<TokId> = Vec::new();
        for child in new_children {
            let c = self.find(child);
            if c != u
                && let Some(c_pts) = self.pts.get(&c)
            {
                child_toks.extend(c_pts.iter().copied());
            }
        }
        if let Some(u_pts) = self.pts.get_mut(&u) {
            for &t in &direct_toks {
                if u_pts.insert(t) {
                    delta_u.push(t);
                }
            }
            for t in child_toks {
                if u_pts.insert(t) {
                    delta_u.push(t);
                }
            }
        } else {
            let cap = direct_toks.len() + child_toks.len();
            if cap > 0 {
                let mut set = FxHashSet::with_capacity_and_hasher(cap, Default::default());
                for &t in &direct_toks {
                    if set.insert(t) {
                        delta_u.push(t);
                    }
                }
                for t in child_toks {
                    if set.insert(t) {
                        delta_u.push(t);
                    }
                }
                if !set.is_empty() {
                    self.pts.insert(u, set);
                }
            }
        }

        let mut queue: Vec<(TokId, Vec<TokId>)> = Vec::new();
        if !delta_u.is_empty() {
            self.frozen.remove(&u);
            grown_set.insert(u);
            if let Some(u_rev) = self.rev.get(&u) {
                for &par in u_rev {
                    queue.push((par, delta_u.clone()));
                }
            }
        }

        for (par, src) in collapse_pulls {
            let p = self.find(par);
            let s = self.find(src);
            if p != s
                && let Some(s_pts) = self.pts.get(&s)
                && !s_pts.is_empty()
            {
                queue.push((p, s_pts.iter().copied().collect()));
            }
        }

        if !queue.is_empty() {
            self.propagate(&mut queue, &mut grown_set);
        }

        BoxUpdate { grown_reps: grown_set.into_iter().collect(), merges, grown_merged }
    }

    /// Add edge `u -> v` to the DAG; collapse SCC if it forms a cycle.
    ///
    /// Returns True if the edge stayed acyclic (caller should pull `pts[v]` into `pts[u]`),
    /// or False if a cycle was collapsed (contents already merged into the new representative).
    #[allow(clippy::too_many_lines)]
    fn add_edge(
        &mut self,
        u: TokId,
        v: TokId,
        grown_set: &mut FxHashSet<TokId>,
        merges: &mut Vec<(TokId, TokId)>,
        grown_merged: &mut FxHashSet<TokId>,
        collapse_pulls: &mut Vec<(TokId, TokId)>,
    ) -> bool {
        let v_has_out = self.fwd.get(&v).is_some_and(|s| !s.is_empty());
        if !v_has_out {
            self.fwd.entry(u).or_default().insert(v);
            self.rev.entry(v).or_default().insert(u);
            return true;
        }

        // Check if `u` is reachable from `v` in the current DAG.
        let mut visited: FxHashSet<TokId> = FxHashSet::default();
        visited.insert(v);
        let mut stack: Vec<TokId> = vec![v];
        let mut found = false;
        while let Some(cur) = stack.pop() {
            if let Some(outs) = self.fwd.get(&cur) {
                for &nxt in outs {
                    if nxt == u {
                        found = true;
                        visited.insert(u);
                    } else if visited.insert(nxt) {
                        stack.push(nxt);
                    }
                }
            }
        }

        if !found {
            self.fwd.entry(u).or_default().insert(v);
            self.rev.entry(v).or_default().insert(u);
            return true;
        }

        // Collect the exact SCC: nodes reachable from `v` that can also reach `u`.
        let mut cycle_set: FxHashSet<TokId> = FxHashSet::default();
        cycle_set.insert(u);
        let mut cycle_list: Vec<TokId> = vec![u];
        let mut bstack: Vec<TokId> = vec![u];
        while let Some(cur) = bstack.pop() {
            if let Some(ins) = self.rev.get(&cur) {
                for &prev in ins {
                    if visited.contains(&prev) && cycle_set.insert(prev) {
                        cycle_list.push(prev);
                        bstack.push(prev);
                    }
                }
            }
        }

        // Contract `cycle_list` into canonical representative `r = u`, reusing the largest set.
        let r = u;
        let mut old_lens: Vec<usize> = Vec::with_capacity(cycle_list.len());
        let mut biggest = r;
        let mut biggest_len = 0usize;
        for &x in &cycle_list {
            let xl = self.pts.get(&x).map_or(0, FxHashSet::len);
            old_lens.push(xl);
            if xl > biggest_len {
                biggest_len = xl;
                biggest = x;
            }
        }

        let new_len = if biggest_len > 0 {
            let mut merged = self.pts.remove(&biggest).unwrap_or_default();
            for &x in &cycle_list {
                if x != biggest
                    && let Some(xp) = self.pts.remove(&x)
                {
                    merged.extend(xp);
                }
            }
            let len = merged.len();
            self.pts.insert(r, merged);
            len
        } else {
            0
        };

        for (&x, &old_len) in cycle_list.iter().zip(&old_lens) {
            let x_grew = old_len < new_len;
            if x == r {
                if x_grew {
                    self.frozen.remove(&r);
                    grown_set.insert(r);
                    if let Some(r_rev) = self.rev.get(&r) {
                        for &par in r_rev {
                            if !cycle_set.contains(&par) {
                                collapse_pulls.push((par, r));
                            }
                        }
                    }
                }
            } else {
                self.parent.insert(x, r);
                merges.push((x, r));
                self.pts.remove(&x);
                self.frozen.remove(&x);
                if x_grew || grown_set.remove(&x) {
                    grown_merged.insert(x);
                    if let Some(x_rev) = self.rev.get(&x) {
                        for &par in x_rev {
                            if !cycle_set.contains(&par) {
                                collapse_pulls.push((par, r));
                            }
                        }
                    }
                }
            }
        }

        // Redirect incoming and outgoing edges of collapsed members onto `r`.
        for &x in &cycle_list {
            if x == r {
                continue;
            }
            if let Some(x_fwd) = self.fwd.remove(&x) {
                let mut add_fwd: Vec<TokId> = Vec::new();
                for child in x_fwd {
                    if !cycle_set.contains(&child) {
                        if let Some(c_rev) = self.rev.get_mut(&child) {
                            c_rev.remove(&x);
                            c_rev.insert(r);
                        }
                        add_fwd.push(child);
                    }
                }
                if !add_fwd.is_empty() {
                    self.fwd.entry(r).or_default().extend(add_fwd);
                }
            }
            if let Some(x_rev) = self.rev.remove(&x) {
                let mut add_rev: Vec<TokId> = Vec::new();
                for par in x_rev {
                    if !cycle_set.contains(&par) {
                        if let Some(p_fwd) = self.fwd.get_mut(&par) {
                            p_fwd.remove(&x);
                            p_fwd.insert(r);
                        }
                        add_rev.push(par);
                    }
                }
                if !add_rev.is_empty() {
                    self.rev.entry(r).or_default().extend(add_rev);
                }
            }
        }

        if let Some(r_fwd) = self.fwd.get_mut(&r) {
            r_fwd.retain(|c| !cycle_set.contains(c));
            if r_fwd.is_empty() {
                self.fwd.remove(&r);
            }
        }
        if let Some(r_rev) = self.rev.get_mut(&r) {
            r_rev.retain(|p| !cycle_set.contains(p));
            if r_rev.is_empty() {
                self.rev.remove(&r);
            }
        }

        false
    }

    /// Push newly arrived tokens upward through `rev` until every ancestor already holds them.
    fn propagate(&mut self, queue: &mut Vec<(TokId, Vec<TokId>)>, grown_set: &mut FxHashSet<TokId>) {
        while let Some((node, incoming)) = queue.pop() {
            let mut added: Vec<TokId> = Vec::new();
            if let Some(n_pts) = self.pts.get_mut(&node) {
                for t in incoming {
                    if n_pts.insert(t) {
                        added.push(t);
                    }
                }
                if added.is_empty() {
                    continue;
                }
            } else {
                let mut set = FxHashSet::with_capacity_and_hasher(incoming.len(), Default::default());
                for t in incoming {
                    if set.insert(t) {
                        added.push(t);
                    }
                }
                if added.is_empty() {
                    continue;
                }
                self.pts.insert(node, set);
            }
            self.frozen.remove(&node);
            grown_set.insert(node);
            if let Some(parents) = self.rev.get(&node) {
                for &par in parents {
                    queue.push((par, added.clone()));
                }
            }
        }
    }
}
