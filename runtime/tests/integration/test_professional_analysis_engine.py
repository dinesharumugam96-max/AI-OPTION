"""Professional multi-source paper analysis, governance, and chat-routing tests."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from langchain_core.messages import HumanMessage
from pydantic import ValidationError

from ai_option_runtime.langgraph_app import graph
from ai_option_runtime.market_intelligence import analyze_snapshot, default_paper_provider
from ai_option_runtime.professional_analysis import (
    PaperAnalysisContextProvider,
    ProfessionalAnalysisContext,
    ProfessionalAnalysisError,
    analyze_professional_context,
    build_professional_analysis_charts,
    default_analysis_provider,
)
from ai_option_runtime.professional_analysis_graph import (
    audit_professional_response,
)


class ProfessionalAnalysisEngineTests(unittest.TestCase):
    query = (
        "Analyze NIFTY using technicals, option chain, volatility, sentiment, "
        "fundamentals and events using paper data"
    )

    @classmethod
    def setUpClass(cls) -> None:
        cls.market_dataset = default_paper_provider().load_snapshot()
        cls.analysis_dataset = default_analysis_provider().load_context()
        cls.market_analytics = analyze_snapshot(cls.market_dataset)
        cls.synthesis = analyze_professional_context(
            cls.analysis_dataset, cls.market_analytics
        )
        cls.charts = build_professional_analysis_charts(
            cls.analysis_dataset, cls.synthesis
        )
        cls.chat = graph.invoke(
            {"messages": [HumanMessage(content=cls.query)]}
        )

    def test_dataset_identity_and_non_execution_scope(self):
        manifest = self.analysis_dataset.manifest
        self.assertEqual(manifest.manifest_id, "ANL-PAPER-001")
        self.assertEqual(
            manifest.dataset_id, "NIFTY-MULTI-SOURCE-PAPER-001"
        )
        self.assertEqual(manifest.provider_id, "paper.analysis.fixture")
        self.assertEqual(
            manifest.data_status, "ILLUSTRATIVE_SYNTHETIC_PAPER_DATA"
        )
        self.assertTrue(manifest.approved)
        self.assertFalse(manifest.network_access)
        self.assertFalse(manifest.broker_capability)
        self.assertFalse(manifest.execution_capability)

    def test_source_clocks_are_aligned_fresh_and_no_lookahead(self):
        context = self.analysis_dataset.context
        self.assertEqual(context.as_of, self.market_dataset.snapshot.as_of)
        for panel in (
            context.volatility,
            context.sentiment,
            context.fundamentals,
            context.events,
        ):
            with self.subTest(source=panel.source_id):
                self.assertLessEqual(panel.observed_at, context.as_of)
                self.assertLessEqual(panel.available_at, context.as_of)
                self.assertLessEqual(
                    (context.as_of - panel.available_at).total_seconds(),
                    panel.max_age_hours * 3600,
                )
        self.assertTrue(
            all(record.known_at <= context.as_of for record in context.events.records)
        )

    def test_all_professional_domains_are_synthesized_and_bounded(self):
        self.assertEqual(
            set(self.synthesis["domain_scores"]),
            {
                "technical",
                "options",
                "volatility",
                "sentiment",
                "fundamentals",
                "events",
            },
        )
        for score in self.synthesis["domain_scores"].values():
            self.assertGreaterEqual(score, -100)
            self.assertLessEqual(score, 100)

    def test_weighted_synthesis_is_deterministic_and_not_a_probability(self):
        self.assertEqual(self.synthesis["weighted_evidence_score"], 5.05)
        self.assertEqual(self.synthesis["aggregate_evidence"], "MIXED_EVIDENCE")
        self.assertEqual(
            self.synthesis["confidence"]["calibration_status"],
            "HEURISTIC_NOT_PROBABILITY",
        )
        self.assertAlmostEqual(
            sum(self.synthesis["directional_weights"].values()),
            1.0,
            places=12,
        )

    def test_conflict_and_event_risk_reduce_confidence(self):
        confidence = self.synthesis["confidence"]
        self.assertEqual(confidence["score"], 0.55)
        self.assertEqual(confidence["label"], "MODERATE")
        self.assertEqual(
            {item["reason"] for item in confidence["deductions"]},
            {
                "cross_domain_conflict",
                "known_high_impact_event",
                "weak_aggregate_direction",
            },
        )
        self.assertEqual(self.synthesis["event_risk"]["risk_level"], "HIGH")
        self.assertEqual(
            self.synthesis["event_risk"]["directional_use"],
            "CONFIDENCE_PENALTY_ONLY",
        )

    def test_contrary_evidence_unknowns_and_conflicts_are_explicit(self):
        self.assertTrue(self.synthesis["evidence_for"])
        self.assertTrue(self.synthesis["evidence_against"])
        self.assertTrue(self.synthesis["contrary_evidence_register"])
        self.assertTrue(self.synthesis["conflicts"])
        self.assertGreaterEqual(len(self.synthesis["unknowns"]), 4)
        self.assertEqual(
            self.synthesis["decision_status"], "NO_TRADE_OR_EXPIRY_DECISION"
        )

    def test_weekly_and_monthly_evidence_is_descriptive_only(self):
        evidence = self.synthesis["expiry_evidence"]
        self.assertEqual(
            {item["expiry_kind"] for item in evidence}, {"WEEKLY", "MONTHLY"}
        )
        self.assertTrue(
            all(
                item["comparison_status"]
                == "DESCRIPTIVE_ONLY_NO_EXPIRY_SELECTION"
                for item in evidence
            )
        )

    def test_freshness_register_covers_every_supplied_source(self):
        register = self.synthesis["source_freshness_register"]
        self.assertEqual(len(register), 5)
        self.assertTrue(
            all(item["freshness_status"] == "PASS" for item in register)
        )
        self.assertEqual(self.synthesis["data_quality"]["source_count"], 5)

    def test_professional_charts_are_render_ready_and_accessible(self):
        self.assertEqual(
            self.charts["chart_bundle_contract"],
            "GOVERNED_PROFESSIONAL_ANALYSIS_CHART_BUNDLE_V1",
        )
        self.assertEqual(self.charts["render_status"], "RENDER_READY")
        self.assertEqual(self.charts["chart_count"], 4)
        self.assertEqual(self.charts["visible_markdown_chart_count"], 2)
        for chart in self.charts["charts"]:
            with self.subTest(chart=chart["chart_id"]):
                self.assertTrue(chart["axes"])
                self.assertTrue(chart["series"])
                self.assertTrue(chart["data"])
                self.assertTrue(chart["accessibility_summary"])
        for visual in self.charts["markdown_visualizations"]:
            self.assertIn("xychart-beta", visual["mermaid"])

    def test_chat_routes_to_professional_analysis_not_simulation(self):
        self.assertEqual(self.chat["chat_intent"], "PROFESSIONAL_ANALYSIS")
        self.assertEqual(
            self.chat["chat_task_status"], "BUILT_PROFESSIONAL_ANALYSIS"
        )
        self.assertEqual(
            self.chat["response_scope_status"],
            "PAPER_MULTI_SOURCE_ANALYSIS_ONLY",
        )
        self.assertEqual(self.chat["simulation_result"]["status"], "NOT_RUN")
        self.assertEqual(self.chat["status"], "COMPLETE")
        self.assertEqual(self.chat["chat_audit_status"], "PASS")
        self.assertEqual(
            self.chat["trace_summary"]["workflow_kind"],
            "PROFESSIONAL_ANALYSIS",
        )

    def test_chat_response_is_chief_owned_and_specialist_grounded(self):
        response = self.chat["chat_result"]
        self.assertEqual(
            response["response_contract"],
            "GOVERNED_PROFESSIONAL_ANALYSIS_RESPONSE_V1",
        )
        self.assertEqual(response["orchestration"]["owner"], "AGT-CHIEF-001")
        self.assertEqual(
            response["orchestration"]["specialists"],
            ["AGT-MKT-001", "AGT-VOL-001"],
        )
        for result in response["specialist_observations"].values():
            self.assertEqual(result["status"], "COMPLETE")
            self.assertTrue(result["evidence"])
            self.assertTrue(result["no_execution"])

    def test_response_contains_every_professional_safety_marker(self):
        for marker in (
            "PAPER_MULTI_SOURCE_ANALYSIS_ONLY",
            "NOT_CURRENT_MARKET_DATA",
            "NO_TRADE_OR_EXPIRY_DECISION",
            "NOT_SENT_TO_BROKER",
            "NOT_EXECUTABLE",
            "NOT_AN_EXECUTION",
            "NO_REAL_MUTATION_PERFORMED",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.chat["user_response"])

    def test_tampered_analysis_dataset_hash_fails_closed(self):
        source = Path(
            "runtime/configuration/datasets/professional_analysis_paper_v1.json"
        )
        raw = json.loads(source.read_text(encoding="utf-8"))
        raw["context"]["sentiment"]["advance_decline_ratio"] = 9.0
        with TemporaryDirectory() as directory:
            target = Path(directory) / "tampered.json"
            target.write_text(json.dumps(raw), encoding="utf-8")
            with self.assertRaises(ProfessionalAnalysisError) as raised:
                PaperAnalysisContextProvider(target).load_context()
        self.assertEqual(
            raised.exception.code, "ANALYSIS_DATASET_HASH_MISMATCH"
        )

    def test_missing_source_and_lookahead_fail_contract_validation(self):
        raw = self.analysis_dataset.context.model_dump(mode="json")
        missing = deepcopy(raw)
        missing.pop("sentiment")
        with self.assertRaises(ValidationError):
            ProfessionalAnalysisContext.model_validate(missing)
        lookahead = deepcopy(raw)
        lookahead["volatility"]["available_at"] = "2026-02-13T10:00:00Z"
        lookahead["volatility"]["observed_at"] = "2026-02-13T09:00:00Z"
        with self.assertRaises(ValidationError):
            ProfessionalAnalysisContext.model_validate(lookahead)

    def test_response_contract_tampering_fails_audit(self):
        state = deepcopy(self.chat)
        state["result"]["multi_source_synthesis"]["domain_scores"].pop(
            "events"
        )
        audit = audit_professional_response(state)
        self.assertEqual(audit["response_audit_status"], "FAILED")
        self.assertIn(
            "domain_scores", audit["professional_analysis_error"]["message"]
        )

    def test_safety_marker_tampering_fails_audit(self):
        state = deepcopy(self.chat)
        state["user_response"] = state["user_response"].replace(
            "NO_TRADE_OR_EXPIRY_DECISION", ""
        )
        audit = audit_professional_response(state)
        self.assertEqual(audit["response_audit_status"], "FAILED")
        self.assertIn(
            "user_response.NO_TRADE_OR_EXPIRY_DECISION",
            audit["professional_analysis_error"]["message"],
        )


if __name__ == "__main__":
    unittest.main()
