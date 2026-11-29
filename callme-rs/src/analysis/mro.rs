//! Method resolution orders of classes whose base classes are not all known for sure.
//!
//! A base expression may evaluate to one of several classes (`Base = A if c else B`), or to a
//! class or to something that is not a user class (`A if c else object`). `State::bases` keeps
//! one slot per base expression, holding its alternatives, and `compute_mro` gives one C3
//! linearisation per choice of an alternative in each slot. An ordinary class has a single one.

use std::sync::Arc;

use super::state::Table;
use crate::model::ClassId;

/// Linearisations kept per class; past it, one merged order in which nothing hides.
pub const MAX_ORDERS: usize = 16;

/// What one base expression may be: classes, and None for a value that is no user class.
pub type Slot = Vec<Option<ClassId>>;

/// The orders in which an attribute lookup on one class may visit the classes.
///
/// ```text
/// orders  one C3 linearisation per choice of base classes, each starting with the class
///         itself
/// merged  every class in `orders`, each once, in the order first seen
/// exact   false when there would be more than `MAX_ORDERS` linearisations: `orders` is then
///         the single merged order, in which no class hides the attributes of another
/// ```
#[derive(Debug)]
#[allow(missing_docs)]
pub struct Mro {
    pub orders: Vec<Arc<[ClassId]>>,
    pub merged: Arc<[ClassId]>,
    pub exact: bool,
}

impl Mro {
    /// Return the one order of an ordinary class (exact, with one linearisation), if it is one.
    #[inline]
    pub fn single(&self) -> Option<&[ClassId]> {
        if self.exact && self.orders.len() == 1 { Some(&self.orders[0]) } else { None }
    }
}

/// Return the MROs of `cls` from the base slots known so far.
///
/// A cyclic hierarchy, which only stale values can produce, is cut where it closes. When C3
/// finds no consistent order, it takes the next class depth first instead of failing.
pub fn compute_mro(cls: ClassId, bases: &Table<ClassId, Vec<Slot>>) -> Mro {
    match orders(cls, bases, &mut Vec::new()) {
        Some(orders) => {
            let mut merged: Vec<ClassId> = Vec::new();
            for &c in orders.iter().flatten() {
                if !merged.contains(&c) {
                    merged.push(c);
                }
            }
            Mro { orders: orders.into_iter().map(Arc::from).collect(), merged: Arc::from(merged), exact: true }
        }
        None => {
            let merged: Arc<[ClassId]> = Arc::from(merged_order(cls, bases, &mut Vec::new()));
            Mro { orders: vec![merged.clone()], merged, exact: false }
        }
    }
}

/// Return the linearisations of `cls`, or None if there are more than `MAX_ORDERS`.
///
/// ```text
/// visiting  the classes on the current path; a base among them is left out
/// ```
fn orders(cls: ClassId, bases: &Table<ClassId, Vec<Slot>>, visiting: &mut Vec<ClassId>) -> Option<Vec<Vec<ClassId>>> {
    let slots = match bases.get(cls) {
        Some(s) if !s.is_empty() => s,
        _ => return Some(vec![vec![cls]]),
    };
    visiting.push(cls);
    // per slot, each base's orders; an empty order for no base
    let mut choices: Vec<Vec<Vec<ClassId>>> = Vec::with_capacity(slots.len());
    for slot in slots {
        let mut opts: Vec<Vec<ClassId>> = Vec::new();
        for &b in slot {
            let sub = match b {
                Some(b) if !visiting.contains(&b) => match orders(b, bases, visiting) {
                    Some(sub) => sub,
                    None => {
                        visiting.pop();
                        return None;
                    }
                },
                _ => vec![Vec::new()],
            };
            for o in sub {
                if !opts.contains(&o) {
                    opts.push(o);
                }
            }
        }
        if opts.is_empty() {
            opts.push(Vec::new());
        }
        choices.push(opts);
    }
    visiting.pop();
    choices.iter().try_fold(1usize, |n, c| n.checked_mul(c.len()).filter(|&n| n <= MAX_ORDERS))?;
    let mut out: Vec<Vec<ClassId>> = Vec::new();
    let mut idx = vec![0usize; choices.len()]; // one choice per slot, the last varying fastest
    loop {
        let mut seqs: Vec<Vec<ClassId>> = Vec::new();
        let mut heads: Vec<ClassId> = Vec::new();
        for (opts, &i) in choices.iter().zip(&idx) {
            // a base chosen in two slots counts once
            if let Some(&h) = opts[i].first()
                && !heads.contains(&h)
            {
                heads.push(h);
                seqs.push(opts[i].clone());
            }
        }
        seqs.push(heads);
        let order = c3(cls, seqs);
        if !out.contains(&order) {
            out.push(order);
        }
        let mut k = choices.len();
        loop {
            if k == 0 {
                return Some(out);
            }
            k -= 1;
            idx[k] += 1;
            if idx[k] < choices[k].len() {
                break;
            }
            idx[k] = 0;
        }
    }
}

/// Return one linearisation of `cls` that takes every alternative of every slot as a base.
fn merged_order(cls: ClassId, bases: &Table<ClassId, Vec<Slot>>, visiting: &mut Vec<ClassId>) -> Vec<ClassId> {
    let mut flat: Vec<ClassId> = Vec::new();
    for &b in bases.get(cls).into_iter().flatten().flatten().flatten() {
        if !visiting.contains(&b) && !flat.contains(&b) {
            flat.push(b);
        }
    }
    if flat.is_empty() {
        return vec![cls];
    }
    visiting.push(cls);
    let mut seqs: Vec<Vec<ClassId>> = flat.iter().map(|&b| merged_order(b, bases, visiting)).collect();
    visiting.pop();
    seqs.push(flat);
    c3(cls, seqs)
}

/// Merge the base linearisations and the list of bases in `seqs` after `cls`, as C3 does.
///
/// Where no class can come next consistently, the head of the first remaining sequence is
/// taken.
fn c3(cls: ClassId, mut seqs: Vec<Vec<ClassId>>) -> Vec<ClassId> {
    let mut out = vec![cls];
    loop {
        seqs.retain(|s| !s.is_empty());
        if seqs.is_empty() {
            return out;
        }
        let cand =
            seqs.iter().map(|s| s[0]).find(|h| !seqs.iter().any(|other| other[1..].contains(h))).unwrap_or(seqs[0][0]); // inconsistent hierarchy: safe DFS fallback
        if !out.contains(&cand) {
            out.push(cand);
        }
        for s in &mut seqs {
            if s.first() == Some(&cand) {
                s.remove(0);
            }
        }
    }
}
