//! Scoped-thread helpers for the steps of a run that parallelise.
//!
//! The analysis itself is sequential. Before and after it the work splits into independent
//! jobs: the files of one import wave (`frontend::loader`), one CFG per function
//! (`frontend::builder`), and node labels, call sites, sorting and text formatting
//! (`output::callgraph`, `output::export`). Each helper returns its results in input order, so
//! every id and every output byte is the same as with one thread. Callers decide when a step
//! is big enough to be worth spawning threads for (a few microseconds each).

use std::cmp::Ordering;
use std::num::NonZeroUsize;
use std::sync::OnceLock;
use std::sync::atomic::{self, AtomicUsize};
use std::thread;

/// Slices shorter than this are sorted on the current thread by `sort_by`.
const SORT_SPLIT_MIN: usize = 1024;

/// Return the number of threads to use: the available parallelism, read once.
pub fn workers() -> usize {
    static WORKERS: OnceLock<usize> = OnceLock::new();
    *WORKERS.get_or_init(|| thread::available_parallelism().map_or(1, NonZeroUsize::get))
}

/// Return `[f(0), f(1), ..., f(len - 1)]`, computed on up to `workers()` threads if `parallel`.
///
/// Threads claim `chunk` consecutive indices at a time from a shared counter, so jobs of
/// uneven cost balance out, and the results are put back in index order. The current thread
/// works too. A panic in `f` is resumed on the current thread.
pub fn map<T: Send>(len: usize, chunk: usize, parallel: bool, f: impl Fn(usize) -> T + Sync) -> Vec<T> {
    let chunk = chunk.max(1);
    let threads = if parallel { workers().min(len.div_ceil(chunk)) } else { 1 };
    if threads <= 1 {
        return (0..len).map(f).collect();
    }
    let next = AtomicUsize::new(0);
    let work = || {
        let mut done = Vec::new();
        loop {
            let start = next.fetch_add(chunk, atomic::Ordering::Relaxed);
            if start >= len {
                return done;
            }
            done.extend((start..(start + chunk).min(len)).map(|i| (i, f(i))));
        }
    };
    let batches = thread::scope(|s| {
        let handles: Vec<_> = (1..threads).map(|_| s.spawn(work)).collect();
        let mut batches = vec![work()];
        batches.extend(handles.into_iter().map(|h| h.join().unwrap_or_else(|e| std::panic::resume_unwind(e))));
        batches
    });
    let mut slots: Vec<Option<T>> = (0..len).map(|_| None).collect();
    for (i, x) in batches.into_iter().flatten() {
        slots[i] = Some(x);
    }
    slots.into_iter().map(|x| x.expect("every index was claimed")).collect()
}

/// Return `(a(), b())`, running `a` on another thread if `parallel`.
pub fn join<A: Send, B>(parallel: bool, a: impl FnOnce() -> A + Send, b: impl FnOnce() -> B) -> (A, B) {
    if !parallel {
        return (a(), b());
    }
    thread::scope(|s| {
        let ha = s.spawn(a);
        let rb = b();
        (ha.join().unwrap_or_else(|e| std::panic::resume_unwind(e)), rb)
    })
}

/// Sort `slice` by `cmp`, sorting halves of long slices on separate threads and merging them.
///
/// The halves are split until there is one per thread or they are shorter than
/// `SORT_SPLIT_MIN`, and each is sorted with `sort_unstable_by`, so the order of equal
/// elements is unspecified, as with `sort_unstable_by`.
pub fn sort_by<T: Copy + Send + Sync>(slice: &mut [T], cmp: &(impl Fn(&T, &T) -> Ordering + Sync)) {
    // ceil(log2(workers)): the number of halvings that gives each thread a part
    let depth = (usize::BITS - (workers().max(1) - 1).leading_zeros()) as usize;
    sort_split(slice, depth, cmp);
}

/// Sort `slice`, splitting it `depth` more times (see `sort_by`).
fn sort_split<T: Copy + Send + Sync>(slice: &mut [T], depth: usize, cmp: &(impl Fn(&T, &T) -> Ordering + Sync)) {
    if slice.len() < SORT_SPLIT_MIN || depth == 0 {
        slice.sort_unstable_by(cmp);
        return;
    }
    let (left, right) = slice.split_at_mut(slice.len() / 2);
    thread::scope(|s| {
        s.spawn(|| sort_split(left, depth - 1, cmp));
        sort_split(right, depth - 1, cmp);
    });
    let mut merged = Vec::with_capacity(slice.len());
    let (left, right) = slice.split_at(slice.len() / 2);
    let (mut i, mut j) = (0, 0);
    while i < left.len() && j < right.len() {
        if cmp(&left[i], &right[j]) == Ordering::Greater {
            merged.push(right[j]);
            j += 1;
        } else {
            merged.push(left[i]);
            i += 1;
        }
    }
    merged.extend_from_slice(&left[i..]);
    merged.extend_from_slice(&right[j..]);
    slice.copy_from_slice(&merged);
}

#[cfg(test)]
mod tests {
    use super::{join, map, sort_by};

    #[test]
    fn map_keeps_index_order() {
        for (len, chunk) in [(0, 1), (1, 4), (1000, 1), (1000, 7), (1000, 2000)] {
            let got = map(len, chunk, true, |i| i * 3);
            assert_eq!(got, (0..len).map(|i| i * 3).collect::<Vec<_>>());
        }
    }

    #[test]
    fn join_returns_both() {
        assert_eq!(join(true, || 1, || "b"), (1, "b"));
        assert_eq!(join(false, || 1, || "b"), (1, "b"));
    }

    #[test]
    fn sort_by_sorts_long_slices() {
        let mut xs: Vec<u64> = (0..20_000u64).map(|i| i.wrapping_mul(2_654_435_761) % 10_007).collect();
        let mut want = xs.clone();
        want.sort_unstable();
        sort_by(&mut xs, &Ord::cmp);
        assert_eq!(xs, want);
    }
}
