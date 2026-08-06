"""Load the manifest and environment overlay without mutating source data."""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Any

from .settings import RuntimeSettings


PACKAGE_ROOT = Path(__file__).resolve().parents[1]


class ConfigurationError(ValueError):
    """Raised when a configuration artifact cannot be decoded or validated."""


def _deep_merge(base: dict[str, Any], overlay: dict[str, Any]) -> dict[str, Any]:
    merged = deepcopy(base)
    for key, value in overlay.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _deep_merge(merged[key], value)
        else:
            merged[key] = deepcopy(value)
    return merged


class ConfigLoader:
    def __init__(self, package_root: Path = PACKAGE_ROOT) -> None:
        self.package_root = package_root.resolve()

    @staticmethod
    def read_mapping(path: Path) -> dict[str, Any]:
        text = path.read_text(encoding="utf-8")
        try:
            data = json.loads(text)
        except json.JSONDecodeError as json_error:
            try:
                import yaml  # type: ignore[import-not-found]
            except ImportError as error:
                raise ConfigurationError(
                    f"{path} is not JSON-subset YAML; install the 'yaml' extra"
                ) from json_error
            data = yaml.safe_load(text)
        if not isinstance(data, dict):
            raise ConfigurationError(f"{path} must contain a mapping")
        return data

    def load(self, environment: str | None = None) -> RuntimeSettings:
        manifest_path = self.package_root / "configuration" / "runtime_manifest.yaml"
        manifest = self.read_mapping(manifest_path)
        selected = environment or str(manifest.get("environment", "mock"))
        if selected not in {"mock", "test", "development"}:
            raise ConfigurationError(f"unsupported environment: {selected}")
        overlay_path = self.package_root / "configuration" / "environments" / f"{selected}.yaml"
        merged = _deep_merge(manifest, self.read_mapping(overlay_path))
        merged["environment"] = selected
        registries = merged.get("registries", {})
        merged["registries"] = {
            key: self._resolve_inside_package(value) for key, value in registries.items()
        }
        return RuntimeSettings.model_validate(merged)

    def load_registry(self, path: Path) -> dict[str, Any]:
        resolved = path.resolve()
        if not resolved.is_relative_to(self.package_root):
            raise ConfigurationError(f"registry path escapes runtime package: {path}")
        return self.read_mapping(resolved)

    def _resolve_inside_package(self, value: str) -> Path:
        resolved = (self.package_root / value).resolve()
        if not resolved.is_relative_to(self.package_root):
            raise ConfigurationError(f"configured path escapes runtime package: {value}")
        return resolved


def load_runtime_settings(environment: str | None = None) -> RuntimeSettings:
    return ConfigLoader().load(environment)
