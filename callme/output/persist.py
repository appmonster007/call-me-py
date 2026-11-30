"""Save a solver state (or a whole Facts store) to JSON and load it back.

Loading needs the Program it was produced for: function and class ids are stored
as uid strings and resolved against `prog.funcs` / `prog.classes`, and the program
fingerprint must match, so a state cannot be resumed on edited source.

Nodes and tokens reference each other (a closure holds its defining node, a
context holds tokens, a bound method holds its function and receiver), so all of
them live in one table `values`, written in dependency order; everything else
refers to table indices. The document layout is spelled out by `StateDoc` and `Row`.
"""
from __future__ import annotations

import json
import os
from collections.abc import Callable, Iterable, Mapping
from typing import Literal, TypedDict, cast

from ..analysis import Env, Facts, PassState, State
from ..frontend import Program
from ..model import (
    Alloc,
    BoundMethod,
    Box,
    Builtin,
    ClassId,
    ClassMethod,
    ClassObj,
    Closure,
    Ctx,
    Edge,
    FuncId,
    Instance,
    Module,
    Node,
    ParamState,
    Property,
    Site,
    StaticMethod,
    Super,
    Token,
    Vals,
)

# v3: flow_sensitive; v4: module tokens; v5: writes, unknown_decos; v6: defaults;
# v7: class_must, base slots; v8: builtin_bases
FORMAT, VERSION = "callme-state", 8

Path = str | os.PathLike[str]

# ---------------------------------------------------------------- document layout
Ids = list[int]  # indices into the values table
EnvDoc = dict[str, Ids]
AllocRow = tuple[str, int, int] | None  # func uid, line, col
SiteRow = tuple[str, int, int, str, str]  # caller uid, line, col, text, kind
Row = (  # one entry of the values table, tagged by kind
    # uid, params, parent, merged
    tuple[Literal["node"], str, list[tuple[str, Ids]], int | None, bool]
    | tuple[Literal["clo"], str, int | None, int]  # uid, parent node, depth
    | tuple[Literal["builtin"], str, list[Ids], list[tuple[str, Ids]]]  # name, bound, bound_kw
    | tuple[Literal["class"], str]  # class uid
    | tuple[Literal["inst"], str, AllocRow]  # class uid, allocation site
    | tuple[Literal["box"], str, AllocRow]  # container kind, allocation site
    | tuple[Literal["bound"], int, int]  # function, receiver
    | tuple[Literal["classmethod"], int]
    | tuple[Literal["staticmethod"], int]
    | tuple[Literal["super"], str, int]  # start class uid, receiver
    | tuple[Literal["property"], Ids, Ids, Ids]  # fget, fset, fdel
    | tuple[Literal["module"], str]  # dotted module name
)
ROW_LEN = {"node": 5, "clo": 4, "builtin": 4, "class": 2, "inst": 3, "box": 3, "bound": 3,
           "classmethod": 2, "staticmethod": 2, "super": 3, "property": 4,
           "module": 2}  # per Row kind


class StateDoc(TypedDict):
    """JSON layout of a saved `State`, format "callme-state".

    The header (`format`, `version`, `program`, `max_ctx`, `flow_sensitive`) is checked on
    loading. `values` holds every node and token once, as `Row`s; every other field mirrors
    the `State` table of the same name and refers to values by index. Function and class
    ids are stored as uids.
    """

    format: str
    version: int
    program: str | None
    max_ctx: int
    flow_sensitive: bool
    values: list[Row]
    order: Ids
    envs: list[tuple[int, EnvDoc]]
    ret: list[tuple[int, Ids]]
    entry: list[tuple[int, EnvDoc]]
    defaults: list[tuple[int, EnvDoc]]  # closure, default values
    edges: list[tuple[int, SiteRow, int]]  # caller, site, callee
    class_attrs: list[tuple[str, EnvDoc]]
    class_must: list[tuple[str, list[str]]]  # class uid, sorted attribute names
    inst_attrs: list[tuple[int, EnvDoc]]
    heap: list[tuple[int, Ids]]
    extern: list[tuple[str, EnvDoc]]
    writes: list[tuple[int, list[tuple[str, EnvDoc]]]]
    bases: list[tuple[str, list[list[str | None]]]]  # per base slot, its class uids or null
    metaclasses: list[tuple[str, list[str]]]
    builtin_bases: list[tuple[str, list[str]]]  # class uid, sorted box kinds
    unknown_decos: list[tuple[int, SiteRow]]  # node, decorator site


