"""Layer 7 of the interpreter, `StmtLayer`: statements."""
from __future__ import annotations

import ast
from collections.abc import Callable, Iterable
from typing import ClassVar, Final

from ...model import EMPTY, Alloc, ClassObj, Instance, Property, ValAcc
from .names import INEXACT, inexact_key
from .operators import OperatorLayer


class StmtLayer(OperatorLayer):
    """Layer 7: statements. `block` dispatches to `s_<Stmt>`; assignments,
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
            self.bind(h.name, frozenset(Instance(t.cls, at) for t in exc if isinstance(t, ClassObj)))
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
            else:
                self.eval_discard(t)

    def s_Return(self, s: ast.Return) -> None:
        """Join the returned value into the node's return value and end the current path."""
        self.add_ret(self.eval(s.value))
        if self.flow:
            self.live = False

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
        else:
            self.block(self.info.body)
