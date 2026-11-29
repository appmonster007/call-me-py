"""Stubs for `dataclasses`: the decorator, `field`, the generated `__init__`, `replace`,
`asdict`, `astuple` and `make_dataclass`."""
from __future__ import annotations

from ..frontend import DataField
from ..model import (
    EMPTY,
    Alloc,
    BoundMethod,
    Box,
    Builtin,
    ClassId,
    ClassMethod,
    ClassObj,
    Instance,
    Site,
    StaticMethod,
    Token,
    ValAcc,
    Vals,
    is_widen_box,
)
from .registry import Args, Host, call, shallow, stub

FIELDS_MARK = "__dataclass_fields__"  # the class attribute that makes a class a dataclass


def _apply_dataclass(it: Host, cls_vals: Vals) -> Vals:
    """Make each class in `cls_vals` a dataclass, and return the classes.

    Each one is marked with a `__dataclass_fields__` class attribute, which `fields` looks for
    along the MRO, and gets a generated `<dataclass_init>` bound to it as its `__init__`,
    unless it surely defines its own.
    """
    for t in cls_vals:
        if isinstance(t, ClassObj):
            it.state.add_class_attr(t.cls, FIELDS_MARK, frozenset([Builtin("<dataclass_fields>")]),
                                    must=True)
            if not it.state.surely_has_own_class_attr(t.cls, "__init__"):
                init = Builtin("<dataclass_init>", (frozenset([t]),))
                it.state.add_class_attr(t.cls, "__init__", frozenset([init]), must=True)
    return cls_vals


def field_lists(it: Host, cls: ClassId) -> list[list[DataField]]:
    """Return the fields of dataclass `cls`, its dataclass bases' first, for each of its MROs.

    Each MRO is walked from the far end, as `dataclasses` does, so a field that a subclass
    declares again keeps the place of its first declaration and takes the subclass's flags.
    A class has one MRO unless a base expression may be one of several classes.
    """
    out: list[list[DataField]] = []
    for order in it.state.mros(cls):
        found: dict[str, DataField] = {}
        for c in reversed(order):
            if it.state.has_own_class_attr(c, FIELDS_MARK):
                for f in it.prog.classes[c].fields:
                    found[f.name] = f
        fs = list(found.values())
        if fs not in out:
            out.append(fs)
    return out


def fields(it: Host, cls: ClassId) -> list[DataField]:
    """Return the fields of dataclass `cls` in any of its MROs, each name once (`field_lists`)."""
    out: dict[str, DataField] = {}
    for fs in field_lists(it, cls):
        for f in fs:
            out.setdefault(f.name, f)
    return list(out.values())


def dataclass_match_args(it: Host, cls: ClassId) -> list[tuple[str, ...]] | None:
    """Return the `__match_args__` that `@dataclass` gives class `cls`, one per MRO, or None.

    It is None when `cls` itself is no dataclass. The names are those of its fields that are
    positional `__init__` parameters, in order (`field_lists`).
    """
    if not it.state.has_own_class_attr(cls, FIELDS_MARK):
        return None
    return [tuple(f.name for f in fs if f.init and not f.kw_only) for fs in field_lists(it, cls)]


def _is_dataclass(it: Host, cls: ClassId) -> bool:
    """Return True if `cls` or a class it inherits from is a dataclass."""
    return bool(it.state.lookup_class_attr(cls, FIELDS_MARK))


def _missing_value(it: Host, cls: ClassId, name: str, site: Site) -> Vals:
    """Return the value field `name` of dataclass `cls` gets when no argument supplies it.

    A `field(default_factory=...)` has its factory called, and a `field(default=...)` gives the
    default. Any other class attribute is the default itself.
    """
    out = ValAcc()
    for tok in it.state.lookup_class_attr(cls, name):
        if isinstance(tok, Builtin) and tok.name == "<dataclass_field>":
            out.add(call(it, it.state.deref(tok.bound[0]), [], site))
            out.add(it.state.deref(tok.bound[1]))
        else:
            out.add_tok(tok)
    return out.finish()


