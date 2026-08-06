import unittest

from runtime.schemas.lifecycle import RunState
from runtime.workflows import InMemoryWorkflowEngine, RunStateMachine
from runtime.workflows.definitions import chief_analysis_workflow
from runtime.workflows.engine import ReplayConflict, StateConflict
from runtime.workflows.state_machine import InvalidTransition


class WorkflowEngineTests(unittest.TestCase):
    def test_illegal_transition_is_rejected(self):
        with self.assertRaises(InvalidTransition):
            RunStateMachine().require(RunState.CREATED, RunState.COMPLETED)

    def test_full_workflow_checkpoints_and_replays_without_reexecution(self):
        definition = chief_analysis_workflow()
        engine = InMemoryWorkflowEngine()
        calls = []

        def handler(operation):
            def run(snapshot):
                calls.append(operation)
                return {"operation": operation, "prior": len(snapshot.step_results)}
            return run

        handlers = {step.operation: handler(step.operation) for step in definition.steps}
        result = engine.execute(definition, tenant_id="tenant_w", idempotency_key="workflow-1", handlers=handlers)
        self.assertEqual(result.state, RunState.COMPLETED)
        self.assertEqual(len(result.step_results), len(definition.steps))
        checkpoint_count = len(engine.checkpoints(result.run_id, tenant_id="tenant_w"))
        self.assertGreaterEqual(checkpoint_count, len(definition.steps) + 6)
        replay = engine.execute(definition, tenant_id="tenant_w", idempotency_key="workflow-1", handlers=handlers)
        self.assertEqual(replay.run_id, result.run_id)
        self.assertEqual(len(calls), len(definition.steps))

    def test_compare_and_set_and_changed_payload_conflicts(self):
        definition = chief_analysis_workflow()
        engine = InMemoryWorkflowEngine()
        run = engine.create(definition, tenant_id="tenant_w", idempotency_key="workflow-2")
        with self.assertRaises(StateConflict):
            engine.transition(run.run_id, tenant_id="tenant_w", expected_version=999, target=RunState.VALIDATING)
        changed = definition.model_copy(update={"version": "1.0.1"})
        with self.assertRaises(ReplayConflict):
            engine.create(changed, tenant_id="tenant_w", idempotency_key="workflow-2")

    def test_wait_checkpoint_can_resume_and_cross_tenant_mutation_is_denied(self):
        engine = InMemoryWorkflowEngine()
        run = engine.create(chief_analysis_workflow(), tenant_id="tenant_w", idempotency_key="workflow-3")
        run = engine.transition(run.run_id, tenant_id="tenant_w", expected_version=run.state_version, target=RunState.VALIDATING)
        run = engine.transition(run.run_id, tenant_id="tenant_w", expected_version=run.state_version, target=RunState.READY)
        run = engine.transition(run.run_id, tenant_id="tenant_w", expected_version=run.state_version, target=RunState.RUNNING)
        run = engine.transition(run.run_id, tenant_id="tenant_w", expected_version=run.state_version, target=RunState.WAITING)
        with self.assertRaises(PermissionError):
            engine.resume(run.run_id, tenant_id="tenant_other", expected_version=run.state_version)
        resumed = engine.resume(run.run_id, tenant_id="tenant_w", expected_version=run.state_version)
        self.assertEqual(resumed.state, RunState.RUNNING)


if __name__ == "__main__":
    unittest.main()
