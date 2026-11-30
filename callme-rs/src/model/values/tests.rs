//! Tests of the value tables: interning of token sets and contexts, nesting depth, and the
//! lookups that must not intern.

use super::*;
use crate::model::ids::FuncId;

#[test]
fn values_are_interned_sets() {
    let mut v = Values::new();
    let a = v.tok(Token::Module(Name::new("a")));
    let b = v.tok(Token::Module(Name::new("b")));
    assert_eq!(a, v.tok(Token::Module(Name::new("a"))));
    let sa = v.single(a);
    let sb = v.single(b);
    let ab = v.union(sa, sb);
    assert_eq!(ab, v.union(sb, sa));
    assert_eq!(ab, v.of(vec![b, a, b]));
    assert!(v.subset(sa, ab) && !v.subset(ab, sa));
    assert_eq!(v.union(ab, sa), ab);
    assert_eq!(v.union(EMPTY, sb), sb);
}

#[test]
fn depth_counts_nesting() {
    let mut v = Values::new();
    let f = v.closure(FuncId(0), None, 0);
    let sf = v.single(f);
    let p =
        v.tok(Token::Builtin { name: Name::new("<partial>"), bound: Arc::from(vec![sf]), bound_kw: Arc::from(vec![]) });
    let sp = v.single(p);
    let pp =
        v.tok(Token::Builtin { name: Name::new("<partial>"), bound: Arc::from(vec![sp]), bound_kw: Arc::from(vec![]) });
    assert_eq!((v.depth(f), v.depth(p), v.depth(pp)), (0, 1, 2));
}

#[test]
fn val_builder_interns_once() {
    let mut v = Values::new();
    let singles: Vec<Vals> = (0..20)
        .map(|i| {
            let t = v.tok(Token::Module(Name::new(&format!("m{i}"))));
            v.single(t)
        })
        .collect();
    let before = v.vals_count();
    let mut b = ValBuilder::new();
    for &s in &singles {
        b.push(s);
        b.push(s); // consecutive repeat
    }
    let merged = b.finish(&mut v);
    assert_eq!(v.len(merged), 20);
    // Only the final union is interned (no intermediate sets)
    assert_eq!(v.vals_count(), before + 1);
}

#[test]
fn subset_binary_search_matches_linear() {
    let mut v = Values::new();
    let toks: Vec<TokId> = (0..200).map(|i| v.tok(Token::Module(Name::new(&format!("k{i}"))))).collect();
    let big = v.of(toks.clone());
    let first = v.single(toks[0]);
    let mid = v.of(vec![toks[1], toks[100], toks[199]]);
    let extra_tok = v.tok(Token::Module(Name::new("missing")));
    let missing = v.of(vec![toks[50], extra_tok]);
    assert!(v.subset(first, big));
    assert!(v.subset(mid, big));
    assert!(!v.subset(missing, big));
    assert!(!v.subset(big, mid));
}

#[test]
fn find_ctx_and_find_node_do_not_intern() {
    let mut v = Values::new();
    let t = v.tok(Token::Module(Name::new("x")));
    let sv = v.single(t);
    let params = [(Name::new("a"), sv)];
    assert_eq!(v.find_ctx(&params, None, false), None);
    assert_eq!(v.find_node(FuncId(0), &params, None, false), None);
    let c = v.ctx(&params, None, false);
    assert_eq!(v.find_ctx(&params, None, false), Some(c));
    assert_eq!(v.find_node(FuncId(0), &params, None, false), None);
    let n = v.node(FuncId(0), c);
    assert_eq!(v.find_node(FuncId(0), &params, None, false), Some(n));
    // Re-interning hits the existing entry
    assert_eq!(v.ctx(&params, None, false), c);
}