def _post_init(it: Host, obj: Instance, initvars: list[Vals], site: Site) -> None:
    """Call `__post_init__` on `obj` with the `InitVar` values, if its class defines one.

    It is bound as Python binds it: to the class for a classmethod, unbound for a
    staticmethod, and to the instance otherwise.
    """
    post = it.state.lookup_class_attr(obj.cls, "__post_init__")
    if not post:
        return
    bound: set[Token] = set()
    for t in post:
        if isinstance(t, ClassMethod):
            bound.add(BoundMethod(t.func, ClassObj(obj.cls)))
        elif isinstance(t, StaticMethod):
            if is_widen_box(t.func):
                bound.update(it.state.deref(frozenset([t.func])))
            else:
                bound.add(t.func)
        else:
            bound.add(BoundMethod(t, obj))
    it.apply(frozenset(bound), initvars, None, {}, None, site)


@stub("dataclasses.dataclass")
def _dataclass(it: Host, a: Args, _site: Site) -> Vals:
    """Model `dataclasses.dataclass` used bare or with options.

    `@dataclass` applied to a class turns it into a dataclass at once. `@dataclass(...)` with
    options returns the `<dataclass>` decorator, which does the same when it is applied. The
    options are ignored: `kw_only=True` only makes positional arguments raise.
    """
    cls = a.pos[0] if a.pos else EMPTY
    if any(isinstance(t, ClassObj) for t in cls):
        return _apply_dataclass(it, cls)
    return frozenset([Builtin("<dataclass>")])


@stub("<dataclass>")
def _dataclass_deco(it: Host, a: Args, _site: Site) -> Vals:
    """Apply the `<dataclass>` decorator returned by `dataclass(...)` to a class."""
    return _apply_dataclass(it, a.get(0))


@stub("dataclasses.field")
def _dataclass_field(it: Host, a: Args, site: Site) -> Vals:
    """Model `dataclasses.field(default=..., default_factory=...)`: record factory and default."""
    factory = shallow(it, a.kw("default_factory"), site, "widen:factory")
    default = shallow(it, a.kw("default"), site, "widen:default")
    if not factory and not default:
        return EMPTY
    return frozenset([Builtin("<dataclass_field>", (factory, default))])


@stub("<dataclass_init>")
def _dataclass_init(it: Host, a: Args, site: Site) -> Vals:
    """Model the `__init__` that `@dataclass` generates: bind the arguments to the fields.

    The bound class comes first, then the instance. The arguments are bound to the fields of
    each MRO of the class in turn (`field_lists`, `_bind_fields`).
    """
    for owner in a.get(0):
        if isinstance(owner, ClassObj):
            for fs in field_lists(it, owner.cls):
                _bind_fields(it, owner.cls, fs, a, site)
    return EMPTY


def _bind_fields(it: Host, cls: ClassId, fs: list[DataField], a: Args, site: Site) -> None:
    """Bind the arguments of a generated `__init__` call to fields `fs` of dataclass `cls`.

    Positional arguments go to the fields that are init parameters and not keyword-only, in
    order, and keywords to the fields they name; `*args` and `**kwargs` may fill any field
    still open. A field that no argument surely supplies also gets its default or runs its
    factory (`_missing_value`). Fields are stored as instance attributes, and the `InitVar`
    values are passed positionally to `__post_init__`.
    """
    pos = a.pos[2:]
    params = [f for f in fs if f.init]
    positional = [f for f in params if not f.kw_only]
    given: dict[str, Vals] = {}
    sure: set[str] = set()
    for f, v in zip(positional, pos):
        given[f.name] = v
        sure.add(f.name)
    if a.star is not None:
        for f in positional[len(pos):]:
            given[f.name] = given.get(f.name, EMPTY) | a.star
    names = {f.name for f in params}
    for name, v in a.kws.items():
        if name in names:
            given[name] = given.get(name, EMPTY) | v
            sure.add(name)
    if a.kwstar is not None:
        for f in params:
            if f.name not in sure:
                given[f.name] = given.get(f.name, EMPTY) | a.kwstar
    for obj in a.get(1):
        if not isinstance(obj, Instance):
            continue
        initvars: list[Vals] = []
        for f in fs:
            val = given.get(f.name, EMPTY)
            if f.name not in sure:
                val |= _missing_value(it, cls, f.name, site)
            if f.initvar:
                initvars.append(val)
            elif f.init:
                it.state.add_inst_attr(obj, f.name, val)
            elif val:
                it.state.add_inst_attr(obj, f.name, val)
        _post_init(it, obj, initvars, site)


