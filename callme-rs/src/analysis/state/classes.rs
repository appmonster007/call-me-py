//! Layer 2 of the state: class namespaces and the class hierarchy: bases, builtin container
//! bases, metaclasses, the MROs a class may have, and attribute lookup along them.

use std::sync::Arc;

use super::State;
use crate::analysis::mro::{Mro, Slot, compute_mro};
use crate::analysis::readers::DepKey;
use crate::model::{ClassId, ValBuilder, Vals};
use crate::name;
use crate::syntax::Name;

impl State {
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
            self.deref_memo.evict_hier(cls, self.deps.as_deref_mut());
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
                self.deref_memo.evict_with_insts(self.deps.as_deref_mut());
            }
            self.deref_memo.evict_hier(cls, self.deps.as_deref_mut());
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
}
