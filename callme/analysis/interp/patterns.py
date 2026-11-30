"""Layer 10 of the interpreter, `PatternLayer`: `match` patterns."""
from __future__ import annotations

import ast
from typing import Final

from ...model import (EMPTY, Box, Builtin, ClassId, ClassObj, Instance, Site, Token, ValAcc, Vals,
                      join_vals)
from ...stubs import dataclass_match_args
from .definitions import DefLayer

# builtin classes whose class pattern takes one positional sub-pattern: the subject itself
MATCH_SELF: Final = frozenset({"bool", "bytearray", "bytes", "dict", "float", "frozenset", "int",
                               "list", "set", "str", "tuple"})


def _join(binds: dict[str, Vals], name: str, vals: Vals) -> None:
    """Join `vals` into the capture `name` of `binds`."""
    old = binds.get(name)
    binds[name] = vals if old is None else join_vals(old, vals)


class PatternLayer(DefLayer):
    """Layer 10: `match` patterns. What each part of a pattern is matched against, and what
    its captures bind.
    """

    def match_pattern(self, p: ast.pattern, vals: Vals, binds: dict[str, Vals]) -> Vals:
        """Match pattern `p` against a subject that may be `vals`; return what `p` may match.

        Captures are joined into `binds`, so the alternatives of `|` add up. A sub-pattern is
        matched against what Python gives it: the elements of a sequence (`iterate`), the
        values of a mapping, the attributes of a class pattern's instances (`_class_pattern`).
        Only class patterns narrow the subject. Value patterns, mapping keys and class names
        are evaluated.
        """
        if isinstance(p, ast.MatchValue):
            self.eval(p.value)
            return vals
        if isinstance(p, ast.MatchSequence):
            elems = self.iterate(vals, self.site(p, "iter"))
            for sub in p.patterns:
                if isinstance(sub, ast.MatchStar):
                    if sub.name is not None:
                        _join(binds, sub.name, elems)
                else:
                    self.match_pattern(sub, elems, binds)
            return vals
        if isinstance(p, ast.MatchMapping):
            for k in p.keys:
                self.eval(k)
            values = self.state.deref(vals)
            for sub in p.patterns:
                self.match_pattern(sub, values, binds)
            if p.rest is not None:
                _join(binds, p.rest, vals)
            return vals
        if isinstance(p, ast.MatchClass):
            return self._class_pattern(p, vals, binds)
        if isinstance(p, ast.MatchAs):
            got = vals if p.pattern is None else self.match_pattern(p.pattern, vals, binds)
            if p.name is not None:
                _join(binds, p.name, got)
            return got
        if isinstance(p, ast.MatchOr):
            out = ValAcc()
            for alt in p.patterns:
                out.add(self.match_pattern(alt, vals, binds))
            return out.finish()
        return vals  # MatchSingleton

    def _class_pattern(self, p: ast.MatchClass, vals: Vals, binds: dict[str, Vals]) -> Vals:
        """Match class pattern `p`; return the values in `vals` that may be its instances.

        A keyword sub-pattern is matched against that attribute of those instances
        (`attr_value`), and the i-th positional one against the attribute
        `__match_args__[i]` names (`_positional`). Its implicit calls, such as property
        getters, are made at the pattern's "attr" site.
        """
        classes = self.eval(p.cls)
        objs = self._instances_of(vals, classes)
        site = self.site(p, "attr")
        for i, sub in enumerate(p.patterns):
            self.match_pattern(sub, self._positional(classes, objs, i, site), binds)
        for name, sub in zip(p.kwd_attrs, p.kwd_patterns):
            self.match_pattern(sub, self.attr_value(objs, name, site), binds)
        return objs

    def _instances_of(self, vals: Vals, classes: Vals) -> Vals:
        """Return the values in `vals` that may be instances of a class in `classes`.

        Only user classes narrow: an instance is kept if one of them may be in its MRO, a
        class if one of them may be in the MRO of its metaclass, and a widening box always.
        With any other class in `classes`, such as a builtin one, or none known, all of `vals`
        is kept. `__instancecheck__` and virtual subclasses (`ABC.register`) are not modelled.
        """
        if not classes or any(not isinstance(c, ClassObj) for c in classes):
            return vals
        wanted = {c.cls for c in classes if isinstance(c, ClassObj)}
        out: list[Token] = []
        for t in vals:
            if isinstance(t, Instance):
                keep = not wanted.isdisjoint(self.state.mro(t.cls))
            elif isinstance(t, ClassObj):
                keep = any(not wanted.isdisjoint(self.state.mro(m))
                           for m in self.state.get_metaclasses(t.cls))
            else:
                keep = isinstance(t, Box) and t.widen
            if keep:
                out.append(t)
        return frozenset(out)

    def _positional(self, classes: Vals, objs: Vals, i: int, site: Site) -> Vals:
        """Return what the `i`-th positional sub-pattern of a class pattern is matched against.

        That is the attribute that `__match_args__[i]` names, on the instances `objs`, for
        each class in `classes` (`_match_args`). A builtin class that matches itself
        (`MATCH_SELF`) gives its first sub-pattern the whole subject. When the names are not
        known for some class, the sub-pattern is matched against the subject, its contents and
        every attribute of the instances (`_all_attrs`).
        """
        lists: list[tuple[str, ...] | None] = []  # None: the subject itself
        for c in classes:
            if isinstance(c, ClassObj):
                got = self._match_args(c.cls)
            elif isinstance(c, Builtin) and c.name in MATCH_SELF and not c.bound:
                got = [None]
            else:
                got = None
            if got is None:
                return self.state.deref(objs) | self._all_attrs(objs, site)
            lists.extend(got)
        out = ValAcc()
        for names in lists:
            if names is None:
                if i == 0:
                    out.add(objs)
            elif i < len(names):
                out.add(self.attr_value(objs, names[i], site))
        return out.finish()

    def _match_args(self, cls: ClassId) -> list[tuple[str, ...]] | None:
        """Return the `__match_args__` class `cls` may have, one per MRO; None if not known.

        In each MRO, the first class that defines it gives it: its literal value
        (`ClassInfo.match_args`), or the one that `@dataclass` makes
        (`stubs.dataclass_match_args`). It is not known when it is not a literal, when no user
        class in some MRO defines it (a base that is no user class, such as a named tuple, may
        do so), or when `cls` has more than `mro.MAX_ORDERS` MROs.
        """
        if not self.state.mro_exact(cls):
            return None
        out: list[tuple[str, ...]] = []
        for order in self.state.mros(cls):
            for c in order:
                if self.state.has_own_class_attr(c, "__match_args__"):
                    names = self.prog.classes[c].match_args
                    if names is None:
                        return None
                    out.append(names)
                    break
                made = dataclass_match_args(self, c)
                if made is not None:
                    out.extend(made)
                    break
            else:
                return None
        return out

    def _all_attrs(self, objs: Vals, site: Site) -> Vals:
        """Return the values of every attribute that the instances in `objs` may have."""
        names: dict[str, None] = {}
        for t in objs:
            if isinstance(t, Instance):
                d = self.state.deps
                if d is not None:
                    d.read_inst(t)
                names.update(dict.fromkeys(self.state.inst_attrs.get(t, {})))
                for c in self.state.mro(t.cls):
                    names.update(dict.fromkeys(n for n, _ in self.state.class_attr_items(c)))
        out = ValAcc()
        for n in names:
            out.add(self.attr_value(objs, n, site))
        return out.finish()
