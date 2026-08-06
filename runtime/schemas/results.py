"""Result contracts keep partial and no-execution states explicit."""

from enum import StrEnum
from typing import Any
from pydantic import BaseModel, ConfigDict, Field, model_validator
from .errors import RuntimeErrorDetail
from .evidence import EvidenceRef


class ResultStatus(StrEnum):
    COMPLETE = "COMPLETE"
    PARTIAL = "PARTIAL"
    REJECTED = "REJECTED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    TIMED_OUT = "TIMED_OUT"
    EXPIRED = "EXPIRED"


class AgentResult(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    result_id: str = Field(min_length=1)
    agent_id: str = Field(pattern=r"^AGT-[A-Z]+-\d{3}$")
    status: ResultStatus
    output_kind: str = Field(min_length=1)
    data: dict[str, Any] = {}
    evidence: tuple[EvidenceRef, ...] = ()
    assumptions: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()
    missing: tuple[str, ...] = ()
    uncertainty: str | None = None
    error: RuntimeErrorDetail | None = None
    no_execution: bool = True
    schema_version: str = "1.0.0"

    @model_validator(mode="after")
    def partial_is_qualified(self) -> "AgentResult":
        if self.status == ResultStatus.PARTIAL and not self.missing:
            raise ValueError("partial results must identify missing work")
        if not self.no_execution:
            raise ValueError("Phase 5 runtime cannot claim execution")
        return self
