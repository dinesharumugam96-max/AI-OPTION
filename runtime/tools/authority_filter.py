"""Deny-by-default authority checks at the tool execution boundary."""

from pathlib import Path
from ..configuration.loader import ConfigLoader, PACKAGE_ROOT
from ..schemas.authority import AuthorityClass, AuthorityContext, AuthorityDecision
from .interfaces import ToolDescriptor


class AuthorityFilter:
    def __init__(self, registry_path: Path | None = None) -> None:
        raw = ConfigLoader.read_mapping(registry_path or PACKAGE_ROOT / "configuration" / "authority_registry.yaml")
        self.policy_version = str(raw["schema_version"])
        self.global_prohibitions = {AuthorityClass(value) for value in raw.get("global_prohibitions", [])}
        self.assignments = raw["assignments"]

    def decide(self, context: AuthorityContext, tool: ToolDescriptor) -> AuthorityDecision:
        required = tool.required_authority
        assignment = self.assignments.get(context.agent_id)
        if not assignment:
            return self._deny(required, "agent is not registered")
        if required in self.global_prohibitions:
            return self._deny(required, "authority is globally prohibited")
        allowed = {AuthorityClass(value) for value in assignment.get("allow", [])}
        if required not in allowed:
            return self._deny(required, "authority is not assigned to agent")
        if required not in context.granted:
            return self._deny(required, "caller authority context does not grant capability")
        if tool.allowed_agents and context.agent_id not in tool.allowed_agents:
            return self._deny(required, "tool is not visible to agent")
        if context.allowed_tools and tool.name not in context.allowed_tools:
            return self._deny(required, "tool is outside caller scope")
        return AuthorityDecision(allowed=True, authority=required, reason="registered assignment and caller scope allow", policy_version=self.policy_version)

    def _deny(self, authority: AuthorityClass, reason: str) -> AuthorityDecision:
        return AuthorityDecision(allowed=False, authority=authority, reason=reason, policy_version=self.policy_version)
