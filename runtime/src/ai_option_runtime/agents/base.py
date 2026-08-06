"""Common fail-closed execution boundary for every Phase 6 agent."""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import UTC, datetime
from typing import Any

from runtime.monitoring import AuditLog, Metrics, Tracer
from runtime.prompts import PromptRegistry
from runtime.schemas.authority import AuthorityClass
from runtime.schemas.errors import ErrorCode, RuntimeErrorDetail
from runtime.schemas.evidence import EvidenceRef
from runtime.schemas.identity import new_id
from runtime.schemas.lifecycle import RunState
from runtime.schemas.results import AgentResult, ResultStatus
from runtime.tools.authority_filter import AuthorityFilter

from .models import AgentTask


class AdmissionError(ValueError):
    def __init__(self, code: ErrorCode, message: str) -> None:
        self.code = code
        super().__init__(message)


class AgentRuntime(ABC):
    agent_id: str
    version = "0.1.0"
    prompt_version = "0.1.0"
    prompt_id: str
    output_contract: str
    error_contract: str
    cancellation_contract: str
    required_authority: AuthorityClass
    operations: frozenset[str]

    def __init__(self, *, prompts: PromptRegistry | None = None, audit: AuditLog | None = None, metrics: Metrics | None = None, tracer: Tracer | None = None) -> None:
        self.prompts = prompts or PromptRegistry()
        self.audit = audit or AuditLog()
        self.metrics = metrics or Metrics()
        self.tracer = tracer or Tracer()
        self._authority = AuthorityFilter()

    def execute(self, task: AgentTask) -> AgentResult:
        try:
            self._admit(task)
        except AdmissionError as error:
            result = self._result(task, ResultStatus.REJECTED, self.error_contract, {}, error=RuntimeErrorDetail(code=error.code, message=str(error)))
            self._record(task, result)
            return result
        if task.cancelled:
            result = self._result(task, ResultStatus.CANCELLED, self.cancellation_contract, {"cancelled_work": task.task_id, "unknown_effects": [], "final_state": "CANCELLED"})
            self._record(task, result)
            return result
        try:
            with self.tracer.span("agent.execute", tenant_id=task.tenant_id, run_id=task.run_id, task_id=task.task_id, agent_id=self.agent_id, operation=task.operation):
                result = self.handle(task)
        except PermissionError as error:
            result = self._result(task, ResultStatus.REJECTED, self.error_contract, {}, error=RuntimeErrorDetail(code=ErrorCode.UNAUTHORIZED, message=str(error)))
        except (KeyError, TypeError, ValueError) as error:
            result = self._result(task, ResultStatus.REJECTED, self.error_contract, {}, error=RuntimeErrorDetail(code=ErrorCode.INVALID_INPUT, message=str(error)))
        except Exception as error:
            result = self._result(task, ResultStatus.FAILED, self.error_contract, {}, error=RuntimeErrorDetail(code=ErrorCode.INTERNAL, message=f"agent failed safely: {type(error).__name__}"))
        self._record(task, result)
        return result

    @abstractmethod
    def handle(self, task: AgentTask) -> AgentResult:
        raise NotImplementedError

    def complete(self, task: AgentTask, data: dict[str, Any], *, evidence: tuple[EvidenceRef, ...] | None = None, warnings: tuple[str, ...] = ()) -> AgentResult:
        resolved_evidence = evidence if evidence is not None else task.evidence
        if not resolved_evidence:
            return self._result(task, ResultStatus.PARTIAL, self.output_contract, data, evidence=resolved_evidence, missing=("supporting evidence",), warnings=warnings)
        return self._result(task, ResultStatus.COMPLETE, self.output_contract, data, evidence=resolved_evidence, warnings=warnings)

    def partial(self, task: AgentTask, data: dict[str, Any], *, missing: tuple[str, ...], evidence: tuple[EvidenceRef, ...] | None = None, warnings: tuple[str, ...] = ()) -> AgentResult:
        return self._result(task, ResultStatus.PARTIAL, self.output_contract, data, missing=missing, evidence=evidence, warnings=warnings)

    def rejected(self, task: AgentTask, message: str, *, code: ErrorCode = ErrorCode.INVALID_INPUT) -> AgentResult:
        return self._result(task, ResultStatus.REJECTED, self.error_contract, {}, error=RuntimeErrorDetail(code=code, message=message))

    def _admit(self, task: AgentTask) -> None:
        if task.recipient_agent_id != self.agent_id:
            raise AdmissionError(ErrorCode.OUT_OF_SCOPE, "task recipient does not match agent")
        if task.operation not in self.operations:
            raise AdmissionError(ErrorCode.OUT_OF_SCOPE, f"operation is outside {self.agent_id} mandate")
        if task.lifecycle_state != RunState.RUNNING:
            raise AdmissionError(ErrorCode.INVALID_TRANSITION, "agent work requires RUNNING lifecycle state")
        if task.deadline and datetime.now(UTC) >= task.deadline:
            raise AdmissionError(ErrorCode.STALE, "task deadline has expired")
        if any(not item.fresh for item in task.evidence):
            raise AdmissionError(ErrorCode.STALE, "stale evidence is not admissible")
        context = task.authority_context
        if self.required_authority not in context.granted:
            raise AdmissionError(ErrorCode.UNAUTHORIZED, f"authority context lacks {self.required_authority.value}")
        assignment = self._authority.assignments.get(self.agent_id)
        if not assignment or self.required_authority.value not in assignment.get("allow", []):
            raise AdmissionError(ErrorCode.UNAUTHORIZED, "registered authority does not permit operation")
        if AuthorityClass.EXECUTE in context.granted:
            raise AdmissionError(ErrorCode.PROHIBITED_ACTION, "execution authority cannot be delegated to Phase 6 agents")
        try:
            prompt = self.prompts.resolve(self.prompt_id, self.prompt_version)
            if prompt.agent_id != self.agent_id:
                raise AdmissionError(ErrorCode.UNSUPPORTED_SCHEMA, "prompt and agent identity mismatch")
            self.prompts.content(prompt)
        except AdmissionError:
            raise
        except (KeyError, OSError, UnicodeError, ValueError) as error:
            raise AdmissionError(ErrorCode.UNSUPPORTED_SCHEMA, f"prompt admission failed: {type(error).__name__}") from error

    def _result(self, task: AgentTask, status: ResultStatus, output_kind: str, data: dict[str, Any], *, evidence: tuple[EvidenceRef, ...] | None = None, missing: tuple[str, ...] = (), warnings: tuple[str, ...] = (), error: RuntimeErrorDetail | None = None) -> AgentResult:
        prompt = self.prompts.resolve(self.prompt_id, self.prompt_version)
        active_trace_id, active_span_id = self.tracer.current()
        governed = {
            **data,
            "contract_id": output_kind,
            "contract_version": "0.1.0",
            "agent_version": self.version,
            "request_id": task.request_id,
            "message_id": task.message_id,
            "tenant_id": task.tenant_id,
            "run_id": task.run_id,
            "task_id": task.task_id,
            "correlation_id": task.correlation_id,
            "causation_id": task.causation_id,
            "delegation_id": task.delegation_id,
            "trace_id": active_trace_id or new_id("trace"),
            "span_id": active_span_id or new_id("span"),
            "prompt_reference": f"{prompt.prompt_id}@{prompt.version}",
            "prompt_hash": prompt.sha256,
            "confidence_status": "NOT_CALIBRATED",
            "no_mutation_status": "NO_MUTATION_PERFORMED",
            "no_execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        }
        return AgentResult(result_id=new_id("result"), agent_id=self.agent_id, status=status, output_kind=output_kind, data=governed, evidence=evidence if evidence is not None else task.evidence, warnings=warnings, missing=missing, error=error, no_execution=True)

    def _record(self, task: AgentTask, result: AgentResult) -> None:
        self.metrics.increment("agent_runs_total", agent_id=self.agent_id, status=result.status.value)
        self.audit.append(tenant_id=task.tenant_id, actor_id=self.agent_id, action="agent.execute", target_id=task.task_id, outcome=result.status.value, details={"run_id": task.run_id, "operation": task.operation, "result_id": result.result_id})
