"""Incremental box-inclusion graph with online cycle collapse for container dereferencing.

Container tokens (`Box`) may store other `Box`es, forming a directed inclusion graph whose
transitive closure defines `State.deref`. Maintaining that closure incrementally lets `deref`
read each root box's contents in O(1) instead of running a DFS on every cache miss, and lets
`State.add_heap` suppress cache evictions and worklist wakeups when a newly stored token or
box edge adds nothing new to a box's transitive closure.

Whenever a new `Box -> Box` edge closes a directed cycle, the entire strongly connected
component is immediately collapsed into one representative via Union-Find so the condensed
graph (`fwd` / `rev`) stays a DAG at every step.
"""
from __future__ import annotations

from collections.abc import Collection, Iterable, Mapping

from ..model import EMPTY, Box, Token, Vals

_NO_BOXES: tuple[Box, ...] = ()
_NO_MERGES: tuple[tuple[Box, Box], ...] = ()
_EMPTY_BOX_SET: frozenset[Box] = frozenset()

# What `BoxGraph.add_tokens` returns: `(grown_reps, merges, grown_merged)`.
type AddResult = tuple[Collection[Box], Collection[tuple[Box, Box]], Collection[Box]]
_UNCHANGED: AddResult = (_NO_BOXES, _NO_MERGES, _EMPTY_BOX_SET)


