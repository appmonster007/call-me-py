//! Tests of the `deref` memo and the box graph behind it.

use super::State;
use crate::frontend::build_program;
use crate::model::{Alloc, Token};
use crate::name;

#[test]
fn targeted_deref_cache_eviction() {
    let prog = build_program("class A: pass\nclass B: pass\nclass L(list): pass\n", "deref.py").unwrap();
    let cls_by_name = |want: &str| prog.classes.iter().find(|c| c.sym.name() == want).unwrap().id;
    let cls_a = cls_by_name("A");
    let cls_b = cls_by_name("B");
    let cls_l = cls_by_name("L");
    let mut st = State::new(16, Some(prog.fingerprint.clone()), true);
    let b1 = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 1, col: 0 } });
    let b2 = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 2, col: 0 } });
    let v1 = st.values.single(b1);
    let v2 = st.values.single(b2);
    let t1 =
        st.values.tok(Token::Builtin { name: name!("<t1>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });
    let t2 =
        st.values.tok(Token::Builtin { name: name!("<t2>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });
    let tok1 = st.values.single(t1);
    let tok2 = st.values.single(t2);

    assert_eq!(st.deref(v1), v1);
    assert_eq!(st.deref(v2), v2);
    assert!(st.deref_memo.contains(v1) && st.deref_memo.contains(v2));

    st.add_heap(b1, tok1);
    assert!(!st.deref_memo.contains(v1));
    assert!(st.deref_memo.contains(v2)); // unrelated box stays cached
    let expected_v1 = st.values.union(v1, tok1);
    assert_eq!(st.deref(v1), expected_v1);

    // Multi-token values holding instances with builtin_bases non-empty evict per hierarchy class
    st.add_builtin_bases(cls_l, &[name!("list")]);
    assert!(st.deref_memo.contains(v2));
    let ia = st.values.tok(Token::Instance { cls: cls_a, alloc: Some(Alloc { func: prog.module, line: 3, col: 0 }) });
    let ib = st.values.tok(Token::Instance { cls: cls_b, alloc: Some(Alloc { func: prog.module, line: 4, col: 0 }) });
    let via = st.values.single(ia);
    let vib = st.values.single(ib);
    assert_eq!(st.deref(via), via);
    assert_eq!(st.deref(vib), vib);
    assert!(st.deref_memo.contains(via) && st.deref_memo.contains(vib));

    st.add_bases(cls_a, &[vec![Some(cls_l)]]);
    assert!(!st.deref_memo.contains(via));
    assert!(st.deref_memo.contains(vib));
    let ba = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 3, col: 0 } });
    st.add_heap(ba, tok2);
    let got = st.deref(via);
    assert!(st.values.subset(tok2, got));
}

#[test]
fn box_graph_cycle_collapse_suppression_and_binop() {
    use super::Deps;
    use crate::analysis::{SolveOptions, Solver, solve, step};
    use crate::output::{state_from_json, state_to_json};

    let prog = build_program("def f1(): pass\ndef f2(): pass\n", "bg.py").unwrap();
    let mut st = State::new(16, Some(prog.fingerprint.clone()), true);
    st.deps = Some(Box::new(Deps::default()));

    let a = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 1, col: 0 } });
    let b = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 2, col: 0 } });
    let c = st.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 3, col: 0 } });
    let w =
        st.values.tok(Token::Box { kind: name!("widen:partial"), alloc: Alloc { func: prog.module, line: 4, col: 0 } });
    let t1 =
        st.values.tok(Token::Builtin { name: name!("<t1>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });
    let t2 =
        st.values.tok(Token::Builtin { name: name!("<t2>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });
    let t3 =
        st.values.tok(Token::Builtin { name: name!("<t3>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });
    let tw =
        st.values.tok(Token::Builtin { name: name!("<w>"), bound: Vec::new().into(), bound_kw: Vec::new().into() });

    let vt1 = st.values.single(t1);
    let vt2 = st.values.single(t2);
    let vt3 = st.values.single(t3);
    let vtw = st.values.single(tw);
    let va = st.values.single(a);
    let vb = st.values.single(b);
    let vc = st.values.single(c);
    let vw = st.values.single(w);

    let ctx_a = st.values.ctx(&[(name!("k"), vt1)], None, false);
    let ctx_b = st.values.ctx(&[(name!("k"), vt2)], None, false);
    let n_a = st.values.node(prog.module, ctx_a);
    let n_b = st.values.node(prog.module, ctx_b);

    let bc = st.values.of(vec![c, t2]);
    st.add_heap(c, vt1);
    st.add_heap(b, bc);
    st.add_heap(a, vb);
    let exp_a = st.values.of(vec![a, b, c, t1, t2]);
    assert_eq!(st.deref(va), exp_a);

    // Subscribe n_a to a and n_b to b
    st.deps.as_deref_mut().unwrap().set_current(Some(n_a));
    assert_eq!(st.deref(va), exp_a);
    st.deps.as_deref_mut().unwrap().set_current(Some(n_b));
    let exp_b = st.values.of(vec![b, c, t1, t2]);
    assert_eq!(st.deref(vb), exp_b);
    let mut stale = Vec::new();
    st.deps.as_deref_mut().unwrap().take_stale(&mut stale);

    // Redundant add: storing t1 directly into a does NOT grow closure(a) -> no wakeup or eviction
    st.add_heap(a, vt1);
    st.deps.as_deref_mut().unwrap().take_stale(&mut stale);
    assert!(stale.is_empty());
    assert!(st.deref_memo.contains(va));

    // Close cycle c -> a (a -> b -> c -> a): all three collapse to one rep
    st.add_heap(c, va);
    let ra = st.box_graph.find(a);
    assert_eq!(ra, st.box_graph.find(b));
    assert_eq!(ra, st.box_graph.find(c));
    assert_eq!(st.deref(va), exp_a);
    assert_eq!(st.deref(vb), exp_a);
    assert_eq!(st.deref(vc), exp_a);
    st.deps.as_deref_mut().unwrap().take_stale(&mut stale);
    assert!(stale.contains(&n_b));

    // Future growth on c wakes BOTH n_a and n_b (readers merged onto shared rep)
    st.add_heap(c, vt3);
    st.deps.as_deref_mut().unwrap().take_stale(&mut stale);
    assert!(stale.contains(&n_a) && stale.contains(&n_b));

    // Widen box contents propagate upward while widen box itself is stripped
    st.add_heap(a, vw);
    st.add_heap(w, vtw);
    let res = st.deref(vb);
    assert!(st.values.subset(vtw, res) && !st.values.subset(vw, res));

    // Persist round-trip rebuilds box graph cleanly
    st.deps = None;
    let json = state_to_json(&st, &prog);
    let mut loaded = state_from_json(&prog, &json).unwrap();
    let lb = loaded.values.tok(Token::Box { kind: name!("list"), alloc: Alloc { func: prog.module, line: 2, col: 0 } });
    let lvb = loaded.values.single(lb);
    let lres = loaded.deref(lvb);
    assert_eq!(loaded.values.len(lres), st.values.len(res));

    // End-to-end cyclic container + BinOp parity with rounds
    let src = r#"
def f1(): pass
def f2(): pass

a = []
b = []
a.append(b)
b.append(a)
a.append(f1)

def concat():
    c = a + []
    for x in c:
        if callable(x):
            x()
    return c

res = concat()

def mutate():
    a.append(a)
    b.append(f2)

mutate()
for x in res:
    if callable(x):
        x()
"#;
    let prog2 = build_program(src, "cycle_binop.py").unwrap();
    let wl = solve(&prog2, None, &SolveOptions { solver: Solver::Worklist, ..Default::default() }, None).unwrap();
    let rd = solve(&prog2, None, &SolveOptions { solver: Solver::Rounds, ..Default::default() }, None).unwrap();
    let mut recheck = wl.copy();
    step(&prog2, &mut recheck);
    assert!(!recheck.changed);
    assert!(wl.same_result(&rd));
}
