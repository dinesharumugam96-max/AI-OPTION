"""End-to-end tests for the visible Phase 7 workflow audit graph."""

from __future__ import annotations

import json
from pathlib import Path
import unittest

from ai_option_runtime.visible_workflow_graph import graph


class VisibleWorkflowGraphTests(unittest.TestCase):
    """Verify topology, stage evidence, determinism, and final safety output."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = graph.invoke(
            {
                "experiment_id": "P7-EXP-001",
                "experiment_version": "1.0.0",
            }
        )

    def test_graph_exposes_visible_audit_topology(self):
        nodes = set(graph.get_graph().nodes)
        expected = {
            "validate_request",
            "run_admitted_simulation",
            "audit_market",
            "audit_volatility",
            "audit_greeks",
            "audit_strategy",
            "audit_risk",
            "audit_planner",
            "audit_portfolio",
            "audit_simulation",
            "format_result",
        }
        self.assertTrue(expected.issubset(nodes))

    def test_admitted_workflow_returns_simulation_pass(self):
        result = self.result
        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(
            result["workflow_scope_status"],
            "DETERMINISTIC_SIMULATION_ONLY",
        )
        self.assertEqual(result["risk_decision"], "PASS")
        self.assertEqual(result["portfolio_decision"], "COMPATIBLE")

    def test_every_visible_stage_audit_passes(self):
        expected = {
            "market",
            "volatility",
            "greeks",
            "strategy",
            "risk",
            "planner",
            "portfolio",
            "simulation",
        }
        self.assertEqual(set(self.result["stage_statuses"]), expected)
        self.assertEqual(
            set(self.result["stage_statuses"].values()),
            {"PASS"},
        )

    def test_specialist_results_preserve_identity_and_no_execution(self):
        workflow = self.result["result"]
        expected = {
            "market": "AGT-MKT-001",
            "volatility": "AGT-VOL-001",
            "greeks": "AGT-GRK-001",
            "strategy": "AGT-STR-001",
            "risk": "AGT-RSK-001",
            "planner": "AGT-PLN-001",
            "portfolio": "AGT-PRT-001",
        }
        for stage, agent_id in expected.items():
            with self.subTest(stage=stage):
                agent = workflow["agent_results"][stage]
                self.assertEqual(agent["agent_id"], agent_id)
                self.assertEqual(agent["status"], "COMPLETE")
                self.assertTrue(agent["no_execution"])
                self.assertEqual(
                    agent["data"]["no_execution_status"],
                    "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
                )

    def test_planner_audit_proves_non_transmission(self):
        audit = self.result["planner_audit"]
        self.assertEqual(audit["status"], "PASS")
        self.assertEqual(audit["transmission_status"], "NOT_TRANSMITTED")
        self.assertFalse(audit["executable"])
        self.assertEqual(audit["execution_status"], "NOT_EXECUTABLE")

    def test_portfolio_audit_proves_no_real_mutation(self):
        audit = self.result["portfolio_audit"]
        self.assertEqual(audit["status"], "PASS")
        self.assertEqual(audit["compatibility_decision"], "COMPATIBLE")
        self.assertEqual(audit["capital_reservation_status"], "NOT_PERFORMED")
        self.assertEqual(audit["portfolio_mutation_status"], "NOT_PERFORMED")

    def test_simulation_audit_proves_no_broker_or_execution(self):
        result = self.result
        audit = result["simulation_audit"]
        self.assertEqual(audit["status"], "PASS")
        self.assertEqual(result["simulation_status"], "SIMULATED_ONLY")
        self.assertEqual(
            result["broker_transmission_status"],
            "NOT_SENT_TO_BROKER",
        )
        self.assertEqual(result["real_order_status"], "NOT_CREATED")
        self.assertEqual(result["shadow_ledger_status"], "SIMULATED_ONLY")
        self.assertEqual(
            result["real_portfolio_mutation_status"],
            "NOT_PERFORMED",
        )
        self.assertEqual(result["mutation_status"], "NO_REAL_MUTATION_PERFORMED")
        self.assertEqual(result["execution_status"], "NOT_AN_EXECUTION")

    def test_replay_and_ledger_hashes_are_reproducible(self):
        repeated = graph.invoke(
            {
                "experiment_id": "P7-EXP-001",
                "experiment_version": "1.0.0",
            }
        )
        first = self.result["result"]
        second = repeated["result"]
        self.assertEqual(first["dataset_hash"], second["dataset_hash"])
        self.assertEqual(
            first["replay"]["reproducibility_hash"],
            second["replay"]["reproducibility_hash"],
        )
        self.assertEqual(
            first["shadow_portfolio"]["ledger_hash"],
            second["shadow_portfolio"]["ledger_hash"],
        )

    def test_default_request_runs_only_the_admitted_experiment(self):
        result = graph.invoke({})
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["result"]["experiment_id"], "P7-EXP-001")
        self.assertEqual(result["simulation_status"], "SIMULATED_ONLY")

    def test_unknown_experiment_fails_closed(self):
        result = graph.invoke(
            {
                "experiment_id": "UNKNOWN-EXPERIMENT",
                "experiment_version": "1.0.0",
            }
        )
        self.assertEqual(result["status"], "ERROR")
        self.assertEqual(result["workflow_scope_status"], "FAILED_CLOSED")
        self.assertEqual(
            set(result["stage_statuses"].values()),
            {"NOT_RUN"},
        )
        self.assertEqual(result["broker_transmission_status"], "NOT_SENT_TO_BROKER")
        self.assertEqual(result["real_order_status"], "NOT_CREATED")
        self.assertEqual(result["real_portfolio_mutation_status"], "NOT_PERFORMED")
        self.assertEqual(result["execution_status"], "NOT_AN_EXECUTION")

    def test_invalid_request_is_rejected_before_workflow(self):
        result = graph.invoke({"experiment_id": 7})
        self.assertEqual(result["validation_status"], "INVALID")
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["workflow_scope_status"], "NOT_ASSESSED")
        self.assertEqual(result["simulation_status"], "NOT_RUN")
        self.assertEqual(result["result"]["error_type"], "INVALID_WORKFLOW_REQUEST")

    def test_langgraph_config_exposes_visible_workflow(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )
        self.assertEqual(
            config["graphs"]["advisory_workflow"],
            "ai_option_runtime.visible_workflow_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
