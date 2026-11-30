"""Layer 2 of the state: `ClassLayer`, class namespaces and the class hierarchy: bases, builtin
container bases, metaclasses, the MROs a class may have, and attribute lookup along them."""
from __future__ import annotations

from collections.abc import Iterable, Sequence

from ...model import EMPTY, ClassId, Token, ValAcc, Vals
from ..mro import Mro, compute_mro
from .base import EMPTY_ENV, NO_NAMES
from .tables import TableLayer


class ClassLayer(TableLayer):
    """Layer 2 of `State`: class attributes, the hierarchy, and lookups along the MROs.

    The MROs (`_mro`) and `container_kinds` are cached until the hierarchy grows.
    """

    def add_class_attr(self, cls: ClassId, name: str, vals: Vals, must: bool = False) -> None:
        """Join `vals` into attribute `name` of class `cls`, setting `changed` if it grew.

        must  the class body binds `name` on every path through it, or a decorator always
              sets it, so it hides the attribute of the same name on the bases
        """
        existing = self.class_attrs.get(cls)
        is_new = existing is None or name not in existing
        grown = self._class_acc.join(self.class_attrs, cls, name, vals, allow_empty=True)
        if must:
            names = self.class_must.setdefault(cls, set())
            if name not in names:
                names.add(name)
                grown = True
        if grown:
            if self.dispatch is not None:
                if name == "__call__":
                    self.dispatch.invalidate_call(cls)
                elif name == "__init__" or name == "__new__":
                    self.dispatch.invalidate_init(cls)
            self.grew(("class_attr", cls, name))
            if is_new:
                self.grew(("class", cls))

    def class_attr_items(self, cls: ClassId) -> list[tuple[str, Vals]]:
        """Return the attributes defined on class `cls` itself, in definition order."""
        self._class_acc.flush_key(self.class_attrs, cls)
        items = list(self.class_attrs.get(cls, EMPTY_ENV).items())
        d = self.deps
        if d is not None:
            d.read_class(cls)
            for name, _ in items:
                d.read_class_attr(cls, name)
        return items

    def has_own_class_attr(self, cls: ClassId, name: str) -> bool:
        """Return True if class `cls` itself may define attribute `name`."""
        d = self.deps
        if d is not None:
            d.read_class_attr(cls, name)
        return name in self.class_attrs.get(cls, {})

    def surely_has_own_class_attr(self, cls: ClassId, name: str) -> bool:
        """Return True if class `cls` itself binds `name` on every path through its body."""
        d = self.deps
        if d is not None:
            d.read_class_attr(cls, name)
        return name in self.class_must.get(cls, NO_NAMES)

    def add_bases(self, cls: ClassId, slots: Sequence[Sequence[ClassId | None]]) -> None:
        """Join the alternatives of each base slot of `cls` into those known; clear the MRO cache.

        slots  per base expression, in order, the classes it may evaluate to; None stands for a
               value that is no user class (`object`, say), so the slot may add no base
        """
        old = self.bases.get(cls, ())
        merged = [list(s) for s in old] + [[] for _ in range(len(slots) - len(old))]
        for alts, slot in zip(merged, slots):
            for b in slot:
                if b != cls and b not in alts:
                    alts.append(b)
        tup = tuple(tuple(alts) for alts in merged)
        if tup != old:
            self.bases[cls] = tup
            self._mro_cache.clear()
            self._kinds_cache.clear()
            if self.deps is not None and self.deps.seen_mro:
                self.deps.seen_mro.clear()
            self._deref_memo.evict_hier(cls, self.deps)
            if self.dispatch is not None:
                self.dispatch.invalidate_hier(cls)
            self.grew(("hierarchy", cls))

    def add_builtin_bases(self, cls: ClassId, kinds: Iterable[str]) -> None:
        """Record that `cls` has builtin container bases, by the `Box` kinds their instances hold.

        Clears the caches that depend on the hierarchy, since instances of `cls` and of its
        subclasses now stand for containers (`backing_boxes`).
        """
        own = self.builtin_bases.get(cls)
        new = set(kinds) if own is None else (set(kinds) - own)
        if new:
            was_empty = not self.builtin_bases
            if own is None:
                self.builtin_bases[cls] = new
            else:
                own |= new
            self._kinds_cache.clear()
            if was_empty:
                self._deref_memo.evict_with_insts(self.deps)
            self._deref_memo.evict_hier(cls, self.deps)
            if self.dispatch is not None:
                self.dispatch.invalidate_hier(cls)
            if was_empty:
                self.grew(("builtin_bases", None))
            self.grew(("hierarchy", cls))

    def container_kinds(self, cls: ClassId) -> frozenset[str]:
        """Return the `Box` kinds of the builtin containers that `cls` may inherit from.

        These are the `builtin_bases` of every class that may be in its MRO; usually there are
        none. Reads the hierarchy, and is cached until it grows.
        """
        if not self.builtin_bases:
            d = self.deps
            if d is not None:
                d.read_builtin_bases()
            return NO_NAMES
        m = self._mro(cls)
        kinds = self._kinds_cache.get(cls)
        if kinds is None:
            found: set[str] = set()
            for c in m.merged:
                found |= self.builtin_bases.get(c, NO_NAMES)
            kinds = self._kinds_cache[cls] = frozenset(found)
        return kinds

    def add_metaclass(self, cls: ClassId, meta: ClassId) -> None:
        """Record `meta` as a metaclass of `cls`; a class is never its own metaclass."""
        if meta == cls:
            return
        group = self.metaclasses.setdefault(cls, set())
        if meta not in group:
            group.add(meta)
            if self.dispatch is not None:
                self.dispatch.invalidate_hier(cls)
            self.grew(("hierarchy", cls))

    def get_metaclasses(self, cls: ClassId) -> frozenset[ClassId]:
        """Return the metaclasses of `cls`: in each MRO, those of the first class that has any."""
        m = self._mro(cls)
        out: set[ClassId] = set()
        for order in m.orders:
            for c in order:
                ms = self.metaclasses.get(c)
                if ms:
                    out |= ms
                    if m.exact:
                        break
        return frozenset(out)

    def _mro(self, cls: ClassId) -> Mro:
        """Return the MROs of `cls` from the bases known so far (cached until the bases grow)."""
        m = self._mro_cache.get(cls)
        if m is None:
            m = self._mro_cache[cls] = compute_mro(cls, self.bases)
        d = self.deps
        if d is not None:
            d.read_mro(cls, m.merged)
        return m

    def mro(self, cls: ClassId) -> tuple[ClassId, ...]:
        """Return every class that may be in the MRO of `cls`, `cls` first, each once.

        This is the C3 linearisation, unless a base expression may be one of several classes:
        then it merges the MROs of `mros`. It suits membership tests.
        """
        return self._mro(cls).merged

    def mro_exact(self, cls: ClassId) -> bool:
        """Return False if `cls` would have more than `mro.MAX_ORDERS` MROs.

        `mros` then gives the merged order, in which a class does not hide the classes after it.
        """
        return self._mro(cls).exact

    def mros(self, cls: ClassId) -> tuple[tuple[ClassId, ...], ...]:
        """Return the C3 MROs that `cls` may have, one per choice among alternative bases.

        An ordinary class has one. When there would be more than `mro.MAX_ORDERS`, this is the
        merged order of `mro`.
        """
        return self._mro(cls).orders

    def lookup_class_attr(self, cls: ClassId, name: str, *, after: ClassId | None = None) -> Vals:
        """Return the values that attribute `name` of class `cls` may have, or `EMPTY`.

        Along each MRO, the classes that define `name` are joined up to the first that binds
        it on every path through its body (`ClassInfo.must_attrs`), which hides the others.
        The results of all MROs are joined. Each `(class, name)` looked at is recorded as read.

        after  search each MRO after this class, as `super()` does; an MRO without it gives
               `EMPTY`
        """
        m = self._mro(cls)
        single = m.single
        if single is not None and after is None:  # the common case, inlined
            d = self.deps
            found: Vals | None = None
            acc: set[Token] | None = None
            for c in single:
                if d is not None:
                    d.read_class_attr(c, name)
                attrs = self.class_attrs.get(c)
                if attrs is not None and name in attrs:
                    if self._class_acc.dirty:
                        self._class_acc.flush_name(self.class_attrs, c, name)
                    v = attrs[name]
                    if acc is not None:
                        acc.update(v)
                    elif found is None:
                        found = v
                    elif v and v is not found:
                        acc = set(found)
                        acc.update(v)
                    if name in self.class_must.get(c, NO_NAMES):
                        if acc is not None:
                            return frozenset(acc)
                        return EMPTY if found is None else found
            return frozenset(acc) if acc is not None else (EMPTY if found is None else found)
        out = ValAcc()
        for order in m.orders:
            if after is not None:
                if after not in order:
                    continue
                if m.exact:
                    order = order[order.index(after) + 1:]
                else:  # in the merged order, any other class but `cls` may come after it
                    order = tuple(c for c in order if c != after and c != cls)
            out.add(self._lookup_in(order, name, m.exact))
        return out.finish()

    def _lookup_in(self, order: tuple[ClassId, ...], name: str, hide: bool) -> Vals:
        """Return the values of `name` on the classes of `order`, up to one that surely binds it.

        hide  stop at a class that binds `name` on every path; False joins every class
        """
        d = self.deps
        out = ValAcc()
        for c in order:
            if d is not None:
                d.read_class_attr(c, name)
            attrs = self.class_attrs.get(c)
            if attrs is None or name not in attrs:
                continue
            self._class_acc.flush_name(self.class_attrs, c, name)
            out.add(attrs[name])
            if hide and name in self.class_must.get(c, NO_NAMES):
                break
        return out.finish()

    def surely_has_class_attr(self, cls: ClassId, name: str) -> bool:
        """Return True if every lookup of `name` on `cls` finds it on a class.

        That is the case when each MRO has a class that binds `name` on every path through its
        body. Every `(class, name)` looked at, up to that one, is recorded as read.
        """
        m = self._mro(cls)
        d = self.deps
        for order in m.orders if m.exact else ((cls,),):
            for c in order:
                if d is not None:
                    d.read_class_attr(c, name)
                if name in self.class_must.get(c, NO_NAMES):
                    break
            else:
                return False
        return True
