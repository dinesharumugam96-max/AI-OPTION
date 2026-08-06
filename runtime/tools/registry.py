"""Versioned registry with validation, authorization, and safe observations."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ..configuration.loader import ConfigLoader, PACKAGE_ROOT
from ..schemas.authority import AuthorityContext
from .authority_filter import AuthorityFilter
from .interfaces import SideEffectClass, ToolCall, ToolDescriptor, ToolHandler, ToolObservation
from .mock import draft_record, lookup_record, send_notification


HANDLERS: dict[str, ToolHandler] = {
    "runtime.tools.mock:lookup_record": lookup_record,
    "runtime.tools.mock:draft_record": draft_record,
    "runtime.tools.mock:send_notification": send_notification,
}


def _validate_arguments(schema: dict[str, Any], arguments: dict[str, Any]) -> None:
    required = set(schema.get("required", []))
    missing = required - arguments.keys()
    if missing:
        raise ValueError(f"missing arguments: {sorted(missing)}")
    properties = schema.get("properties", {})
    if schema.get("additionalProperties") is False:
        extra = arguments.keys() - properties.keys()
        if extra:
            raise ValueError(f"unexpected arguments: {sorted(extra)}")
    type_map = {"string": str, "boolean": bool, "object": dict, "array": list}
    for key, value in arguments.items():
        expected_name = properties.get(key, {}).get("type")
        valid = True
        if expected_name == "integer":
            valid = type(value) is int
        elif expected_name == "number":
            valid = type(value) in {int, float}
        elif expected_name in type_map:
            valid = isinstance(value, type_map[expected_name])
        if not valid:
            raise ValueError(f"argument {key!r} must be {expected_name}")


class ToolRegistry:
    def __init__(self, authority_filter: AuthorityFilter | None = None) -> None:
        self.authority_filter = authority_filter or AuthorityFilter()
        self._tools: dict[tuple[str, str], tuple[ToolDescriptor, ToolHandler]] = {}

    @classmethod
    def from_manifest(cls, path: Path | None = None) -> "ToolRegistry":
        instance = cls()
        raw = ConfigLoader.read_mapping(path or PACKAGE_ROOT / "tools" / "tool_registry.yaml")
        for item in raw["tools"]:
            item = dict(item)
            handler_name = item.pop("handler")
            try:
                handler = HANDLERS[handler_name]
            except KeyError as error:
                raise ValueError(f"unregistered handler: {handler_name}") from error
            instance.register(ToolDescriptor.model_validate(item), handler)
        return instance

    def register(self, descriptor: ToolDescriptor, handler: ToolHandler) -> None:
        key = (descriptor.name, descriptor.version)
        if key in self._tools:
            raise ValueError(f"duplicate tool version: {descriptor.name}@{descriptor.version}")
        self._tools[key] = (descriptor, handler)

    def get(self, name: str, version: str) -> ToolDescriptor:
        return self._tools[(name, version)][0]

    def visible(self, context: AuthorityContext) -> tuple[ToolDescriptor, ...]:
        return tuple(descriptor for descriptor, _ in self._tools.values() if self.authority_filter.decide(context, descriptor).allowed)

    def invoke(self, call: ToolCall, context: AuthorityContext) -> ToolObservation:
        try:
            descriptor, handler = self._tools[(call.tool_name, call.tool_version)]
        except KeyError:
            return self._error(call, "terminal", "unknown tool version")
        decision = self.authority_filter.decide(context, descriptor)
        if not decision.allowed:
            return self._error(call, "terminal", decision.reason)
        if descriptor.side_effect == SideEffectClass.IRREVERSIBLE_WRITE and not call.approval_ref:
            return self._error(call, "needs-human", "irreversible tool requires approval")
        if descriptor.side_effect != SideEffectClass.READ_ONLY and not call.idempotency_key:
            return self._error(call, "terminal", "write tool requires idempotency key")
        try:
            _validate_arguments(descriptor.input_schema, call.arguments)
            output = handler(call.arguments)
            encoded = json.dumps(output, sort_keys=True, default=str).encode("utf-8")
            if len(encoded) > descriptor.max_result_bytes:
                output = encoded[: descriptor.max_result_bytes].decode("utf-8", errors="ignore")
                return ToolObservation(call_id=call.call_id, tool_name=call.tool_name, success=True, output=output, truncated=True)
            return ToolObservation(call_id=call.call_id, tool_name=call.tool_name, success=True, output=output)
        except (KeyError, TypeError, ValueError) as error:
            return self._error(call, "terminal", str(error))
        except Exception:
            return self._error(call, "retryable", "tool failed safely")

    @staticmethod
    def _error(call: ToolCall, error_type: str, message: str) -> ToolObservation:
        return ToolObservation(call_id=call.call_id, tool_name=call.tool_name, success=False, output={"message": message}, error_type=error_type, retryable=error_type == "retryable", needs_human=error_type == "needs-human")