class FactsDoc(TypedDict):
    """JSON layout of a saved `Facts` store, format "callme-facts": one document per pass name."""

    format: str
    version: int
    program: str
    states: dict[str, object]  # pass name -> that pass's own document


# ---------------------------------------------------------------- State
def _alloc(a: Alloc | None) -> AllocRow:
    """Return the row form of an allocation site: (function uid, line, column), or None."""
    return None if a is None else (a.func.uid, a.line, a.col)


class _Encoder:
    """Builder of the `values` table: gives each node and token one row and one index.

    A value's parts are added before the value itself, so a decoder can rebuild the table
    in one forward scan.
    """

    def __init__(self) -> None:
        """Start with an empty table."""
        self.values: list[Row] = []
        self.ids: dict[Node | Token, int] = {}

    def _add(self, key: Node | Token, row: Row) -> int:
        """Append `row` for `key` and return its index."""
        self.ids[key] = len(self.values)
        self.values.append(row)
        return self.ids[key]

    def node(self, n: Node) -> int:
        """Return the index of node `n`, adding its context's tokens and parent first."""
        if n not in self.ids:
            params = self.params(n.ctx.params)
            parent = self.opt_node(n.ctx.parent)
            self._add(n, ("node", n.func.uid, params, parent, n.ctx.merged))
        return self.ids[n]

    def opt_node(self, n: Node | None) -> int | None:
        """Return the index of node `n`, or None when `n` is None."""
        return None if n is None else self.node(n)

    def tok(self, t: Token) -> int:  # children first, so decoding is one forward scan
        """Return the index of token `t`, adding a row for it on first use.

        The row is tagged by the token's kind ("clo", "builtin", "class", ...; see `Row`), and
        the tokens or nodes it holds are added first.
        """
        if t in self.ids:
            return self.ids[t]
        row: Row
        if isinstance(t, Closure):
            row = ("clo", t.func.uid, self.opt_node(t.parent), t.depth)
        elif isinstance(t, Builtin):
            row = ("builtin", t.name, [self.toks(v) for v in t.bound],
                   [(k, self.toks(v)) for k, v in t.bound_kw])
        elif isinstance(t, ClassObj):
            row = ("class", t.cls.uid)
        elif isinstance(t, Instance):
            row = ("inst", t.cls.uid, _alloc(t.alloc))
        elif isinstance(t, Box):
            row = ("box", t.kind, _alloc(t.alloc))
        elif isinstance(t, BoundMethod):
            row = ("bound", self.tok(t.func), self.tok(t.receiver))
        elif isinstance(t, ClassMethod):
            row = ("classmethod", self.tok(t.func))
        elif isinstance(t, StaticMethod):
            row = ("staticmethod", self.tok(t.func))
        elif isinstance(t, Super):
            row = ("super", t.start.uid, self.tok(t.receiver))
        elif isinstance(t, Module):
            row = ("module", t.name)
        else:
            row = ("property", self.toks(t.fget), self.toks(t.fset), self.toks(t.fdel))
        return self._add(t, row)

    def toks(self, ts: Iterable[Token]) -> Ids:
        """Return the sorted indices of the tokens in `ts`."""
        return sorted(self.tok(t) for t in ts)

    def params(self, ps: ParamState) -> list[tuple[str, Ids]]:
        """Return a context's parameters as (name, token indices) pairs."""
        return [(name, self.toks(ts)) for name, ts in ps]

    def env(self, env: Mapping[str, Vals]) -> EnvDoc:
        """Return an environment as a dict of token indices, sorted by name."""
        return {k: self.toks(v) for k, v in sorted(env.items())}


