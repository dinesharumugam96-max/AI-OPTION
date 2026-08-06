"""Resolve prompt versions and verify source content by SHA-256."""

from __future__ import annotations

from hashlib import sha256
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field

from ..configuration.loader import ConfigLoader, PACKAGE_ROOT


class PromptIntegrityError(ValueError):
    pass


class PromptSpec(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    prompt_id: str = Field(min_length=1)
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    agent_id: str = Field(pattern=r"^AGT-[A-Z]+-\d{3}$")
    source_path: str = Field(min_length=1)
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    status: str = "draft"


class PromptRegistry:
    def __init__(self, repository_root: Path | None = None, registry_path: Path | None = None) -> None:
        self.repository_root = (repository_root or PACKAGE_ROOT.parent).resolve()
        path = registry_path or PACKAGE_ROOT / "prompts" / "prompt_registry.yaml"
        raw = ConfigLoader.read_mapping(path)
        self.version = str(raw["registry_version"])
        self._specs = {(item["prompt_id"], item["version"]): PromptSpec.model_validate(item) for item in raw["prompts"]}

    def resolve(self, prompt_id: str, version: str | None = None) -> PromptSpec:
        candidates = [spec for (pid, _), spec in self._specs.items() if pid == prompt_id]
        if not candidates:
            raise KeyError(f"unknown prompt: {prompt_id}")
        if version is None:
            return sorted(candidates, key=lambda item: tuple(map(int, item.version.split("."))))[-1]
        try:
            return self._specs[(prompt_id, version)]
        except KeyError as error:
            raise KeyError(f"unknown prompt version: {prompt_id}@{version}") from error

    def content(self, spec: PromptSpec) -> str:
        path = (self.repository_root / spec.source_path).resolve()
        if not path.is_relative_to(self.repository_root):
            raise PromptIntegrityError("prompt source escapes repository")
        if not path.is_file():
            bundle_name = f"{Path(spec.source_path).parent.name}.md"
            path = Path(__file__).resolve().parent / "sources" / bundle_name
        if not path.is_file():
            raise PromptIntegrityError(f"prompt source is unavailable: {spec.source_path}")
        content = path.read_bytes()
        actual = sha256(content).hexdigest()
        if actual != spec.sha256:
            raise PromptIntegrityError(f"hash mismatch for {spec.prompt_id}@{spec.version}")
        return content.decode("utf-8")

    def verify_all(self) -> None:
        for spec in self._specs.values():
            self.content(spec)
            bundle_name = f"{Path(spec.source_path).parent.name}.md"
            bundled = Path(__file__).resolve().parent / "sources" / bundle_name
            if bundled.is_file() and sha256(bundled.read_bytes()).hexdigest() != spec.sha256:
                raise PromptIntegrityError(f"bundled hash mismatch for {spec.prompt_id}@{spec.version}")

    def all(self) -> tuple[PromptSpec, ...]:
        return tuple(self._specs.values())
