//! Layer 6 of the interpreter: operators. The dunders behind binary and unary operators,
//! comparisons, subscripts, f-string fields and augmented assignment.

use crate::model::{Alloc, EMPTY, SiteKind, TokId, Token, ValBuilder, Vals};
use crate::name;
use crate::stubs::{Kws, STUBS};
use crate::syntax::Name;
use crate::syntax::ast::{
    AugAssign, BinOp, CmpOp, Compare, Expr, FormattedValue, Operator, Subscript, UnaryOp, UnaryOpExpr,
};

use super::base::Interp;
use super::names::is_load;

/// Return the (normal, reflected, in-place) special methods of a binary operator.
pub fn binop_dunders(op: Operator) -> (Name, Name, Name) {
    match op {
        Operator::Add => (name!("__add__"), name!("__radd__"), name!("__iadd__")),
        Operator::Sub => (name!("__sub__"), name!("__rsub__"), name!("__isub__")),
        Operator::Mult => (name!("__mul__"), name!("__rmul__"), name!("__imul__")),
        Operator::MatMult => (name!("__matmul__"), name!("__rmatmul__"), name!("__imatmul__")),
        Operator::Div => (name!("__truediv__"), name!("__rtruediv__"), name!("__itruediv__")),
        Operator::FloorDiv => (name!("__floordiv__"), name!("__rfloordiv__"), name!("__ifloordiv__")),
        Operator::Mod => (name!("__mod__"), name!("__rmod__"), name!("__imod__")),
        Operator::Pow => (name!("__pow__"), name!("__rpow__"), name!("__ipow__")),
        Operator::LShift => (name!("__lshift__"), name!("__rlshift__"), name!("__ilshift__")),
        Operator::RShift => (name!("__rshift__"), name!("__rrshift__"), name!("__irshift__")),
        Operator::BitOr => (name!("__or__"), name!("__ror__"), name!("__ior__")),
        Operator::BitXor => (name!("__xor__"), name!("__rxor__"), name!("__ixor__")),
        Operator::BitAnd => (name!("__and__"), name!("__rand__"), name!("__iand__")),
    }
}

/// Return the special method of a unary operator other than `not`.
fn unaryop_dunder(op: UnaryOp) -> Option<Name> {
    match op {
        UnaryOp::UAdd => Some(name!("__pos__")),
        UnaryOp::USub => Some(name!("__neg__")),
        UnaryOp::Invert => Some(name!("__invert__")),
        UnaryOp::Not => None,
    }
}

/// Return the (normal, reflected) special methods of a comparison other than `in` / `is`.
fn cmp_dunders(op: CmpOp) -> Option<(Name, Name)> {
    match op {
        CmpOp::Eq => Some((name!("__eq__"), name!("__eq__"))),
        CmpOp::NotEq => Some((name!("__ne__"), name!("__ne__"))),
        CmpOp::Lt => Some((name!("__lt__"), name!("__gt__"))),
        CmpOp::LtE => Some((name!("__le__"), name!("__ge__"))),
        CmpOp::Gt => Some((name!("__gt__"), name!("__lt__"))),
        CmpOp::GtE => Some((name!("__ge__"), name!("__le__"))),
        CmpOp::Is | CmpOp::IsNot | CmpOp::In | CmpOp::NotIn => None,
    }
}

/// Return the container box kinds and whether the right operand contributes elements for `op`.
fn container_binop(op: Operator) -> Option<(&'static [&'static str], bool)> {
    match op {
        Operator::Add | Operator::Mult => Some((&["list", "deque"], true)),
        Operator::BitOr => Some((&["set", "dict"], true)),
        Operator::BitXor | Operator::BitAnd => Some((&["set"], true)),
        Operator::Sub => Some((&["set"], false)),
        _ => None,
    }
}