def _site(s: Site) -> SiteRow:
    """Return the row form of a call site: (caller uid, line, column, text, kind)."""
    return (s.caller.uid, s.line, s.col, s.text, s.kind)


def state_to_dict(state: State) -> StateDoc:
    """Encode `state` as a JSON-ready `StateDoc`."""
    state.flush()
    enc = _Encoder()
    order = [enc.node(n) for n in state.order]
    envs = [(enc.node(n), enc.env(e)) for n, e in state.envs.items()]
    ret = [(enc.node(n), enc.toks(v)) for n, v in state.ret.items()]
    entry = [(enc.node(n), enc.env(e)) for n, e in state.entry.items()]
    edges = sorted((enc.node(e.caller), _site(e.site), enc.node(e.callee)) for e in state.edges)
    return {"format": FORMAT, "version": VERSION, "program": state.program,
            "max_ctx": state.max_ctx, "flow_sensitive": state.flow, "values": enc.values,
            "order": order, "envs": envs, "ret": ret, "entry": entry,
            "defaults": [(enc.tok(t), enc.env(e)) for t, e in state.defaults.items()],
            "edges": edges,
            "class_attrs": [(c.uid, enc.env(e)) for c, e in state.class_attrs.items()],
            "class_must": [(c.uid, sorted(m)) for c, m in state.class_must.items()],
            "inst_attrs": [(enc.tok(i), enc.env(e)) for i, e in state.inst_attrs.items()],
            "heap": [(enc.tok(b), enc.toks(v)) for b, v in state.heap.items()],
            "extern": [(f.uid, enc.env(e)) for f, e in state.extern.items()],
            "writes": [(enc.node(n), [(f.uid, enc.env(e))
                                      for f, e in sorted(ws.items(), key=lambda p: p[0].uid)])
                       for n, ws in state.writes.items()],
            "bases": [(c.uid, [[None if b is None else b.uid for b in slot] for slot in slots])
                      for c, slots in state.bases.items()],
            "metaclasses": [(c.uid, sorted(m.uid for m in ms))
                            for c, ms in state.metaclasses.items()],
            "builtin_bases": [(c.uid, sorted(k)) for c, k in state.builtin_bases.items()],
            "unknown_decos": sorted((enc.node(n), _site(s)) for n, s in state.unknown_decos)}


def state_from_dict(prog: Program, d: object) -> State:
    """Decode a `state_to_dict` document, such as one read with `json.load`, for `prog`.

    Function and class uids are resolved against `prog`. Raises `ValueError` if the header
    is not "callme-state" version 8, if the document was produced for another program or
    version of it (the fingerprints differ), or if a row is malformed or names an unknown
    id.
    """
    doc = cast(StateDoc, d)  # the layout is trusted once the header matches
    if not isinstance(d, dict) or doc.get("format") != FORMAT or doc.get("version") != VERSION:
        raise ValueError(f"not a {FORMAT} v{VERSION} document")
    if doc["program"] != prog.fingerprint:
        raise ValueError("state was produced for a different program (or another version of it)")
    dec = _Decoder(prog)
    for row in doc["values"]:
        dec.vals.append(dec.value(row))
    state = State(doc["max_ctx"], doc["program"], doc["flow_sensitive"])
    _decode_tables(dec, state, doc)
    state.changed = False
    return state


