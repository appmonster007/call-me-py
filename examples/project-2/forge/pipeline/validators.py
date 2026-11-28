"""Schema validation hierarchy and business rule evaluation engine."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from ..errors import ValidationError


@dataclass
class ValidationIssue:
    """Single field or rule violation produced during validation."""

    field: str
    message: str


class Validator:
    """Base validator interface returning a list of ValidationIssue."""

    def check(self, value: Any) -> list[ValidationIssue]:
        raise NotImplementedError

    def assert_valid(self, value: Any) -> None:
        issues = self.check(value)
        if issues:
            text = ", ".join(f"{i.field}: {i.message}" for i in issues)
            raise ValidationError(text)


class FieldValidator(Validator):
    """Validates a single key in a mapping using a predicate."""

    def __init__(self, field_name: str, predicate: Callable[[Any], bool], message: str) -> None:
        self.field_name = field_name
        self.predicate = predicate
        self.message = message

    def check(self, value: Any) -> list[ValidationIssue]:
        if not isinstance(value, dict) or self.field_name not in value:
            return [ValidationIssue(self.field_name, "missing required field")]
        if not self.predicate(value[self.field_name]):
            return [ValidationIssue(self.field_name, self.message)]
        return []


class CompositeValidator(Validator):
    """Runs multiple child validators and concatenates their issues."""

    def __init__(self, validators: list[Validator]) -> None:
        self.validators = list(validators)

    def add(self, validator: Validator) -> None:
        self.validators.append(validator)

    def check(self, value: Any) -> list[ValidationIssue]:
        issues: list[ValidationIssue] = []
        for v in self.validators:
            issues.extend(v.check(value))
        return issues


class SchemaValidator(CompositeValidator):
    """Builds a validator from a dictionary mapping field names to predicates."""

    def __init__(self, schema: dict[str, tuple[Callable[[Any], bool], str]]) -> None:
        children = [FieldValidator(name, pred, msg) for name, (pred, msg) in schema.items()]
        super().__init__(children)


class RuleEngine:
    """Evaluates named rule functions against records and triggers action hooks."""

    def __init__(self) -> None:
        self._rules: list[tuple[str, Callable[[Any], bool], Callable[[Any], Any]]] = []

    def register(
        self,
        name: str,
        condition: Callable[[Any], bool],
        action: Callable[[Any], Any],
    ) -> None:
        self._rules.append((name, condition, action))

    def evaluate(self, item: Any) -> dict[str, Any]:
        outcomes: dict[str, Any] = {}
        for name, cond, act in self._rules:
            if cond(item):
                outcomes[name] = act(item)
        return outcomes


def is_non_empty_str(val: Any) -> bool:
    return isinstance(val, str) and bool(val.strip())


def is_positive_number(val: Any) -> bool:
    return isinstance(val, (int, float)) and val > 0


def is_non_empty_list(val: Any) -> bool:
    return isinstance(val, list) and len(val) > 0
