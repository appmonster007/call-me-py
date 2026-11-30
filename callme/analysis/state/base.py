"""Layer 0 of the state: `StateBase`, with every field of `State` and its `__init__`, `flush`,
and `read` and `grew`, through which the worklist solver learns what each node reads and what
grew."""
from __future__ import annotations

from ...model import Box, ClassId, Closure, Edge, FuncId, Instance, Node, Site, Vals
from ..boxgraph import BoxGraph
from ..deps import Deps
from ..dispatch import DispatchCache
from ..mro import Mro, Slot
from ..readers import DepKey
from ..staging import Env, EnvAcc, FlatAcc, Writes, WritesAcc
from .memo import DerefMemo

NO_NAMES: frozenset[str] = frozenset()
EMPTY_ENV: Env = {}


class StateBase:
    """Layer 0 of `State`: its fields, the staging accumulators behind them, and the hooks
    through which the worklist solver tracks reads and growth.

    Each `_*_acc` stages the joins into one table, which `flush` materialises (`staging`). The
    getters of the layers above materialise just what they read.
    """

    max_ctx: int
    program: str | None  # Program.fingerprint of the source this state describes
    flow: bool  # flow-sensitive locals (strong updates, joins); False = one union per local
    order: list[Node]
    by_func: dict[FuncId, set[Node]]
    envs: dict[Node, Env]
    ret: dict[Node, Vals]  # return value per node
    edges: set[Edge]
    entry: dict[Node, Env]  # entry states of widened contexts
    defaults: dict[Closure, Env]  # default values per closure, evaluated where it was defined
    class_attrs: dict[ClassId, Env]  # class-level attribute table per class
    class_must: dict[ClassId, set[str]]  # attributes a class body binds on every path
    inst_attrs: dict[Instance, Env]  # instance attributes per abstract object
    heap: dict[Box, Vals]  # what was stored into each container after its creation
    extern: dict[FuncId, Env]  # writes from other scopes: global / nonlocal, and `module.attr = v`
    writes: dict[Node, Writes]  # per-node global / nonlocal / module-attr writes (incl. callees)
    bases: dict[ClassId, tuple[Slot, ...]]  # per base expression, the classes it may be
    metaclasses: dict[ClassId, set[ClassId]]  # direct user metaclass(es) per class
    builtin_bases: dict[ClassId, set[str]]  # box kinds of the builtin container bases per class
    unknown_decos: set[tuple[Node, Site]]  # decorator sites confirmed unresolved -> identity
    pending_decos: dict[Node, set[Site]]  # transient: empty decorator sites seen per node
    fresh: set[Node]  # registered nodes not analysed yet (`solver.visit` analyses them nested)
    _mro_cache: dict[ClassId, Mro]
    _kinds_cache: dict[ClassId, frozenset[str]]
    _deref_memo: DerefMemo  # memoised `deref` results
    _box_graph: BoxGraph
    _direct_heap_boxes: set[Box]
    _merged: dict[FuncId, Node]  # cached widened `func[*]` node per widened function
    _entry_acc: EnvAcc[Node]
    _envs_acc: EnvAcc[Node]
    _ret_acc: FlatAcc[Node]
    _defaults_acc: EnvAcc[Closure]
    _class_acc: EnvAcc[ClassId]
    _inst_acc: EnvAcc[Instance]
    _heap_acc: FlatAcc[Box]
    _extern_acc: EnvAcc[FuncId]
    _writes_acc: WritesAcc
    changed: bool
    deps: Deps | None  # dependency tracking, while the worklist solver runs
    dispatch: DispatchCache | None  # semi-naive call-dispatch cache, while a solver runs

    def __init__(self, max_ctx: int = 16, program: str | None = None, flow: bool = True) -> None:
        """Create an empty state.

        max_ctx  contexts per function before calls are widened to one shared context
        program  fingerprint of the `Program` the state describes, checked when resuming
        flow     True for flow-sensitive locals; False makes each local the union of its bindings
        """
        self.max_ctx = max_ctx
        self.program = program
        self.flow = flow
        self.order = []
        self.by_func = {}
        self.envs = {}
        self.ret = {}
        self.edges = set()
        self.entry = {}
        self.defaults = {}
        self.class_attrs = {}
        self.class_must = {}
        self.inst_attrs = {}
        self.heap = {}
        self.extern = {}
        self.writes = {}
        self.bases = {}
        self.metaclasses = {}
        self.builtin_bases = {}
        self.unknown_decos = set()
        self.pending_decos = {}
        self.fresh = set()
        self._mro_cache = {}
        self._kinds_cache = {}
        self._deref_memo = DerefMemo()
        self._box_graph = BoxGraph()
        self._direct_heap_boxes = set()
        self._merged = {}
        self._entry_acc = EnvAcc(promote_at=0)  # widened entries grow across many calls
        self._envs_acc = EnvAcc()
        self._ret_acc = FlatAcc()
        self._defaults_acc = EnvAcc()
        self._class_acc = EnvAcc()
        self._inst_acc = EnvAcc()
        self._heap_acc = FlatAcc()
        self._extern_acc = EnvAcc()
        self._writes_acc = WritesAcc()
        self.changed = False
        self.deps = None
        self.dispatch = None

    def flush(self, *, clear: bool = False) -> None:
        """Materialise every staged mutable set back into the public `State` tables.

        clear  when True, also drop the staging sets after flushing to release memory
        """
        self._entry_acc.flush_all(self.entry, clear=clear)
        self._envs_acc.flush_all(self.envs, clear=clear)
        self._ret_acc.flush_all(self.ret, clear=clear)
        self._defaults_acc.flush_all(self.defaults, clear=clear)
        self._class_acc.flush_all(self.class_attrs, clear=clear)
        self._inst_acc.flush_all(self.inst_attrs, clear=clear)
        self._heap_acc.flush_all(self.heap, clear=clear)
        self._extern_acc.flush_all(self.extern, clear=clear)
        self._writes_acc.flush_all(self.writes, clear=clear)

    def read(self, key: DepKey) -> None:
        """Record that the node being analysed reads `key` (only while the worklist solver runs)."""
        d = self.deps
        if d is not None:
            d.read_key(key)

    def grew(self, key: DepKey) -> None:
        """Record that `key` grew: set `changed`, and mark its current readers stale."""
        self.changed = True
        d = self.deps
        if d is not None:
            d.mark_grew(key)
