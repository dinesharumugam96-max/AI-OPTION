"""Chief-to-Volatility delegation and non-decision governance tests."""

from __future__ import annotations

import unittest
from typing import Any

from ai_option_runtime.agents.chief_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class ChiefVolatilityGraphGovernanceTests(unittest.TestCase):
    """Verify governed Volatility delegation, joins, and safety boundaries."""

    @staticmethod
    def volatility_evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:chief-volatility-fixture",
            "provenance": {
                "source_id": "chief-volatility-fixture",
                "location": "fixture://chief/volatility/input-series",
                "content_hash": "a" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["volatility-input-series"],
            "score": 1.0,
            "fresh": True,
        }

    @classmethod
    def volatility_child(
        cls,
        suffix: str,
        *,
        parent_message_id: str,
        run_id: str,
        correlation_id: str,
        manifest_approved: bool = True,
        method: str = "realized_close_to_close",
        allowed_methods: list[str] | None = None,
        prices: list[float] | None = None,
        tenant_id: str = "tenant-a",
        causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("advise",),
    ) -> dict[str, Any]:
        methods = allowed_methods or ["realized_close_to_close"]
        selected_prices = prices if prices is not None else [
            100.0,
            101.0,
            99.0,
            102.0,
            103.0,
        ]
        return {
            "request_id": f"req-vol-child-{suffix}",
            "message_id": f"msg-vol-child-{suffix}",
            "correlation_id": correlation_id,
            "causation_id": causation_id or parent_message_id,
            "delegation_id": f"del-vol-child-{suffix}",
            "tenant_id": tenant_id,
            "run_id": run_id,
            "task_id": f"task-vol-child-{suffix}",
            "recipient_agent_id": "AGT-VOL-001",
            "operation": "calculate_volatility",
            "objective": "Calculate admitted volatility measures",
            "authority_context": {
                "context_id": f"auth-vol-child-{suffix}",
                "tenant_id": tenant_id,
                "principal_id": "chief-delegation",
                "agent_id": "AGT-VOL-001",
                "granted": list(child_authority),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "volatility_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": tenant_id,
                    "manifest_id": "volatility-chief-fixture",
                    "allowed_methods": methods,
                    "annualization": 252,
                    "method_versions": {
                        method_name: "reference-1" for method_name in methods
                    },
                },
                "calculations": [
                    {
                        "calculation_id": f"calculation-{suffix}",
                        "method": method,
                        "prices": selected_prices,
                    }
                ],
            },
            "evidence": [cls.volatility_evidence()],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    @classmethod
    def parent_task(
        cls,
        suffix: str,
        *,
        manifest_approved: bool = True,
        method: str = "realized_close_to_close",
        allowed_methods: list[str] | None = None,
        prices: list[float] | None = None,
        volatility_tenant_id: str = "tenant-a",
        child_causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("advise",),
        parent_authority: tuple[str, ...] = ("orchestrate",),
    ) -> dict[str, Any]:
        parent_message_id = f"msg-chief-volatility-{suffix}"
        run_id = f"run-chief-volatility-{suffix}"
        correlation_id = f"corr-chief-volatility-{suffix}"

        child = cls.volatility_child(
            suffix,
            parent_message_id=parent_message_id,
            run_id=run_id,
            correlation_id=correlation_id,
            manifest_approved=manifest_approved,
            method=method,
            allowed_methods=allowed_methods,
            prices=prices,
            tenant_id=volatility_tenant_id,
            causation_id=child_causation_id,
            child_authority=child_authority,
        )

        return {
            "request_id": f"req-chief-volatility-{suffix}",
            "message_id": parent_message_id,
            "correlation_id": correlation_id,
            "causation_id": "msg-user",
            "delegation_id": f"del-chief-volatility-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": run_id,
            "task_id": f"task-chief-volatility-{suffix}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": "Join governed volatility calculations",
            "authority_context": {
                "context_id": f"auth-chief-volatility-{suffix}",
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
                        "agent_id": "AGT-VOL-001",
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

    def test_complete_volatility_result_is_joined_by_chief(self):
        result = self.invoke(self.parent_task("complete-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["routing_status"], "CHIEF_OWNED")

        chief = result["result"]
        self.assertEqual(chief["data"]["join_count"], 1)
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["agent_id"], "AGT-VOL-001")
        self.assertEqual(joined["status"], "COMPLETE")
        self.assertEqual(
            joined["data"]["volatility_calculation_status"],
            "SUCCESS",
        )
        self.assertEqual(
            joined["data"]["no_strategy_decision_status"],
            "NO_STRATEGY_DECISION_PERFORMED",
        )
        self.assertEqual(
            joined["data"]["no_risk_validation_status"],
            "NO_RISK_VALIDATION_PERFORMED",
        )
        self.assertTrue(joined["evidence_ids"])
        self.assertTrue(joined["no_execution"])
        self.assertEqual(
            chief["data"]["user_facing_synthesis"]["execution_statement"],
            "No trade or portfolio action was executed.",
        )
        self.assert_safety(result)

    def test_invalid_series_qualifies_chief_result(self):
        result = self.invoke(
            self.parent_task("partial-002", prices=[100.0, 101.0])
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief = result["result"]
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertEqual(
            joined["data"]["volatility_calculation_status"],
            "CALCULATION_ABSTENTION",
        )
        self.assertIn("complete result from AGT-VOL-001", chief["missing"])
        self.assert_safety(result)

    def test_unapproved_manifest_qualifies_chief_result(self):
        result = self.invoke(
            self.parent_task("manifest-003", manifest_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertIn("approved Volatility Manifest", joined["missing"])
        self.assert_safety(result)

    def test_disallowed_method_qualifies_chief_result(self):
        result = self.invoke(
            self.parent_task(
                "method-004",
                method="realized_ewma",
                allowed_methods=["realized_close_to_close"],
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(
            joined["data"]["volatility_calculation_status"],
            "CALCULATION_ABSTENTION",
        )
        self.assertIn(
            "method is not admitted: realized_ewma",
            joined["data"]["rejected_calculations_and_reasons"][0]["reason"],
        )
        self.assert_safety(result)

    def test_cross_tenant_volatility_delegation_is_rejected(self):
        result = self.invoke(
            self.parent_task(
                "tenant-005",
                volatility_tenant_id="tenant-b",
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
                "causation-006",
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
                "child-execution-007",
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
                "parent-execution-008",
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
