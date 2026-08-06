"""Provider-neutral tool models."""

from enum import StrEnum
from typing import Any, Callable
from pydantic import BaseModel, ConfigDict, Field, model_validator
from ..schemas.authority import AuthorityClass


class SideEffectClass(StrEnum):
    READ_ONLY = "read_only"
    REVERSIBLE_WRITE = "reversible_write"
    IRREVERSIBLE_WRITE = "irreversible_write"


class ExecutionLocality(StrEnum):
    NATIVE = "native"
    MCP = "mcp"
    SANDBOX = "sandbox"


class ToolDescriptor(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    name: str = Field(pattern=r"^[a-z][a-z0-9_.-]+$")
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    description: str = Field(min_length=20)
    input_schema: dict[str, Any]
    output_schema: dict[str, Any]
    side_effect: SideEffectClass
    locality: ExecutionLocality = ExecutionLocality.NATIVE
    required_authority: AuthorityClass
    allowed_agents: frozenset[str] = frozenset()
    timeout_seconds: float = Field(default=30.0, gt=0)
    max_result_bytes: int = Field(default=10_240, ge=256)

    @model_validator(mode="after")
    def require_strict_input_schema(self) -> "ToolDescriptor":
        properties = self.input_schema.get("properties", {})
        if self.input_schema.get("type") != "object":
            raise ValueError("tool input schema must describe an object")
        if self.input_schema.get("additionalProperties") is not False:
            raise ValueError("tool input schema must deny additional properties")
        if set(self.input_schema.get("required", [])) != set(properties):
            raise ValueError("strict tool schemas must require every declared property")
        return self


class ToolCall(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    call_id: str = Field(min_length=1)
    tool_name: str = Field(min_length=1)
    tool_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    arguments: dict[str, Any]
    idempotency_key: str | None = None
    approval_ref: str | None = None


class ToolObservation(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    call_id: str
    tool_name: str
    success: bool
    output: Any = None
    error_type: str | None = None
    retryable: bool = False
    needs_human: bool = False
    truncated: bool = False
    provenance: str = "tool-output:untrusted"


ToolHandler = Callable[[dict[str, Any]], Any]
