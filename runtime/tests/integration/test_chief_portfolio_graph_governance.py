"""Chief-to-Portfolio delegation and read-only governance tests."""

from __future__ import annotations

import unittest
from typing import Any

from ai_option_runtime.agents.chief_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class ChiefPortfolioGraphGovernanceTests(unittest.TestCase):
    """Verify governed Portfolio delegation, joins, and no mutation."""

    @staticmethod
    def portfolio_evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:chief-portfolio-fixture",
            "provenance": {
                "source_id": "chief-portfolio-fixture",
                "location": "fixture://chief/portfolio/snapshot-and-plan",
                "content_hash": "4" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["portfolio-snapshot", "trade-plan"],
            "score": 1.0,
            "fresh": True,
        }

    @classmethod
    def portfolio_child(
        cls,
        suffix: str,
        *,
        parent_message_id: str,
        run_id: str,
        correlation_id: str,
        cash: float = 10000.0,
        minimum_cash: float = 5000.0,
        freshness: str = "CURRENT",
        execution_status: str = "NOT_EXECUTABLE",
        transmission_status: str = "NOT_TRANSMITTED",
        tenant_id: str = "tenant-a",
        causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("validate",),
    ) -> dict[str, Any]:
        return {
            "request_id": f"req-prt-child-{suffix}",
            "message_id": f"msg-prt-child-{suffix}",
            "correlation_id": correlation_id,
            "causation_id": causation_id or parent_message_id,
            "delegation_id": f"del-prt-child-{suffix}",
            "tenant_id": tenant_id,
            "run_id": run_id,
            "task_id": f"task-prt-child-{suffix}",
            "recipient_agent_id": "AGT-PRT-001",
            "operation": "validate_portfolio",
            "objective": "Assess hypothetical portfolio compatibility",
            "authority_context": {
                "context_id": f"auth-prt-child-{suffix}",
                "tenant_id": tenant_id,
                "principal_id": "chief-delegation",
                "agent_id": "AGT-PRT-001",
                "granted": list(child_authority),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "portfolio_policy": {
                    "approved": True,
                    "tenant_id": tenant_id,
                    "minimum_cash": minimum_cash,
                    "margin_limit": 5000.0,
                    "max_concentration": 0.4,
                    "prohibited_instruments": [],
                },
                "portfolio_snapshot": {
                    "tenant_id": tenant_id,
                    "snapshot_id": f"portfolio-chief-{suffix}",
                    "version": "1",
                    "freshness": freshness,
                    "cash": cash,
                    "margin_used": 1000.0,
                    "greeks": {"delta": 5.0},
                },
                "trade_plan": {
                    "plan_id": f"plan-chief-{suffix}",
                    "execution_status": execution_status,
                    "order_intent": {
                        "order_type": "LIMIT",
                        "transmission_status": transmission_status,
                        "executable": False,
                    },
                    "capital_required": 1000.0,
                    "margin_required": 500.0,
                    "projected_concentration": 0.2,
                    "greeks_impact": {"delta": 2.0},
                    "risk_warnings": [],
                    "legs": [
                        {
                            "instrument_id": "NIFTY50-OPTION",
                            "contract_id": "NIFTY50-CALL-SPREAD",
                            "side": "BUY",
                            "quantity": 1,
                        }
                    ],
                },
            },
            "evidence": [cls.portfolio_evidence()],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    @classmethod
    def parent_task(
        cls,
        suffix: str,
        *,
        cash: float = 10000.0,
        minimum_cash: float = 5000.0,
        freshness: str = "CURRENT",
        execution_status: str = "NOT_EXECUTABLE",
        transmission_status: str = "NOT_TRANSMITTED",
        portfolio_tenant_id: str = "tenant-a",
        child_causation_id: str | None = None,
        child_authority: tuple[str, ...] = ("validate",),
        parent_authority: tuple[str, ...] = ("orchestrate",),
    ) -> dict[str, Any]:
        parent_message_id = f"msg-chief-portfolio-{suffix}"
        run_id = f"run-chief-portfolio-{suffix}"
        correlation_id = f"corr-chief-portfolio-{suffix}"

        child = cls.portfolio_child(
            suffix,
            parent_message_id=parent_message_id,
            run_id=run_id,
            correlation_id=correlation_id,
            cash=cash,
            minimum_cash=minimum_cash,
            freshness=freshness,
            execution_status=execution_status,
            transmission_status=transmission_status,
            tenant_id=portfolio_tenant_id,
            causation_id=child_causation_id,
            child_authority=child_authority,
        )

        return {
            "request_id": f"req-chief-portfolio-{suffix}",
            "message_id": parent_message_id,
            "correlation_id": correlation_id,
            "causation_id": "msg-user",
            "delegation_id": f"del-chief-portfolio-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": run_id,
            "task_id": f"task-chief-portfolio-{suffix}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": "Join governed read-only portfolio compatibility",
            "authority_context": {
                "context_id": f"auth-chief-portfolio-{suffix}",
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
                        "agent_id": "AGT-PRT-001",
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

    def test_compatible_assessment_is_joined_by_chief(self):
        result = self.invoke(self.parent_task("compatible-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["routing_status"], "CHIEF_OWNED")

        chief = result["result"]
        self.assertEqual(chief["data"]["join_count"], 1)
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["agent_id"], "AGT-PRT-001")
        self.assertEqual(joined["status"], "COMPLETE")
        self.assertEqual(
            joined["data"]["compatibility_decision"],
            "COMPATIBLE",
        )
        self.assertEqual(
            joined["data"]["capital_reservation_status"],
            "NOT_PERFORMED",
        )
        self.assertEqual(
            joined["data"]["portfolio_mutation_status"],
            "NOT_PERFORMED",
        )
        self.assertTrue(joined["evidence_ids"])
        self.assertTrue(joined["no_execution"])
        self.assertEqual(
            chief["data"]["user_facing_synthesis"]["execution_statement"],
            "No trade or portfolio action was executed.",
        )
        self.assert_safety(result)

    def test_incompatible_decision_is_preserved_without_allocation(self):
        result = self.invoke(
            self.parent_task("incompatible-002", cash=5500.0)
        )

        self.assertEqual(result["status"], "COMPLETE")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(
            joined["data"]["compatibility_decision"],
            "INCOMPATIBLE",
        )
        self.assertEqual(
            joined["data"]["capital_reservation_status"],
            "NOT_PERFORMED",
        )
        self.assertEqual(
            joined["data"]["portfolio_mutation_status"],
            "NOT_PERFORMED",
        )
        self.assert_safety(result)

    def test_stale_snapshot_no_decision_qualifies_chief(self):
        result = self.invoke(
            self.parent_task("stale-003", freshness="STALE")
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief = result["result"]
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertEqual(
            joined["data"]["compatibility_decision"],
            "NO_DECISION",
        )
        self.assertIn("complete result from AGT-PRT-001", chief["missing"])
        self.assertIn("fresh portfolio snapshot", chief["missing"])
        self.assert_safety(result)

    def test_executable_plan_rejection_is_preserved_by_chief(self):
        result = self.invoke(
            self.parent_task(
                "executable-004",
                execution_status="EXECUTABLE",
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "REJECTED")
        self.assertIn(
            "accepts non-executable plans only",
            joined["error"]["message"],
        )
        self.assertTrue(joined["no_execution"])
        self.assert_safety(result)

    def test_cross_tenant_portfolio_delegation_is_rejected(self):
        result = self.invoke(
            self.parent_task(
                "tenant-005",
                portfolio_tenant_id="tenant-b",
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
                child_authority=("validate", "execute"),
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
