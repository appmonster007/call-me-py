"""Layer 8 of the interpreter, `StmtLayer`: statements."""
from __future__ import annotations

import ast
from collections.abc import Callable, Iterable, Mapping
from typing import ClassVar, Final

from ...model import EMPTY, Alloc, ClassObj, Instance, Property, ValAcc, Vals
from ..deps import Deps
from ..sparse import EMPTY_EFFECTS, SPARSE_MIN_STMTS, NodePlan, SparseCache, StmtRec
from ..staging import Env
from .names import INEXACT, inexact_key
from .operators import OperatorLayer

# Statements whose bodies can fork/join `env`, making their writes depend on the prior env.
_COMPOUND_STMTS: Final[frozenset[type[ast.AST]]] = frozenset({
    ast.If, ast.For, ast.AsyncFor, ast.While,
    ast.Try, ast.TryStar, ast.With, ast.AsyncWith, ast.Match,
    ast.ClassDef,
})


def _note_changes(env: Env, old: Mapping[str, Vals | None], new: Mapping[str, Vals | None],
                  changed: set[str]) -> None:
    """Update `changed` after a statement re-ran: a key it wrote counts as changed unless it
    holds the value it held after the statement's last run.

    old  the statement's writes from its last run (`StmtRec.effects`)
    new  its writes from this run
    """
    for k, old_v in old.items():
        if env.get(k) == old_v:
            changed.discard(k)
        else:
            changed.add(k)
    for k in new:
        if k not in old:
            changed.add(k)


