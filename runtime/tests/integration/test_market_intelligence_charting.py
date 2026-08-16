"""Governed paper market data, analytics, charts, and chat routing tests."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from langchain_core.messages import HumanMessage
from pydantic import ValidationError

from ai_option_runtime.langgraph_app import graph
from ai_option_runtime.market_chart_graph import audit_market_chart_response
from ai_option_runtime.market_intelligence import (
    MarketBar,
    MarketDataError,
    OptionChainRow,
    PaperFileMarketDataProvider,
    PaperMarketSnapshot,
    analyze_snapshot,
    build_market_chart_bundle,
    default_paper_provider,
)


class MarketIntelligenceChartingTests(unittest.TestCase):
    query = "Show NIFTY technical and option-chain charts using paper data"

    @classmethod
    def setUpClass(cls) -> None:
        cls.dataset = default_paper_provider().load_snapshot()
        cls.analytics = analyze_snapshot(cls.dataset)
        cls.bundle = build_market_chart_bundle(cls.dataset)
        cls.chat = graph.invoke(
            {"messages": [HumanMessage(content=cls.query)]}
        )

    def test_paper_dataset_identity_and_scope(self):
        manifest = self.dataset.manifest
        self.assertEqual(manifest.manifest_id, "MKT-PAPER-001")
        self.assertEqual(manifest.dataset_id, "NIFTY-PAPER-DAILY-001")
        self.assertEqual(manifest.provider_id, "paper.nse.fixture")
        self.assertEqual(
            manifest.data_status,
            "ILLUSTRATIVE_SYNTHETIC_PAPER_DATA",
        )
        self.assertFalse(manifest.network_access)
        self.assertFalse(manifest.broker_capability)
        self.assertFalse(manifest.execution_capability)

    def test_snapshot_has_price_and_both_expiry_classes(self):
        snapshot = self.dataset.snapshot
        self.assertEqual(snapshot.underlying, "NIFTY 50")
        self.assertEqual(len(snapshot.bars), 30)
        self.assertEqual(
            {chain.expiry_kind for chain in snapshot.option_chains},
            {"WEEKLY", "MONTHLY"},
        )
        self.assertTrue(
            all(chain.expiry_date >= snapshot.as_of.date() for chain in snapshot.option_chains)
        )

    def test_descriptive_technical_indicators_are_deterministic(self):
        result = self.analytics
        self.assertEqual(
            result["analysis_status"],
            "COMPLETE_DESCRIPTIVE_PAPER_ANALYSIS",
        )
        self.assertEqual(
            result["decision_status"],
            "NO_DIRECTIONAL_TRADE_DECISION",
        )
        self.assertEqual(result["latest_close"], 24605.0)
        self.assertAlmostEqual(result["ema_9"], 24615.2952, places=4)
        self.assertAlmostEqual(result["sma_20"], 24565.5, places=4)
        self.assertAlmostEqual(result["rsi_14"], 60.06, places=2)
        self.assertAlmostEqual(result["atr_14"], 99.5714, places=4)
        self.assertEqual(result["trend_evidence"], "MIXED_OR_RANGE_EVIDENCE")

    def test_weekly_and_monthly_positioning_is_computed(self):
        expiries = {
            item["expiry_kind"]: item
            for item in self.analytics["expiry_positioning"]
        }
        self.assertAlmostEqual(expiries["WEEKLY"]["pcr_oi"], 0.93, places=4)
        self.assertAlmostEqual(expiries["MONTHLY"]["pcr_oi"], 0.9291, places=4)
        for item in expiries.values():
            self.assertEqual(item["call_oi_wall"], 24800.0)
            self.assertEqual(item["put_oi_wall"], 24400.0)
            self.assertEqual(item["max_pain"]["strike"], 24600.0)
            self.assertGreater(item["total_option_volume"], 0)
            self.assertIn("descriptive", item["interpretation_boundary"])

    def test_chart_bundle_is_render_ready_and_accessible(self):
        self.assertEqual(
            self.bundle["chart_bundle_contract"],
            "GOVERNED_MARKET_CHART_BUNDLE_V1",
        )
        self.assertEqual(self.bundle["render_status"], "RENDER_READY")
        self.assertEqual(self.bundle["chart_count"], 9)
        self.assertEqual(self.bundle["visible_markdown_chart_count"], 3)
        for item in self.bundle["markdown_visualizations"]:
            self.assertIn("xychart-beta", item["mermaid"])
        chart_types = {chart["chart_type"] for chart in self.bundle["charts"]}
        self.assertIn("CANDLESTICK_WITH_OVERLAYS", chart_types)
        self.assertIn("GROUPED_COLUMN", chart_types)
        self.assertIn("DIVERGING_COLUMN", chart_types)
        self.assertIn("MULTI_LINE", chart_types)
        for chart in self.bundle["charts"]:
            with self.subTest(chart=chart["chart_id"]):
                self.assertTrue(chart["axes"])
                self.assertTrue(chart["series"])
                self.assertTrue(chart["data"])
                self.assertTrue(chart["accessibility_summary"])

    def test_chat_routes_to_market_charting_not_simulation(self):
        result = self.chat
        self.assertEqual(result["chat_intent"], "MARKET_CHART_ANALYSIS")
        self.assertEqual(result["chat_task_status"], "BUILT_MARKET_CHART")
        self.assertEqual(result["response_scope_status"], "PAPER_MARKET_ANALYSIS_ONLY")
        self.assertEqual(result["simulation_result"]["status"], "NOT_RUN")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["chat_audit_status"], "PASS")
        self.assertEqual(result["trace_summary"]["workflow_kind"], "MARKET_CHARTING")

    def test_chat_response_is_chief_owned_and_market_agent_grounded(self):
        response = self.chat["chat_result"]
        self.assertEqual(
            response["response_contract"],
            "GOVERNED_MARKET_CHART_RESPONSE_V1",
        )
        self.assertEqual(response["orchestration"]["owner"], "AGT-CHIEF-001")
        self.assertEqual(response["orchestration"]["specialists"], ["AGT-MKT-001"])
        market = response["market_observation"]
        self.assertEqual(market["status"], "COMPLETE")
        self.assertEqual(
            market["data"]["market_data_status"],
            "PAPER_SNAPSHOT_CURRENT",
        )
        self.assertEqual(market["data"]["data_mode"], "PAPER_SNAPSHOT")
        self.assertTrue(market["evidence"])
        self.assertTrue(market["no_execution"])

    def test_market_chart_response_has_every_safety_marker(self):
        for marker in (
            "PAPER_DATA_ONLY",
            "NOT_CURRENT_MARKET_DATA",
            "NO_DIRECTIONAL_TRADE_DECISION",
            "NOT_SENT_TO_BROKER",
            "NOT_EXECUTABLE",
            "NOT_AN_EXECUTION",
            "NO_REAL_MUTATION_PERFORMED",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.chat["user_response"])

    def test_tampered_dataset_hash_fails_closed(self):
        source = Path(
            "runtime/configuration/datasets/market_intelligence_paper_v1.json"
        )
        raw = json.loads(source.read_text(encoding="utf-8"))
        raw["snapshot"]["spot"] = 99999.0
        with TemporaryDirectory() as directory:
            target = Path(directory) / "tampered.json"
            target.write_text(json.dumps(raw), encoding="utf-8")
            with self.assertRaises(MarketDataError) as raised:
                PaperFileMarketDataProvider(target).load_snapshot()
        self.assertEqual(raised.exception.code, "PAPER_DATASET_HASH_MISMATCH")

    def test_invalid_bar_and_crossed_quote_are_rejected(self):
        with self.assertRaises(ValidationError):
            MarketBar.model_validate(
                {
                    "timestamp": "2026-01-02T10:00:00Z",
                    "open": 100,
                    "high": 99,
                    "low": 98,
                    "close": 101,
                    "volume": 1,
                }
            )
        with self.assertRaises(ValidationError):
            OptionChainRow.model_validate(
                {
                    "strike": 100,
                    "call_oi": 1,
                    "put_oi": 1,
                    "call_oi_change": 0,
                    "put_oi_change": 0,
                    "call_volume": 1,
                    "put_volume": 1,
                    "call_iv": 10,
                    "put_iv": 10,
                    "call_bid": 12,
                    "call_ask": 11,
                    "put_bid": 5,
                    "put_ask": 6,
                }
            )

    def test_lookahead_bar_is_rejected(self):
        raw = self.dataset.snapshot.model_dump(mode="json")
        raw["bars"][-1]["timestamp"] = "2026-02-13T10:00:00Z"
        with self.assertRaises(ValidationError):
            PaperMarketSnapshot.model_validate(raw)

    def test_chart_contract_tampering_fails_audit(self):
        state = deepcopy(self.chat)
        state["result"]["chart_bundle"]["charts"][0]["axes"] = {}
        audit = audit_market_chart_response(state)
        self.assertEqual(audit["response_audit_status"], "FAILED")
        self.assertIn(
            "chart.price-structure",
            audit["market_chart_error"]["message"],
        )

    def test_safety_marker_tampering_fails_audit(self):
        state = deepcopy(self.chat)
        state["user_response"] = state["user_response"].replace(
            "NO_DIRECTIONAL_TRADE_DECISION", ""
        )
        audit = audit_market_chart_response(state)
        self.assertEqual(audit["response_audit_status"], "FAILED")
        self.assertIn(
            "user_response.NO_DIRECTIONAL_TRADE_DECISION",
            audit["market_chart_error"]["message"],
        )


if __name__ == "__main__":
    unittest.main()