impl Interp<'_> {
    /// Read `val[slc]` at `outer`: call `__getitem__` on instances/stubs and deref containers.
    fn subscript_load(&mut self, val: Vals, slc: Vals, outer: &Expr) -> Vals {
        let site = self.site(outer, SiteKind::Op);
        let mut out = ValBuilder::new();
        let mut rest: Vec<TokId> = Vec::new();
        self.weak_depth += 1;
        for &t in self.toks(val).iter() {
            match self.tok(t) {
                Token::Instance { cls, .. } => {
                    let f = self.state.lookup_class_attr(cls, name!("__getitem__"), None);
                    if f != EMPTY {
                        let bound = self.bind_all(f, cls, t);
                        let r = self.apply(bound, &[slc], None, &Kws::default(), None, site);
                        out.push(r);
                        continue;
                    }
                }
                Token::Builtin { name, bound, bound_kw } => {
                    let full = Name::new(&format!("{name}.__getitem__"));
                    if STUBS.contains(full) {
                        let callee = self.one(Token::Builtin { name: full, bound, bound_kw });
                        let r = self.apply(callee, &[slc], None, &Kws::default(), None, site);
                        out.push(r);
                        continue;
                    }
                }
                _ => {}
            }
            rest.push(t);
        }
        self.weak_depth -= 1;
        let rest = self.state.values.of(rest);
        let d = self.state.deref(rest);
        out.push(d);
        out.finish(&mut self.state.values)
    }

    /// Evaluate `x[i]` when it is read: call `__getitem__` on instances that define it.
    ///
    /// Other values are containers, collapsed to their elements, so their value plus their
    /// stored contents is the result. A store or delete target gives `EMPTY`.
    pub fn e_subscript(&mut self, outer: &Expr, e: &Subscript) -> Vals {
        let slc = self.eval(&e.slice);
        let val = self.eval(&e.value);
        if !is_load(outer) {
            return EMPTY;
        }
        self.subscript_load(val, slc, outer)
    }

    /// Evaluate `a op b` via dunders and built-in container binary operators.
    ///
    /// Calls `a.__op__(b)`, or `b.__rop__(a)` when `a` does not define it. For container
    /// operators (`+`, `*`, `|`, `^`, `&`, `-`), combines the operand elements and allocates a
    /// fresh container `Box` when either operand holds a matching mutable container.
    pub fn e_binop(&mut self, outer: &Expr, e: &BinOp) -> Vals {
        let left = self.eval(&e.left);
        let right = self.eval(&e.right);
        let (op, rop, _) = binop_dunders(e.op);
        let site = self.site(outer, SiteKind::Op);
        let (mut found, mut out) = self.invoke_dunder(left, op, &[right], site);
        if !found {
            let (rf, rout) = self.invoke_dunder(right, rop, &[left], site);
            found = rf;
            out = rout;
        }
        if let Some((kinds, include_right)) = container_binop(e.op)
            && (left != EMPTY || right != EMPTY)
        {
            let src = if include_right { self.u(left, right) } else { left };
            let mut top_boxes: Vec<(TokId, Name)> = Vec::new();
            for &t in self.toks(src).iter() {
                if let Token::Box { kind, .. } = *self.state.values.get(t)
                    && kinds.contains(&&*kind)
                {
                    top_boxes.push((t, kind));
                }
            }
            if !top_boxes.is_empty() {
                let dl = self.state.deref(left);
                let elems = if include_right {
                    let dr = self.state.deref(right);
                    self.u(dl, dr)
                } else {
                    dl
                };
                let mut in_heap = ValBuilder::new();
                for &(b, _) in &top_boxes {
                    let stored = self.state.direct_heap_val(b);
                    in_heap.push(stored);
                }
                let in_heap = in_heap.finish(&mut self.state.values);
                let strip: Vec<TokId> = top_boxes
                    .iter()
                    .map(|&(b, _)| b)
                    .filter(|b| !self.state.values.slice(in_heap).contains(b))
                    .collect();
                let kept = self.state.values.filter(elems, |_, t| !strip.contains(&t));
                let mut new_boxes: Vec<TokId> = Vec::new();
                let alloc = Alloc::of(&site);
                for &(_, kind) in &top_boxes {
                    new_boxes.push(self.state.values.tok(Token::Box { kind, alloc }));
                }
                let nb = self.state.values.of(new_boxes);
                let combined = self.u(kept, nb);
                out = self.u(out, combined);
                let keys = self.state.dict_keys(src); // d1 | d2
                self.state.add_dict_keys(nb, keys);
            } else if !found {
                let dl = self.state.deref(left);
                let elems = if include_right {
                    let dr = self.state.deref(right);
                    self.u(dl, dr)
                } else {
                    dl
                };
                out = self.u(out, elems);
            }
        }
        out
    }

    /// Evaluate `-a`, `+a`, `~a` or `not a` by calling the matching special method.
    ///
    /// `not a` calls `__bool__`, or `__len__` when no class defines it, and returns `EMPTY`.
    pub fn e_unaryop(&mut self, outer: &Expr, e: &UnaryOpExpr) -> Vals {
        let v = self.eval(&e.operand);
        let site = self.site(outer, SiteKind::Op);
        let Some(dunder) = unaryop_dunder(e.op) else {
            let found = self.invoke_dunder_discard(v, name!("__bool__"), &[], site);
            if !found {
                self.invoke_dunder_discard(v, name!("__len__"), &[], site);
            }
            return EMPTY;
        };
        self.invoke_dunder(v, dunder, &[], site).1
    }

    /// Evaluate a comparison chain by calling the comparison methods; the result is `EMPTY`.
    ///
    /// Each `a op b` calls `a.__op__(b)`, or the reflected method of `b` when no instance has
    /// the first; `in` and `not in` call `b.__contains__(a)`.
    pub fn e_compare(&mut self, outer: &Expr, e: &Compare) -> Vals {
        let mut left = self.eval(&e.left);
        let site = self.site(outer, SiteKind::Op);
        for (i, (op, comp)) in e.ops.iter().zip(&e.comparators).enumerate() {
            if i > 0 {
                self.weak_depth += 1;
            }
            let right = self.eval(comp);
            if matches!(op, CmpOp::In | CmpOp::NotIn) {
                self.invoke_dunder_discard(right, name!("__contains__"), &[left], site);
            } else if let Some((a, b)) = cmp_dunders(*op) {
                let found = self.invoke_dunder_discard(left, a, &[right], site);
                if !found {
                    self.invoke_dunder_discard(right, b, &[left], site);
                }
            }
            left = right;
            if i > 0 {
                self.weak_depth -= 1;
            }
        }
        EMPTY
    }

    /// Evaluate an f-string field, calling the special methods that formatting it would call.
    ///
    /// `!r` calls `__repr__` and `!s` calls `__str__`; otherwise `__format__` is tried first.
    /// Each falls back to the next of `__str__` and `__repr__` when no class defines it.
    pub fn e_formatted_value(&mut self, outer: &Expr, e: &FormattedValue) -> Vals {
        let v = self.eval(&e.value);
        self.eval_discard_opt(e.format_spec.as_deref());
        let site = self.site(outer, SiteKind::Op);
        if e.conversion == i32::from(b'r') {
            self.invoke_dunder_discard(v, name!("__repr__"), &[], site);
        } else if e.conversion == i32::from(b's') {
            let found = self.invoke_dunder_discard(v, name!("__str__"), &[], site);
            if !found {
                self.invoke_dunder_discard(v, name!("__repr__"), &[], site);
            }
        } else {
            let mut found = self.invoke_dunder_discard(v, name!("__format__"), &[EMPTY], site);
            if !found {
                found = self.invoke_dunder_discard(v, name!("__str__"), &[], site);
            }
            if !found {
                self.invoke_dunder_discard(v, name!("__repr__"), &[], site);
            }
        }
        EMPTY
    }

    /// Run `target op= value`, calling `__iop__`, else `__op__`, else reflected `__rop__`.
    ///
    /// Evaluates the target's subexpressions once before reading its value and writing back.
    /// `+=` and `|=` also store the value's elements into the target's containers, since lists,
    /// sets and dicts are mutated in place: `xs += d` the keys of a dict (`State::elements`),
    /// and `d |= e` its values, while `e`'s keys, or the items of pairs, become `d`'s keys. In
    /// flow mode the target keeps its old value too, because it still refers to the same
    /// container.
    pub fn s_aug_assign(&mut self, s: &AugAssign) {
        let mut obj = EMPTY;
        let mut slc = EMPTY;
        let lhs = match &s.target {
            Expr::Name(n) => self.lookup(n.id),
            Expr::Attribute(a) => {
                obj = self.eval(&a.value);
                self.attribute(obj, &s.target, a)
            }
            Expr::Subscript(sub) => {
                obj = self.eval(&sub.value);
                slc = self.eval(&sub.slice);
                self.subscript_load(obj, slc, &s.target)
            }
            _ => EMPTY,
        };
        let rhs = self.eval(&s.value);
        let (op, rop, iop) = binop_dunders(s.op);
        let site = self.site(&s.value, SiteKind::Op);
        let (found, r) = self.invoke_dunder(lhs, iop, &[rhs], site);
        let res = if found {
            r
        } else {
            let (found, r) = self.invoke_dunder(lhs, op, &[rhs], site);
            if found { r } else { self.invoke_dunder(rhs, rop, &[lhs], site).1 }
        };
        if matches!(s.op, Operator::Add) {
            // xs += ys mutates in place
            let d = self.state.elements(rhs);
            self.store(&s.target, lhs, d, false);
        } else if matches!(s.op, Operator::BitOr) {
            // s |= t / d |= e mutate in place
            let d = self.state.deref(rhs);
            self.store(&s.target, lhs, d, false);
            let ks = self.state.dict_keys(rhs);
            let keys = self.u(d, ks);
            self.state.add_dict_keys(lhs, keys);
        }
        // flow mode keeps lhs: `xs += ys` rebinds xs to the same (mutated) container
        let keep = if self.flow { lhs } else { EMPTY };
        let a = self.u(keep, res);
        let new_val = self.u(a, rhs);
        match &s.target {
            Expr::Name(n) => self.bind(n.id, new_val, false),
            Expr::Attribute(a) => {
                let site = self.site(&s.target, SiteKind::Attr);
                self.set_attr(obj, a.attr, new_val, site);
            }
            Expr::Subscript(sub) => {
                let site = self.site(&s.target, SiteKind::Op);
                let (found, _) = self.invoke_dunder(obj, name!("__setitem__"), &[slc, new_val], site);
                let backing = self.container_boxes(obj, name!("__setitem__"));
                let recv = self.u(obj, backing);
                self.store(&sub.value, recv, new_val, !found);
                self.state.add_dict_keys(recv, slc);
            }
            _ => self.assign(&s.target, new_val),
        }
    }
}
