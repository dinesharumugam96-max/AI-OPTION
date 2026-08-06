"""Checkpointed in-memory engine with compare-and-set transitions."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from hashlib import sha256
from threading import RLock
from typing import Any, Callable

from ..schemas.identity import new_id
from ..schemas.lifecycle import RunState
from .models import Checkpoint, RunSnapshot, WorkflowDefinition
from .router import AgentRouter
from .state_machine import RunStateMachine

StepHandler = Callable[[RunSnapshot], Any]


class ReplayConflict(ValueError):
    pass


class StateConflict(ValueError):
    pass


class InMemoryWorkflowEngine:
    def __init__(self, router: AgentRouter | None = None) -> None:
        self.router = router or AgentRouter()
        self.state_machine = RunStateMachine()
        self._runs: dict[str, RunSnapshot] = {}
        self._idempotency: dict[tuple[str, str], tuple[str, str]] = {}
        self._checkpoints: dict[str, list[Checkpoint]] = {}
        self._lock = RLock()

    def create(self, definition: WorkflowDefinition, *, tenant_id: str, idempotency_key: str) -> RunSnapshot:
        payload_hash = sha256(definition.model_dump_json().encode("utf-8")).hexdigest()
        scope = (tenant_id, idempotency_key)
        with self._lock:
            prior = self._idempotency.get(scope)
            if prior:
                prior_hash, run_id = prior
                if prior_hash != payload_hash:
                    raise ReplayConflict("idempotency key reused with changed workflow payload")
                return self._runs[run_id]
            snapshot = RunSnapshot(run_id=new_id("run"), tenant_id=tenant_id, workflow_id=definition.workflow_id, workflow_version=definition.version)
            self._runs[snapshot.run_id] = snapshot
            self._idempotency[scope] = (payload_hash, snapshot.run_id)
            self._checkpoint(snapshot)
            return snapshot

    def transition(self, run_id: str, *, tenant_id: str, expected_version: int, target: RunState, failure: str | None = None) -> RunSnapshot:
        with self._lock:
            current = self._runs[run_id]
            if current.tenant_id != tenant_id:
                raise PermissionError("cross-tenant workflow mutation denied")
            if current.state_version != expected_version:
                raise StateConflict(f"expected version {expected_version}, found {current.state_version}")
            self.state_machine.require(current.state, target)
            updated = current.model_copy(update={"state": target, "state_version": current.state_version + 1, "failure": failure, "updated_at": datetime.now(UTC)})
            self._runs[run_id] = updated
            self._checkpoint(updated)
            return updated

    def record_step(self, run_id: str, *, tenant_id: str, step_id: str, result: Any) -> RunSnapshot:
        with self._lock:
            current = self._runs[run_id]
            if current.tenant_id != tenant_id:
                raise PermissionError("cross-tenant workflow mutation denied")
            if current.state != RunState.RUNNING:
                raise StateConflict("steps can only be recorded while RUNNING")
            if step_id in current.step_results:
                if current.step_results[step_id] != result:
                    raise ReplayConflict("step replay changed the recorded result")
                return current
            results = dict(current.step_results)
            results[step_id] = result
            updated = current.model_copy(update={"step_results": results, "state_version": current.state_version + 1, "updated_at": datetime.now(UTC)})
            self._runs[run_id] = updated
            self._checkpoint(updated)
            return updated

    def execute(self, definition: WorkflowDefinition, *, tenant_id: str, idempotency_key: str, handlers: dict[str, StepHandler]) -> RunSnapshot:
        run = self.create(definition, tenant_id=tenant_id, idempotency_key=idempotency_key)
        if run.state.terminal:
            return run
        if run.state == RunState.CREATED:
            run = self.transition(run.run_id, tenant_id=tenant_id, expected_version=run.state_version, target=RunState.VALIDATING)
            try:
                for step in definition.steps:
                    self.router.route(step.required_authority, step.agent_id)
            except (PermissionError, LookupError) as error:
                return self.transition(run.run_id, tenant_id=tenant_id, expected_version=run.state_version, target=RunState.REJECTED, failure=str(error))
            run = self.transition(run.run_id, tenant_id=tenant_id, expected_version=run.state_version, target=RunState.READY)
            run = self.transition(run.run_id, tenant_id=tenant_id, expected_version=run.state_version, target=RunState.RUNNING)
        for step in definition.steps:
            if step.step_id in run.step_results:
                continue
            if not set(step.depends_on).issubset(run.step_results):
                return self.transition(run.run_id, tenant_id=tenant_id, expected_version=run.state_version, target=RunState.FAILED, failure=f"unmet dependencies for {step.step_id}")
            handler = handlers.get(step.operation)
            if handler is None:
                if step.optional:
                    run = self.record_step(run.run_id, tenant_id=tenant_id, step_id=step.step_id, result={"skipped": "no handler"})
                    continue
                return self.transition(run.run_id, tenant_id=tenant_id, expected_version=run.state_version, target=RunState.FAILED, failure=f"missing handler: {step.operation}")
            try:
                result = handler(run)
            except Exception as error:
                if step.optional:
                    result = {"partial": True, "error": type(error).__name__}
                else:
                    return self.transition(run.run_id, tenant_id=tenant_id, expected_version=run.state_version, target=RunState.FAILED, failure=f"step {step.step_id} failed: {type(error).__name__}")
            run = self.record_step(run.run_id, tenant_id=tenant_id, step_id=step.step_id, result=result)
        run = self.transition(run.run_id, tenant_id=tenant_id, expected_version=run.state_version, target=RunState.COMPLETING)
        return self.transition(run.run_id, tenant_id=tenant_id, expected_version=run.state_version, target=RunState.COMPLETED)

    def resume(self, run_id: str, *, tenant_id: str, expected_version: int) -> RunSnapshot:
        current = self.get(run_id, tenant_id=tenant_id)
        if current.state not in {RunState.WAITING, RunState.SUSPENDED}:
            raise StateConflict(f"run cannot resume from {current.state}")
        current = self.transition(run_id, tenant_id=tenant_id, expected_version=expected_version, target=RunState.RESUMING)
        return self.transition(run_id, tenant_id=tenant_id, expected_version=current.state_version, target=RunState.RUNNING)

    def get(self, run_id: str, *, tenant_id: str) -> RunSnapshot:
        run = self._runs[run_id]
        if run.tenant_id != tenant_id:
            raise PermissionError("cross-tenant workflow read denied")
        return run

    def checkpoints(self, run_id: str, *, tenant_id: str) -> tuple[Checkpoint, ...]:
        self.get(run_id, tenant_id=tenant_id)
        return tuple(self._checkpoints.get(run_id, ()))

    def _checkpoint(self, snapshot: RunSnapshot) -> None:
        serialized = json.dumps(snapshot.model_dump(mode="json"), sort_keys=True, separators=(",", ":"))
        chain = self._checkpoints.setdefault(snapshot.run_id, [])
        chain.append(Checkpoint(checkpoint_id=new_id("chk"), run_id=snapshot.run_id, tenant_id=snapshot.tenant_id, sequence=len(chain) + 1, snapshot=snapshot, payload_hash=sha256(serialized.encode("utf-8")).hexdigest()))
