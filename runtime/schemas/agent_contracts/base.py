"""Common schemas for all eleven documented agent packages."""

from typing import Any
from pydantic import BaseModel, ConfigDict, Field, model_validator
from ..authority import AuthorityClass
from ..evidence import EvidenceRef
from ..results import AgentResult


class AgentInput(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    contract_id: str = Field(min_length=1)
    contract_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    tenant_id: str = Field(min_length=1)
    run_id: str = Field(min_length=1)
    task_id: str | None = None
    authority_context_ref: str = Field(min_length=1)
    payload: dict[str, Any]
    evidence: tuple[EvidenceRef, ...] = ()


class AgentOutput(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    contract_id: str = Field(min_length=1)
    contract_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    tenant_id: str = Field(min_length=1)
    run_id: str = Field(min_length=1)
    task_id: str | None = None
    result: AgentResult


class AgentContract(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    agent_id: str = Field(pattern=r"^AGT-[A-Z]+-\d{3}$")
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    prompt_id: str = Field(min_length=1)
    authorities: frozenset[AuthorityClass]
    input_contracts: tuple[str, ...]
    output_contracts: tuple[str, ...]
    execution_prohibited: bool = True

    @model_validator(mode="after")
    def phase_five_ceiling(self) -> "AgentContract":
        if AuthorityClass.EXECUTE in self.authorities or not self.execution_prohibited:
            raise ValueError("execution authority is prohibited")
        return self
