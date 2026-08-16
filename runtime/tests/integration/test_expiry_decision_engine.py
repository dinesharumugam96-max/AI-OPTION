"""Governed weekly/monthly expiry decision-support tests."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from langchain_core.messages import HumanMessage

from ai_option_runtime.expiry_decision import (
    ExpiryDecisionError,
    ExpiryDecisionPolicyProvider,
    build_expiry_decision,
    build_expiry_decision_charts,
    default_expiry_policy_provider,
    rank_expiries,
)
from ai_option_runtime.expiry_decision_graph import audit_expiry_response
from ai_option_runtime.langgraph_app import graph
from ai_option_runtime.market_intelligence import analyze_snapshot, default_paper_provider
from ai_option_runtime.professional_analysis import (
    analyze_professional_context,
    default_analysis_provider,
)


class ExpiryDecisionEngineTests(unittest.TestCase):
    query = (
        "For NIFTY weekly versus monthly expiry, assess Call, Put, spread, "
        "neutral, Wait or No-Trade using paper data"
    )

    @classmethod
    def setUpClass(cls) -> None:
        cls.policy_dataset = default_expiry_policy_provider().load_policy()
        cls.market_analytics = analyze_snapshot(
            default_paper_provider().load_snapshot()
        )
        cls.synthesis = analyze_professional_context(
            default_analysis_provider().load_context(), cls.market_analytics
        )
        cls.references = {
            "CURRENT_QUOTES": "VERIFIED_PAPER",
            "GREEKS": "MISSING",
            "LIQUIDITY": "VERIFIED_PAPER",
            "EXPIRY_DATES": "VERIFIED_PAPER",
            "CONTRACT_SPECIFICATIONS": "MISSING",
            "MARGIN": "MISSING",
        }
        cls.decision = build_expiry_decision(
            cls.policy_dataset,
            cls.market_analytics,
            cls.synthesis,
            cls.references,
        )
        cls.charts = build_expiry_decision_charts(cls.decision)
        cls.chat = graph.invoke({"messages": [HumanMessage(content=cls.query)]})

    def test_policy_identity_and_non_execution_scope(self):
        manifest = self.policy_dataset.manifest
        self.assertEqual(manifest.manifest_id, "EXP-POL-001")
        self.assertEqual(manifest.policy_id, "NIFTY-PAPER-EXPIRY-DECISION-001")
        self.assertEqual(manifest.provider_id, "internal.expiry.policy")
        self.assertTrue(manifest.approved)
        self.assertTrue(manifest.paper_only)
        self.assertFalse(manifest.execution_capability)

    def test_policy_admits_exactly_six_assessment_labels(self):
        self.assertEqual(
            set(self.policy_dataset.policy.supported_assessments),
            {
                "CALL",
                "PUT",
                "DEFINED_RISK_SPREAD",
                "NEUTRAL_STRUCTURE",
                "WAIT",
                "NO_TRADE",
            },
        )
        self.assertAlmostEqual(
            sum(self.policy_dataset.policy.expiry_ranking_weights.values()),
            1.0,
            places=12,
        )
        self.assertAlmostEqual(
            sum(self.policy_dataset.policy.action_ranking_weights.values()),
            1.0,
            places=12,
        )

    def test_weekly_and_monthly_are_ranked_from_supplied_expiries(self):
        rankings = rank_expiries(
            self.market_analytics,
            self.synthesis,
            self.policy_dataset.policy,
        )
        self.assertEqual(
            {item["expiry_kind"] for item in rankings}, {"WEEKLY", "MONTHLY"}
        )
        self.assertEqual(rankings[0]["expiry_kind"], "MONTHLY")
        self.assertEqual(rankings[0]["days_to_expiry"], 12)
        self.assertEqual(rankings[1]["days_to_expiry"], 5)

    def test_expiry_robustness_is_bounded_and_deterministic(self):
        rankings = self.decision["expiry_rankings"]
        self.assertEqual(rankings[0]["expiry_robustness_score"], 0.7269)
        self.assertEqual(rankings[1]["expiry_robustness_score"], 0.402)
        for item in rankings:
            self.assertGreaterEqual(item["expiry_robustness_score"], 0)
            self.assertLessEqual(item["expiry_robustness_score"], 1)
            self.assertEqual(
                item["comparison_boundary"],
                "PAPER_REFERENCE_ONLY_NOT_EXECUTABLE",
            )

    def test_fixture_assessment_is_wait_and_selects_no_executable_expiry(self):
        self.assertEqual(self.decision["assessment"], "WAIT")
        self.assertIsNone(self.decision["selected_expiry"])
        self.assertEqual(
            self.decision["reevaluation_expiry_reference"]["expiry_kind"],
            "MONTHLY",
        )
        self.assertEqual(
            self.decision["assessment_scope"],
            "PAPER_DECISION_SUPPORT_NOT_FINANCIAL_ADVICE",
        )

    def test_wait_is_explained_by_blocked_decision_gates(self):
        gates = {item["gate"]: item["status"] for item in self.decision["decision_gates"]}
        self.assertEqual(gates["data_quality"], "PASS")
        self.assertEqual(gates["directional_strength"], "BLOCKED")
        self.assertEqual(gates["directional_confidence"], "BLOCKED")
        self.assertEqual(gates["event_risk"], "BLOCKED")
        self.assertEqual(gates["cross_domain_conflict"], "BLOCKED")
        self.assertEqual(gates["critical_references"], "BLOCKED")

    def test_reference_gaps_are_explicit_and_capital_preserving(self):
        self.assertEqual(
            self.decision["missing_or_stale_references"],
            ["CONTRACT_SPECIFICATIONS", "GREEKS", "MARGIN"],
        )
        self.assertFalse(self.decision["execution_boundary"]["executable"])
        self.assertEqual(
            self.decision["execution_boundary"]["broker_transmission_status"],
            "NOT_SENT_TO_BROKER",
        )

    def test_all_candidates_remain_visible_with_eligibility_and_blockers(self):
        candidates = self.decision["candidate_assessments"]
        self.assertEqual(len(candidates), 6)
        self.assertEqual(
            {item["assessment"] for item in candidates},
            {
                "CALL",
                "PUT",
                "DEFINED_RISK_SPREAD",
                "NEUTRAL_STRUCTURE",
                "WAIT",
                "NO_TRADE",
            },
        )
        eligible = [item["assessment"] for item in candidates if item["eligibility"] == "ELIGIBLE"]
        self.assertEqual(eligible, ["WAIT"])
        self.assertTrue(all(item["not_a_probability"] for item in candidates))

    def test_low_confidence_forces_no_trade(self):
        synthesis = deepcopy(self.synthesis)
        synthesis["confidence"]["score"] = 0.30
        decision = build_expiry_decision(
            self.policy_dataset, self.market_analytics, synthesis, self.references
        )
        self.assertEqual(decision["assessment"], "NO_TRADE")
        self.assertIsNone(decision["selected_expiry"])

    def test_strong_bullish_complete_evidence_can_select_call(self):
        synthesis = deepcopy(self.synthesis)
        synthesis["weighted_evidence_score"] = 50.0
        synthesis["aggregate_evidence"] = "BULLISH_EVIDENCE"
        synthesis["confidence"]["score"] = 0.80
        synthesis["event_risk"]["risk_level"] = "LOW"
        synthesis["conflicts"] = []
        references = {name: "VERIFIED_PAPER" for name in self.references}
        decision = build_expiry_decision(
            self.policy_dataset, self.market_analytics, synthesis, references
        )
        self.assertEqual(decision["assessment"], "CALL")
        self.assertEqual(decision["selected_expiry"]["expiry_kind"], "MONTHLY")

    def test_moderate_directional_evidence_prefers_defined_risk_spread(self):
        synthesis = deepcopy(self.synthesis)
        synthesis["weighted_evidence_score"] = 25.0
        synthesis["aggregate_evidence"] = "BULLISH_EVIDENCE"
        synthesis["confidence"]["score"] = 0.80
        synthesis["event_risk"]["risk_level"] = "LOW"
        synthesis["conflicts"] = []
        references = {name: "VERIFIED_PAPER" for name in self.references}
        decision = build_expiry_decision(
            self.policy_dataset, self.market_analytics, synthesis, references
        )
        self.assertEqual(decision["assessment"], "DEFINED_RISK_SPREAD")

    def test_complete_mixed_evidence_can_select_neutral_structure(self):
        synthesis = deepcopy(self.synthesis)
        synthesis["confidence"]["score"] = 0.80
        synthesis["event_risk"]["risk_level"] = "LOW"
        synthesis["conflicts"] = []
        references = {name: "VERIFIED_PAPER" for name in self.references}
        decision = build_expiry_decision(
            self.policy_dataset, self.market_analytics, synthesis, references
        )
        self.assertEqual(decision["assessment"], "NEUTRAL_STRUCTURE")

    def test_incomplete_reference_register_fails_closed(self):
        references = deepcopy(self.references)
        references.pop("MARGIN")
        with self.assertRaises(ExpiryDecisionError) as raised:
            build_expiry_decision(
                self.policy_dataset,
                self.market_analytics,
                self.synthesis,
                references,
            )
        self.assertEqual(raised.exception.code, "REFERENCE_REGISTER_INCOMPLETE")

    def test_stale_professional_synthesis_fails_closed(self):
        synthesis = deepcopy(self.synthesis)
        synthesis["data_quality"]["freshness"] = "FAILED"
        with self.assertRaises(ExpiryDecisionError) as raised:
            build_expiry_decision(
                self.policy_dataset,
                self.market_analytics,
                synthesis,
                self.references,
            )
        self.assertEqual(raised.exception.code, "DECISION_DATA_STALE")

    def test_tampered_policy_hash_fails_closed(self):
        source = Path(
            "runtime/configuration/decision_policies/expiry_decision_policy_v1.json"
        )
        raw = json.loads(source.read_text(encoding="utf-8"))
        raw["policy"]["directional_confidence_min"] = 0.70
        with TemporaryDirectory() as directory:
            target = Path(directory) / "tampered-policy.json"
            target.write_text(json.dumps(raw), encoding="utf-8")
            with self.assertRaises(ExpiryDecisionError) as raised:
                ExpiryDecisionPolicyProvider(target).load_policy()
        self.assertEqual(raised.exception.code, "EXPIRY_POLICY_HASH_MISMATCH")

    def test_decision_charts_are_render_ready_and_accessible(self):
        self.assertEqual(
            self.charts["chart_bundle_contract"],
            "GOVERNED_EXPIRY_DECISION_CHART_BUNDLE_V1",
        )
        self.assertEqual(self.charts["chart_count"], 3)
        self.assertEqual(self.charts["visible_markdown_chart_count"], 2)
        for chart in self.charts["charts"]:
            self.assertTrue(chart["axes"])
            self.assertTrue(chart["series"])
            self.assertTrue(chart["data"])
            self.assertTrue(chart["accessibility_summary"])
        for visual in self.charts["markdown_visualizations"]:
            self.assertIn("xychart-beta", visual["mermaid"])

    def test_chat_routes_to_expiry_decision_not_simulation(self):
        self.assertEqual(self.chat["chat_intent"], "EXPIRY_DECISION")
        self.assertEqual(self.chat["chat_task_status"], "BUILT_EXPIRY_DECISION")
        self.assertEqual(
            self.chat["response_scope_status"],
            "PAPER_EXPIRY_DECISION_SUPPORT_ONLY",
        )
        self.assertEqual(self.chat["simulation_result"]["status"], "NOT_RUN")
        self.assertEqual(self.chat["status"], "COMPLETE")
        self.assertEqual(self.chat["chat_audit_status"], "PASS")
        self.assertEqual(self.chat["trace_summary"]["workflow_kind"], "EXPIRY_DECISION")

    def test_response_is_chief_owned_strategy_ranked_and_risk_validated(self):
        response = self.chat["chat_result"]
        self.assertEqual(
            response["response_contract"], "GOVERNED_EXPIRY_DECISION_RESPONSE_V1"
        )
        self.assertEqual(response["orchestration"]["owner"], "AGT-CHIEF-001")
        self.assertEqual(
            response["orchestration"]["specialists"],
            ["AGT-MKT-001", "AGT-VOL-001", "AGT-STR-001", "AGT-RSK-001"],
        )
        strategy = response["specialist_validations"]["strategy"]
        risk = response["specialist_validations"]["risk"]
        self.assertEqual(strategy["data"]["ranking"][0]["strategy_id"], "WAIT")
        self.assertEqual(risk["data"]["risk_decision"], "PASS_WITH_WARNINGS")
        self.assertTrue(strategy["no_execution"])
        self.assertTrue(risk["no_execution"])

    def test_response_contains_every_expiry_safety_marker(self):
        for marker in (
            "PAPER_EXPIRY_DECISION_SUPPORT_ONLY",
            "NOT_CURRENT_MARKET_DATA",
            "PAPER_ASSESSMENT_NOT_FINANCIAL_ADVICE",
            "NO_EXECUTABLE_EXPIRY_SELECTED",
            "NOT_SENT_TO_BROKER",
            "NOT_EXECUTABLE",
            "NOT_AN_EXECUTION",
            "NO_REAL_MUTATION_PERFORMED",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.chat["user_response"])

    def test_response_tampering_fails_audit(self):
        state = deepcopy(self.chat)
        state["result"]["expiry_decision"]["assessment"] = "CALL"
        audit = audit_expiry_response(state)
        self.assertEqual(audit["response_audit_status"], "FAILED")
        self.assertIn("assessment", audit["expiry_decision_error"]["message"])

    def test_safety_marker_tampering_fails_audit(self):
        state = deepcopy(self.chat)
        state["user_response"] = state["user_response"].replace(
            "NO_EXECUTABLE_EXPIRY_SELECTED", ""
        )
        audit = audit_expiry_response(state)
        self.assertEqual(audit["response_audit_status"], "FAILED")
        self.assertIn(
            "user_response.NO_EXECUTABLE_EXPIRY_SELECTED",
            audit["expiry_decision_error"]["message"],
        )


if __name__ == "__main__":
    unittest.main()
