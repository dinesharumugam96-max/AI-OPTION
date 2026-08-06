"""Safe typed runtime errors."""

from enum import StrEnum
from pydantic import BaseModel, ConfigDict, Field


class ErrorCode(StrEnum):
    INVALID_INPUT = "INVALID_INPUT"
    UNSUPPORTED_SCHEMA = "UNSUPPORTED_SCHEMA"
    UNAUTHENTICATED = "UNAUTHENTICATED"
    UNAUTHORIZED = "UNAUTHORIZED"
    OUT_OF_SCOPE = "OUT_OF_SCOPE"
    STALE = "STALE"
    REPLAY_CONFLICT = "REPLAY_CONFLICT"
    INVALID_TRANSITION = "INVALID_TRANSITION"
    PROHIBITED_ACTION = "PROHIBITED_ACTION"
    TOOL_FAILURE = "TOOL_FAILURE"
    INTERNAL = "INTERNAL"


class RuntimeErrorDetail(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    code: ErrorCode
    message: str = Field(min_length=1)
    retryable: bool = False
    safe_details: dict[str, str] = {}


class RuntimeContractError(ValueError):
    def __init__(self, detail: RuntimeErrorDetail) -> None:
        self.detail = detail
        super().__init__(f"{detail.code}: {detail.message}")
