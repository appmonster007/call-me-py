"""Entity base class, mixins, descriptor attributes, and subclass registry."""
from __future__ import annotations

from collections.abc import Callable
from typing import Any

from ..errors import ValidationError


class NonEmptyText:
    """Descriptor enforcing non-empty trimmed string values on domain models."""

    def __init__(self, field_name: str) -> None:
        self.field_name = field_name
        self.storage_name = f"_{field_name}"

    def __get__(self, obj: Any, owner: type | None = None) -> Any:
        if obj is None:
            return self
        return getattr(obj, self.storage_name, "")

    def __set__(self, obj: Any, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValidationError(f"{self.field_name} must not be empty")
        setattr(obj, self.storage_name, cleaned)


class TimestampedMixin:
    """Tracks logical revision ticks for creation and updates."""

    def init_timestamps(self, tick: int = 1) -> None:
        self.created_tick = tick
        self.updated_tick = tick

    def touch(self, tick: int) -> None:
        self.updated_tick = max(self.updated_tick, tick)


class AuditableMixin:
    """Records a compact audit trail of state changes on an entity."""

    def init_audit(self) -> None:
        self.audit_log: list[str] = []

    def record_change(self, actor: str, action: str) -> None:
        self.audit_log.append(f"{actor}:{action}")

    def last_action(self) -> str:
        return self.audit_log[-1] if self.audit_log else "none"


class ValidatableMixin:
    """Allows subclasses to expose composable validation rules."""

    def validation_rules(self) -> list[Callable[[], str | None]]:
        return []

    def validate(self) -> list[str]:
        issues: list[str] = []
        for rule in self.validation_rules():
            msg = rule()
            if msg:
                issues.append(msg)
        return issues

    def ensure_valid(self) -> None:
        issues = self.validate()
        if issues:
            raise ValidationError("; ".join(issues))


class BaseEntity(TimestampedMixin, AuditableMixin, ValidatableMixin):
    """Common superclass for persisted entities with automatic subclass registration."""

    registry: dict[str, type[BaseEntity]] = {}
    entity_kind: str = "entity"

    def __init_subclass__(cls, *, kind: str | None = None, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        if kind is not None:
            cls.entity_kind = kind
            BaseEntity.registry[kind] = cls

    def __init__(self, entity_id: str) -> None:
        self.entity_id = entity_id
        self.init_timestamps(1)
        self.init_audit()

    @classmethod
    def kind_name(cls) -> str:
        return cls.entity_kind

    @property
    def key(self) -> str:
        return f"{self.entity_kind}:{self.entity_id}"

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.entity_id,
            "kind": self.entity_kind,
            "created_tick": self.created_tick,
            "updated_tick": self.updated_tick,
        }

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} {self.entity_id}>"
