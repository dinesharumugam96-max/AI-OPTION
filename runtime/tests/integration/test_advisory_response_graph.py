"""End-to-end contract tests for the governed advisory response graph."""

from __future__ import annotations

import json
from pathlib import Path
import unittest

from ai_option_runtime.advisory_response_graph import (
    MANDATORY_LIMITATIONS,
    graph,
)

from .test_chief_advisory_workflow import chief_task


class AdvisoryResponseGraphTests(unittest.TestCase):
    """Verify deterministic user-facing synthesis and retained safety evidence."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = graph.invoke({"task": chief_task("response-complete")})
        cls.payload = cls.result["result"]

    def test_graph_exposes_response_generation_topology(self):
        nodes = set(graph.get_graph().nodes)
        expected = {
            "chief_advisory_workflow",
            "validate_response_source",
            "generate_governed_response",
            "audit_governed_response",
            "format_response",
        }
        self.assertTrue(expected.issubset(nodes))

    def test_response_is_complete_and_audited(self):
        result = self.result
        self.assertEqual(result["source_validation_status"], "PASS")
        self.assertEqual(result["response_generation_status"], "GENERATED")
        self.assertEqual(result["response_audit_status"], "PASS")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["response_status"], "COMPLETE")
        self.assertEqual(
            result["response_scope_status"],
            "SIMULATION_EDUCATION_ONLY",
        )

    def test_response_contract_and_objective_are_explicit(self):
        self.assertEqual(
            self.payload["response_contract"],
            "GOVERNED_ADVISORY_RESPONSE_V1",
        )
        self.assertEqual(
            self.payload["response_scope"],
            "SIMULATION_EDUCATION_ONLY",
        )
        self.assertEqual(
            self.payload["objective"],
            "Run the governed deterministic advisory simulation",
        )

    def test_market_volatility_and_greeks_are_summarized(self):
        self.assertEqual(
            self.payload["market_summary"]["market_data_status"],
            "CURRENT",
        )
        self.assertEqual(self.payload["market_summary"]["observation_count"], 1)
        self.assertEqual(
            self.payload["volatility_summary"]["calculation_status"],
            "SUCCESS",
        )
        self.assertGreater(
            self.payload["volatility_summary"]["record_count"],
            0,
        )
        self.assertEqual(
            self.payload["greeks_summary"]["calculation_status"],
            "SUCCESS",
        )
        self.assertIn(
            "delta",
            self.payload["greeks_summary"]["aggregate_position_greeks"],
        )

    def test_strategy_and_risk_remain_advisory(self):
        strategy = self.payload["strategy_assessment"]
        risk = self.payload["risk_assessment"]
        self.assertEqual(strategy["strategy_status"], "ADVISORY_COMPARISON")
        self.assertEqual(
            strategy["top_candidate"]["strategy_id"],
            "defined-risk-call",
        )
        self.assertEqual(risk["risk_decision"], "PASS")
        self.assertEqual(risk["override_status"], "NO_OVERRIDE_PERFORMED")

    def test_trade_plan_is_documentation_only(self):
        plan = self.payload["trade_plan_documentation"]
        self.assertEqual(plan["plan_status"], "COMPLETE")
        self.assertEqual(plan["transmission_status"], "NOT_TRANSMITTED")
        self.assertFalse(plan["executable"])
        self.assertIsNone(plan["broker_route"])
        self.assertEqual(plan["execution_status"], "NOT_EXECUTABLE")
        self.assertTrue(plan["human_approval_required"])

    def test_portfolio_assessment_cannot_reserve_or_mutate(self):
        portfolio = self.payload["portfolio_assessment"]
        self.assertEqual(portfolio["compatibility_decision"], "COMPATIBLE")
        self.assertEqual(
            portfolio["capital_reservation_status"],
            "NOT_PERFORMED",
        )
        self.assertEqual(
            portfolio["portfolio_mutation_status"],
            "NOT_PERFORMED",
        )

    def test_evidence_register_is_fresh_and_deduplicated(self):
        evidence = self.payload["evidence_register"]
        evidence_ids = [item["evidence_id"] for item in evidence]
        self.assertEqual(self.payload["evidence_count"], len(evidence))
        self.assertEqual(len(evidence_ids), len(set(evidence_ids)))
        self.assertTrue(all(item["fresh"] for item in evidence))
        self.assertTrue(all(item["source_id"] for item in evidence))

    def test_mandatory_limitations_are_preserved(self):
        limitations = self.payload["limitations"]
        for limitation in MANDATORY_LIMITATIONS:
            with self.subTest(limitation=limitation):
                self.assertIn(limitation, limitations)

    def test_simulation_replay_evidence_is_exposed(self):
        evidence = self.payload["simulation_evidence"]
        self.assertEqual(evidence["experiment_id"], "P7-EXP-001")
        self.assertEqual(evidence["simulation_status"], "SIMULATED_ONLY")
        self.assertEqual(len(evidence["dataset_hash"]), 64)
        self.assertEqual(len(evidence["replay_hash"]), 64)
        self.assertEqual(len(evidence["ledger_hash"]), 64)

    def test_user_response_is_clear_and_safety_marked(self):
        text = self.result["user_response"]
        self.assertEqual(text, self.payload["text"])
        self.assertIn("Governed advisory simulation: COMPLETE", text)
        self.assertIn("Strategy: ADVISORY_COMPARISON", text)
        self.assertIn("Trade plan: COMPLETE; documentation only", text)
        self.assertIn("Safety: SIMULATED_ONLY", text)
        self.assertIn("NOT_SENT_TO_BROKER", text)
        self.assertIn("NOT_AN_EXECUTION", text)

    def test_final_output_preserves_no_execution_and_no_mutation(self):
        result = self.result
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
        self.assertEqual(
            result["real_portfolio_mutation_status"],
            "NOT_PERFORMED",
        )

    def test_repeated_response_is_deterministic(self):
        repeated = graph.invoke({"task": chief_task("response-repeated")})
        self.assertEqual(self.result["user_response"], repeated["user_response"])
        self.assertEqual(
            self.payload["simulation_evidence"],
            repeated["result"]["simulation_evidence"],
        )
        self.assertEqual(
            self.payload["evidence_register"],
            repeated["result"]["evidence_register"],
        )

    def test_langgraph_config_exposes_advisory_response(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )
        self.assertEqual(
            config["graphs"]["advisory_response"],
            "ai_option_runtime.advisory_response_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
