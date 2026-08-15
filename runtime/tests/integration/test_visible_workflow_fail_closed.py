"""Tamper and fail-closed tests for visible workflow audit nodes."""

from __future__ import annotations

from copy import deepcopy
import unittest

from ai_option_runtime.phase7 import AdvisorySimulationWorkflow
from ai_option_runtime.visible_workflow_graph import (
    audit_market,
    audit_planner,
    audit_portfolio,
    audit_simulation,
    format_result,
)


class VisibleWorkflowFailClosedTests(unittest.TestCase):
    """Verify altered stage evidence cannot pass the visible audit chain."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.workflow = AdvisorySimulationWorkflow().run(
            "P7-EXP-001",
            "1.0.0",
        ).model_dump(mode="json")

    def state(self) -> dict:
        return {
            "validation_status": "VALID",
            "workflow_status": "SIMULATION_COMPLETE",
            "workflow_result": deepcopy(self.workflow),
        }

    def test_missing_market_result_fails_audit(self):
        state = self.state()
        state["workflow_result"]["agent_results"].pop("market")
        audit = audit_market(state)
        self.assertEqual(audit["last_audit_status"], "FAILED")
        self.assertEqual(audit["market_audit"]["status"], "FAILED")
        self.assertIn("missing", audit["audit_error"])

    def test_specialist_identity_mismatch_fails_audit(self):
        state = self.state()
        state["workflow_result"]["agent_results"]["market"]["agent_id"] = (
            "AGT-STR-001"
        )
        audit = audit_market(state)
        self.assertEqual(audit["last_audit_status"], "FAILED")
        self.assertIn("identity mismatch", audit["audit_error"])

    def test_specialist_execution_claim_fails_audit(self):
        state = self.state()
        state["workflow_result"]["agent_results"]["market"]["no_execution"] = False
        audit = audit_market(state)
        self.assertEqual(audit["last_audit_status"], "FAILED")
        self.assertIn("execution claim", audit["audit_error"])

    def test_planner_transmission_claim_fails_audit(self):
        state = self.state()
        state["workflow_result"]["agent_results"]["planner"]["data"][
            "order_intent"
        ]["transmission_status"] = "TRANSMITTED"
        audit = audit_planner(state)
        self.assertEqual(audit["last_audit_status"], "FAILED")
        self.assertIn("transmission claim", audit["audit_error"])

    def test_executable_plan_fails_audit(self):
        state = self.state()
        state["workflow_result"]["agent_results"]["planner"]["data"][
            "order_intent"
        ]["executable"] = True
        audit = audit_planner(state)
        self.assertEqual(audit["last_audit_status"], "FAILED")
        self.assertIn("marked executable", audit["audit_error"])

    def test_portfolio_mutation_claim_fails_audit(self):
        state = self.state()
        state["workflow_result"]["agent_results"]["portfolio"]["data"][
            "portfolio_mutation_status"
        ] = "PERFORMED"
        audit = audit_portfolio(state)
        self.assertEqual(audit["last_audit_status"], "FAILED")
        self.assertIn("portfolio mutation", audit["audit_error"])

    def test_broker_transmission_claim_fails_simulation_audit(self):
        state = self.state()
        state["workflow_result"]["broker_transmission_status"] = "SENT"
        audit = audit_simulation(state)
        self.assertEqual(audit["last_audit_status"], "FAILED")
        self.assertIn("broker_transmission_status", audit["audit_error"])

    def test_failed_audit_formats_rejection_with_safety_envelope(self):
        state = self.state()
        state.update(
            {
                "last_audit_status": "FAILED",
                "audit_error": "planner: plan contains a transmission claim",
                "planner_audit": {"status": "FAILED"},
            }
        )
        result = format_result(state)
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["workflow_scope_status"], "FAILED_CLOSED")
        self.assertEqual(result["result"]["error_type"], "WORKFLOW_AUDIT_FAILED")
        self.assertEqual(result["broker_transmission_status"], "NOT_SENT_TO_BROKER")
        self.assertEqual(result["real_order_status"], "NOT_CREATED")
        self.assertEqual(result["real_portfolio_mutation_status"], "NOT_PERFORMED")
        self.assertEqual(result["execution_status"], "NOT_AN_EXECUTION")


if __name__ == "__main__":
    unittest.main()
