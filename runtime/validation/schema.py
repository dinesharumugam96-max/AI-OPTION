"""Resolve a versioned schema and validate strict boundary input."""

from importlib import import_module
from pathlib import Path
from typing import Any
from pydantic import ValidationError
from ..configuration.loader import ConfigLoader, PACKAGE_ROOT
from .base import ValidationOutcome


class SchemaValidator:
    def __init__(self, path: Path | None = None) -> None:
        raw = ConfigLoader.read_mapping(path or PACKAGE_ROOT / "configuration" / "schema_registry.yaml")
        self._schemas = {(item["schema_id"], item["version"]): item["model"] for item in raw["schemas"]}

    def validate(self, schema_id: str, version: str, payload: Any) -> ValidationOutcome:
        target = self._schemas.get((schema_id, version))
        if not target:
            return ValidationOutcome.fail("schema", "UNSUPPORTED_SCHEMA", f"unknown schema {schema_id}@{version}")
        module_name, object_name = target.split(":", 1)
        model = getattr(import_module(module_name), object_name)
        try:
            model.model_validate(payload)
        except ValidationError as error:
            return ValidationOutcome.fail("schema", "INVALID_SCHEMA", str(error))
        return ValidationOutcome.pass_("schema", schema_id=schema_id, version=version)
