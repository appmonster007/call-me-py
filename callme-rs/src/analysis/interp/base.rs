//! Layer 0 of the interpreter: the `Interp` struct and its constructor, the value helpers every
//! layer uses, and `bind_attr` and `LoopFrame`.

use std::sync::Arc;

use indexmap::{IndexMap, IndexSet};
use rustc_hash::{FxBuildHasher, FxHashSet};

use crate::frontend::{FuncInfo, Program};
use crate::model::{ClassId, EMPTY, NodeId, Site, TokId, Token, ValBuilder, Vals, Values, is_widen_box};
use crate::name;
use crate::syntax::Name;

use crate::analysis::readers::DepKey;
use crate::analysis::staging::LocalEnv;
use crate::analysis::state::{Env, State};

/// The call edges found by one run: (site, callee node) pairs.
pub type Calls = Vec<(Site, NodeId)>;

/// Flow mode: the environment where a path ends, and whether a live path gets there.
pub type End = (Env, bool);

/// Environments that leave one loop early: one per `break` and one per `continue`.
#[derive(Default)]
pub struct LoopFrame {
    /// the environment at each `break`
    pub breaks: Vec<Env>,
    /// the environment at each `continue`
    pub continues: Vec<Env>,
}

/// Abstract interpreter for one node: a function body run under one context.
///
/// It evaluates expressions to `Vals`, collects the call edges it finds in `calls`, and writes
/// shared facts (contexts, attributes, the heap) into `state`. In flow mode, `env` is the
/// environment at the current point, `summary` collects every value each local takes, and
/// `live` is False once the current path has ended.
///
/// The Python version is a chain of layer classes; here every layer is an `impl Interp` block
/// in the module of the same name (`names`, `modules`, `calls`, `attributes`, `expressions`,
/// `operators`, `statements`, `definitions`, `flow`), and `e_<expr>` / `s_<stmt>` dispatch is
/// a `match` in `eval` and `stmt`.
pub struct Interp<'a> {
    /// the program
    pub prog: &'a Program,
    /// the global state
    pub state: &'a mut State,
    /// the node being run
    pub node: NodeId,
    /// the function being run
    pub info: &'a FuncInfo,
    /// flow mode: the locals at the current program point
    pub env: Env,
    /// the return value accumulated so far
    pub ret: ValBuilder,
    /// the call edges found so far
    pub calls: Calls,
    /// the classes whose bodies are running, innermost last, with their namespaces
    pub class_stack: Vec<(ClassId, Env)>,
    /// the comprehensions being run, innermost last: each variable and its key
    pub comp_stack: Vec<&'a [(Name, Name)]>,
    /// flow-sensitive locals
    pub flow: bool,
    /// flow mode: every value each local takes anywhere (what `State.envs` stores)
    pub summary: LocalEnv,
    /// flow mode: False after return / raise / break / continue, until a live path joins
    pub live: bool,
    /// enclosing loops, innermost last
    pub loops: Vec<LoopFrame>,
    /// enclosing try / with bodies: the union of every state seen inside (may raise)
    pub tries: Vec<LocalEnv>,
    /// decorator sites that evaluated to `EMPTY` in this run
    pub empty_decos: IndexSet<Site, FxBuildHasher>,
    /// fi mode: default values per closure token, kept until the body is stable
    pub pending_defaults: IndexMap<TokId, Env, FxBuildHasher>,
    /// the depth a fresh callee's nested visit runs at (`analyze`'s `nest`), or None to nest none
    pub nest: Option<usize>,
    /// locals changed since the last `visit_fresh` flush into `State.envs`
    pub dirty_env: FxHashSet<Name>,
    /// above 0 inside conditional expressions, stubs or implicit calls: no strong kills
    pub weak_depth: u32,
    /// wrapper tokens currently being dispatched in `apply` (cycle guard)
    pub active_apply: FxHashSet<TokId>,
    /// wrapper tokens that already ran a widened cycle-breaking pass
    pub widened_apply: FxHashSet<TokId>,
    /// set by `bind_args_into` when `State::defaults` was consulted
    pub bind_read_defaults: bool,
    /// true when `analyze` was called without an explicit `env` override
    pub allow_sparse: bool,
    /// true while recording local reads/writes of a tracked top-level statement
    pub stmt_recording: bool,
    /// true while recording a compound top-level statement whose writes may merge
    pub stmt_weak_writes: bool,
    /// local env keys read or weakly/conditionally updated by the active top-level statement
    pub stmt_deps: FxHashSet<Name>,
    /// local env keys written or popped by the active top-level statement
    pub stmt_writes: FxHashSet<Name>,
}