class BoxGraph:
    """Maintains the transitive stored contents of container `Box`es over a condensed DAG.

    Each active SCC representative `r` owns:
    - `pts[r]`: mutable set of every non-widen token transitively stored inside `r`'s SCC
    - `frozen[r]`: lazily materialised `frozenset(pts[r])`, cleared whenever `pts[r]` grows
    - `fwd[r]` / `rev[r]`: outgoing / incoming edges to other active SCC representatives

    Collapsed boxes map through `parent` (Union-Find with path compression) to their active
    representative. Because every newly formed cycle is collapsed immediately, `fwd` and `rev`
    are always acyclic and satisfy the invariant `pts[v] <= pts[u]` for every edge `u -> v`.
    """

    __slots__ = ("parent", "fwd", "rev", "pts", "frozen")

    parent: dict[Box, Box]
    fwd: dict[Box, set[Box]]
    rev: dict[Box, set[Box]]
    pts: dict[Box, set[Token]]
    frozen: dict[Box, Vals]

    def __init__(self) -> None:
        """Create an empty box-inclusion graph."""
        self.parent = {}
        self.fwd = {}
        self.rev = {}
        self.pts = {}
        self.frozen = {}

    def copy(self) -> BoxGraph:
        """Return an independent copy of the graph (immutable `Vals` in `frozen` are shared)."""
        out = BoxGraph()
        out.parent = dict(self.parent)
        out.fwd = {k: set(v) for k, v in self.fwd.items()}
        out.rev = {k: set(v) for k, v in self.rev.items()}
        out.pts = {k: set(v) for k, v in self.pts.items()}
        out.frozen = dict(self.frozen)
        return out

    def rebuild(self, heap: Mapping[Box, Vals]) -> None:
        """Clear and rebuild the inclusion graph from a direct `State.heap` mapping."""
        self.parent.clear()
        self.fwd.clear()
        self.rev.clear()
        self.pts.clear()
        self.frozen.clear()
        for box, vals in heap.items():
            if vals and box.kind != "dict:keys":
                self.add_tokens(box, vals)

    def find(self, box: Box) -> Box:
        """Return the active SCC representative of `box`, compressing the Union-Find path."""
        parent = self.parent
        if not parent:
            return box
        p = parent.get(box)
        if p is None:
            return box
        root = p
        nxt = parent.get(root)
        while nxt is not None:
            root = nxt
            nxt = parent.get(root)
        cur = box
        while cur is not root:
            nxt = parent[cur]
            parent[cur] = root
            cur = nxt
        return root

    def frozen_of(self, rep: Box) -> Vals:
        """Return the transitive stored contents of active representative `rep` as `Vals`."""
        cached = self.frozen.get(rep)
        if cached is not None:
            return cached
        p = self.pts.get(rep)
        if not p:
            return EMPTY
        val = frozenset(p)
        self.frozen[rep] = val
        return val

    def add_tokens(self, box: Box, diff: Iterable[Token]) -> AddResult:
        """Record newly stored tokens `diff` in `box` and propagate transitive closure growth.

        Returns `(grown_reps, merges, grown_merged)`:
        - `grown_reps`: active representatives whose transitive closure grew
        - `merges`: `(old_rep, new_rep)` pairs collapsed in order during cycle contraction
        - `grown_merged`: collapsed representatives whose closure grew when they were merged
        """
        u = self.find(box)
        has_box = False
        for t in diff:
            if type(t) is Box:
                has_box = True
                break
        if not has_box:
            return self._add_plain(u, diff)
        return self._add_with_boxes(box, diff)

    def _add_plain(self, u: Box, diff: Iterable[Token]) -> AddResult:
        """Fast path for `add_tokens` when `diff` contains no `Box` tokens."""
        pts = self.pts
        u_pts = pts.get(u)
        if u_pts is None:
            pts[u] = set(diff)
            added: set[Token] | frozenset[Token] | list[Token] = (
                diff if isinstance(diff, (set, frozenset)) else list(pts[u])
            )
        elif isinstance(diff, (set, frozenset)):
            if diff <= u_pts:
                return _UNCHANGED
            added = diff - u_pts
            u_pts.update(added)
        else:
            added_list = [t for t in diff if t not in u_pts]
            if not added_list:
                return _UNCHANGED
            u_pts.update(added_list)
            added = added_list
        self.frozen.pop(u, None)
        u_rev = self.rev.get(u)
        if not u_rev:
            return ((u,), _NO_MERGES, _EMPTY_BOX_SET)
        grown_reps: set[Box] = {u}
        queue: list[tuple[Box, Collection[Token]]] = [(par, added) for par in u_rev]
        self._propagate(queue, grown_reps)
        return (grown_reps, _NO_MERGES, _EMPTY_BOX_SET)

    def _add_with_boxes(self, box: Box, diff: Iterable[Token]) -> AddResult:
        """Full path for `add_tokens` when `diff` contains one or more `Box` tokens.

        First every new `Box -> Box` edge is inserted, collapsing any cycle it closes
        (`_add_edge`); then the direct tokens and the newly linked children's contents are
        added to `box`'s representative, and the growth is pushed up to its ancestors.
        """
        direct_toks: list[Token] = []
        edge_boxes: list[Box] = []
        for t in diff:
            if type(t) is Box:
                edge_boxes.append(t)
                if not t.widen:
                    direct_toks.append(t)
            else:
                direct_toks.append(t)

        grown_reps: set[Box] = set()
        merges: list[tuple[Box, Box]] = []
        grown_merged: set[Box] = set()
        new_children: list[Box] = []
        collapse_pulls: list[tuple[Box, Box]] = []

        parent = self.parent
        u = self.find(box) if box in parent else box
        for child_box in edge_boxes:
            v = self.find(child_box) if child_box in parent else child_box
            if u == v:
                continue
            u_fwd = self.fwd.get(u)
            if u_fwd is not None and v in u_fwd:
                continue
            if self._add_edge(u, v, grown_reps, merges, grown_merged, collapse_pulls):
                new_children.append(v)
            else:
                u = self.find(box) if box in parent else box

        delta_u = self._pull_children(u, direct_toks, new_children)
        queue: list[tuple[Box, Collection[Token]]] = []
        if delta_u:
            self.frozen.pop(u, None)
            grown_reps.add(u)
            u_rev = self.rev.get(u)
            if u_rev:
                for par in u_rev:
                    queue.append((par, delta_u))
        pts = self.pts
        for par, src in collapse_pulls:
            p = self.find(par)
            s = self.find(src)
            if p != s:
                s_pts = pts.get(s)
                if s_pts:
                    queue.append((p, s_pts))
        if queue:
            self._propagate(queue, grown_reps)
        return (grown_reps, merges, grown_merged)

    def _pull_children(self, u: Box, direct_toks: list[Token],
                       new_children: list[Box]) -> Collection[Token]:
        """Add `direct_toks` and the contents of `new_children` to representative `u`, and
        return the tokens `u` did not hold before."""
        pts = self.pts
        u_pts = pts.get(u)
        if u_pts is None:
            acc: set[Token] = set(direct_toks)
            for child in new_children:
                c = self.find(child)
                if c != u:
                    c_pts = pts.get(c)
                    if c_pts:
                        acc.update(c_pts)
            if acc:
                pts[u] = acc
            return acc
        added: set[Token] = set()
        for t in direct_toks:
            if t not in u_pts:
                added.add(t)
        for child in new_children:
            c = self.find(child)
            if c != u:
                c_pts = pts.get(c)
                if c_pts:
                    if len(c_pts) <= len(u_pts):
                        for t in c_pts:
                            if t not in u_pts:
                                added.add(t)
                    else:
                        added.update(c_pts - u_pts)
        if added:
            u_pts.update(added)
        return added

    def _add_edge(
        self,
        u: Box,
        v: Box,
        grown_reps: set[Box],
        merges: list[tuple[Box, Box]],
        grown_merged: set[Box],
        collapse_pulls: list[tuple[Box, Box]],
    ) -> bool:
        """Add edge `u -> v` to the DAG, collapsing the cycle it closes into `u`.

        Returns True if the edge stayed acyclic, so the caller must pull `pts[v]` into `pts[u]`,
        or False if a cycle was collapsed, whose contents are then merged already. A collapse
        appends to `merges`, `grown_merged` and `collapse_pulls` as `_merge_contents` says.

        u, v  active representatives, not already linked
        """
        visited = self._reach(v, u) if self.fwd.get(v) else None
        if visited is None:
            self.fwd.setdefault(u, set()).add(v)
            self.rev.setdefault(v, set()).add(u)
            return True
        cycle_set, cycle_list = self._cycle(u, visited)
        self._merge_contents(u, cycle_list, cycle_set, grown_reps, merges, grown_merged,
                             collapse_pulls)
        self._redirect_edges(u, cycle_list, cycle_set)
        return False

    def _reach(self, v: Box, u: Box) -> set[Box] | None:
        """Return every box reachable from `v` in the DAG if `u` is one of them, else None."""
        visited: set[Box] = {v}
        stack: list[Box] = [v]
        found = False
        fwd = self.fwd
        while stack:
            cur = stack.pop()
            for nxt in fwd.get(cur, _NO_BOXES):
                if nxt == u:
                    found = True
                    visited.add(u)
                elif nxt not in visited:
                    visited.add(nxt)
                    stack.append(nxt)
        return visited if found else None

    def _cycle(self, u: Box, visited: set[Box]) -> tuple[set[Box], list[Box]]:
        """Return the members of the cycle that a new edge `u -> v` closes, as a set and as a
        list starting with `u`: the boxes reachable from `v` (`visited`) that can reach `u`."""
        cycle_set: set[Box] = {u}
        cycle_list: list[Box] = [u]
        stack: list[Box] = [u]
        rev = self.rev
        while stack:
            cur = stack.pop()
            for prev in rev.get(cur, _NO_BOXES):
                if prev in visited and prev not in cycle_set:
                    cycle_set.add(prev)
                    cycle_list.append(prev)
                    stack.append(prev)
        return cycle_set, cycle_list

    def _merge_contents(
        self,
        r: Box,
        cycle_list: list[Box],
        cycle_set: set[Box],
        grown_reps: set[Box],
        merges: list[tuple[Box, Box]],
        grown_merged: set[Box],
        collapse_pulls: list[tuple[Box, Box]],
    ) -> None:
        """Union the contents of the cycle's members into `pts[r]` and point them at `r`.

        The largest member set is reused. Each other member is appended to `merges` as
        `(member, r)`, and if its contents grew (or it had grown already in this call) it moves
        from `grown_reps` to `grown_merged`. The parents outside the cycle of every member that
        grew are appended to `collapse_pulls` as `(parent, r)`, to receive the new contents.
        """
        pts = self.pts
        old_lens: dict[Box, int] = {}
        biggest = r
        biggest_len = 0
        for x in cycle_list:
            xp = pts.get(x)
            xl = len(xp) if xp is not None else 0
            old_lens[x] = xl
            if xl > biggest_len:
                biggest_len = xl
                biggest = x
        new_len = 0
        if biggest_len > 0:
            merged = pts[biggest]
            for x in cycle_list:
                if x != biggest:
                    xp = pts.get(x)
                    if xp:
                        merged.update(xp)
            pts[r] = merged
            new_len = len(merged)

        parent = self.parent
        frozen = self.frozen
        rev = self.rev
        for x in cycle_list:
            x_grew = old_lens[x] < new_len
            if x == r:
                if x_grew:
                    frozen.pop(r, None)
                    grown_reps.add(r)
                    for par in rev.get(r, _NO_BOXES):
                        if par not in cycle_set:
                            collapse_pulls.append((par, r))
            else:
                parent[x] = r
                merges.append((x, r))
                pts.pop(x, None)
                frozen.pop(x, None)
                if x_grew or x in grown_reps:
                    grown_reps.discard(x)
                    grown_merged.add(x)
                    for par in rev.get(x, _NO_BOXES):
                        if par not in cycle_set:
                            collapse_pulls.append((par, r))

    def _redirect_edges(self, r: Box, cycle_list: list[Box], cycle_set: set[Box]) -> None:
        """Move the edges of the cycle's members onto representative `r`, dropping the edges
        inside the cycle, so that `fwd` and `rev` stay acyclic."""
        fwd = self.fwd
        rev = self.rev
        for x in cycle_list:
            if x == r:
                continue
            x_fwd = fwd.pop(x, None)
            if x_fwd:
                r_fwd = fwd.setdefault(r, set())
                for child in x_fwd:
                    if child not in cycle_set:
                        c_rev = rev[child]
                        c_rev.discard(x)
                        c_rev.add(r)
                        r_fwd.add(child)
            x_rev = rev.pop(x, None)
            if x_rev:
                r_rev = rev.setdefault(r, set())
                for par in x_rev:
                    if par not in cycle_set:
                        p_fwd = fwd[par]
                        p_fwd.discard(x)
                        p_fwd.add(r)
                        r_rev.add(par)
        r_fwd = fwd.get(r)
        if r_fwd is not None:
            r_fwd.difference_update(cycle_set)
            if not r_fwd:
                del fwd[r]
        r_rev = rev.get(r)
        if r_rev is not None:
            r_rev.difference_update(cycle_set)
            if not r_rev:
                del rev[r]

    def _propagate(self, queue: list[tuple[Box, Collection[Token]]], grown_reps: set[Box]) -> None:
        """Push newly arrived tokens up through `rev` until every ancestor already holds them.

        Each ancestor that grew is added to `grown_reps` and its `frozen` copy dropped.

        queue  `(rep, tokens)` pairs still to add, consumed by the call
        """
        pts = self.pts
        rev = self.rev
        frozen = self.frozen
        while queue:
            node, incoming = queue.pop()
            n_pts = pts.get(node)
            if n_pts is None:
                pts[node] = set(incoming)
                added: Collection[Token] = incoming
            elif isinstance(incoming, (set, frozenset)):
                if incoming <= n_pts:
                    continue
                diff_set = incoming - n_pts
                n_pts.update(diff_set)
                added = diff_set
            else:
                diff_list = [t for t in incoming if t not in n_pts]
                if not diff_list:
                    continue
                n_pts.update(diff_list)
                added = diff_list
            frozen.pop(node, None)
            grown_reps.add(node)
            parents = rev.get(node)
            if parents:
                for par in parents:
                    queue.append((par, added))
