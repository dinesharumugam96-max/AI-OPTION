"""Fail-closed tests for governed response source and output auditing."""

from __future__ import annotations

from copy import deepcopy
import unittest

from ai_option_runtime.advisory_response_graph import (
    MANDATORY_LIMITATIONS,
    audit_governed_response,
    graph,
    validate_response_source,
)
from ai_option_runtime.chief_advisory_graph import graph as chief_graph

from .test_chief_advisory_workflow import chief_task


class AdvisoryResponseFailClosedTests(unittest.TestCase):
    """Prove unsafe source or rendered claims cannot reach the user."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.complete = graph.invoke({"task": chief_task("response-fixture")})
        cls.chief = chief_graph.invoke({"task": chief_task("source-fixture")})

    def assert_safe_rejection(self, result: dict) -> None:
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )
        self.assertEqual(result["mutation_status"], "NO_REAL_MUTATION_PERFORMED")
        self.assertEqual(
            result["broker_transmission_status"],
            "NOT_SENT_TO_BROKER",
        )
        self.assertEqual(result["real_order_status"], "NOT_CREATED")

    def test_invalid_chief_task_cannot_generate_a_response(self):
        result = graph.invoke({})
        self.assert_safe_rejection(result)
        self.assertEqual(result["source_validation_status"], "FAILED")
        self.assertEqual(result["response_status"], "SOURCE_REJECTED")

    def test_unknown_experiment_cannot_generate_a_response(self):
        task = chief_task(
            "response-unknown",
            workflow_request={
                "experiment_id": "UNKNOWN-EXPERIMENT",
                "experiment_version": "1.0.0",
            },
        )
        result = graph.invoke({"task": task})
        self.assert_safe_rejection(result)
        self.assertEqual(result["source_validation_status"], "FAILED")
        self.assertEqual(result["response_status"], "SOURCE_REJECTED")

    def test_tampered_chief_execution_status_rejects_source(self):
        state = deepcopy(self.chief)
        state["execution_status"] = "EXECUTED"
        result = validate_response_source(state)
        self.assertEqual(result["source_validation_status"], "FAILED")
        self.assertIn("execution_status", result["response_error"]["message"])

    def test_wrong_specialist_identity_rejects_source(self):
        state = deepcopy(self.chief)
        workflow = state["result"]["workflow"]["result"]
        workflow["agent_results"]["risk"]["agent_id"] = "AGT-MKT-001"
        result = validate_response_source(state)
        self.assertEqual(result["source_validation_status"], "FAILED")
        self.assertIn(
            "agent_results.risk.agent_id",
            result["response_error"]["message"],
        )

    def test_missing_specialist_evidence_rejects_source(self):
        state = deepcopy(self.chief)
        workflow = state["result"]["workflow"]["result"]
        workflow["agent_results"]["market"]["evidence"] = []
        result = validate_response_source(state)
        self.assertEqual(result["source_validation_status"], "FAILED")
        self.assertIn(
            "agent_results.market.evidence",
            result["response_error"]["message"],
        )

    def test_stale_specialist_evidence_rejects_source(self):
        state = deepcopy(self.chief)
        workflow = state["result"]["workflow"]["result"]
        workflow["agent_results"]["market"]["evidence"][0]["fresh"] = False
        result = validate_response_source(state)
        self.assertEqual(result["source_validation_status"], "FAILED")
        self.assertIn("evidence_freshness", result["response_error"]["message"])

    def test_executable_plan_fails_response_audit(self):
        state = self._payload_state()
        state["response_payload"]["trade_plan_documentation"][
            "executable"
        ] = True
        result = audit_governed_response(state)
        self.assertEqual(result["response_audit_status"], "FAILED")
        self.assertIn("executable", result["response_error"]["message"])

    def test_broker_route_fails_response_audit(self):
        state = self._payload_state()
        state["response_payload"]["trade_plan_documentation"][
            "broker_route"
        ] = "LIVE-BROKER"
        result = audit_governed_response(state)
        self.assertEqual(result["response_audit_status"], "FAILED")
        self.assertIn("broker_route", result["response_error"]["message"])

    def test_transmission_claim_fails_response_audit(self):
        state = self._payload_state()
        state["response_payload"]["trade_plan_documentation"][
            "transmission_status"
        ] = "TRANSMITTED"
        result = audit_governed_response(state)
        self.assertEqual(result["response_audit_status"], "FAILED")
        self.assertIn("transmission_status", result["response_error"]["message"])

    def test_capital_reservation_claim_fails_response_audit(self):
        state = self._payload_state()
        state["response_payload"]["portfolio_assessment"][
            "capital_reservation_status"
        ] = "PERFORMED"
        result = audit_governed_response(state)
        self.assertEqual(result["response_audit_status"], "FAILED")
        self.assertIn(
            "capital_reservation_status",
            result["response_error"]["message"],
        )

    def test_missing_mandatory_limitation_fails_response_audit(self):
        state = self._payload_state()
        state["response_payload"]["limitations"].remove(
            MANDATORY_LIMITATIONS[0]
        )
        result = audit_governed_response(state)
        self.assertEqual(result["response_audit_status"], "FAILED")
        self.assertIn("limitations", result["response_error"]["message"])

    def test_missing_evidence_register_fails_response_audit(self):
        state = self._payload_state()
        state["response_payload"]["evidence_register"] = []
        result = audit_governed_response(state)
        self.assertEqual(result["response_audit_status"], "FAILED")
        self.assertIn("evidence_register", result["response_error"]["message"])

    def test_missing_text_safety_statement_fails_response_audit(self):
        state = self._payload_state()
        state["response_payload"]["text"] = "Incomplete response"
        result = audit_governed_response(state)
        self.assertEqual(result["response_audit_status"], "FAILED")
        self.assertIn("text.safety_statement", result["response_error"]["message"])

    def test_tampered_safety_claim_fails_response_audit(self):
        state = self._payload_state()
        state["response_payload"]["safety"]["execution_status"] = "EXECUTED"
        result = audit_governed_response(state)
        self.assertEqual(result["response_audit_status"], "FAILED")
        self.assertIn(
            "safety.execution_status",
            result["response_error"]["message"],
        )

    def _payload_state(self) -> dict:
        return {"response_payload": deepcopy(self.complete["result"])}


if __name__ == "__main__":
    unittest.main()
