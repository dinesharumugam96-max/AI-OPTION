"""Versioned validator registry and uniform invocation surface."""

from pathlib import Path
from typing import Any
from ..configuration.loader import ConfigLoader, PACKAGE_ROOT
from .authority import validate_authority
from .freshness import validate_freshness
from .identity import validate_identity
from .lifecycle import validate_transition
from .prohibited_actions import validate_prohibited_action
from .replay import ReplayGuard
from .schema import SchemaValidator
from .scope import validate_scope
from .terminality import validate_terminality


class ValidatorRegistry:
    def __init__(self, path: Path | None = None) -> None:
        raw = ConfigLoader.read_mapping(path or PACKAGE_ROOT / "validation" / "validator_registry.yaml")
        self.version = str(raw["registry_version"])
        self._enabled = {item["validator_id"] for item in raw["validators"] if item.get("enabled", True)}
        replay = ReplayGuard()
        schema = SchemaValidator()
        self._validators = {
            "identity": validate_identity,
            "schema": schema.validate,
            "authority": validate_authority,
            "lifecycle": validate_transition,
            "scope": validate_scope,
            "freshness": validate_freshness,
            "replay": replay.validate,
            "terminality": validate_terminality,
            "prohibited_actions": validate_prohibited_action,
        }
        unknown = self._enabled - self._validators.keys()
        if unknown:
            raise ValueError(f"unknown configured validators: {sorted(unknown)}")

    def run(self, validator_id: str, **kwargs: Any):
        if validator_id not in self._enabled:
            raise PermissionError(f"validator disabled or unregistered: {validator_id}")
        return self._validators[validator_id](**kwargs)

    def enabled(self) -> tuple[str, ...]:
        return tuple(sorted(self._enabled))