class _Decoder:
    """The state of decoding one `StateDoc`: the program's ids by uid and the decoded `values`.

    Each method decodes one part of a row and raises `ValueError` when it is malformed or
    names an id that `prog` (or the table so far) does not have.
    """

    __slots__ = ("prog", "funcs", "classes", "vals")

    def __init__(self, prog: Program) -> None:
        """Start decoding a document for `prog`, with an empty value table."""
        self.prog = prog
        self.funcs = {f.uid: f for f in prog.funcs}
        self.classes = {c.uid: c for c in prog.classes}
        self.vals: list[Node | Token] = []

    def func(self, uid: str) -> FuncId:
        """Return the function with uid `uid`."""
        if uid not in self.funcs:
            raise ValueError(f"unknown function {uid}")
        return self.funcs[uid]

    def cls(self, uid: str) -> ClassId:
        """Return the class with uid `uid`."""
        if uid not in self.classes:
            raise ValueError(f"unknown class {uid}")
        return self.classes[uid]

    def alloc(self, a: AllocRow) -> Alloc | None:
        """Decode an allocation site row."""
        return None if a is None else Alloc(self.func(a[0]), a[1], a[2])

    def site(self, s: SiteRow) -> Site:
        """Decode a call site row."""
        uid, line, col, text, kind = s
        return Site(self.func(uid), line, col, text, kind)

    def get[T](self, i: int, kind: type[T]) -> T:
        """Return decoded value `i`, which must be a `kind`."""
        v = self.vals[i]
        if not isinstance(v, kind):
            raise ValueError(f"value {i} is a {type(v).__name__}, expected a {kind.__name__}")
        return v

    def opt_node(self, i: int | None) -> Node | None:
        """Return decoded node `i`, or None when `i` is None."""
        return None if i is None else self.get(i, Node)

    def tok(self, i: int) -> Token:
        """Return decoded token `i`, which must not be a node."""
        v = self.vals[i]
        if isinstance(v, Node):
            raise ValueError(f"value {i} is a context node, expected a token")
        return v

    def recv(self, i: int) -> ClassObj | Instance:
        """Return decoded value `i`, which must be a class or an instance."""
        v = self.vals[i]
        if not isinstance(v, (ClassObj, Instance)):
            raise ValueError(f"value {i} is a {type(v).__name__}, expected a receiver")
        return v

    def toks(self, ids: Iterable[int]) -> Vals:
        """Return the set of decoded tokens with indices `ids`."""
        return frozenset(self.tok(i) for i in ids)

    def env(self, e: EnvDoc) -> Env:
        """Decode an environment."""
        return {k: self.toks(ids) for k, ids in e.items()}

    def value(self, v: Row) -> Node | Token:
        """Decode one row of the `values` table, whose parts are decoded already."""
        if ROW_LEN.get(v[0]) != len(v):
            raise ValueError(f"unknown or malformed value row {v!r}")
        match v:
            case ("node", uid, params, parent, merged):
                ctx = Ctx(tuple((name, self.toks(ids)) for name, ids in params),
                          self.opt_node(parent), merged)
                return Node(self.func(uid), ctx)
            case ("clo", uid, parent, depth):
                return Closure(self.func(uid), self.opt_node(parent), depth)
            case ("builtin", name, bound, bound_kw):
                return Builtin(name, tuple(self.toks(b) for b in bound),
                               tuple((k, self.toks(b)) for k, b in bound_kw))
            case ("class", uid):
                return ClassObj(self.cls(uid))
            case ("inst", uid, a):
                return Instance(self.cls(uid), self.alloc(a))
            case ("box", kind, a):
                box_alloc = self.alloc(a)
                if box_alloc is None:
                    raise ValueError("container token without an allocation site")
                return Box(kind, box_alloc)
            case ("bound", f, r):
                return BoundMethod(self.tok(f), self.recv(r))
            case ("classmethod", f):
                return ClassMethod(self.tok(f))
            case ("staticmethod", f):
                return StaticMethod(self.tok(f))
            case ("super", uid, r):
                return Super(self.cls(uid), self.recv(r))
            case ("property", fget, fset, fdel):
                return Property(self.toks(fget), self.toks(fset), self.toks(fdel))
            case ("module", name):
                if name not in self.prog.modules:
                    raise ValueError(f"unknown module {name!r}")
                return Module(name)


