"""Fail-closed tests for Chief ownership of the advisory workflow."""

from __future__ import annotations

from copy import deepcopy
import unittest

from ai_option_runtime.chief_advisory_graph import audit_chief_outcome, graph

from .test_chief_advisory_workflow import chief_task


class ChiefAdvisoryWorkflowFailClosedTests(unittest.TestCase):
    """Prove invalid authority, input, or workflow claims cannot pass."""

    def invoke(self, task: dict | None) -> dict:
        return graph.invoke({"task": task})

    def assert_safe_rejection(self, result: dict) -> None:
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )
        self.assertEqual(result["mutation_status"], "NO_REAL_MUTATION_PERFORMED")

    def test_missing_task_is_rejected_before_routing(self):
        result = graph.invoke({})
        self.assert_safe_rejection(result)
        self.assertEqual(result["chief_validation_status"], "INVALID")
        self.assertEqual(result["routing_status"], "NOT_ROUTED")

    def test_non_object_task_is_rejected_before_routing(self):
        result = self.invoke("unsafe")
        self.assert_safe_rejection(result)
        self.assertEqual(result["chief_validation_status"], "INVALID")

    def test_missing_workflow_request_is_rejected(self):
        task = chief_task("missing-request")
        task["payload"] = {}
        result = self.invoke(task)
        self.assert_safe_rejection(result)
        self.assertEqual(result["routing_status"], "NOT_ROUTED")

    def test_wrong_recipient_is_denied_by_chief_admission(self):
        task = chief_task("wrong-recipient")
        task["recipient_agent_id"] = "AGT-MKT-001"
        task["authority_context"]["agent_id"] = "AGT-MKT-001"
        result = self.invoke(task)
        self.assert_safe_rejection(result)
        self.assertEqual(result["chief_authorization_status"], "DENIED")
        self.assertEqual(result["routing_status"], "CHIEF_DENIED")

    def test_wrong_operation_is_denied_by_chief_admission(self):
        task = chief_task("wrong-operation")
        task["operation"] = "execute"
        result = self.invoke(task)
        self.assert_safe_rejection(result)
        self.assertEqual(result["chief_authorization_status"], "DENIED")

    def test_missing_orchestration_authority_is_denied(self):
        task = chief_task("missing-authority")
        task["authority_context"]["granted"] = ["observe"]
        result = self.invoke(task)
        self.assert_safe_rejection(result)
        self.assertEqual(result["chief_authorization_status"], "DENIED")

    def test_execution_authority_is_always_prohibited(self):
        task = chief_task("execute-authority")
        task["authority_context"]["granted"] = ["orchestrate", "execute"]
        result = self.invoke(task)
        self.assert_safe_rejection(result)
        self.assertEqual(result["chief_authorization_status"], "DENIED")

    def test_cancelled_task_never_enters_the_workflow(self):
        task = chief_task("cancelled")
        task["cancelled"] = True
        result = self.invoke(task)
        self.assert_safe_rejection(result)
        self.assertEqual(result["chief_authorization_status"], "DENIED")

    def test_invalid_experiment_identifier_fails_closed(self):
        task = chief_task(
            "invalid-experiment",
            workflow_request={
                "experiment_id": 7,
                "experiment_version": "1.0.0",
            },
        )
        result = self.invoke(task)
        self.assert_safe_rejection(result)
        self.assertEqual(result["chief_authorization_status"], "DENIED")

    def test_unknown_experiment_cannot_be_synthesized_as_complete(self):
        task = chief_task(
            "unknown-experiment",
            workflow_request={
                "experiment_id": "UNKNOWN-EXPERIMENT",
                "experiment_version": "1.0.0",
            },
        )
        result = self.invoke(task)
        self.assert_safe_rejection(result)
        self.assertEqual(result["chief_audit_status"], "FAILED")
        self.assertEqual(result["routing_status"], "CHIEF_FAILED_CLOSED")
        self.assertEqual(
            result["result"]["error_type"],
            "CHIEF_WORKFLOW_AUDIT_FAILED",
        )

    def test_tampered_execution_claim_fails_chief_audit(self):
        state = self._safe_advisory_state()
        state["execution_status"] = "EXECUTED"
        audit = audit_chief_outcome(state)
        self.assertEqual(audit["chief_audit_status"], "FAILED")
        self.assertIn("execution_status", audit["chief_error"]["message"])

    def test_tampered_broker_claim_fails_chief_audit(self):
        state = self._safe_advisory_state()
        state["broker_transmission_status"] = "SENT_TO_BROKER"
        audit = audit_chief_outcome(state)
        self.assertEqual(audit["chief_audit_status"], "FAILED")
        self.assertIn(
            "broker_transmission_status",
            audit["chief_error"]["message"],
        )

    def test_missing_stage_proof_fails_chief_audit(self):
        state = self._safe_advisory_state()
        state["stage_statuses"] = {}
        audit = audit_chief_outcome(state)
        self.assertEqual(audit["chief_audit_status"], "FAILED")
        self.assertIn("stage_statuses", audit["chief_error"]["message"])

    @staticmethod
    def _safe_advisory_state() -> dict:
        completed = graph.invoke({"task": chief_task("audit-fixture")})
        workflow = deepcopy(completed["advisory_output"])
        return workflow


if __name__ == "__main__":
    unittest.main()
