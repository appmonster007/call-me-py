//! `DerefMemo`: the results of `State::deref`, each kept until something it read grows.

use std::hash::Hash;

use rustc_hash::{FxHashMap, FxHashSet};

use crate::analysis::boxgraph::BoxGraph;
use crate::analysis::deps::Deps;
use crate::analysis::readers::DepKey;
use crate::model::{ClassId, TokId, Vals};

/// One memoised `State::deref` result and what it read.
#[derive(Clone, Debug)]
pub(super) struct DerefEntry {
    /// the result
    pub(super) res: Vals,
    /// the representative boxes whose contents it holds (`BoxGraph::find`)
    pub(super) boxes: Box<[TokId]>,
    /// whether the input held an instance with an allocation site
    pub(super) has_inst: bool,
    /// every class that may be in the MROs of those instances; empty while no class had a
    /// builtin container base, since the instances then stand for no container
    pub(super) hier_classes: Box<[ClassId]>,
}

impl DerefEntry {
    /// Record in `d` the reads that made this result, the one for `vals`, unless the visit in
    /// progress has recorded them already.
    ///
    /// ```text
    /// no_builtin_bases  no class has a builtin container base yet
    /// ```
    pub(super) fn replay_reads(&self, vals: Vals, d: &mut Deps, graph: &BoxGraph, no_builtin_bases: bool) {
        if (self.boxes.is_empty() && !self.has_inst) || d.mark_deref_seen(vals) {
            return;
        }
        if self.has_inst {
            if !self.hier_classes.is_empty() {
                for &c in self.hier_classes.iter() {
                    d.read(DepKey::Hierarchy(c));
                }
            } else if no_builtin_bases {
                d.read_builtin_bases();
            }
        }
        for &b in self.boxes.iter() {
            d.read(DepKey::Heap(graph.find_ro(b)));
        }
    }
}

/// The memoised results of `State::deref`, indexed by what each one read.
///
/// A result is evicted when one of its boxes grows or is merged into a grown SCC, when the
/// hierarchy of one of its classes grows, and, for a result with instances computed while no
/// class had a builtin container base, when the first such base appears. Evicting a result
/// also forgets that the visit in progress recorded its reads (`Deps::clear_deref_seen`), so
/// the next lookup records them again.
#[derive(Clone, Debug, Default)]
pub(super) struct DerefMemo {
    /// the memo itself
    results: FxHashMap<Vals, DerefEntry>,
    /// per representative box, the results that hold its contents
    by_box: FxHashMap<TokId, Vec<Vals>>,
    /// per class, the results whose instances may have it in their MROs
    by_hier: FxHashMap<ClassId, Vec<Vals>>,
    /// the results with instances computed while no class had a builtin container base
    with_insts: FxHashSet<Vals>,
}

impl DerefMemo {
    /// Return the memoised result for `vals`.
    #[inline]
    pub(super) fn get(&self, vals: Vals) -> Option<&DerefEntry> {
        self.results.get(&vals)
    }

    /// Return True if a result for `vals` is memoised.
    #[cfg(test)]
    pub(super) fn contains(&self, vals: Vals) -> bool {
        self.results.contains_key(&vals)
    }

    /// Memoise `entry` as the result for `vals`, indexed by the boxes and classes it read.
    pub(super) fn add(&mut self, vals: Vals, entry: DerefEntry) {
        for &b in entry.boxes.iter() {
            index(&mut self.by_box, b, vals);
        }
        if entry.has_inst {
            if !entry.hier_classes.is_empty() {
                for &c in entry.hier_classes.iter() {
                    index(&mut self.by_hier, c, vals);
                }
            } else {
                self.with_insts.insert(vals);
            }
        }
        self.results.insert(vals, entry);
    }

    /// Evict the results that hold the contents of representative box `b`.
    pub(super) fn evict_box(&mut self, b: TokId, deps: Option<&mut Deps>) {
        if let Some(affected) = self.by_box.remove(&b) {
            drop_results(&mut self.results, affected, deps);
        }
    }

    /// Evict the results whose instances may have `cls` in their MROs.
    pub(super) fn evict_hier(&mut self, cls: ClassId, deps: Option<&mut Deps>) {
        if let Some(affected) = self.by_hier.remove(&cls) {
            drop_results(&mut self.results, affected, deps);
        }
    }

    /// Evict the results with instances computed while no class had a builtin container base.
    pub(super) fn evict_with_insts(&mut self, deps: Option<&mut Deps>) {
        if !self.with_insts.is_empty() {
            drop_results(&mut self.results, self.with_insts.drain(), deps);
        }
    }

    /// Index the results that read box `old` under `rep`, the SCC it was merged into.
    pub(super) fn move_box(&mut self, old: TokId, rep: TokId) {
        if let Some(affected) = self.by_box.remove(&old) {
            let dst = self.by_box.entry(rep).or_default();
            for v in affected {
                if self.results.contains_key(&v) && dst.last() != Some(&v) {
                    dst.push(v);
                }
            }
        }
    }

    /// Forget every result.
    pub(super) fn clear(&mut self) {
        self.results.clear();
        self.by_box.clear();
        self.by_hier.clear();
        self.with_insts.clear();
    }
}

/// Remove the results for `affected` from `results`, and their marks in `deps`.
fn drop_results(
    results: &mut FxHashMap<Vals, DerefEntry>,
    affected: impl IntoIterator<Item = Vals>,
    mut deps: Option<&mut Deps>,
) {
    for v in affected {
        results.remove(&v);
        if let Some(d) = deps.as_deref_mut() {
            d.clear_deref_seen(v);
        }
    }
}

/// Add `vals` to the list that `index` holds under `key`, unless it was the last one added.
fn index<K: Hash + Eq>(index: &mut FxHashMap<K, Vec<Vals>>, key: K, vals: Vals) {
    let v = index.entry(key).or_default();
    if v.last() != Some(&vals) {
        v.push(vals);
    }
}
