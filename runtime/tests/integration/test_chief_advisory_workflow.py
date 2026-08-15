"""End-to-end tests for Chief ownership of the advisory workflow."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from typing import Any

from ai_option_runtime.chief_advisory_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


def chief_task(
    suffix: str,
    *,
    workflow_request: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return {
        "request_id": f"req-chief-workflow-{suffix}",
        "message_id": f"msg-chief-workflow-{suffix}",
        "correlation_id": f"corr-chief-workflow-{suffix}",
        "causation_id": "msg-user",
        "delegation_id": f"del-chief-workflow-{suffix}",
        "tenant_id": "tenant-a",
        "run_id": f"run-chief-workflow-{suffix}",
        "task_id": f"task-chief-workflow-{suffix}",
        "recipient_agent_id": "AGT-CHIEF-001",
        "operation": "orchestrate",
        "objective": "Run the governed deterministic advisory simulation",
        "authority_context": {
            "context_id": f"auth-chief-workflow-{suffix}",
            "tenant_id": "tenant-a",
            "principal_id": "local-user",
            "agent_id": "AGT-CHIEF-001",
            "granted": ["orchestrate"],
            "allowed_tools": [],
            "allowed_resources": [],
        },
        "cancelled": False,
        "payload": {
            "workflow_request": workflow_request
            if workflow_request is not None
            else {
                "experiment_id": "P7-EXP-001",
                "experiment_version": "1.0.0",
            }
        },
        "evidence": [],
        "created_at": FIXED_NOW,
        "schema_version": "1.0.0",
    }


class ChiefAdvisoryWorkflowTests(unittest.TestCase):
    """Verify Chief admission, nested routing, synthesis, and safety."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = graph.invoke({"task": chief_task("complete")})

    def test_graph_exposes_chief_owned_composition(self):
        nodes = set(graph.get_graph().nodes)
        expected = {
            "validate_chief_request",
            "authorize_advisory_workflow",
            "advisory_workflow",
            "audit_chief_outcome",
            "format_chief_result",
        }
        self.assertTrue(expected.issubset(nodes))

    def test_chief_completes_the_advisory_workflow(self):
        result = self.result
        self.assertEqual(result["chief_validation_status"], "VALID")
        self.assertEqual(result["chief_authorization_status"], "AUTHORIZED")
        self.assertEqual(result["chief_audit_status"], "PASS")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(
            result["routing_status"],
            "CHIEF_ADVISORY_WORKFLOW_COMPLETE",
        )

    def test_chief_identity_and_objective_are_preserved(self):
        result = self.result
        self.assertEqual(result["chief_agent_id"], "AGT-CHIEF-001")
        self.assertEqual(result["result"]["chief_agent_id"], "AGT-CHIEF-001")
        self.assertEqual(
            result["result"]["objective"],
            "Run the governed deterministic advisory simulation",
        )

    def test_nested_workflow_preserves_every_stage_pass(self):
        workflow = self.result["result"]["workflow"]
        self.assertEqual(workflow["status"], "PASS")
        self.assertEqual(
            workflow["workflow_scope_status"],
            "DETERMINISTIC_SIMULATION_ONLY",
        )
        self.assertEqual(
            set(workflow["stage_statuses"].values()),
            {"PASS"},
        )

    def test_risk_and_portfolio_decisions_remain_authoritative(self):
        workflow = self.result["result"]["workflow"]
        self.assertEqual(workflow["risk_decision"], "PASS")
        self.assertEqual(workflow["portfolio_decision"], "COMPATIBLE")

    def test_chief_and_workflow_both_prove_no_execution(self):
        result = self.result
        workflow = result["result"]["workflow"]
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )
        self.assertEqual(result["mutation_status"], "NO_REAL_MUTATION_PERFORMED")
        self.assertEqual(workflow["execution_status"], "NOT_AN_EXECUTION")
        self.assertEqual(
            workflow["broker_transmission_status"],
            "NOT_SENT_TO_BROKER",
        )
        self.assertEqual(workflow["real_order_status"], "NOT_CREATED")
        self.assertEqual(
            workflow["real_portfolio_mutation_status"],
            "NOT_PERFORMED",
        )

    def test_full_workflow_result_remains_available_for_audit(self):
        workflow_result = self.result["result"]["workflow"]["result"]
        self.assertEqual(workflow_result["experiment_id"], "P7-EXP-001")
        self.assertIn("agent_results", workflow_result)
        self.assertIn("replay", workflow_result)
        self.assertIn("evaluation", workflow_result)

    def test_default_experiment_is_admitted_by_chief(self):
        result = graph.invoke(
            {"task": chief_task("defaults", workflow_request={})}
        )
        workflow = result["result"]["workflow"]["result"]
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(workflow["experiment_id"], "P7-EXP-001")
        self.assertEqual(result["experiment_version"], "1.0.0")

    def test_repeated_chief_workflow_is_deterministic(self):
        repeated = graph.invoke({"task": chief_task("repeated")})
        first = self.result["result"]["workflow"]["result"]
        second = repeated["result"]["workflow"]["result"]
        self.assertEqual(first["dataset_hash"], second["dataset_hash"])
        self.assertEqual(
            first["replay"]["reproducibility_hash"],
            second["replay"]["reproducibility_hash"],
        )

    def test_langgraph_config_exposes_chief_advisory_workflow(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )
        self.assertEqual(
            config["graphs"]["chief_advisory_workflow"],
            "ai_option_runtime.chief_advisory_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
