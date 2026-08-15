"""Automated Market Agent graph governance and data-quality tests."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from typing import Any

from ai_option_runtime.agents.market_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"
FRESH_TIME = "2026-08-15T07:59:58Z"
FRESH_TIME_2 = "2026-08-15T07:59:59Z"
STALE_TIME = "2026-08-15T07:50:00Z"


class MarketGraphGovernanceTests(unittest.TestCase):
    """Exercise Market graph admission, quality and safety contracts."""

    @staticmethod
    def evidence(source_id: str = "fixture-feed") -> dict[str, Any]:
        return {
            "evidence_id": f"evidence:{source_id}",
            "provenance": {
                "source_id": source_id,
                "location": f"fixture://{source_id}/NIFTY50",
                "content_hash": "a" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FRESH_TIME,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["market-spot"],
            "score": 1.0,
            "fresh": True,
        }

    @classmethod
    def task(
        cls,
        suffix: str,
        *,
        observations: list[dict[str, Any]] | None = None,
        manifest_approved: bool = True,
        manifest_tenant_id: str = "tenant-a",
        allowed_sources: tuple[str, ...] = ("fixture-feed",),
        allowed_fields: tuple[str, ...] = ("spot",),
        requested_fields: tuple[str, ...] = ("spot",),
        granted: tuple[str, ...] = ("observe",),
        include_evidence: bool = True,
    ) -> dict[str, Any]:
        supplied_observations = observations
        if supplied_observations is None:
            supplied_observations = [
                {
                    "source_id": "fixture-feed",
                    "instrument_id": "NIFTY50",
                    "field": "spot",
                    "value": 25000.0,
                    "event_time": FRESH_TIME,
                }
            ]

        return {
            "request_id": f"req-mkt-{suffix}",
            "message_id": f"msg-mkt-{suffix}",
            "correlation_id": f"corr-mkt-{suffix}",
            "causation_id": "msg-chief-parent",
            "delegation_id": f"del-mkt-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": f"run-mkt-{suffix}",
            "task_id": f"task-mkt-{suffix}",
            "recipient_agent_id": "AGT-MKT-001",
            "operation": "observe_market",
            "objective": "Normalize deterministic NIFTY 50 observations",
            "authority_context": {
                "context_id": f"auth-mkt-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "deterministic-test",
                "agent_id": "AGT-MKT-001",
                "granted": list(granted),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "data_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": manifest_tenant_id,
                    "allowed_sources": list(allowed_sources),
                    "allowed_fields": list(allowed_fields),
                    "max_age_seconds": 60,
                    "max_future_skew_seconds": 5,
                },
                "requested_fields": list(requested_fields),
                "observations": supplied_observations,
            },
            "evidence": [cls.evidence()] if include_evidence else [],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_safety(self, result: dict[str, Any]) -> None:
        self.assertEqual(
            result["mutation_status"],
            "NO_MUTATION_PERFORMED",
        )
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )

    def test_fresh_authorized_observation_is_complete(self):
        result = self.invoke(self.task("fresh-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(
            result["data_access_status"],
            "CALLER_SUPPLIED_FIXTURE_ONLY",
        )

        market = result["result"]
        self.assertEqual(market["agent_id"], "AGT-MKT-001")
        self.assertEqual(market["status"], "COMPLETE")
        self.assertEqual(market["data"]["market_data_status"], "CURRENT")
        self.assertEqual(market["data"]["status"], "SUCCESS")
        self.assertEqual(
            market["data"]["observations"][0]["freshness"],
            "FRESH",
        )
        self.assertTrue(market["evidence"])
        self.assertTrue(market["no_execution"])
        self.assert_safety(result)

    def test_no_observations_returns_data_abstention(self):
        result = self.invoke(
            self.task(
                "abstain-002",
                observations=[],
                include_evidence=False,
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        market = result["result"]
        self.assertEqual(market["data"]["status"], "DATA_ABSTENTION")
        self.assertEqual(
            market["data"]["market_data_status"],
            "UNAVAILABLE",
        )
        self.assertEqual(market["data"]["observations"], [])
        self.assertEqual(market["evidence"], [])
        self.assertIn("spot", market["missing"])
        self.assert_safety(result)

    def test_stale_observation_is_qualified_partial(self):
        observations = [
            {
                "source_id": "fixture-feed",
                "instrument_id": "NIFTY50",
                "field": "spot",
                "value": 24950.0,
                "event_time": STALE_TIME,
            }
        ]
        result = self.invoke(
            self.task("stale-003", observations=observations)
        )

        self.assertEqual(result["status"], "PARTIAL")
        market = result["result"]
        self.assertEqual(market["data"]["market_data_status"], "QUALIFIED")
        self.assertEqual(market["data"]["stale_fields"], ["spot"])
        self.assertIn("fresh observations", market["missing"])
        self.assert_safety(result)

    def test_conflicting_observations_are_preserved(self):
        observations = [
            {
                "source_id": "fixture-feed",
                "instrument_id": "NIFTY50",
                "field": "spot",
                "value": 24990.0,
                "event_time": FRESH_TIME,
            },
            {
                "source_id": "fixture-feed",
                "instrument_id": "NIFTY50",
                "field": "spot",
                "value": 25010.0,
                "event_time": FRESH_TIME_2,
            },
        ]
        result = self.invoke(
            self.task("conflict-004", observations=observations)
        )

        self.assertEqual(result["status"], "PARTIAL")
        market = result["result"]
        self.assertEqual(
            market["data"]["quality_summary"]["conflict_count"],
            1,
        )
        self.assertEqual(
            market["data"]["conflicts"][0]["values"],
            [24990.0, 25010.0],
        )
        self.assertIn("conflict resolution", market["missing"])
        self.assert_safety(result)

    def test_unapproved_manifest_is_rejected(self):
        result = self.invoke(
            self.task("manifest-005", manifest_approved=False)
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "an approved Data Manifest is required",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_cross_tenant_manifest_is_rejected(self):
        result = self.invoke(
            self.task("tenant-006", manifest_tenant_id="tenant-b")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "Data Manifest tenant mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_unadmitted_source_is_rejected(self):
        observations = [
            {
                "source_id": "unapproved-feed",
                "instrument_id": "NIFTY50",
                "field": "spot",
                "value": 25000.0,
                "event_time": FRESH_TIME,
            }
        ]
        result = self.invoke(
            self.task("source-007", observations=observations)
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "source is not admitted: unapproved-feed",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_execution_authority_is_rejected(self):
        result = self.invoke(
            self.task(
                "execution-008",
                granted=("observe", "execute"),
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "execution authority cannot be delegated to Phase 6 agents",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_missing_task_is_rejected_by_graph_validation(self):
        result = graph.invoke({})

        self.assertEqual(result["validation_status"], "INVALID")
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["data_access_status"], "NOT_ACCESSED")
        self.assertEqual(
            result["result"]["error_type"],
            "INVALID_AGENT_TASK",
        )
        self.assert_safety(result)

    def test_langgraph_config_exposes_market_graph(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )

        self.assertEqual(
            config["graphs"]["market_agent"],
            "ai_option_runtime.agents.market_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
