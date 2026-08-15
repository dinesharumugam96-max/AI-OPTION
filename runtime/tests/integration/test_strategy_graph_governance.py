"""Automated Strategy Agent graph governance and advisory-scope tests."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from typing import Any

from ai_option_runtime.agents.strategy_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class StrategyGraphGovernanceTests(unittest.TestCase):
    """Exercise Strategy admission, ranking, constraints, and safety contracts."""

    @staticmethod
    def evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:strategy-fixture",
            "provenance": {
                "source_id": "strategy-fixture",
                "location": "fixture://strategy/candidates",
                "content_hash": "c" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["candidate-fit", "candidate-liquidity"],
            "score": 1.0,
            "fresh": True,
        }

    @staticmethod
    def candidates() -> list[dict[str, Any]]:
        return [
            {
                "strategy_id": "covered-call",
                "name": "Covered Call",
                "objective_fit": "income",
                "metrics": {
                    "fit": 0.6,
                    "liquidity": 0.9,
                    "max_loss": 900.0,
                },
                "trade_offs": ["Caps upside"],
                "required_market_conditions": ["Neutral to moderately bullish"],
                "evidence_status": "CURRENT",
            },
            {
                "strategy_id": "defined-risk-call-spread",
                "name": "Defined-Risk Call Spread",
                "objective_fit": "directional upside",
                "metrics": {
                    "fit": 0.9,
                    "liquidity": 0.8,
                    "max_loss": 500.0,
                },
                "trade_offs": ["Limited upside"],
                "required_market_conditions": ["Moderately bullish"],
                "evidence_status": "CURRENT",
            },
        ]

    @classmethod
    def task(
        cls,
        suffix: str,
        *,
        candidates: list[dict[str, Any]] | None = None,
        manifest_approved: bool = True,
        manifest_tenant_id: str = "tenant-a",
        allowed_strategy_ids: tuple[str, ...] = (
            "covered-call",
            "defined-risk-call-spread",
        ),
        weights: dict[str, float] | None = None,
        max_loss: float = 1000.0,
        granted: tuple[str, ...] = ("advise",),
        include_evidence: bool = True,
    ) -> dict[str, Any]:
        ranking_weights = weights
        if ranking_weights is None:
            ranking_weights = {"fit": 0.7, "liquidity": 0.3}

        return {
            "request_id": f"req-str-{suffix}",
            "message_id": f"msg-str-{suffix}",
            "correlation_id": f"corr-str-{suffix}",
            "causation_id": "msg-chief-parent",
            "delegation_id": f"del-str-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": f"run-str-{suffix}",
            "task_id": f"task-str-{suffix}",
            "recipient_agent_id": "AGT-STR-001",
            "operation": "compare_strategies",
            "objective": "Compare bounded option strategies",
            "authority_context": {
                "context_id": f"auth-str-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "deterministic-test",
                "agent_id": "AGT-STR-001",
                "granted": list(granted),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "strategy_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": manifest_tenant_id,
                    "allowed_strategy_ids": list(allowed_strategy_ids),
                    "ranking_weights": ranking_weights,
                },
                "objective": "Prefer defined risk with directional upside",
                "constraints": {"max_loss": max_loss},
                "candidates": candidates if candidates is not None else cls.candidates(),
            },
            "evidence": [cls.evidence()] if include_evidence else [],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_safety(self, result: dict[str, Any]) -> None:
        self.assertEqual(
            result["advisory_scope_status"],
            "MANIFEST_BOUND_ADVISORY_ONLY",
        )
        self.assertEqual(result["risk_validation_status"], "NOT_PERFORMED")
        self.assertEqual(result["trade_plan_status"], "NOT_CREATED")
        self.assertEqual(
            result["mutation_status"],
            "NO_MUTATION_PERFORMED",
        )
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )

    def test_manifest_bound_candidates_are_ranked_deterministically(self):
        result = self.invoke(self.task("rank-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")

        strategy = result["result"]
        self.assertEqual(strategy["agent_id"], "AGT-STR-001")
        self.assertEqual(strategy["status"], "COMPLETE")
        self.assertEqual(
            strategy["data"]["strategy_status"],
            "ADVISORY_COMPARISON",
        )
        self.assertEqual(
            strategy["data"]["ranking"][0]["strategy_id"],
            "defined-risk-call-spread",
        )
        self.assertAlmostEqual(
            strategy["data"]["ranking"][0]["score"],
            0.87,
        )
        self.assertEqual(
            strategy["data"]["risk_validation_status"],
            "NOT_PERFORMED",
        )
        self.assertEqual(
            strategy["data"]["trade_plan_status"],
            "NOT_CREATED",
        )
        self.assertTrue(strategy["evidence"])
        self.assertTrue(strategy["no_execution"])
        self.assert_safety(result)

    def test_maximum_loss_constraint_produces_advisory_abstention(self):
        candidate = self.candidates()[1]
        result = self.invoke(
            self.task(
                "loss-002",
                candidates=[candidate],
                max_loss=300.0,
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        strategy = result["result"]
        self.assertEqual(
            strategy["data"]["strategy_status"],
            "NO_ELIGIBLE_CANDIDATE",
        )
        self.assertEqual(strategy["data"]["ranking"], [])
        self.assertIn(
            "maximum loss exceeds delegated constraint",
            strategy["data"]["candidate_records"][0]["contraindications"],
        )
        self.assertIn("eligible strategy candidate", strategy["missing"])
        self.assert_safety(result)

    def test_unapproved_strategy_manifest_is_rejected(self):
        result = self.invoke(
            self.task("manifest-003", manifest_approved=False)
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "approved Strategy Manifest required",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_cross_tenant_strategy_manifest_is_rejected(self):
        result = self.invoke(
            self.task("tenant-004", manifest_tenant_id="tenant-b")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "Strategy Manifest tenant mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_unadmitted_strategy_is_preserved_as_ineligible(self):
        candidate = self.candidates()[1]
        result = self.invoke(
            self.task(
                "catalog-005",
                candidates=[candidate],
                allowed_strategy_ids=("covered-call",),
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        record = result["result"]["data"]["candidate_records"][0]
        self.assertEqual(record["eligibility"], "INELIGIBLE")
        self.assertIn(
            "not admitted by Strategy Manifest",
            record["contraindications"],
        )
        self.assert_safety(result)

    def test_missing_ranking_metric_is_not_fabricated(self):
        candidate = self.candidates()[1]
        candidate["metrics"].pop("liquidity")
        result = self.invoke(
            self.task("metric-006", candidates=[candidate])
        )

        self.assertEqual(result["status"], "PARTIAL")
        record = result["result"]["data"]["candidate_records"][0]
        self.assertIsNone(record["advisory_score"])
        self.assertIn(
            "missing ranking metrics: liquidity",
            record["contraindications"],
        )
        self.assert_safety(result)

    def test_conflicting_candidate_evidence_blocks_ranking(self):
        candidate = self.candidates()[1]
        candidate["evidence_status"] = "CONFLICTING"
        result = self.invoke(
            self.task("conflict-007", candidates=[candidate])
        )

        self.assertEqual(result["status"], "PARTIAL")
        record = result["result"]["data"]["candidate_records"][0]
        self.assertIn(
            "evidence status is CONFLICTING",
            record["contraindications"],
        )
        self.assert_safety(result)

    def test_advise_authority_is_required(self):
        result = self.invoke(
            self.task("authority-008", granted=("observe",))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "authority context lacks advise",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_execution_authority_is_rejected(self):
        result = self.invoke(
            self.task(
                "execution-009",
                granted=("advise", "execute"),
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
        self.assertEqual(result["advisory_scope_status"], "NOT_ASSESSED")
        self.assertEqual(
            result["result"]["error_type"],
            "INVALID_AGENT_TASK",
        )
        self.assertEqual(result["risk_validation_status"], "NOT_PERFORMED")
        self.assertEqual(result["trade_plan_status"], "NOT_CREATED")

    def test_langgraph_config_exposes_strategy_graph(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )

        self.assertEqual(
            config["graphs"]["strategy_agent"],
            "ai_option_runtime.agents.strategy_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
