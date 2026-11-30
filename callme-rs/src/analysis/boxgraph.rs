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
        let added = add_new(&mut self.pts, u, diff.iter().copied(), diff.len());
        if added.is_empty() {
            return BoxUpdate::default();
        }
        self.frozen.remove(&u);
        let parents = match self.rev.get(&u) {
            Some(r) if !r.is_empty() => r,
            _ => return BoxUpdate { grown_reps: vec![u], merges: Vec::new(), grown_merged: FxHashSet::default() },
        };
        let mut queue: Vec<(TokId, Vec<TokId>)> = parents.iter().map(|&p| (p, added.clone())).collect();
        let mut grown_set: FxHashSet<TokId> = FxHashSet::default();
        grown_set.insert(u);
        self.propagate(&mut queue, &mut grown_set);
        BoxUpdate {
            grown_reps: grown_set.into_iter().collect(),
            merges: Vec::new(),
            grown_merged: FxHashSet::default(),
        }
    }

    /// Full path for `add_tokens` when `diff` contains one or more `Box` tokens.
    ///
    /// First every new `Box -> Box` edge is inserted, collapsing any cycle it closes
    /// (`add_edge`); then the direct tokens and the newly linked children's contents are added
    /// to `box_tok`'s representative, and the growth is pushed up to its ancestors.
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

        let mut ch = Changes::default();
        let mut new_children: Vec<TokId> = Vec::new();
        let mut u = self.find(box_tok);
        for child_box in edge_boxes {
            let v = self.find(child_box);
            if u == v || self.fwd.get(&u).is_some_and(|s| s.contains(&v)) {
                continue;
            }
            if self.add_edge(u, v, &mut ch) {
                new_children.push(v);
            } else {
                u = self.find(box_tok);
            }
        }

        let delta_u = self.pull_children(u, &direct_toks, new_children);
        let mut queue: Vec<(TokId, Vec<TokId>)> = Vec::new();
        if !delta_u.is_empty() {
            self.frozen.remove(&u);
            ch.grown_reps.insert(u);
            if let Some(u_rev) = self.rev.get(&u) {
                for &par in u_rev {
                    queue.push((par, delta_u.clone()));
                }
            }
        }
        for &(par, src) in &ch.collapse_pulls {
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
            self.propagate(&mut queue, &mut ch.grown_reps);
        }
        BoxUpdate { grown_reps: ch.grown_reps.into_iter().collect(), merges: ch.merges, grown_merged: ch.grown_merged }
    }

    /// Add `direct_toks` and the contents of `new_children` to representative `u`, and return
    /// the tokens `u` did not hold before.
    fn pull_children(&mut self, u: TokId, direct_toks: &[TokId], new_children: Vec<TokId>) -> Vec<TokId> {
        let mut child_toks: Vec<TokId> = Vec::new();
        for child in new_children {
            let c = self.find(child);
            if c != u
                && let Some(c_pts) = self.pts.get(&c)
            {
                child_toks.extend(c_pts.iter().copied());
            }
        }
        let cap = direct_toks.len() + child_toks.len();
        add_new(&mut self.pts, u, direct_toks.iter().copied().chain(child_toks), cap)
    }

    /// Add edge `u -> v` to the DAG, collapsing the cycle it closes into `u`.
    ///
    /// Returns true if the edge stayed acyclic, so the caller must pull `pts[v]` into `pts[u]`,
    /// or false if a cycle was collapsed, whose contents are then merged already. A collapse
    /// records its effects in `ch`, as `merge_contents` says. `u` and `v` are active
    /// representatives, not already linked.
    fn add_edge(&mut self, u: TokId, v: TokId, ch: &mut Changes) -> bool {
        let visited = if self.fwd.get(&v).is_some_and(|s| !s.is_empty()) { self.reach(v, u) } else { None };
        let Some(visited) = visited else {
            self.fwd.entry(u).or_default().insert(v);
            self.rev.entry(v).or_default().insert(u);
            return true;
        };
        let (cycle_set, cycle_list) = self.cycle(u, &visited);
        self.merge_contents(u, &cycle_list, &cycle_set, ch);
        self.redirect_edges(u, &cycle_list, &cycle_set);
        false
    }

    /// Return every box reachable from `v` in the DAG if `u` is one of them, else None.
    fn reach(&self, v: TokId, u: TokId) -> Option<FxHashSet<TokId>> {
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
        found.then_some(visited)
    }

    /// Return the members of the cycle that a new edge `u -> v` closes, as a set and as a list
    /// starting with `u`: the boxes reachable from `v` (`visited`) that can reach `u`.
    fn cycle(&self, u: TokId, visited: &FxHashSet<TokId>) -> (FxHashSet<TokId>, Vec<TokId>) {
        let mut cycle_set: FxHashSet<TokId> = FxHashSet::default();
        cycle_set.insert(u);
        let mut cycle_list: Vec<TokId> = vec![u];
        let mut stack: Vec<TokId> = vec![u];
        while let Some(cur) = stack.pop() {
            if let Some(ins) = self.rev.get(&cur) {
                for &prev in ins {
                    if visited.contains(&prev) && cycle_set.insert(prev) {
                        cycle_list.push(prev);
                        stack.push(prev);
                    }
                }
            }
        }
        (cycle_set, cycle_list)
    }

    /// Union the contents of the cycle's members into `pts[r]` and point them at `r`.
    ///
    /// The largest member set is reused. Each other member is appended to `ch.merges` as
    /// `(member, r)`, and if its contents grew (or it had grown already in this call) it moves
    /// to `ch.grown_merged`. The parents outside the cycle of every member that grew are
    /// appended to `ch.collapse_pulls` as `(parent, r)`, to receive the new contents.
    fn merge_contents(&mut self, r: TokId, cycle_list: &[TokId], cycle_set: &FxHashSet<TokId>, ch: &mut Changes) {
        let mut old_lens: Vec<usize> = Vec::with_capacity(cycle_list.len());
        let mut biggest = r;
        let mut biggest_len = 0usize;
        for &x in cycle_list {
            let xl = self.pts.get(&x).map_or(0, FxHashSet::len);
            old_lens.push(xl);
            if xl > biggest_len {
                biggest_len = xl;
                biggest = x;
            }
        }
        let new_len = if biggest_len > 0 {
            let mut merged = self.pts.remove(&biggest).unwrap_or_default();
            for &x in cycle_list {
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

        let pull_parents = |rev: &FxHashMap<TokId, FxHashSet<TokId>>, x: TokId, pulls: &mut Vec<(TokId, TokId)>| {
            if let Some(x_rev) = rev.get(&x) {
                pulls.extend(x_rev.iter().filter(|par| !cycle_set.contains(par)).map(|&par| (par, r)));
            }
        };
        for (&x, &old_len) in cycle_list.iter().zip(&old_lens) {
            let x_grew = old_len < new_len;
            if x == r {
                if x_grew {
                    self.frozen.remove(&r);
                    ch.grown_reps.insert(r);
                    pull_parents(&self.rev, r, &mut ch.collapse_pulls);
                }
            } else {
                self.parent.insert(x, r);
                ch.merges.push((x, r));
                self.pts.remove(&x);
                self.frozen.remove(&x);
                if x_grew || ch.grown_reps.remove(&x) {
                    ch.grown_merged.insert(x);
                    pull_parents(&self.rev, x, &mut ch.collapse_pulls);
                }
            }
        }
    }

    /// Move the edges of the cycle's members onto representative `r`, dropping the edges inside
    /// the cycle, so that `fwd` and `rev` stay acyclic.
    fn redirect_edges(&mut self, r: TokId, cycle_list: &[TokId], cycle_set: &FxHashSet<TokId>) {
        for &x in cycle_list {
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
        for edges in [&mut self.fwd, &mut self.rev] {
            if let Some(r_edges) = edges.get_mut(&r) {
                r_edges.retain(|c| !cycle_set.contains(c));
                if r_edges.is_empty() {
                    edges.remove(&r);
                }
            }
        }
    }

    /// Push newly arrived tokens up through `rev` until every ancestor already holds them.
    ///
    /// Each ancestor that grew is added to `grown_set` and its `frozen` copy dropped. `queue`
    /// holds the `(rep, tokens)` pairs still to add, and is consumed.
    fn propagate(&mut self, queue: &mut Vec<(TokId, Vec<TokId>)>, grown_set: &mut FxHashSet<TokId>) {
        while let Some((node, incoming)) = queue.pop() {
            let cap = incoming.len();
            let added = add_new(&mut self.pts, node, incoming, cap);
            if added.is_empty() {
                continue;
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

/// The changes one `add_with_boxes` call accumulates, returned as a `BoxUpdate`.
#[derive(Default)]
struct Changes {
    /// active representatives whose transitive closure grew
    grown_reps: FxHashSet<TokId>,
    /// `(old_rep, new_rep)` pairs collapsed, in order
    merges: Vec<(TokId, TokId)>,
    /// collapsed representatives whose closure grew when they were merged
    grown_merged: FxHashSet<TokId>,
    /// `(parent, rep)` pairs: `parent` must receive the contents a collapse gave `rep`
    collapse_pulls: Vec<(TokId, TokId)>,
}

/// Add `toks` to `pts[rep]`, creating the set when it has none, and return the tokens it did
/// not hold before, in order. An empty set is never stored.
///
/// cap  the capacity of a new set (the number of tokens)
#[inline]
fn add_new(
    pts: &mut FxHashMap<TokId, FxHashSet<TokId>>,
    rep: TokId,
    toks: impl IntoIterator<Item = TokId>,
    cap: usize,
) -> Vec<TokId> {
    let mut added: Vec<TokId> = Vec::new();
    if let Some(set) = pts.get_mut(&rep) {
        for t in toks {
            if set.insert(t) {
                added.push(t);
            }
        }
    } else {
        let mut set = FxHashSet::with_capacity_and_hasher(cap, Default::default());
        for t in toks {
            if set.insert(t) {
                added.push(t);
            }
        }
        if !set.is_empty() {
            pts.insert(rep, set);
        }
    }
    added
}
