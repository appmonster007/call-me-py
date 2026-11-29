"""Method resolution orders of classes whose base classes are not all known for sure.

A base expression may evaluate to one of several classes (`Base = A if c else B`), or to a
class or to something that is not a user class (`A if c else object`). `State.bases` keeps one
slot per base expression, holding its alternatives, and `compute_mro` gives one C3
linearisation per choice of an alternative in each slot. An ordinary class has a single one.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from itertools import product
from math import prod

from ..model import ClassId

MAX_ORDERS = 16  # linearisations kept per class; past it, one merged order in which nothing hides
Slot = tuple[ClassId | None, ...]  # what one base expression may be; None: no user class
Bases = Mapping[ClassId, tuple[Slot, ...]]


@dataclass(frozen=True, slots=True)
class Mro:
    """The orders in which an attribute lookup on one class may visit the classes.

    orders  one C3 linearisation per choice of base classes, each starting with the class
            itself
    merged  every class in `orders`, each once, in the order first seen
    exact   False when there would be more than `MAX_ORDERS` linearisations: `orders` is then
            the single merged order, in which no class hides the attributes of another
    single  the one order of an ordinary class (exact, with one linearisation), else None
    """

    orders: tuple[tuple[ClassId, ...], ...]
    merged: tuple[ClassId, ...]
    exact: bool
    single: tuple[ClassId, ...] | None


def compute_mro(cls: ClassId, bases: Bases) -> Mro:
    """Return the MROs of `cls` from the base slots known so far.

    A cyclic hierarchy, which only stale values can produce, is cut where it closes. When C3
    finds no consistent order, it takes the next class depth first instead of failing.
    """
    orders = _orders(cls, bases, set())
    if orders is None:
        merged = _merged(cls, bases, set())
        return Mro((merged,), merged, False, None)
    single = orders[0] if len(orders) == 1 else None
    return Mro(tuple(orders), tuple(_unique(c for o in orders for c in o)), True, single)


def _orders(cls: ClassId, bases: Bases,
            visiting: set[ClassId]) -> list[tuple[ClassId, ...]] | None:
    """Return the linearisations of `cls`, or None if there are more than `MAX_ORDERS`.

    visiting  the classes on the current path; a base among them is left out
    """
    slots = bases.get(cls, ())
    if not slots:
        return [(cls,)]
    visiting.add(cls)
    choices: list[list[tuple[ClassId, ...]]] = []  # per slot, each base's orders; () for none
    for slot in slots:
        opts: list[tuple[ClassId, ...]] = []
        for b in slot:
            if b is None or b in visiting:
                opts.append(())
                continue
            sub = _orders(b, bases, visiting)
            if sub is None:
                visiting.discard(cls)
                return None
            opts.extend(sub)
        choices.append(_unique(opts) or [()])
    visiting.discard(cls)
    if prod(len(c) for c in choices) > MAX_ORDERS:
        return None
    out: list[tuple[ClassId, ...]] = []
    for combo in product(*choices):
        seqs: dict[ClassId, tuple[ClassId, ...]] = {}
        for o in combo:
            if o:
                seqs.setdefault(o[0], o)  # a base chosen in two slots counts once
        order = _c3(cls, [list(o) for o in seqs.values()] + [list(seqs)])
        if order not in out:
            out.append(order)
    return out


def _merged(cls: ClassId, bases: Bases, visiting: set[ClassId]) -> tuple[ClassId, ...]:
    """Return one linearisation of `cls` that takes every alternative of every slot as a base."""
    flat = _unique(b for slot in bases.get(cls, ()) for b in slot
                   if b is not None and b not in visiting)
    if not flat:
        return (cls,)
    visiting.add(cls)
    seqs = [list(_merged(b, bases, visiting)) for b in flat]
    visiting.discard(cls)
    return _c3(cls, seqs + [list(flat)])


def _c3(cls: ClassId, seqs: list[list[ClassId]]) -> tuple[ClassId, ...]:
    """Merge the base linearisations and the list of bases in `seqs` after `cls`, as C3 does.

    `seqs` is consumed. Where no class can come next consistently, the head of the first
    remaining sequence is taken.
    """
    out: list[ClassId] = [cls]
    while True:
        seqs = [s for s in seqs if s]
        if not seqs:
            return tuple(out)
        cand: ClassId | None = None
        for s in seqs:
            h = s[0]
            if not any(h in other[1:] for other in seqs):
                cand = h
                break
        if cand is None:  # inconsistent hierarchy: safe DFS fallback
            cand = seqs[0][0]
        if cand not in out:
            out.append(cand)
        for s in seqs:
            if s and s[0] == cand:
                s.pop(0)


def _unique[T](xs: Iterable[T]) -> list[T]:
    """Return the items of `xs` without repeats, in the order first seen."""
    return list(dict.fromkeys(xs))
