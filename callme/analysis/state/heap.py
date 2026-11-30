"""Layer 3 of the state: `HeapLayer`, the heap: what is stored into each container `Box`, the
keys of dicts, and `deref`, which follows the containers held by containers."""
from __future__ import annotations

from collections.abc import Iterable, Sequence

from ...model import EMPTY, Box, Builtin, ClassId, Instance, Token, ValAcc, Vals, keys_box
from ...stubs import DEFAULTDICT_HOOK
from ..deps import Deps
from .classes import ClassLayer
from .memo import DerefEntry


class HeapLayer(ClassLayer):
    """Layer 3 of `State`: the heap and the box-inclusion graph (`BoxGraph`) behind `deref`.

    An instance of a class with a builtin container base, such as `class L(list)`, stands for a
    container `Box` of that kind allocated with it (`backing_boxes`).
    """

    def rebuild_box_graph(self) -> None:
        """Rebuild the incremental box-inclusion graph from `self.heap` and clear `deref` caches.

        Called after deserialising `State.heap` directly (e.g. `persist.state_from_dict`).
        """
        self._heap_acc.flush_all(self.heap)
        self._box_graph.rebuild(self.heap)
        self._deref_memo.clear()

    def add_heap(self, box: Box, vals: Vals) -> None:
        """Join `vals` into what is stored in container `box`, updating the box-inclusion graph."""
        diff = self._heap_acc.join_diff(self.heap, box, vals)
        if diff is None:
            return
        grown_reps, merges, grown_merged = self._box_graph.add_tokens(box, diff)
        memo = self._deref_memo
        if merges:
            d = self.deps
            for old, rep in merges:
                if old in grown_merged:
                    memo.evict_box(old, d)
                    self.grew(("heap", old))
                else:
                    memo.move_box(old, rep)
                if d is not None:
                    d.merge_heap(old, rep)
        for rep in grown_reps:
            memo.evict_box(rep, self.deps)
            self.grew(("heap", rep))
        if self._direct_heap_boxes and box in self._direct_heap_boxes:
            rep = self._box_graph.find(box)
            if rep not in grown_reps:
                self.grew(("heap", rep))

    def heap_val(self, box: Box) -> Vals:
        """Return what is stored in container `box`, materialising any staged updates."""
        if self._heap_acc.dirty:
            return self._heap_acc.get(self.heap, box)
        return self.heap.get(box, EMPTY)

    def direct_heap_val(self, box: Box) -> Vals:
        """Return direct contents of `box` and record a direct-heap dependency for `box`."""
        self._direct_heap_boxes.add(box)
        d = self.deps
        if d is not None:
            d.read_heap(self._box_graph.find(box))
        return self.heap_val(box)

    def deref(self, vals: Vals) -> Vals:
        """Return `vals` plus everything stored into the containers it holds, transitively.

        Containers found among the stored values are read too, so a list of lists yields the
        elements of both. An instance of a container subclass adds the boxes it stands for
        (`backing_boxes`) and their contents. Internal widening boxes (`is_widen_kind`) are
        expanded and stripped from the result so they do not leak into user values or
        contexts. The contents of each container are kept up to date, cycles collapsed, in
        `_box_graph`, and each result is memoised (`DerefMemo`) until something it read grows.
        The worklist solver records those reads on every visit that asks for the result.
        """
        if not vals:
            return EMPTY
        if len(vals) == 1:  # the common case of a value that holds no container
            (t,) = vals
            if type(t) is not Box:
                if type(t) is not Instance or t.alloc is None:
                    return vals
                if not self.builtin_bases:
                    d = self.deps
                    if d is not None:
                        d.read_builtin_bases()
                    return vals
        cached = self._deref_memo.results.get(vals)
        if cached is not None:
            d = self.deps
            if d is not None and (cached[1] or cached[2]) and vals not in d.seen_deref:
                self._replay_deref_reads(vals, cached, d)
            return cached[0]
        return self._deref_new(vals)

    def _replay_deref_reads(self, vals: Vals, entry: DerefEntry, d: Deps) -> None:
        """Record in `d` the reads made by memoised `entry`, the `deref` result for `vals`."""
        _, boxes, has_inst, hier_classes = entry
        d.seen_deref.add(vals)
        if has_inst:
            if hier_classes:
                for c in hier_classes:
                    d.read_hierarchy(c)
            elif not self.builtin_bases:
                d.read_builtin_bases()
        find = self._box_graph.find
        for b in boxes:
            d.read_heap(find(b))

    def _deref_new(self, vals: Vals) -> Vals:
        """Return `deref(vals)` for `vals` that has no memoised result, and memoise it."""
        boxes: list[Box] = []
        has_widen = False
        insts: list[Instance] = []
        for t in vals:
            tt = type(t)
            if tt is Box:
                assert isinstance(t, Box)
                boxes.append(t)
                if t.widen:
                    has_widen = True
            elif tt is Instance:
                assert isinstance(t, Instance)
                if t.alloc is not None:
                    insts.append(t)
        has_inst = bool(insts)
        backing: list[Box] = []
        hier_classes: tuple[ClassId, ...] = ()
        if has_inst:
            if self.builtin_bases:
                hc: dict[ClassId, None] = {}
                for inst in insts:
                    for c in self._mro(inst.cls).merged:
                        hc[c] = None
                    for k in self.container_kinds(inst.cls):
                        assert inst.alloc is not None
                        backing.append(Box(k, inst.alloc))
                hier_classes = tuple(hc)
                boxes += backing
            elif self.deps is not None:
                self.deps.read_builtin_bases()
        if not boxes:
            self._memoise_deref(vals, vals, (), has_inst, hier_classes)
            return vals
        bg = self._box_graph
        if len(boxes) == 1:
            box = boxes[0]
            rep = bg.find(box)
            reps: tuple[Box, ...] = (rep,)
            pts = bg.pts.get(rep)
            if pts and len(vals) == 1 and not backing:
                # `vals` is this one box: what it reaches, plus the box itself (there already if
                # it reaches itself) unless it is a widening box
                res = bg.frozen_of(rep)
                if not has_widen and box not in pts:
                    res = res | vals
            else:
                res = _with_contents(vals, has_widen, backing, (pts,) if pts else ())
        else:
            reps = tuple(dict.fromkeys(map(bg.find, boxes)))
            pts_of = bg.pts
            res = _with_contents(vals, has_widen, backing,
                                 [p for r in reps if (p := pts_of.get(r))])
        self._memoise_deref(vals, res, reps, has_inst, hier_classes)
        return res

    def _memoise_deref(self, vals: Vals, res: Vals, reps: tuple[Box, ...], has_inst: bool,
                       hier_classes: tuple[ClassId, ...]) -> None:
        """Memoise `res` as `deref(vals)`, recording its reads for the visit in progress.

        reps          the representative boxes whose contents `res` holds
        has_inst      `vals` holds an instance with an allocation site
        hier_classes  the classes that may be in the MROs of those instances
        """
        d = self.deps
        if d is not None:
            for r in reps:
                d.read_heap(r)
            if reps or has_inst:
                d.seen_deref.add(vals)
        self._deref_memo.add(vals, (res, reps, has_inst, hier_classes))

    def dict_keys(self, vals: Vals) -> Vals:
        """Return the keys stored into the dicts in `vals`, as iterating them yields.

        The dicts are its dict boxes and those its instances of dict subclasses stand for
        (`backing_boxes`). Their contents are not looked into: a dict held by a list is an
        element of the list, and iterating the list yields the dict itself. Each keys box looked
        at is recorded as read.
        """
        out = ValAcc()
        d = self.deps
        subclasses = bool(self.builtin_bases) or d is not None
        for t in vals:
            if isinstance(t, Box):
                if t.kind != "dict":
                    continue
                kb = keys_box(t)
            elif (subclasses and isinstance(t, Instance) and t.alloc is not None
                  and "dict" in self.container_kinds(t.cls)):
                kb = Box("dict:keys", t.alloc)  # keys_box of its backing dict box
            else:
                continue
            if d is not None:
                d.read_heap(kb)
            out.add(self.heap_val(kb))
        return out.finish()

    def elements(self, vals: Vals) -> Vals:
        """Return what iterating `vals` may yield: `deref(vals)` and its dicts' keys, dereferenced.

        A collapsed container stands for its elements, but a dict's elements are its keys,
        which only this adds (`dict_keys`).
        """
        out = self.deref(vals)
        keys = self.dict_keys(vals)
        return out | self.deref(keys) if keys else out

    def add_dict_keys(self, recv: Vals, keys: Vals) -> None:
        """Join `keys` into the keys of every dict `Box` in `recv` (`keys_box`).

        A defaultdict's hook (`stubs.DEFAULTDICT_HOOK`) is left out of `keys`. It stands only
        for a defaultdict, which is unhashable, and the collapse puts it in values such as
        `sorted(d)`, whose elements would then yield it and call its factory. Unlike `add_heap`,
        this keeps the `deref` cache, which never reads a keys box.
        """
        if any(isinstance(t, Builtin) and t.name == DEFAULTDICT_HOOK for t in keys):
            keys = frozenset(t for t in keys
                             if not (isinstance(t, Builtin) and t.name == DEFAULTDICT_HOOK))
        if keys:
            for t in recv:
                if isinstance(t, Box) and t.kind == "dict":
                    kb = keys_box(t)
                    if self._heap_acc.join(self.heap, kb, keys):
                        self.grew(("heap", kb))

    def backing_boxes(self, vals: Vals) -> list[Box]:
        """Return the container boxes that the instances in `vals` stand for.

        An instance of a class with builtin container bases (`container_kinds`) stands for one
        `Box` of each kind, allocated where the instance was; one with no known allocation site
        stands for none. Reads the hierarchy for those classes.
        """
        if not self.builtin_bases:
            d = self.deps
            if d is not None and any(isinstance(t, Instance) and t.alloc is not None for t in vals):
                d.read_builtin_bases()
            return []
        return [Box(k, t.alloc) for t in vals if isinstance(t, Instance) and t.alloc is not None
                for k in self.container_kinds(t.cls)]


def _with_contents(vals: Vals, has_widen: bool, backing: list[Box],
                   contents: Sequence[Iterable[Token]]) -> Vals:
    """Return `vals` without its widening boxes, with the `backing` boxes and every `contents`.

    Return `vals` itself when that adds and removes nothing.

    has_widen  `vals` holds a widening box (`Box.widen`)
    """
    if not has_widen and not backing and not contents:
        return vals
    out = {t for t in vals if not (type(t) is Box and t.widen)} if has_widen else set(vals)
    out.update(backing)
    for c in contents:
        out.update(c)
    return frozenset(out)
