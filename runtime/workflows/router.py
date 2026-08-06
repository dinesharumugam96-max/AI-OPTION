"""Registry-backed workflow lookup and authority-aware agent routing."""

from pathlib import Path
from ..configuration.loader import ConfigLoader, PACKAGE_ROOT
from ..schemas.authority import AuthorityClass
from .models import WorkflowDefinition


class AgentRouter:
    def __init__(self, agent_registry: Path | None = None) -> None:
        raw = ConfigLoader.read_mapping(agent_registry or PACKAGE_ROOT / "configuration" / "agent_registry.yaml")
        self._agents = {item["agent_id"]: item for item in raw["agents"]}

    def route(self, required: AuthorityClass, preferred_agent: str | None = None) -> str:
        if required == AuthorityClass.EXECUTE:
            raise PermissionError("no registered agent has execution authority")
        if preferred_agent:
            item = self._agents.get(preferred_agent)
            if item and required.value in item["authorities"]:
                return preferred_agent
            raise PermissionError(f"preferred agent lacks {required.value} authority")
        matches = sorted(agent_id for agent_id, item in self._agents.items() if required.value in item["authorities"])
        if not matches:
            raise LookupError(f"no agent can satisfy authority: {required.value}")
        return matches[0]


class WorkflowRegistry:
    def __init__(self, path: Path | None = None) -> None:
        raw = ConfigLoader.read_mapping(path or PACKAGE_ROOT / "workflows" / "workflow_registry.yaml")
        self._definitions = {(item["workflow_id"], item["version"]): WorkflowDefinition.model_validate(item) for item in raw["workflows"]}

    def resolve(self, workflow_id: str, version: str | None = None) -> WorkflowDefinition:
        candidates = [definition for (key, _), definition in self._definitions.items() if key == workflow_id]
        if not candidates:
            raise KeyError(workflow_id)
        if version is None:
            return sorted(candidates, key=lambda item: tuple(map(int, item.version.split("."))))[-1]
        return self._definitions[(workflow_id, version)]