@stub("dataclasses.replace")
def _dataclass_replace(it: Host, a: Args, site: Site) -> Vals:
    """Model `dataclasses.replace(obj, **changes)`: build a new instance of `obj`'s class.

    Its `__init__` is called with each init field as a keyword: the change if there is one,
    otherwise the field's current value on `obj`. An `InitVar` gets only its change; when there
    is none, its default applies.
    """
    out = ValAcc()
    extra = a.kwstar or EMPTY
    for obj in a.get(0):
        if not (isinstance(obj, Instance) and _is_dataclass(it, obj.cls)):
            continue
        kws: dict[str, Vals] = {}
        for f in fields(it, obj.cls):
            if not f.init:
                continue
            if f.name in a.kws:
                kws[f.name] = a.kws[f.name] | extra
            elif not f.initvar:
                kws[f.name] = _current(it, obj, f.name) | extra
        out.add(it.instantiate(ClassObj(obj.cls), [], None, kws, None, site))
    return out.finish()


def _current(it: Host, obj: Instance, name: str) -> Vals:
    """Return what attribute `name` of dataclass instance `obj` may hold: its own or the default.

    A `field(default=...)` stands for its default; a default factory's results are already on
    the instance.
    """
    out = ValAcc(it.state.inst_attr(obj, name))
    for tok in it.state.lookup_class_attr(obj.cls, name):
        if isinstance(tok, Builtin) and tok.name == "<dataclass_field>":
            out.add(it.state.deref(tok.bound[1]))
        else:
            out.add_tok(tok)
    return out.finish()


def _field_values(it: Host, objs: Vals, seen: set[Instance]) -> Vals:
    """Return the values of the fields of the dataclass instances in `objs`, nested ones flattened.

    Containers are collapsed to their elements, as everywhere, and a dataclass instance found
    among the values is replaced by its own field values, as `asdict` and `astuple` turn it
    into a dict or tuple. `seen` stops cycles.
    """
    out: set[Token] = set()
    nested: list[Instance] = []
    for t in objs:
        if not (isinstance(t, Instance) and t not in seen and _is_dataclass(it, t.cls)):
            continue
        seen.add(t)
        for f in fields(it, t.cls):
            if f.initvar:
                continue
            for v in it.state.deref(_current(it, t, f.name)):
                if isinstance(v, Instance) and _is_dataclass(it, v.cls):
                    nested.append(v)
                else:
                    out.add(v)
    if nested:
        out.update(_field_values(it, frozenset(nested), seen))
    return frozenset(out)


@stub("dataclasses.asdict")
def _dataclass_asdict(it: Host, a: Args, site: Site) -> Vals:
    """Model `dataclasses.asdict(obj, dict_factory=dict)`: a new dict of the field values.

    With a `dict_factory`, it is called with a new list of the (name, value) pairs instead,
    and its result is returned.
    """
    vals = _field_values(it, a.get(0), set())
    factory = a.get(1, "dict_factory")
    if factory:
        return call(it, factory, [vals | frozenset([Box("list", Alloc.of(site))])], site)
    return vals | frozenset([Box("dict", Alloc.of(site))])


@stub("dataclasses.astuple")
def _dataclass_astuple(it: Host, a: Args, site: Site) -> Vals:
    """Model `dataclasses.astuple(obj, tuple_factory=tuple)`: a tuple of the field values.

    With a `tuple_factory`, it is called with a new list of the values instead, and its result
    is returned.
    """
    vals = _field_values(it, a.get(0), set())
    factory = a.get(1, "tuple_factory")
    if factory:
        return call(it, factory, [vals | frozenset([Box("list", Alloc.of(site))])], site)
    return vals


@stub("dataclasses.make_dataclass")
def _make_dataclass(_it: Host, _a: Args, _site: Site) -> Vals:
    """Model `dataclasses.make_dataclass(...)`: dynamic class creation is not tracked."""
    return EMPTY
