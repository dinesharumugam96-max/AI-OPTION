"""Versioned workflow and checkpoint models."""

from datetime import UTC, datetime
from typing import Any
from pydantic import BaseModel, ConfigDict, Field, model_validator
from ..schemas.authority import AuthorityClass
from ..schemas.lifecycle import RunState


class WorkflowStep(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    step_id: str = Field(min_length=1)
    agent_id: str = Field(pattern=r"^AGT-[A-Z]+-\d{3}$")
    operation: str = Field(min_length=1)
    required_authority: AuthorityClass
    depends_on: tuple[str, ...] = ()
    optional: bool = False


class WorkflowDefinition(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    workflow_id: str = Field(min_length=1)
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    steps: tuple[WorkflowStep, ...] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_graph(self) -> "WorkflowDefinition":
        step_ids = [step.step_id for step in self.steps]
        if len(step_ids) != len(set(step_ids)):
            raise ValueError("workflow step IDs must be unique")
        known: set[str] = set()
        for step in self.steps:
            if not set(step.depends_on).issubset(known):
                raise ValueError(f"step {step.step_id} has forward, missing, or cyclic dependency")
            known.add(step.step_id)
        return self


class RunSnapshot(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    run_id: str
    tenant_id: str
    workflow_id: str
    workflow_version: str
    state: RunState = RunState.CREATED
    state_version: int = 1
    step_results: dict[str, Any] = {}
    failure: str | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    schema_version: int = 1


class Checkpoint(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    checkpoint_id: str
    run_id: str
    tenant_id: str
    sequence: int = Field(ge=1)
    snapshot: RunSnapshot
    payload_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    schema_version: int = 1
