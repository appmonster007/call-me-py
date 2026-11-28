"""Rule engine: evaluates every rule against a device's signal context and reports what fired."""
from __future__ import annotations

from collections import Counter
from collections.abc import Iterable, Iterator
from dataclasses import dataclass

from ..errors import RuleError
from ..models import Severity
from .library import Rule
from .predicates import SignalContext, describe


@dataclass(frozen=True)
class Firing:
    """One rule whose condition held for one device."""

    rule: str
    device_id: str
    severity: Severity
    message: str


class RuleEngine:
    """Hold a set of uniquely named rules and evaluate them, most severe first."""

    def __init__(self, rules: Iterable[Rule] = ()) -> None:
        self._rules: dict[str, Rule] = {}
        for rule in rules:
            self.add(rule)

    def add(self, rule: Rule) -> None:
        """Add ``rule``. A second rule with the same name raises ``RuleError``."""
        if rule.name in self._rules:
            raise RuleError(f"duplicate rule {rule.name!r}")
        self._rules[rule.name] = rule

    def ordered(self) -> list[Rule]:
        """Return the rules sorted by severity (highest first), then by name."""
        return sorted(self._rules.values(), key=lambda r: (-r.severity, r.name))

    def evaluate(self, ctx: SignalContext) -> list[Firing]:
        """Return a :class:`Firing` for every rule whose predicate holds in ``ctx``."""
        firings: list[Firing] = []
        for rule in self.ordered():
            if rule.predicate(ctx):
                message = f"{rule.summary}: {describe(rule.predicate)}"
                firings.append(Firing(rule.name, ctx.device_id, rule.severity, message))
        return firings

    def evaluate_many(self, contexts: Iterable[SignalContext]) -> Iterator[list[Firing]]:
        """Evaluate each context in turn and yield its firings."""
        for ctx in contexts:
            yield self.evaluate(ctx)

    def counts(self, firings: Iterable[Firing]) -> dict[str, int]:
        """Return how often each rule fired, most frequent first."""
        tally = Counter(f.rule for f in firings)
        return dict(tally.most_common())

    def __len__(self) -> int:
        return len(self._rules)
