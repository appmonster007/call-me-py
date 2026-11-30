//! `Key` and `Table`: dense tables indexed by the `u32` handles of the model, which hold most
//! of the tables of `State`.

use std::marker::PhantomData;

use crate::model::{ClassId, FuncId, NodeId, TokId};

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