impl<'a> Interp<'a> {
    /// Prepare to interpret `node`, a function body under one context, against `state`.
    pub fn new(prog: &'a Program, state: &'a mut State, node: NodeId) -> Interp<'a> {
        let fid = state.values.node_func(node);
        let flow = state.flow;
        Interp {
            prog,
            state,
            node,
            info: prog.func(fid),
            env: Env::default(),
            ret: ValBuilder::new(),
            calls: Vec::new(),
            class_stack: Vec::new(),
            comp_stack: Vec::new(),
            flow,
            summary: LocalEnv::default(),
            live: true,
            loops: Vec::new(),
            tries: Vec::new(),
            empty_decos: IndexSet::default(),
            pending_defaults: IndexMap::default(),
            nest: None,
            dirty_env: FxHashSet::default(),
            weak_depth: 0,
            active_apply: FxHashSet::default(),
            widened_apply: FxHashSet::default(),
            bind_read_defaults: false,
            allow_sparse: false,
            stmt_recording: false,
            stmt_weak_writes: false,
            stmt_deps: FxHashSet::default(),
            stmt_writes: FxHashSet::default(),
        }
    }

    // ------------------------------------------------------------ value helpers

    /// Return the value table.
    pub fn v(&mut self) -> &mut Values {
        &mut self.state.values
    }

    /// Return the union of `a` and `b`.
    pub fn u(&mut self, a: Vals, b: Vals) -> Vals {
        self.state.values.union(a, b)
    }

    /// Return the value holding only `t`.
    pub fn single(&mut self, t: TokId) -> Vals {
        self.state.values.single(t)
    }

    /// Intern `tok` and return the value holding only it.
    pub fn one(&mut self, tok: Token) -> Vals {
        let t = self.state.values.tok(tok);
        self.state.values.single(t)
    }

    /// Return the tokens of `v`.
    pub fn toks(&self, v: Vals) -> Arc<[TokId]> {
        self.state.values.toks(v)
    }

    /// Return the token behind `t` (cloned, so the table may grow while it is used).
    pub fn tok(&self, t: TokId) -> Token {
        self.state.values.get(t).clone()
    }

    /// Return the value of `f(t)` for every token of `v`.
    pub fn map_vals(&mut self, v: Vals, mut f: impl FnMut(&mut Interp<'a>, TokId) -> TokId) -> Vals {
        let toks = self.toks(v);
        let out: Vec<TokId> = toks.iter().map(|&t| f(self, t)).collect();
        self.state.values.of(out)
    }

    /// Have `solver::visit_at` analyse callee `node` now if it was never analysed, so its results
    /// show here.
    ///
    /// A caller run before its callees would otherwise call further functions with partial
    /// values, and the contexts made from those stay for good. First the environment so far, the
    /// summary in flow mode, is joined into `State.envs` for this node, where a closure defined
    /// here reads it. Every value in it is one the finished run reports too: in
    /// flow-insensitive mode, the variables of the comprehensions being run are left out unless
    /// a lambda reads them (`end_comp` drops those). The callers further out need no such join,
    /// since they are paused at their own calls.
    pub fn visit_fresh(&mut self, node: NodeId) {
        let Some(depth) = self.nest else {
            return;
        };
        if !self.state.fresh.contains(&node) {
            return;
        }
        if !self.dirty_env.is_empty() {
            let mut grew = false;
            let func = self.state.values.node_func(self.node);
            for k in self.dirty_env.drain() {
                let v = if self.flow {
                    self.summary.get(&mut self.state.values, k)
                } else {
                    self.env.get(&k).copied().unwrap_or(EMPTY)
                };
                if v != EMPTY && self.state.join_env_key(self.node, k, v) {
                    grew = true;
                    self.state.grew(DepKey::EnvVar(self.node, k));
                    self.state.grew(DepKey::FuncEnv(func, k));
                }
            }
            if grew && !self.flow {
                self.state.grew(DepKey::Env(self.node));
            }
        }
        crate::analysis::solver::visit_at(self.prog, self.state, node, depth);
    }

    /// Return the tokens widened into `tok` if it is a widening `Box`, else `{tok}`.
    pub fn unwrap_widen(&mut self, tok: TokId) -> Vals {
        let s = self.single(tok);
        if is_widen_box(&self.state.values, tok) { self.state.deref(s) } else { s }
    }

    /// Bind `tok` through `receiver` (`bind_attr`), unwrapping any widened `StaticMethod`.
    pub fn bind_one(&mut self, tok: TokId, owner_cls: ClassId, receiver: TokId) -> Vals {
        let res = bind_attr(&mut self.state.values, tok, owner_cls, receiver);
        self.unwrap_widen(res)
    }

    /// Return `v` with each token bound as an attribute read through `receiver` (`bind_one`).
    pub fn bind_all(&mut self, v: Vals, owner_cls: ClassId, receiver: TokId) -> Vals {
        let mut out = ValBuilder::new();
        for &t in self.toks(v).iter() {
            let b = self.bind_one(t, owner_cls, receiver);
            out.push(b);
        }
        out.finish(&mut self.state.values)
    }

    /// Return the class of an `Instance` token, or None for other tokens.
    pub fn instance_cls(&self, t: TokId) -> Option<ClassId> {
        match self.state.values.get(t) {
            Token::Instance { cls, .. } => Some(*cls),
            _ => None,
        }
    }

    /// Run `f` with `weak_depth` raised by one, as the Python version's `try` / `finally` does.
    pub fn weakly<T>(&mut self, f: impl FnOnce(&mut Interp<'a>) -> T) -> T {
        self.weak_depth += 1;
        let out = f(self);
        self.weak_depth -= 1;
        out
    }

    /// Return the `Site` of `e` as made by `make_site`, for the current function.
    pub fn site(&self, e: &crate::syntax::ast::Expr, kind: crate::model::SiteKind) -> Site {
        self.prog.site(self.info.id, e, kind)
    }

    /// Return the implicit `Site` of `match` pattern `p` (`make_pattern_site`), for the
    /// current function.
    pub fn pattern_site(&self, p: &crate::syntax::ast::Pattern, kind: crate::model::SiteKind) -> Site {
        self.prog.pattern_site(self.info.id, p, kind)
    }
}

/// Return `tok` bound as Python binds an attribute read through `receiver`.
///
/// A classmethod binds the owner class `owner_cls`, a staticmethod gives its function, and a
/// function read through an instance becomes a bound method. `partialmethod` and
/// `singledispatchmethod` tokens bind `receiver` as their first argument. Other tokens are
/// unchanged.
pub fn bind_attr(v: &mut Values, tok: TokId, owner_cls: ClassId, receiver: TokId) -> TokId {
    match v.get(tok).clone() {
        Token::ClassMethod(f) => {
            let cls = v.tok(Token::ClassObj(owner_cls));
            return v.tok(Token::BoundMethod { func: f, receiver: cls });
        }
        Token::StaticMethod(f) => return f,
        _ => {}
    }
    if !matches!(v.get(receiver), Token::Instance { .. }) {
        return tok;
    }
    match v.get(tok).clone() {
        Token::Closure { .. } => v.tok(Token::BoundMethod { func: tok, receiver }),
        Token::Builtin { name, bound, bound_kw } => {
            let recv = v.single(receiver);
            if name == name!("<dataclass_init>") {
                v.tok(Token::BoundMethod { func: tok, receiver })
            } else if name == name!("<partialmethod>") && !bound.is_empty() {
                let mut b = vec![bound[0], recv];
                b.extend(&bound[1..]);
                v.tok(Token::Builtin { name: name!("<partial>"), bound: Arc::from(b), bound_kw })
            } else if name == name!("<partialmethod*>") && bound.len() >= 3 {
                let rest = v.union(recv, bound[1]);
                v.tok(Token::Builtin {
                    name: name!("<partial*>"),
                    bound: Arc::from(vec![bound[0], rest, bound[2]]),
                    bound_kw,
                })
            } else if name == name!("<singledispatchmethod>") {
                let inner =
                    v.tok(Token::Builtin { name: name!("<singledispatch>"), bound, bound_kw: Arc::from(Vec::new()) });
                v.tok(Token::BoundMethod { func: inner, receiver })
            } else {
                tok
            }
        }
        _ => tok,
    }
}