def _decode_tables(dec: _Decoder, state: State, doc: StateDoc) -> None:
    """Fill the tables of the new `state` from `doc`, whose values `dec` has decoded.

    The nodes of `doc["order"]` are registered as analysed (not fresh), and the box graph is
    rebuilt from the decoded heap.
    """
    for i in doc["order"]:
        state.register(dec.get(i, Node))
    state.fresh.clear()  # a saved state's nodes have been analysed
    state.envs = {dec.get(i, Node): dec.env(e) for i, e in doc["envs"]}
    state.ret = {dec.get(i, Node): dec.toks(ids) for i, ids in doc["ret"]}
    state.entry = {dec.get(i, Node): dec.env(e) for i, e in doc["entry"]}
    state.defaults = {dec.get(i, Closure): dec.env(e) for i, e in doc["defaults"]}
    state.edges = {Edge(dec.get(c, Node), dec.site(s), dec.get(t, Node))
                   for c, s, t in doc["edges"]}
    state.class_attrs = {dec.cls(c): dec.env(e) for c, e in doc["class_attrs"]}
    state.class_must = {dec.cls(c): set(m) for c, m in doc["class_must"]}
    state.inst_attrs = {dec.get(i, Instance): dec.env(e) for i, e in doc["inst_attrs"]}
    state.heap = {dec.get(i, Box): dec.toks(ids) for i, ids in doc["heap"]}
    state.rebuild_box_graph()
    state.extern = {dec.func(f): dec.env(e) for f, e in doc["extern"]}
    state.writes = {dec.get(i, Node): {dec.func(f): dec.env(e) for f, e in ws}
                    for i, ws in doc["writes"]}
    state.bases = {dec.cls(c): tuple(tuple(None if b is None else dec.cls(b) for b in slot)
                                     for slot in slots)
                   for c, slots in doc["bases"]}
    state.metaclasses = {dec.cls(c): {dec.cls(m) for m in ms} for c, ms in doc["metaclasses"]}
    state.builtin_bases = {dec.cls(c): set(k) for c, k in doc["builtin_bases"]}
    state.unknown_decos = {(dec.get(n, Node), dec.site(s)) for n, s in doc["unknown_decos"]}


def save_state(state: State, path: Path) -> None:
    """Write `state` to the file at `path` as a `StateDoc` JSON document."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(state_to_dict(state), f)


def load_state(prog: Program, path: Path) -> State:
    """Read a state saved by `save_state` from `path`, for the program `prog`.

    The state keeps its own `max_ctx` and flow mode. Raises `ValueError` as
    `state_from_dict` does, e.g. when the source changed since the state was saved.
    """
    with open(path, encoding="utf-8") as f:
        return state_from_dict(prog, json.load(f))


# ---------------------------------------------------------------- Facts
Encode = Callable[[PassState], object]
Decode = Callable[[Program, object], PassState]
Codec = tuple[Encode, Decode]


def _encode_callgraph(state: PassState) -> StateDoc:
    """Encode the call graph pass state; raise `TypeError` if it is not a `State`."""
    if not isinstance(state, State):
        raise TypeError(f"callgraph state must be a State, not a {type(state).__name__}")
    return state_to_dict(state)


CODECS: dict[str, Codec] = {"callgraph": (_encode_callgraph, state_from_dict)}  # pass name -> codec


def facts_to_dict(facts: Facts, codecs: Mapping[str, Codec] = CODECS) -> FactsDoc:
    """Encode a `Facts` store as a JSON-ready `FactsDoc`, each pass through its codec.

    codecs  (encode, decode) pair per pass name; raises `ValueError` if a pass has none
    """
    missing = set(facts.states) - set(codecs)
    if missing:
        raise ValueError(f"no codec for passes {sorted(missing)}")
    return {"format": "callme-facts", "version": VERSION, "program": facts.program,
            "states": {k: codecs[k][0](v) for k, v in facts.states.items()}}


def facts_from_dict(prog: Program, d: object, codecs: Mapping[str, Codec] = CODECS) -> Facts:
    """Decode a `facts_to_dict` document for `prog`, each pass through its codec.

    Raises `ValueError` if it is not a "callme-facts" document for this program.
    """
    doc = cast(FactsDoc, d)  # the layout is trusted once the header matches
    if (not isinstance(d, dict) or doc.get("format") != "callme-facts"
            or doc.get("program") != prog.fingerprint):
        raise ValueError("not a callme-facts document for this program")
    return Facts(doc["program"], {k: codecs[k][1](prog, v) for k, v in doc["states"].items()})
