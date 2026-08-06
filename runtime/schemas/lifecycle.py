"""Runtime and delegated-task lifecycle contracts."""

from datetime import UTC, datetime
from enum import StrEnum
from pydantic import BaseModel, ConfigDict, Field


class RunState(StrEnum):
    CREATED = "CREATED"
    VALIDATING = "VALIDATING"
    READY = "READY"
    RUNNING = "RUNNING"
    WAITING = "WAITING"
    SUSPENDED = "SUSPENDED"
    RESUMING = "RESUMING"
    COMPLETING = "COMPLETING"
    COMPLETED = "COMPLETED"
    REJECTED = "REJECTED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    TIMED_OUT = "TIMED_OUT"
    EXPIRED = "EXPIRED"

    @property
    def terminal(self) -> bool:
        return self in {self.COMPLETED, self.REJECTED, self.FAILED, self.CANCELLED, self.TIMED_OUT, self.EXPIRED}


class TaskState(StrEnum):
    CREATED = "CREATED"
    ASSIGNED = "ASSIGNED"
    ACCEPTED = "ACCEPTED"
    IN_PROGRESS = "IN_PROGRESS"
    WAITING_DEPENDENCY = "WAITING_DEPENDENCY"
    PARTIAL = "PARTIAL"
    SUCCEEDED = "SUCCEEDED"
    REJECTED = "REJECTED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    TIMED_OUT = "TIMED_OUT"
    SKIPPED = "SKIPPED"


class LifecycleRecord(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    record_id: str = Field(min_length=1)
    entity_type: str = Field(min_length=1)
    entity_id: str = Field(min_length=1)
    tenant_id: str = Field(min_length=1)
    run_id: str = Field(min_length=1)
    task_id: str | None = None
    attempt: int = Field(default=1, ge=1)
    previous_state: RunState | None = None
    current_state: RunState
    state_version: int = Field(ge=1)
    transition_id: str = Field(min_length=1)
    transition_reason: str = Field(min_length=1)
    actor_id: str = Field(min_length=1)
    checkpoint_ref: str | None = None
    result_status: str | None = None
    schema_version: int = Field(default=1, ge=1)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
