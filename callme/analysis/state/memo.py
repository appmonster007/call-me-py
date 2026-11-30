"""`DerefMemo`: the results of `State.deref`, each kept until something it read grows."""
from __future__ import annotations

from collections.abc import Iterable
from typing import final

from ...model import Box, ClassId, Vals
from ..deps import Deps

DerefEntry = tuple[Vals, tuple[Box, ...], bool, tuple[ClassId, ...]]
"""One memoised `deref` result and what it read.

```text
[0]  the result
[1]  the representative boxes whose contents it holds (`BoxGraph.find`)
[2]  whether the input held an instance with an allocation site
[3]  every class that may be in the MROs of those instances; empty while no class had a
     builtin container base, since the instances then stand for no container
```
"""


@final
class DerefMemo:
    """The memoised results of `State.deref`, indexed by what each one read.

    A result is evicted when one of its boxes grows or is merged into a grown SCC, when the
    hierarchy of one of its classes grows, and, for a result with instances computed while no
    class had a builtin container base, when the first such base appears. Evicting a result
    also forgets that the visit in progress recorded its reads (`Deps.seen_deref`), so the next
    lookup records them again.

    results  the memo itself, read directly by `deref`
    """

    __slots__ = ("results", "_by_box", "_by_hier", "_with_insts")

    def __init__(self) -> None:
        """Start with no results."""
        self.results: dict[Vals, DerefEntry] = {}
        self._by_box: dict[Box, set[Vals]] = {}
        self._by_hier: dict[ClassId, set[Vals]] = {}
        self._with_insts: set[Vals] = set()

    def __contains__(self, vals: Vals) -> bool:
        return vals in self.results

    def add(self, vals: Vals, entry: DerefEntry) -> None:
        """Memoise `entry` as the result for `vals`, indexed by the boxes and classes it read."""
        self.results[vals] = entry
        _, boxes, has_inst, hier_classes = entry
        for b in boxes:
            _index(self._by_box, b, vals)
        if has_inst:
            if hier_classes:
                for c in hier_classes:
                    _index(self._by_hier, c, vals)
            else:
                self._with_insts.add(vals)

    def evict_box(self, box: Box, deps: Deps | None) -> None:
        """Evict the results that hold the contents of representative box `box`."""
        affected = self._by_box.pop(box, None)
        if affected is not None:
            self._drop(affected, deps)

    def evict_hier(self, cls: ClassId, deps: Deps | None) -> None:
        """Evict the results whose instances may have `cls` in their MROs."""
        affected = self._by_hier.pop(cls, None)
        if affected is not None:
            self._drop(affected, deps)

    def evict_with_insts(self, deps: Deps | None) -> None:
        """Evict the results with instances computed while no class had a builtin container base."""
        if self._with_insts:
            self._drop(self._with_insts, deps)
            self._with_insts.clear()

    def move_box(self, old: Box, rep: Box) -> None:
        """Index the results that read box `old` under `rep`, the SCC it was merged into."""
        affected = self._by_box.pop(old, None)
        if affected is not None:
            dst = self._by_box.get(rep)
            if dst is None:
                self._by_box[rep] = affected
            else:
                dst.update(affected)

    def clear(self) -> None:
        """Forget every result."""
        self.results.clear()
        self._by_box.clear()
        self._by_hier.clear()
        self._with_insts.clear()

    def _drop(self, affected: Iterable[Vals], deps: Deps | None) -> None:
        """Remove the results for `affected`, and their marks in `deps.seen_deref`."""
        results = self.results
        seen = deps.seen_deref if deps is not None and deps.seen_deref else None
        for v in affected:
            results.pop(v, None)
            if seen is not None:
                seen.discard(v)


def _index[K](index: dict[K, set[Vals]], key: K, vals: Vals) -> None:
    """Add `vals` to the set that `index` holds under `key`."""
    s = index.get(key)
    if s is None:
        index[key] = {vals}
    else:
        s.add(vals)
