"""Validated runtime configuration models."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class RegistryPaths(StrictModel):
    agents: Path
    authority: Path
    schemas: Path
    prompts: Path
    tools: Path
    workflows: Path
    validators: Path
    providers: Path
    instruments: Path
    contracts: Path
    calendars: Path
    datasets: Path
    models: Path
    replays: Path
    simulations: Path
    experiments: Path
    specialist_policies: Path


class MemorySettings(StrictModel):
    adapter: Literal["in_memory"] = "in_memory"
    session_ttl_seconds: int = Field(default=86_400, ge=1)
    inactivity_timeout_seconds: int = Field(default=1_800, ge=1)
    read_only_by_default: bool = True


class ToolSettings(StrictModel):
    adapter: Literal["mock"] = "mock"
    default_timeout_seconds: float = Field(default=30.0, gt=0)
    max_result_bytes: int = Field(default=10_240, ge=256)
    irreversible_requires_approval: bool = True
    execution_enabled: bool = False


class RetrievalSettings(StrictModel):
    adapter: Literal["in_memory"] = "in_memory"
    candidate_k: int = Field(default=20, ge=1)
    result_k: int = Field(default=5, ge=1)
    min_score: float = Field(default=0.15, ge=-1, le=1)
    max_context_chars: int = Field(default=12_000, ge=256)

    @model_validator(mode="after")
    def result_count_fits_candidates(self) -> "RetrievalSettings":
        if self.result_k > self.candidate_k:
            raise ValueError("result_k cannot exceed candidate_k")
        return self


class WorkflowSettings(StrictModel):
    adapter: Literal["in_memory"] = "in_memory"
    checkpoint_enabled: bool = True
    max_steps: int = Field(default=32, ge=1)
    max_delegation_depth: int = Field(default=3, ge=0)


class MonitoringSettings(StrictModel):
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    redact_sensitive_values: bool = True
    audit_hash_chain: bool = True


class RuntimeSettings(StrictModel):
    schema_version: int = Field(default=1, ge=1)
    runtime_name: str = Field(min_length=1)
    runtime_version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    environment: Literal["mock", "test", "development"] = "mock"
    deny_by_default: bool = True
    registries: RegistryPaths
    memory: MemorySettings = MemorySettings()
    tools: ToolSettings = ToolSettings()
    retrieval: RetrievalSettings = RetrievalSettings()
    workflows: WorkflowSettings = WorkflowSettings()
    monitoring: MonitoringSettings = MonitoringSettings()
