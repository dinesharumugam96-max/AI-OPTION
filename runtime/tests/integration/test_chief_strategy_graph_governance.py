"""Chief-to-Strategy delegation and advisory join governance tests."""

from __future__ import annotations

import unittest
from typing import Any

from ai_option_runtime.agents.chief_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class ChiefStrategyGraphGovernanceTests(unittest.TestCase):
    """Verify governed Strategy delegation and Chief-owned joining."""

    @staticmethod
    def strategy_evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:chief-strategy-fixture",
            "provenance": {
                "source_id": "chief-strategy-fixture",
                "location": "fixture://chief/strategy/candidates",
                "content_hash": "d" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["strategy-fit", "strategy-liquidity"],
            "score": 1.0,
            "fresh": True,
        }

    @staticmethod
    def candidate(*, max_loss: float = 500.0) -> dict[str, Any]:
        return {
            "strategy_id": "defined-risk-call-spread",
            "name": "Defined-Risk Call Spread",
            "objective_fit": "directional upside",
            "metrics": {
                "fit": 0.9,
                "liquidity": 0.8,
                "max_loss": max_loss,
            },
            "trade_offs": ["Limited upside"],
            "required_market_conditions": ["Moderately bullish"],
            "evidence_status": "CURRENT",
        }

    @classmethod
    def strategy_child(
        cls,
        suffix: str,
        *,
        parent_message_id: str,
        run_id: str,
        correlation_id: str,
        max_loss: float = 500.0,
        max_loss_limit: float = 1000.0,
        manifest_approved: bool = True,
        tenant_id: str = "tenant-a",
        causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("advise",),
    ) -> dict[str, Any]:
        return {
            "request_id": f"req-str-child-{suffix}",
            "message_id": f"msg-str-child-{suffix}",
            "correlation_id": correlation_id,
            "causation_id": causation_id or parent_message_id,
            "delegation_id": f"del-str-child-{suffix}",
            "tenant_id": tenant_id,
            "run_id": run_id,
            "task_id": f"task-str-child-{suffix}",
            "recipient_agent_id": "AGT-STR-001",
            "operation": "compare_strategies",
            "objective": "Compare a bounded defined-risk strategy",
            "authority_context": {
                "context_id": f"auth-str-child-{suffix}",
                "tenant_id": tenant_id,
                "principal_id": "chief-delegation",
                "agent_id": "AGT-STR-001",
                "granted": list(child_authority),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "strategy_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": tenant_id,
                    "allowed_strategy_ids": [
                        "defined-risk-call-spread"
                    ],
                    "ranking_weights": {
                        "fit": 0.7,
                        "liquidity": 0.3,
                    },
                },
                "objective": "Prefer defined risk with directional upside",
                "constraints": {"max_loss": max_loss_limit},
                "candidates": [cls.candidate(max_loss=max_loss)],
            },
            "evidence": [cls.strategy_evidence()],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    @classmethod
    def parent_task(
        cls,
        suffix: str,
        *,
        max_loss: float = 500.0,
        max_loss_limit: float = 1000.0,
        manifest_approved: bool = True,
        strategy_tenant_id: str = "tenant-a",
        child_causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("advise",),
        parent_authority: tuple[str, ...] = ("orchestrate",),
    ) -> dict[str, Any]:
        parent_message_id = f"msg-chief-strategy-{suffix}"
        run_id = f"run-chief-strategy-{suffix}"
        correlation_id = f"corr-chief-strategy-{suffix}"

        child = cls.strategy_child(
            suffix,
            parent_message_id=parent_message_id,
            run_id=run_id,
            correlation_id=correlation_id,
            max_loss=max_loss,
            max_loss_limit=max_loss_limit,
            manifest_approved=manifest_approved,
            tenant_id=strategy_tenant_id,
            causation_id=child_causation_id,
            child_authority=child_authority,
        )

        return {
            "request_id": f"req-chief-strategy-{suffix}",
            "message_id": parent_message_id,
            "correlation_id": correlation_id,
            "causation_id": "msg-user",
            "delegation_id": f"del-chief-strategy-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": run_id,
            "task_id": f"task-chief-strategy-{suffix}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": "Join governed Strategy advice",
            "authority_context": {
                "context_id": f"auth-chief-strategy-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "local-user",
                "agent_id": "AGT-CHIEF-001",
                "granted": list(parent_authority),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "delegation_depth": 1,
                "max_delegation_depth": 3,
                "delegations": [
                    {
                        "agent_id": "AGT-STR-001",
                        "optional": False,
                        "task": child,
                    }
                ],
            },
            "evidence": [],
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

    def test_strategy_advice_is_joined_by_chief(self):
        result = self.invoke(self.parent_task("complete-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["routing_status"], "CHIEF_OWNED")

        chief = result["result"]
        self.assertEqual(chief["data"]["join_count"], 1)
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["agent_id"], "AGT-STR-001")
        self.assertEqual(joined["status"], "COMPLETE")
        self.assertEqual(
            joined["data"]["strategy_status"],
            "ADVISORY_COMPARISON",
        )
        self.assertEqual(
            joined["data"]["ranking"][0]["strategy_id"],
            "defined-risk-call-spread",
        )
        self.assertEqual(
            joined["data"]["risk_validation_status"],
            "NOT_PERFORMED",
        )
        self.assertEqual(
            joined["data"]["trade_plan_status"],
            "NOT_CREATED",
        )
        self.assertTrue(joined["evidence_ids"])
        self.assertTrue(joined["no_execution"])
        self.assertIn(
            "Ranking is advisory and not Risk approval.",
            chief["warnings"],
        )
        self.assert_safety(result)

    def test_no_eligible_strategy_qualifies_chief_output(self):
        result = self.invoke(
            self.parent_task(
                "partial-002",
                max_loss=500.0,
                max_loss_limit=300.0,
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief = result["result"]
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertEqual(
            joined["data"]["strategy_status"],
            "NO_ELIGIBLE_CANDIDATE",
        )
        self.assertIn("complete result from AGT-STR-001", chief["missing"])
        self.assertIn("eligible strategy candidate", chief["missing"])
        self.assert_safety(result)

    def test_unapproved_manifest_error_is_preserved_by_chief(self):
        result = self.invoke(
            self.parent_task("manifest-003", manifest_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "REJECTED")
        self.assertIn(
            "approved Strategy Manifest required",
            joined["error"]["message"],
        )
        self.assertEqual(
            joined["evidence_ids"],
            ["evidence:chief-strategy-fixture"],
        )
        self.assertTrue(joined["no_execution"])
        self.assert_safety(result)

    def test_cross_tenant_strategy_delegation_is_rejected(self):
        result = self.invoke(
            self.parent_task(
                "tenant-004",
                strategy_tenant_id="tenant-b",
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "delegated task scope/correlation mismatch",
            result["result"]["error"]["message"],
        )
        self.assertEqual(result["result"]["evidence"], [])
        self.assert_safety(result)

    def test_wrong_child_causation_is_rejected(self):
        result = self.invoke(
            self.parent_task(
                "causation-005",
                child_causation_id="msg-not-chief-parent",
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "delegated task recipient or causation mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_child_execution_authority_is_preserved_as_rejection(self):
        result = self.invoke(
            self.parent_task(
                "child-execution-006",
                child_authority=("advise", "execute"),
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "REJECTED")
        self.assertIn(
            "execution authority cannot be delegated to Phase 6 agents",
            joined["error"]["message"],
        )
        self.assertTrue(joined["no_execution"])
        self.assert_safety(result)

    def test_parent_execution_authority_is_rejected_before_delegation(self):
        result = self.invoke(
            self.parent_task(
                "parent-execution-007",
                parent_authority=("orchestrate", "execute"),
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "execution authority cannot be delegated to Phase 6 agents",
            result["result"]["error"]["message"],
        )
        self.assertEqual(result["result"]["evidence"], [])
        self.assert_safety(result)


if __name__ == "__main__":
    unittest.main()
