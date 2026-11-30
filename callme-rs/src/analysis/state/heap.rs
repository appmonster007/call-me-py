//! Layer 3 of the state: the heap: what is stored into each container `Box`, the keys of
//! dicts, and `deref`, which follows the containers held by containers.

use rustc_hash::FxHashSet;

use super::State;
use super::memo::DerefEntry;
use crate::analysis::readers::DepKey;
use crate::model::{Alloc, ClassId, EMPTY, TokId, Token, ValBuilder, Vals, is_widen_kind, keys_box};
use crate::name;
use crate::stubs::defaultdict_hook;

impl State {
    /// Rebuild the incremental box-inclusion graph from `self.heap` and clear `deref` caches.
    ///
    /// Called after deserialising `State::heap` directly (e.g. `persist::state_from_json`).
    pub fn rebuild_box_graph(&mut self) {
        self.heap_acc.flush_all(&mut self.heap, &mut self.values, false);
        self.box_graph.rebuild(&self.heap, &self.values);
        self.deref_memo.clear();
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
                    self.deref_memo.evict_box(old, self.deps.as_deref_mut());
                    self.grew(DepKey::Heap(old));
                } else {
                    self.deref_memo.move_box(old, rep);
                }
                if let Some(d) = self.deps.as_deref_mut() {
                    d.merge_heap(old, rep);
                }
            }
        }
        for &rep in &upd.grown_reps {
            self.deref_memo.evict_box(rep, self.deps.as_deref_mut());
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

    /// Return `vals` plus everything stored into the containers it holds, transitively.
    ///
    /// Containers found among the stored values are read too, so a list of lists yields the
    /// elements of both. An instance of a container subclass adds the boxes it stands for
    /// (`backing_boxes`) and their contents. Internal widening boxes (`is_widen_kind`) are
    /// expanded and stripped from the result so they do not leak into user values or
    /// contexts. The contents of each container are kept up to date, cycles collapsed, in
    /// `box_graph`, and each result is memoised (`DerefMemo`) until something it read grows.
    /// The worklist solver records those reads on every visit that asks for the result.
    pub fn deref(&mut self, vals: Vals) -> Vals {
        if vals == EMPTY {
            return EMPTY;
        }
        {
            // the common case of a value that holds no container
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
        if let Some(entry) = self.deref_memo.get(vals) {
            if let Some(d) = self.deps.as_deref_mut() {
                entry.replay_reads(vals, d, &self.box_graph, self.builtin_bases.is_empty());
            }
            return entry.res;
        }
        self.deref_new(vals)
    }

    /// Return `deref(vals)` for `vals` that has no memoised result, and memoise it.
    fn deref_new(&mut self, vals: Vals) -> Vals {
        let mut boxes: Vec<TokId> = Vec::new();
        let mut has_widen = false;
        let mut insts: Vec<(ClassId, Alloc)> = Vec::new();
        for &t in self.values.slice(vals) {
            match *self.values.get(t) {
                Token::Box { kind, .. } => {
                    boxes.push(t);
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
                boxes.extend_from_slice(&backing);
            } else if let Some(d) = self.deps.as_deref_mut() {
                d.read_builtin_bases();
            }
        }
        let hier_classes = hier_classes.into_boxed_slice();
        if boxes.is_empty() {
            self.memoise_deref(vals, vals, Vec::new(), has_inst, hier_classes);
            return vals;
        }
        let mut reps: Vec<TokId> = Vec::with_capacity(boxes.len());
        let res = if let [b] = boxes[..] {
            let r = self.box_graph.find(b);
            reps.push(r);
            let pts = self.box_graph.frozen_of(r, &mut self.values);
            if pts != EMPTY && self.values.len(vals) == 1 && backing.is_empty() {
                // `vals` is this one box: what it reaches, plus the box itself (there already if
                // it reaches itself) unless it is a widening box
                if has_widen || self.box_graph.contains_tok(r, b) { pts } else { self.values.union(pts, vals) }
            } else {
                let mut acc = self.deref_base(vals, has_widen, backing);
                acc.push(pts);
                acc.finish(&mut self.values)
            }
        } else {
            let mut rep_set: Option<FxHashSet<TokId>> = None;
            for b in boxes {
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
                        rep_set = Some(reps.iter().copied().collect()); // past 16, a set is faster
                    }
                }
            }
            let mut acc = self.deref_base(vals, has_widen, backing);
            for &r in &reps {
                let pts = self.box_graph.frozen_of(r, &mut self.values);
                acc.push(pts);
            }
            acc.finish(&mut self.values)
        };
        self.memoise_deref(vals, res, reps, has_inst, hier_classes);
        res
    }

    /// Start a union of `vals`, without its widening boxes, and the `backing` boxes.
    ///
    /// ```text
    /// has_widen  `vals` holds a widening box (`is_widen_kind`)
    /// ```
    fn deref_base(&mut self, vals: Vals, has_widen: bool, backing: Vec<TokId>) -> ValBuilder {
        let mut acc = ValBuilder::new();
        let base = if has_widen {
            self.values.filter(vals, |v, t| !matches!(v.get(t), Token::Box { kind, .. } if is_widen_kind(kind)))
        } else {
            vals
        };
        acc.push(base);
        if !backing.is_empty() {
            let extra = self.values.of(backing);
            acc.push(extra);
        }
        acc
    }

    /// Memoise `res` as `deref(vals)`, recording its reads for the visit in progress.
    ///
    /// ```text
    /// reps          the representative boxes whose contents `res` holds
    /// has_inst      `vals` holds an instance with an allocation site
    /// hier_classes  the classes that may be in the MROs of those instances
    /// ```
    fn memoise_deref(&mut self, vals: Vals, res: Vals, reps: Vec<TokId>, has_inst: bool, hier_classes: Box<[ClassId]>) {
        if let Some(d) = self.deps.as_deref_mut() {
            for &r in &reps {
                d.read(DepKey::Heap(r));
            }
            if !reps.is_empty() || has_inst {
                d.mark_deref_seen(vals);
            }
        }
        let entry = DerefEntry { res, boxes: reps.into_boxed_slice(), has_inst, hier_classes };
        self.deref_memo.add(vals, entry);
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
}
