"""Regression tests for unsound spots: each test is a program whose traced run calls a function
that the analysis used to miss, or (named `..._still_...`) a precise case that the fix keeps.
Snippets marked `MODES` run in both modes; the others test flow mode only."""
from __future__ import annotations

import textwrap

import pytest

from callme import analyze_source

MODES = pytest.mark.parametrize("flow", [True, False], ids=["flow", "fi"])


def _at(src: str, text: str, *, flow: bool = True) -> set[str]:
    """Return the callee names at the unique call site whose source text equals `text`."""
    cg = analyze_source(textwrap.dedent(src), "t.py", "short", flow_sensitive=flow)
    sites = [s for s in cg.sites if s.text == text]
    assert len(sites) == 1, f"{text!r}: expected 1 site, found {len(sites)}"
    return set(cg.targets(sites[0]))


# ------------------------------------------------------------ #3 comprehension scope
@MODES
def test_comprehension_target_does_not_hide_global(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        x = f
        def h(xs):
            ys = [x for x in xs]
            x()
            return ys
        h([g])
    """
    assert _at(src, "x()", flow=flow) == {"f"}


@MODES
def test_comprehension_target_does_not_hide_enclosing_local(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        def outer():
            x = f
            def inner(xs):
                [x for x in xs]
                return x()
            return inner([g])
        outer()
    """
    assert _at(src, "x()", flow=flow) == {"f"}


@MODES
def test_comprehension_in_class_body_binds_no_attribute(flow: bool) -> None:
    src = """
        def g(_): pass
        class C:
            def x(self): pass
            ys = [x for x in [g]]
        C.x(C())
    """
    assert _at(src, "C.x(C())", flow=flow) == {"C.x"}


@MODES
def test_lambda_in_comprehension_reads_its_variable(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        x = g
        def h():
            fs = [lambda: x() for x in [f]]
            gs = [lambda: (lambda: x())() for x in [f]]
            for c in fs + gs:
                c()
        h()
    """
    cg = analyze_source(textwrap.dedent(src), "t.py", "short", flow_sensitive=flow)
    callees = {(e.caller.func.qualname, e.callee.func.qualname) for e in cg.edges}
    assert ("h.<lambda>@6", "f") in callees
    assert ("h.<lambda>@7", "f") in callees
    assert not any(c == "g" for _, c in callees)


@MODES
def test_nested_comprehensions_and_defaults_see_the_right_variable(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        def k(): pass
        def h():
            rows = [[g]]
            out = [[x for x in row] for x in rows]
            cbs = [lambda cb=x: cb() for x in [k]]
            for c in cbs:
                c()
            [x() for x in [f]]
            return out
        h()
    """
    assert _at(src, "cb()", flow=flow) == {"k"}
    assert _at(src, "x()", flow=flow) == {"f"}


# ------------------------------------------------------------ #5 strong kills need an exact callee
def test_kill_needs_every_path_of_the_callee() -> None:
    src = """
        import os
        def f(): pass
        def g(): pass
        h = f
        def setter():
            global h
            h = g
        if os.environ:
            cb = setter
        else:
            cb = os.getcwd          # unmodelled: the analysis sees no value here
        cb()
        h()
    """
    assert _at(src, "h()") == {"f", "g"}


def test_kill_needs_a_def_of_this_activation() -> None:
    src = """
        def f(): pass
        def g(): pass
        saved = []
        def outer():
            x = f
            def setx():
                nonlocal x
                x = g
            if saved:
                saved[0]()          # the setx of an earlier activation: writes its x
                return x()
            saved.append(setx)
        outer()
        outer()
    """
    assert _at(src, "x()") == {"f", "g"}


def test_kill_needs_the_name_to_still_hold_the_def() -> None:
    src = """
        import os
        def f(): pass
        def g(): pass
        def outer(other):
            x = f
            def setx():
                nonlocal x
                x = g
            if other:
                setx = other        # unmodelled: the analysis sees no value here
            setx()
            return x()
        outer(os.getcwd)
    """
    assert _at(src, "x()") == {"f", "g"}


def test_kill_through_a_parameter_or_alias_stays_weak() -> None:
    src = """
        import os
        def f(): pass
        def g(): pass
        def outer(other):
            x = f
            def setx():
                nonlocal x
                x = g
            cb = setx if os.environ else other
            cb()
            return x()
        outer(os.getcwd)
    """
    assert _at(src, "x()") == {"f", "g"}


def test_direct_call_of_a_local_def_still_kills() -> None:
    src = """
        def f(): pass
        def g(): pass
        h = f
        def setter():
            global h
            h = g
        setter()
        h()
        def outer():
            x = f
            def setx():
                nonlocal x
                x = g
            setx()
            return x()
        outer()
    """
    assert _at(src, "h()") == {"g"}
    assert _at(src, "x()") == {"g"}


# ------------------------------------------------------------ #9 defaults are evaluated at the def
@MODES
def test_method_default_reads_the_class_body(flow: bool) -> None:
    src = """
        def f(*_): pass
        class C:
            X = f
            def m(self, cb=X):
                cb()
            n = lambda self, cb=X: cb(self)
        C().m()
        C().n()
    """
    assert _at(src, "cb()", flow=flow) == {"f"}
    assert _at(src, "cb(self)", flow=flow) == {"f"}


@MODES
def test_default_of_a_nested_def_still_reads_the_method_locals(flow: bool) -> None:
    src = """
        def f(): pass
        class C:
            def m(self):
                def inner(cb=self.h):
                    cb()
                inner()
            def h(self):
                f()
        C().m()
    """
    assert _at(src, "cb()", flow=flow) == {"C.h"}


def test_default_holds_the_value_at_the_def() -> None:
    src = """
        def a(): pass
        def b(): pass
        x = a
        def f(cb=x):
            cb()
        x = b
        f()
    """
    assert _at(src, "cb()") == {"a"}


# ------------------------------------------------------------ #11 dataclass fields
@MODES
def test_dataclass_field_holds_its_argument(flow: bool) -> None:
    src = """
        from dataclasses import dataclass
        def f(): pass
        def g(): pass
        @dataclass
        class D:
            cb: object
            other: object = None
        D(f).cb()
        D(None, other=g).other()
    """
    assert _at(src, "D(f).cb()", flow=flow) == {"f"}
    assert _at(src, "D(None, other=g).other()", flow=flow) == {"g"}


@MODES
def test_dataclass_fields_follow_bases_and_field_kinds(flow: bool) -> None:
    src = """
        from dataclasses import KW_ONLY, InitVar, dataclass, field
        from typing import ClassVar
        def f(): pass
        def g(): pass
        def h(): pass
        def k(): pass
        @dataclass
        class A:
            a: object
            n: ClassVar[int] = 0
            late: object = field(init=False, default=h)
        @dataclass
        class B(A):
            b: object
            hook: InitVar[object] = None
            _: KW_ONLY
            z: object = None
            def __post_init__(self, hook):
                hook()
        x = B(f, g, k, z=h)
        x.a()
        x.b()
        x.z()
        x.late()
    """
    assert _at(src, "x.a()", flow=flow) == {"f"}
    assert _at(src, "x.b()", flow=flow) == {"g"}
    assert _at(src, "x.z()", flow=flow) == {"h"}
    assert _at(src, "x.late()", flow=flow) == {"h"}
    assert _at(src, "hook()", flow=flow) == {"k"}


@MODES
def test_dataclass_replace_asdict_and_astuple_carry_fields(flow: bool) -> None:
    src = """
        from dataclasses import asdict, astuple, dataclass, replace
        def f(): pass
        def g(): pass
        @dataclass
        class D:
            cb: object
            tag: object = None
        @dataclass
        class Outer:
            inner: D
        d = D(f)
        replace(d, cb=g).cb()
        replace(d, tag=1).cb()
        asdict(d)["cb"]()
        astuple(d)[0]()
        asdict(Outer(d))["inner"]["cb"]()
    """
    assert _at(src, "replace(d, cb=g).cb()", flow=flow) == {"g"}
    assert _at(src, "replace(d, tag=1).cb()", flow=flow) == {"f"}
    assert _at(src, "asdict(d)['cb']()", flow=flow) == {"f"}
    assert _at(src, "astuple(d)[0]()", flow=flow) == {"f"}
    assert _at(src, "asdict(Outer(d))['inner']['cb']()", flow=flow) == {"f"}


@MODES
def test_dataclass_factory_still_runs_only_when_not_given(flow: bool) -> None:
    src = """
        from dataclasses import dataclass, field
        def f(): pass
        def make(): return f
        @dataclass
        class D:
            cb: object = field(default_factory=make)
        def given():
            return D(f)
        given().cb()
    """
    cg = analyze_source(textwrap.dedent(src), "t.py", "short", flow_sensitive=flow)
    assert ("given", "make") not in cg.function_edges()
    assert _at(src, "given().cb()", flow=flow) == {"f"}


# ------------------------------------------------------------ #17 container methods
@MODES
def test_list_append_stores_even_when_an_element_defines_append(flow: bool) -> None:
    src = """
        def f(): pass
        class C:
            def append(self, x): pass
        xs = [C()]
        xs.append(f)
        xs[-1]()
    """
    assert _at(src, "xs[-1]()", flow=flow) == {"f"}


@MODES
def test_dict_get_reads_even_when_a_value_defines_get(flow: bool) -> None:
    src = """
        def f(): pass
        class Store:
            def get(self, key): return None
        d = {'a': f, 's': Store()}
        d.get('a')()
    """
    assert _at(src, "d.get('a')()", flow=flow) == {"f"}


@MODES
def test_method_stub_still_applies_to_values_without_a_box(flow: bool) -> None:
    src = """
        def f(): pass
        def h(**kw):
            kw.get('cb')()
        h(cb=f)
    """
    assert _at(src, "kw.get('cb')()", flow=flow) == {"f"}


# ------------------------------------------------------------ #12 conditional class attributes
@MODES
def test_conditional_override_does_not_hide_the_base_method(flow: bool) -> None:
    src = """
        import sys
        class B:
            def run(self): pass
        class S(B):
            if sys.argv:
                def run(self): pass
        S().run()
    """
    assert _at(src, "S().run()", flow=flow) == {"B.run", "S.run"}


@MODES
def test_unconditional_override_still_hides_the_base_method(flow: bool) -> None:
    src = """
        import sys
        class B:
            def run(self): pass
        class S(B):
            try:
                from os import getcwd as run
            except ImportError:
                def run(self): pass
        class T(B):
            def run(self): pass
        S().run()
        T().run()
    """
    assert _at(src, "S().run()", flow=flow) == {"S.run"}
    assert _at(src, "T().run()", flow=flow) == {"T.run"}


@MODES
def test_deleted_class_attribute_falls_back_to_the_base(flow: bool) -> None:
    src = """
        class B:
            def run(self): pass
        class S(B):
            def run(self): pass
            del run
        S().run()
    """
    assert "B.run" in _at(src, "S().run()", flow=flow)


@MODES
def test_conditional_attribute_may_still_reach_getattr(flow: bool) -> None:
    src = """
        import sys
        def g(): pass
        class C:
            if sys.argv:
                def run(self): pass
            def __getattr__(self, name):
                return g
        C().run()
    """
    assert _at(src, "C().run()", flow=flow) == {"C.run", "g"}


@MODES
def test_conditional_init_keeps_the_dataclass_init(flow: bool) -> None:
    src = """
        import sys
        from dataclasses import dataclass
        def f(): pass
        def g(): pass
        @dataclass
        class D:
            cb: object
            if sys.argv:
                def __init__(self, cb):
                    self.cb = g
        D(f).cb()
    """
    assert _at(src, "D(f).cb()", flow=flow) == {"f", "g"}


@MODES
def test_each_alternative_base_is_looked_up(flow: bool) -> None:
    src = """
        import sys
        class A:
            def run(self): pass
        class B:
            def run(self): pass
        Base = A if sys.argv else B
        class S(Base):
            pass
        class T(Base):
            def run(self):
                super().run()
        S().run()
        T().run()
    """
    assert _at(src, "S().run()", flow=flow) == {"A.run", "B.run"}
    assert _at(src, "super().run()", flow=flow) == {"A.run", "B.run"}


@MODES
def test_alternative_dataclass_bases_give_their_own_fields(flow: bool) -> None:
    src = """
        import sys
        from dataclasses import dataclass
        def f(): pass
        @dataclass
        class A:
            x: object
        @dataclass
        class B:
            y: object
        @dataclass
        class D(A if sys.argv else B):
            pass
        d = D(f)
        d.x()
        d.y()
    """
    assert _at(src, "d.x()", flow=flow) == {"f"}
    assert _at(src, "d.y()", flow=flow) == {"f"}


@MODES
def test_separate_bases_still_shadow_in_mro_order(flow: bool) -> None:
    src = """
        class A:
            def run(self): pass
        class B:
            def run(self): pass
        class S(A, B):
            pass
        S().run()
    """
    assert _at(src, "S().run()", flow=flow) == {"A.run"}


@MODES
def test_base_that_may_be_no_class_may_still_reach_getattr(flow: bool) -> None:
    src = """
        import sys
        def g(): pass
        class A:
            def run(self): pass
        Base = A if sys.argv else object
        class C(Base):
            def __getattr__(self, name):
                return g
        C().run()
    """
    assert _at(src, "C().run()", flow=flow) == {"A.run", "g"}


def test_too_many_alternative_mros_merge_without_hiding() -> None:
    from callme.analysis import mro as mro_mod
    from callme.analysis.state import State
    from callme.model import Builtin, ClassId
    st = State()
    leaf = ClassId("S", "t.py", 1, 0)
    pairs = [(ClassId(f"A{i}", "t.py", 10 + i, 0), ClassId(f"B{i}", "t.py", 20 + i, 0))
             for i in range(5)]  # 2**5 = 32 combinations, over MAX_ORDERS
    assert 2 ** len(pairs) > mro_mod.MAX_ORDERS
    st.add_bases(leaf, [list(p) for p in pairs])
    for a, b in pairs:
        st.add_class_attr(a, "run", frozenset([Builtin(a.uid)]), must=True)
        st.add_class_attr(b, "run", frozenset([Builtin(b.uid)]), must=True)
    st.add_class_attr(leaf, "run", frozenset([Builtin("own")]), must=True)
    everything = {Builtin(c.uid) for p in pairs for c in p}
    assert len(st.mros(leaf)) == 1 and set(st.mro(leaf)) == {leaf, *(c for p in pairs for c in p)}
    assert st.lookup_class_attr(leaf, "run") == everything | {Builtin("own")}
    assert st.lookup_class_attr(leaf, "run", after=leaf) == everything
    assert st.surely_has_class_attr(leaf, "run")
    assert not st.surely_has_class_attr(leaf, "other")

    small = State()  # under the cap: one C3 order per choice, each hiding the rest
    small.add_bases(leaf, [list(pairs[0])])
    a, b = pairs[0]
    small.add_class_attr(a, "run", frozenset([Builtin("a")]), must=True)
    small.add_class_attr(b, "run", frozenset([Builtin("b")]), must=True)
    assert small.mros(leaf) == ((leaf, a), (leaf, b))
    assert small.lookup_class_attr(leaf, "run") == {Builtin("a"), Builtin("b")}
    small.add_bases(leaf, [[None]])
    assert small.mros(leaf) == ((leaf, a), (leaf, b), (leaf,))
    assert not small.surely_has_class_attr(leaf, "run")


# ------------------------------------------------------------ #13 builtin container subclasses
@MODES
def test_container_subclass_holds_its_constructor_elements(flow: bool) -> None:
    src = """
        def f(): pass
        class L(list):
            pass
        for x in L([f]):
            x()
    """
    assert _at(src, "x()", flow=flow) == {"f"}


@MODES
def test_container_subclass_method_stores_through_self(flow: bool) -> None:
    src = """
        def f(): pass
        class L(list):
            def push(self, x):
                self.append(x)
        xs = L()
        xs.push(f)
        xs[0]()
        call = lambda cb: cb()
        call(*xs)
    """
    assert _at(src, "xs[0]()", flow=flow) == {"f"}
    assert _at(src, "cb()", flow=flow) == {"f"}


@MODES
def test_dict_subclass_keywords_and_super_setitem(flow: bool) -> None:
    src = """
        def on_load(): pass
        def on_save(): pass
        class Registry(dict):
            def __setitem__(self, k, v):
                super().__setitem__(k, v)
        r = Registry(a=on_load)
        r["b"] = on_save
        for h in r.values():
            h()
    """
    assert _at(src, "h()", flow=flow) == {"on_load", "on_save"}


@MODES
def test_container_subclass_super_init_and_iter(flow: bool) -> None:
    src = """
        def f(): pass
        class L(list):
            def __init__(self, items):
                super().__init__(items)
            def __iter__(self):
                return super().__iter__()
        for x in L([f]):
            x()
    """
    assert _at(src, "x()", flow=flow) == {"f"}


@MODES
def test_tuple_subclass_new_and_subscript(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        class P(tuple):
            pass
        class Q(tuple):
            def __new__(cls, a):
                return super().__new__(cls, (a,))
        P((f,))[0]()
        Q(g)[0]()
    """
    assert _at(src, "P((f,))[0]()", flow=flow) == {"f"}
    assert _at(src, "Q(g)[0]()", flow=flow) == {"g"}


@MODES
def test_user_override_of_a_container_method_is_kept(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        class L(list):
            def append(self, x):
                super().append(g)
        xs = L()
        xs.append(f)
        xs[0]()
    """
    assert _at(src, "xs[0]()", flow=flow) == {"g"}


@MODES
def test_container_base_is_inherited_and_unbound_methods_store(flow: bool) -> None:
    src = """
        from collections import OrderedDict
        def f(): pass
        def g(): pass
        class A(OrderedDict):
            pass
        class B(A):
            def put(self, x):
                dict.update(self, k=x)
        b = B()
        b.put(f)
        b.setdefault("k", g)
        b.get("k")()
    """
    assert _at(src, "b.get('k')()", flow=flow) == {"f", "g"}


@MODES
def test_generator_iter_yields_the_elements(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        class Bag:
            def __init__(self, items):
                self.items = items
            def __iter__(self):
                for i in self.items:
                    yield i
        class View:
            def __init__(self, items):
                self.items = items
            def __iter__(self):
                return iter(self.items)
        for x in Bag([f]):
            x()
        for y in View([g]):
            y()
    """
    assert _at(src, "x()", flow=flow) == {"f"}
    assert _at(src, "y()", flow=flow) == {"g"}


@MODES
def test_iterator_objects_still_have_next_called(flow: bool) -> None:
    src = """
        def f(): pass
        class It:
            def __next__(self):
                return f
        class Seq:
            def __iter__(self):
                return It()
        for x in Seq():
            x()
    """
    assert _at(src, "x()", flow=flow) == {"f"}


@MODES
def test_augmented_subscript_store_into_container_subclass(flow: bool) -> None:
    src = """
        def f(): pass
        class D(dict):
            pass
        d = D(k=[])
        e = d
        d["k"] += [f]   # stores into the box d and e stand for, not by widening d
        for x in e["k"]:
            x()
    """
    assert _at(src, "x()", flow=flow) == {"f"}


@MODES
def test_iterable_elements_of_a_list_stay_elements(flow: bool) -> None:
    src = """
        def f(): pass
        class Order:
            def __init__(self):
                self.lines = [f]
            def __iter__(self):
                return iter(self.lines)
            def m(self): pass
        for o in [Order()]:
            o.m()
        for c in sorted([Order()]):
            c.m()
        for n in iter([Order(), f]):
            n()
    """
    assert _at(src, "o.m()", flow=flow) == {"Order.m"}
    assert _at(src, "c.m()", flow=flow) == {"Order.m"}
    assert _at(src, "n()", flow=flow) == {"f"}


# ------------------------------------------------------------ #14 match patterns
@MODES
def test_class_pattern_keyword_captures_the_attribute(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        class P:
            def __init__(self, h): self.h = h
        class Q:
            def __init__(self, h): self.h = h
        class R(P):
            pass
        def run(s):
            match s:
                case P(h=cb):
                    cb()
        run(P(f)); run(Q(g)); run(R(f))
    """
    assert _at(src, "cb()", flow=flow) == {"f"}


@MODES
def test_class_pattern_positional_captures_via_match_args(flow: bool) -> None:
    src = """
        from dataclasses import dataclass
        def f(): pass
        def g(): pass
        class P:
            __match_args__ = ("a", "b")
            def __init__(self, a, b): self.a = a; self.b = b
        @dataclass
        class D:
            a: object
            b: object
        match P(f, g):
            case P(x, y):
                x()
                y()
        match D(f, g):
            case D(u, v):
                u()
                v()
    """
    assert _at(src, "x()", flow=flow) == {"f"}
    assert _at(src, "y()", flow=flow) == {"g"}
    assert _at(src, "u()", flow=flow) == {"f"}
    assert _at(src, "v()", flow=flow) == {"g"}


@MODES
def test_class_pattern_unknown_match_args_takes_every_attribute(flow: bool) -> None:
    src = """
        from collections import namedtuple
        def f(): pass
        def g(): pass
        names = ["a"]
        class P:
            __match_args__ = tuple(names)
            def __init__(self, a): self.a = a
        class N(namedtuple("N", "a")):
            def __init__(self, a): self.a = a
        match P(f):
            case P(x):
                x()
        match N(g):
            case N(y):
                y()
    """
    assert "f" in _at(src, "x()", flow=flow)
    assert "g" in _at(src, "y()", flow=flow)


@MODES
def test_class_pattern_property_or_and_as(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        class A:
            @property
            def h(self): return f
            def m(self): pass
        class B:
            def __init__(self): self.h = g
            def m(self): pass
        def run(s):
            match s:
                case A(h=cb) | B(h=cb):
                    cb()
            match s:
                case A() as a:
                    a.m()
        run(A()); run(B())
    """
    assert _at(src, "cb()", flow=flow) == {"f", "g"}
    assert _at(src, "a.m()", flow=flow) == {"A.m"}


@MODES
def test_sequence_pattern_iterates_and_builtin_class_matches_itself(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        class It(list):
            def __iter__(self):
                yield f
        match It():
            case [a]:
                a()
        match [g]:
            case list(xs):
                for x in xs:
                    x()
    """
    assert _at(src, "a()", flow=flow) == {"f"}
    assert _at(src, "x()", flow=flow) == {"g"}


# ------------------------------------------------------------ #16 dict keys
@MODES
def test_iterating_a_dict_gives_its_keys(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        def h(): pass
        for a in {f: 1}:
            a()
        d = {}
        d[g] = 1
        for b in d:
            b()
        e = {h: 1}
        for c in e.keys():
            c()
        for x, y in e.items():
            x()
    """
    assert _at(src, "a()", flow=flow) == {"f"}
    assert _at(src, "b()", flow=flow) == {"g"}
    assert _at(src, "c()", flow=flow) == {"h"}
    assert _at(src, "x()", flow=flow) == {"h"}


@MODES
def test_dict_lookups_stay_free_of_keys(flow: bool) -> None:
    src = """
        def f(): pass
        def g(): pass
        d = {f: g}
        d[f]()
        d.get(f)()
        d.pop(f)()
        dict(d)[f]()
        {**d}[f]()
        for k in d.keys():
            k()
    """
    for call in ("d[f]()", "d.get(f)()", "d.pop(f)()", "dict(d)[f]()", "{**d}[f]()"):
        assert _at(src, call, flow=flow) == {"g"}, call
    assert _at(src, "k()", flow=flow) == {"f"}


@MODES
def test_dict_writers_record_keys(flow: bool) -> None:
    src = """
        def f1(): pass
        def f2(): pass
        def f3(): pass
        def f4(): pass
        def f5(): pass
        def f6(): pass
        def f7(): pass
        def f8(): pass
        a = {}
        a.setdefault(f1, 1)
        a.update({f2: 1})
        a.update([(f3, 1)])
        a |= {f4: 1}
        b = dict.fromkeys([f5])
        c = {k: 1 for k in [f6]} | dict([(f7, 1)])
        e = {**{f8: 1}}
        for x in a:
            x()
        for y in b:
            y()
        for z in c:
            z()
        for w in e:
            w()
    """
    assert _at(src, "x()", flow=flow) == {"f1", "f2", "f3", "f4"}
    assert _at(src, "y()", flow=flow) == {"f5"}
    assert _at(src, "z()", flow=flow) == {"f6", "f7"}
    assert _at(src, "w()", flow=flow) == {"f8"}


@MODES
def test_consumers_of_a_dict_see_its_keys(flow: bool) -> None:
    src = """
        def f(): pass
        def call(cb): cb()
        d = {f: 1}
        sorted(d)[0]()
        list(map(call, d))
        [*d][0]()
        (u,) = d
        u()
        next(iter(d))()
        def run(*cbs):
            for q in cbs:
                q()
        run(*d)
    """
    for c in ("sorted(d)[0]()", "cb()", "[*d][0]()", "u()", "next(iter(d))()", "q()"):
        assert "f" in _at(src, c, flow=flow), c


@MODES
def test_collections_dicts_and_dict_subclasses_record_keys(flow: bool) -> None:
    src = """
        from collections import Counter, OrderedDict, defaultdict
        def f1(): pass
        def f2(): pass
        def f3(): pass
        def f4(): pass
        def f5(): pass
        groups = defaultdict(list)
        groups[f1].append(1)
        for a in groups:
            a()
        for b in Counter([f2]):
            b()
        for c in OrderedDict({f3: 1}):
            c()
        class D(dict):
            def put(self, k, v):
                super().__setitem__(k, v)
        dd = D({f4: 1})
        dd.put(f5, 1)
        for e in dd:
            e()
    """
    assert _at(src, "a()", flow=flow) == {"f1"}
    assert _at(src, "b()", flow=flow) == {"f2"}
    assert _at(src, "c()", flow=flow) == {"f3"}
    assert _at(src, "e()", flow=flow) == {"f4", "f5"}


@MODES
def test_a_defaultdict_factory_is_still_not_called_by_its_keys(flow: bool) -> None:
    src = """
        from collections import defaultdict
        def make(): return defaultdict(list)
        series = defaultdict(make)
        series["k"][1.0].append(2.0)
        buckets = series.get("k", {})
        vals = [v for start in sorted(buckets) for v in buckets[start]]
        vals[-1]
    """
    cg = analyze_source(textwrap.dedent(src), "t.py", "short", flow_sensitive=flow)
    assert _at(src, "series['k']", flow=flow) == {"make"}
    assert not [cg.targets(s) for s in cg.sites if s.text == "vals[-1]" and cg.targets(s)]


# ------------------------------------------------------------ #23 annotations
@MODES
def test_def_annotations_are_evaluated(flow: bool) -> None:
    src = """
        def f1(): pass
        def f2(): pass
        def f3(): pass
        def f4(): pass
        def f5(): pass
        def f6(): pass
        def f7(): pass
        def h(q: f1(), /, x: f2() = 1, *args: f3(), y: f4(), **kws: f5()) -> f6(): pass
        class C:
            T = f7
            def m(self, z: T()) -> None: pass
    """
    for i in range(1, 7):
        assert _at(src, f"f{i}()", flow=flow) == {f"f{i}"}, i
    assert _at(src, "T()", flow=flow) == {"f7"}


@MODES
def test_module_and_class_annotations_are_evaluated(flow: bool) -> None:
    src = """
        class O:
            a = 0
        def f(): pass
        def g(): pass
        def h(): pass
        def k(): return O()
        def j(): return 0
        m: f() = 1
        class C:
            n: g()
        def run():
            k().a: int
            k()[j()]: int
            class Inner:
                v: h()
        run()
    """
    assert _at(src, "f()", flow=flow) == {"f"}
    assert _at(src, "g()", flow=flow) == {"g"}
    assert _at(src, "h()", flow=flow) == {"h"}
    assert _at(src, "j()", flow=flow) == {"j"}


@MODES
def test_a_lambda_in_an_annotation_runs(flow: bool) -> None:
    src = """
        def f(): pass
        def h(x: (lambda: f())()): pass
    """
    assert _at(src, "(lambda: f())()", flow=flow) == {"h.<lambda>@3"}
    assert _at(src, "f()", flow=flow) == {"f"}


@MODES
def test_annotations_that_never_run_are_no_call_sites(flow: bool) -> None:
    local = """
        def f(): pass
        def run():
            z: f() = 1
        run()
    """
    future = """
        from __future__ import annotations
        def f(): pass
        def h(x: f()) -> f(): pass
        m: f() = 1
        class C:
            n: f()
    """
    for src in (local, future):
        cg = analyze_source(textwrap.dedent(src), "t.py", "short", flow_sensitive=flow)
        assert not [s for s in cg.sites if s.text == "f()"]
