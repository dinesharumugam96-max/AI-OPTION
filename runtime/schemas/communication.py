"""Typed request, delegation, approval, and cancellation payloads."""

from typing import Any, Literal
from pydantic import BaseModel, ConfigDict, Field


class RequestPayload(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    objective: str = Field(min_length=1)
    operation_type: str = Field(min_length=1)
    acceptance_criteria: tuple[str, ...] = ()
    expected_output_schema: str = Field(min_length=1)
    permitted_scope: dict[str, Any]
    policy_refs: tuple[str, ...] = ()
    tool_assumptions: tuple[str, ...] = ()


class DelegationPayload(RequestPayload):
    assignee_id: str = Field(min_length=1)
    parent_task_id: str | None = None
    delegation_depth: int = Field(default=1, ge=1)


class ApprovalPayload(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    action_hash: str = Field(min_length=32)
    action: dict[str, Any]
    decision: Literal["pending", "approved", "rejected", "expired", "revoked"] = "pending"
    conditions: tuple[str, ...] = ()


class CancellationPayload(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    target_id: str = Field(min_length=1)
    reason: str = Field(min_length=1)
    scope: Literal["task", "run", "branch"]
