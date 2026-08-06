"""Shared validation result contract."""

from typing import Any, Callable
from pydantic import BaseModel, ConfigDict, Field


class ValidationIssue(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    code: str = Field(min_length=1)
    message: str = Field(min_length=1)
    field: str | None = None


class ValidationOutcome(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    validator_id: str
    passed: bool
    issues: tuple[ValidationIssue, ...] = ()
    evidence: dict[str, Any] = {}

    @classmethod
    def pass_(cls, validator_id: str, **evidence: Any) -> "ValidationOutcome":
        return cls(validator_id=validator_id, passed=True, evidence=evidence)

    @classmethod
    def fail(cls, validator_id: str, code: str, message: str, field: str | None = None) -> "ValidationOutcome":
        return cls(validator_id=validator_id, passed=False, issues=(ValidationIssue(code=code, message=message, field=field),))


Validator = Callable[..., ValidationOutcome]
