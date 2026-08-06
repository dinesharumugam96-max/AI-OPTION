"""No external effects; handlers model registry behavior for tests."""

from typing import Any


def lookup_record(arguments: dict[str, Any]) -> dict[str, Any]:
    return {"found": True, "key": arguments["key"], "value": f"mock:{arguments['key']}"}


def draft_record(arguments: dict[str, Any]) -> dict[str, Any]:
    return {"draft_id": f"draft:{arguments['title']}", "reversible": True}


def send_notification(arguments: dict[str, Any]) -> dict[str, Any]:
    return {"sent": False, "mock": True, "recipient": arguments["recipient"]}
