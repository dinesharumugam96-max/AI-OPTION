"""P6-001: bounded orchestration, join, and evidence-preserving synthesis."""

from typing import Any

from runtime.schemas.authority import AuthorityClass
from runtime.schemas.evidence import EvidenceRef
from runtime.schemas.results import AgentResult, ResultStatus

from .base import AgentRuntime
from .models import AgentTask


class ChiefAgent(AgentRuntime):
    agent_id = "AGT-CHIEF-001"
    prompt_id = "CHIEF-PROMPT"
    output_contract = "User-Facing Synthesis"
    error_contract = "Typed Rejection"
    cancellation_contract = "Cancellation Outcome"
    required_authority = AuthorityClass.ORCHESTRATE
    operations = frozenset({"orchestrate", "synthesize"})

    def __init__(self, specialists: dict[str, AgentRuntime] | None = None, **kwargs) -> None:
        super().__init__(**kwargs)
        self.specialists = specialists or {}

    def admit_orchestration(self, task: AgentTask) -> None:
        """Apply the Chief runtime admission boundary without starting a join."""

        self._admit(task)
        if task.cancelled:
            raise PermissionError("cancelled Chief task cannot start orchestration")

    def handle(self, task: AgentTask):
        results: list[AgentResult] = []
        optional_agents: set[str] = set()
        supplied = task.payload.get("specialist_results", [])
        if not isinstance(supplied, list):
            raise TypeError("specialist_results must be a list")
        for raw in supplied:
            result = raw if isinstance(raw, AgentResult) else AgentResult.model_validate(raw)
            self._validate_specialist_result(task, result)
            results.append(result)
        delegations = task.payload.get("delegations", [])
        if not isinstance(delegations, list):
            raise TypeError("delegations must be a list")
        if int(task.payload.get("delegation_depth", 0)) > int(task.payload.get("max_delegation_depth", 3)):
            raise PermissionError("delegation depth exceeds governed limit")
        for item in delegations:
            if not isinstance(item, dict):
                raise TypeError("delegation must be an object")
            agent_id = str(item.get("agent_id", ""))
            if agent_id == self.agent_id:
                raise PermissionError("Chief cannot recursively delegate to itself")
            specialist = self.specialists.get(agent_id)
            if specialist is None:
                raise PermissionError(f"recipient is not in the runtime specialist registry: {agent_id}")
            child_raw = item.get("task")
            child = child_raw if isinstance(child_raw, AgentTask) else AgentTask.model_validate(child_raw)
            if child.tenant_id != task.tenant_id or child.run_id != task.run_id or child.correlation_id != task.correlation_id:
                raise PermissionError("delegated task scope/correlation mismatch")
            if child.recipient_agent_id != agent_id or child.causation_id != task.message_id:
                raise PermissionError("delegated task recipient or causation mismatch")
            result = specialist.execute(child)
            results.append(result)
            if item.get("optional") is True:
                optional_agents.add(agent_id)
        if not results:
            return self.partial(task, {"orchestration_status": "NO_SPECIALIST_RESULTS", "specialist_results": [], "user_facing_synthesis": None}, missing=("specialist result or governed delegation",))
        evidence_by_id: dict[str, EvidenceRef] = {}
        warnings: list[str] = []
        missing: list[str] = []
        result_register: list[dict[str, Any]] = []
        risk_vetoes: list[str] = []
        for result in results:
            self._validate_specialist_result(task, result)
            for evidence in result.evidence:
                evidence_by_id[evidence.evidence_id] = evidence
            warnings.extend(result.warnings)
            if result.status != ResultStatus.COMPLETE and result.agent_id not in optional_agents:
                missing.append(f"complete result from {result.agent_id}")
            missing.extend(result.missing)
            decision = result.data.get("risk_decision")
            if decision == "VETO":
                risk_vetoes.append(result.result_id)
            result_register.append({
                "agent_id": result.agent_id,
                "result_id": result.result_id,
                "status": result.status.value,
                "output_kind": result.output_kind,
                "warnings": list(result.warnings),
                "missing": list(result.missing),
                "error": result.error.model_dump(mode="json") if result.error is not None else None,
                "evidence_ids": [item.evidence_id for item in result.evidence],
                "no_execution": result.no_execution,
                "data": result.data,
            })
        synthesis_status = "RISK_VETOED" if risk_vetoes else ("QUALIFIED_PARTIAL" if missing else "COMPLETE")
        data = {
            "orchestration_status": synthesis_status,
            "specialist_results": result_register,
            "join_count": len(results),
            "risk_veto_references": risk_vetoes,
            "user_facing_synthesis": {
                "objective": task.objective,
                "status": synthesis_status,
                "result_summary": [{"agent_id": item["agent_id"], "status": item["status"], "output_kind": item["output_kind"]} for item in result_register],
                "warnings": list(dict.fromkeys(warnings)),
                "limitations": list(dict.fromkeys(missing)),
                "execution_statement": "No trade or portfolio action was executed.",
            },
            "routing_status": "CHIEF_OWNED",
            "risk_override_status": "NO_OVERRIDE_PERFORMED",
            "planning_status": "NOT_PERFORMED_BY_CHIEF",
            "validation_status": "NOT_PERFORMED_BY_CHIEF",
            "downstream_restrictions": ["Specialist evidence and restrictions remain authoritative within their scope", "Risk veto cannot be overridden", "Human approval is not execution"],
        }
        evidence = tuple(evidence_by_id.values())
        if risk_vetoes:
            missing.append("Risk clearance")
        return self.partial(task, data, missing=tuple(dict.fromkeys(missing)), evidence=evidence, warnings=tuple(dict.fromkeys(warnings))) if missing else self.complete(task, data, evidence=evidence, warnings=tuple(dict.fromkeys(warnings)))

    def _validate_specialist_result(self, task: AgentTask, result: AgentResult) -> None:
        if result.agent_id == self.agent_id or result.agent_id not in self.specialists:
            raise PermissionError("unregistered specialist result")
        if result.data.get("run_id") != task.run_id or result.data.get("correlation_id") != task.correlation_id:
            raise PermissionError("specialist result scope/correlation mismatch")
        if not result.no_execution:
            raise PermissionError("specialist result contains an execution claim")