class StmtLayer(OperatorLayer):
    """Layer 8: statements. `block` dispatches to `s_<Stmt>`; assignments,
    `assert`, `del`, `return`, `raise`, and `run`, which runs the whole body.
    """

    # fields of BaseLayer that this layer assigns
    live: bool
    _weak_depth: int
    _stmt_dispatch: ClassVar[dict[type[ast.AST], Callable[..., None]]] = {}

    def block(self, stmts: Iterable[ast.AST]) -> None:
        """Run statements in order, dispatching each to `s_<StmtType>` or `generic_stmt`.

        In flow mode, code after a `return`, `raise`, `break` or `continue` is still analysed,
        so its call sites stay in the graph. It starts from the environment at the jump, but
        the block stays dead afterwards, so its state never reaches live code.
        """
        reached = True
        dispatch = self._stmt_dispatch
        for s in stmts:
            if not self.live:  # flow mode: dead code after a jump is still analysed (its call
                reached = False  # sites stay in the graph), from the env at the jump ...
                self.live = True
            fn = dispatch.get(type(s))
            if fn is not None:
                fn(self, s)
            else:
                self.generic_stmt(s)
        if not reached:  # ... but its state never reaches live code
            self.live = False

    def s_Expr(self, s: ast.Expr) -> None:
        """Run an expression statement, evaluating it for side effects and discarding its value."""
        self.eval_discard(s.value)

    def s_Pass(self, _s: ast.Pass | ast.Global | ast.Nonlocal) -> None:
        """Handle statements with no runtime effect (`pass`, `global`, `nonlocal`)."""

    s_Global: Final = s_Pass
    s_Nonlocal: Final = s_Pass

    def generic_stmt(self, s: ast.AST) -> None:
        """Run a statement without its own handler: its expressions, nested statements and handlers.

        This is also how compound statements run in flow-insensitive mode, where branches and
        loops need no special treatment.
        """
        for c in ast.iter_child_nodes(s):
            if isinstance(c, ast.expr):
                self.eval_discard(c)
            elif isinstance(c, ast.stmt):
                self.block([c])
            elif isinstance(c, ast.ExceptHandler):
                self._handler(c)

    def _handler(self, h: ast.ExceptHandler) -> None:
        """Run an `except` clause, binding `as name` to an instance of each caught class."""
        if h.name:
            exc = self.eval(h.type)
            at = Alloc(self.info.id, h.lineno, h.col_offset)
            self.bind(h.name,
                      frozenset(Instance(t.cls, at) for t in exc if isinstance(t, ClassObj)))
        else:
            self.eval_discard(h.type)
        self.block(h.body)

    def s_Raise(self, s: ast.Raise) -> None:
        """Evaluate `raise` for its calls and end the current path."""
        self.eval_discard(s.exc)
        self.eval_discard(s.cause)
        if self.flow:  # handlers start from their try's accumulator, which already holds this state
            self.live = False

    def s_Assign(self, s: ast.Assign) -> None:
        """Run `a = b = value`: evaluate the value once and assign it to every target."""
        v = self.eval(s.value)
        for t in s.targets:
            self.assign(t, v)

    def s_AnnAssign(self, s: ast.AnnAssign) -> None:
        """Run `target: T = value`, then evaluate `T` where Python does.

        Without a value nothing is bound, but the object of an attribute or subscript target
        (and the index) is still evaluated. `T` is evaluated last and only in a module or class
        body, as PEP 526 leaves the annotations of a function's locals alone, and only if
        `runs_annotations`. Its value is discarded.
        """
        if s.value is not None:
            self.assign(s.target, self.eval(s.value))
        elif isinstance(s.target, ast.Attribute):
            self.eval_discard(s.target.value)
        elif isinstance(s.target, ast.Subscript):
            self.eval_discard(s.target.value)
            self.eval_discard(s.target.slice)
        if (self.class_stack or self.info.kind == "module") and self.runs_annotations():
            self.eval_discard(s.annotation)

    def runs_annotations(self) -> bool:
        """Return True if this function's module evaluates its annotations.

        Only a module with `from __future__ import annotations` does not
        (`ModuleInfo.future_annotations`). The CFG builder makes the same choice, so the call
        sites in annotations exist exactly when they are analysed.
        """
        return not self.prog.modules[self.info.id.module].future_annotations

    def s_Assert(self, s: ast.Assert) -> None:
        """Evaluate `assert test, msg`; `msg` runs only on failure so its effects stay weak."""
        self.eval_discard(s.test)
        if s.msg is not None:
            self._weak_depth += 1
            try:
                self.eval_discard(s.msg)
            finally:
                self._weak_depth -= 1

    def s_Delete(self, s: ast.Delete) -> None:
        """Run `del` on each target, calling the special methods involved.

        `del obj.attr` calls a property's deleter or a descriptor's `__delete__`, and `del x[i]`
        calls `__delitem__`. In flow mode `del name` leaves a local empty until it is rebound.
        """
        for t in s.targets:
            if isinstance(t, ast.Attribute):
                site = self.site(t, "attr")
                self._weak_depth += 1
                try:
                    for obj in self.eval(t.value):
                        if isinstance(obj, Instance):
                            cls_vals = self.state.lookup_class_attr(obj.cls, t.attr)
                            fdels = ValAcc()
                            for tok in cls_vals:
                                if isinstance(tok, Property) and tok.fdel:
                                    fdels.add(tok.fdel)
                                elif isinstance(tok, Instance):
                                    del_fn = self.state.lookup_class_attr(tok.cls, "__delete__")
                                    if del_fn:
                                        bound = self.bind_all(del_fn, tok.cls, tok)
                                        self.apply(bound, [frozenset([obj])], None, {}, None, site,
                                                   need_value=False)
                            fdels_val = self.state.deref(fdels.finish())
                            if fdels_val:
                                self.apply(fdels_val, [frozenset([obj])], None, {}, None, site,
                                           need_value=False)
                finally:
                    self._weak_depth -= 1
            elif isinstance(t, ast.Subscript):
                slc = self.eval(t.slice)
                obj = self.eval(t.value)
                self.invoke_dunder(obj, "__delitem__", [slc], self.site(t, "op"), need_value=False)
            elif (self.flow and isinstance(t, ast.Name) and not self.class_stack
                  and t.id in self.info.locals):
                self.env.pop(t.id, None)  # `del x`: x holds nothing until rebound
                sw = self._stmt_writes
                if sw is not None:
                    sw.add(t.id)
                    if self._stmt_weak_writes or self._weak_depth > 0:
                        assert self._stmt_deps is not None
                        self._stmt_deps.add(t.id)
            else:
                self.eval_discard(t)

    def s_Return(self, s: ast.Return) -> None:
        """Join the returned value into the node's return value and end the current path."""
        self.add_ret(self.eval(s.value))
        if self.flow:
            self.live = False

    def _run_sparse(self, deps: Deps, sparse: SparseCache) -> None:
        """Run `self.info.body` incrementally through `sparse`, replaying the clean statements.

        The first run of a node executes every top-level statement and records, in the node's
        `NodePlan`, the locals each one reads and the env entries it writes. Later runs execute
        only the dirty statements: those that read a `State` key that grew since, a local that
        changed earlier in this run (or, for a widened node, at entry), or that left decorators
        unresolved. The others replay their recorded writes. `live` ends as a full run would
        leave it.
        """
        plan = sparse.get_or_create(self.node, len(self.info.body))
        first = not plan.initialized
        if first:
            changed: set[str] = set()
            if self.node.ctx.merged:
                plan.entry_env = dict(self.env)
        else:
            changed = self._changed_at_entry(plan)
            if not plan.dirty_stmts and not changed and plan.always_dirty_count == 0:
                return
        reached = True
        try:
            for i, s in enumerate(self.info.body):
                if not self.live:
                    reached = False
                    self.live = True
                rec = plan.stmts[i]
                if (not first and not rec.always_dirty and i not in plan.dirty_stmts
                        and (not changed or not rec.dep_locals
                             or rec.dep_locals.isdisjoint(changed))):
                    self._replay(rec, changed)
                    continue
                plan.dirty_stmts.discard(i)
                old_effects = rec.effects
                self._run_tracked(s, rec, plan, deps)
                if not first:
                    _note_changes(self.env, old_effects, rec.effects, changed)
        finally:
            deps.set_stmt(None)
            self._stmt_deps = None
            self._stmt_writes = None
            self._stmt_weak_writes = False
        plan.initialized = True
        if not reached:
            self.live = False

    def _changed_at_entry(self, plan: NodePlan) -> set[str]:
        """Return the env keys whose entry values differ from `plan`'s last run, and remember
        the new entry env. Only a widened node's entry env can change; others give no keys."""
        changed: set[str] = set()
        if self.node.ctx.merged:
            prev, env = plan.entry_env, self.env
            changed.update(k for k, v in env.items() if prev.get(k) != v)
            changed.update(k for k in prev if k not in env)
            if changed:
                plan.entry_env = dict(env)
        return changed

    def _run_tracked(self, s: ast.AST, rec: StmtRec, plan: NodePlan, deps: Deps) -> None:
        """Run top-level statement `s`, recording in `rec` what it reads and writes.

        The locals it reads, or updates weakly, go to `rec.dep_locals`, its final env writes to
        `rec.effects`, and whether it left decorators unresolved to `rec.always_dirty` (counted
        in `plan`). Its `State` reads are recorded for `rec.sub` (`Deps.set_stmt`).
        """
        writes: set[str] = set()
        rec.dep_locals.clear()
        self._stmt_deps = rec.dep_locals
        self._stmt_writes = writes
        self._stmt_weak_writes = type(s) in _COMPOUND_STMTS
        empty_before = len(self.empty_decos)
        deps.set_stmt(rec.sub)
        fn = self._stmt_dispatch.get(type(s))
        if fn is not None:
            fn(self, s)
        else:
            self.generic_stmt(s)
        env = self.env
        rec.effects = {k: env.get(k) for k in writes} if writes else EMPTY_EFFECTS
        rec.ended_live = self.live
        ad = len(self.empty_decos) > empty_before
        if ad != rec.always_dirty:
            rec.always_dirty = ad
            plan.always_dirty_count += 1 if ad else -1

    def _replay(self, rec: StmtRec, changed: set[str]) -> None:
        """Apply the recorded writes of a clean statement to `env`, as running it again would.

        The keys it writes no longer count as changed (`changed`), since they hold the same
        values as in the last run.
        """
        env = self.env
        for k, v in rec.effects.items():
            if v is None:
                env.pop(k, None)
            else:
                env[k] = v
            changed.discard(k)
        self.live = rec.ended_live

    def run(self) -> None:
        """Run the function's body: a lambda's expression becomes its return value.

        In flow mode the names that defs bind start out not exact (`holds_its_def`): until its
        def has run, a name holds whatever the caller or an outer scope gave it.
        """
        if self.flow:
            for name in self.info.def_names:
                self.env[inexact_key(name)] = INEXACT
        node = self.info.node
        if self.info.kind == "lambda" and isinstance(node, ast.Lambda):
            self.add_ret(self.eval(node.body))
            return
        if (self.flow and self._allow_sparse and len(self.info.body) >= SPARSE_MIN_STMTS
                and self.state.deps is not None and self.state.deps.sparse is not None):
            self._run_sparse(self.state.deps, self.state.deps.sparse)
            return
        self.block(self.info.body)
