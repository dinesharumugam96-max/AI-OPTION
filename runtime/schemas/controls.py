"""Budget, freshness, approval, and runtime control contracts."""

from datetime import datetime
from typing import Any, Literal
from pydantic import BaseModel, ConfigDict, Field


class Budget(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    max_steps: int = Field(ge=1)
    max_tool_calls: int = Field(ge=0)
    deadline: datetime | None = None


class FreshnessRequirement(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    as_of: datetime
    max_age_seconds: int = Field(ge=0)


class RuntimeControl(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    control_id: str = Field(min_length=1)
    operation: Literal["cancel", "suspend", "resume", "inspect"]
    target_id: str = Field(min_length=1)
    parameters: dict[str, Any] = {}
