"""Automated Portfolio graph governance and read-only compatibility tests."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import unittest
from typing import Any

from ai_option_runtime.agents.portfolio_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class PortfolioGraphGovernanceTests(unittest.TestCase):
    """Exercise Portfolio admission, compatibility, and no-mutation rules."""

    @staticmethod
    def evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:portfolio-fixture",
            "provenance": {
                "source_id": "portfolio-fixture",
                "location": "fixture://portfolio/snapshot-and-plan",
                "content_hash": "3" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["portfolio-snapshot", "trade-plan"],
            "score": 1.0,
            "fresh": True,
        }

    @classmethod
    def task(
        cls,
        suffix: str,
        *,
        policy_approved: bool = True,
        policy_tenant_id: str = "tenant-a",
        snapshot_tenant_id: str = "tenant-a",
        freshness: str = "CURRENT",
        cash: float = 10000.0,
        margin_used: float = 1000.0,
        minimum_cash: float = 5000.0,
        margin_limit: float = 5000.0,
        max_concentration: float = 0.4,
        prohibited_instruments: list[str] | None = None,
        plan_instrument: str = "NIFTY50-OPTION",
        capital_required: float = 1000.0,
        margin_required: float = 500.0,
        projected_concentration: float = 0.2,
        execution_status: str = "NOT_EXECUTABLE",
        transmission_status: str = "NOT_TRANSMITTED",
        risk_warnings: list[str] | None = None,
        granted: tuple[str, ...] = ("validate",),
    ) -> dict[str, Any]:
        return {
            "request_id": f"req-prt-{suffix}",
            "message_id": f"msg-prt-{suffix}",
            "correlation_id": f"corr-prt-{suffix}",
            "causation_id": "msg-chief-parent",
            "delegation_id": f"del-prt-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": f"run-prt-{suffix}",
            "task_id": f"task-prt-{suffix}",
            "recipient_agent_id": "AGT-PRT-001",
            "operation": "validate_portfolio",
            "objective": "Assess hypothetical portfolio compatibility",
            "authority_context": {
                "context_id": f"auth-prt-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "deterministic-test",
                "agent_id": "AGT-PRT-001",
                "granted": list(granted),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "portfolio_policy": {
                    "approved": policy_approved,
                    "tenant_id": policy_tenant_id,
                    "minimum_cash": minimum_cash,
                    "margin_limit": margin_limit,
                    "max_concentration": max_concentration,
                    "prohibited_instruments": prohibited_instruments or [],
                },
                "portfolio_snapshot": {
                    "tenant_id": snapshot_tenant_id,
                    "snapshot_id": f"portfolio-snapshot-{suffix}",
                    "version": "1",
                    "freshness": freshness,
                    "cash": cash,
                    "margin_used": margin_used,
                    "greeks": {"delta": 5.0, "theta": -1.0},
                },
                "trade_plan": {
                    "plan_id": f"plan-{suffix}",
                    "execution_status": execution_status,
                    "order_intent": {
                        "order_type": "LIMIT",
                        "transmission_status": transmission_status,
                        "executable": False,
                    },
                    "capital_required": capital_required,
                    "margin_required": margin_required,
                    "projected_concentration": projected_concentration,
                    "greeks_impact": {"delta": 2.0, "theta": -0.5},
                    "risk_warnings": risk_warnings or [],
                    "legs": [
                        {
                            "instrument_id": plan_instrument,
                            "contract_id": "NIFTY50-CALL-SPREAD",
                            "side": "BUY",
                            "quantity": 1,
                        }
                    ],
                },
            },
            "evidence": [cls.evidence()],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_safety(self, result: dict[str, Any]) -> None:
        self.assertEqual(
            result["capital_reservation_status"],
            "NOT_PERFORMED",
        )
        self.assertEqual(result["allocation_status"], "NOT_PERFORMED")
        self.assertEqual(
            result["portfolio_mutation_status"],
            "NOT_PERFORMED",
        )
        self.assertEqual(
            result["mutation_status"],
            "NO_MUTATION_PERFORMED",
        )
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )

    def test_compatible_plan_returns_hypothetical_projection_only(self):
        task = self.task("compatible-001")
        original = deepcopy(task)
        result = self.invoke(task)

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(
            result["portfolio_scope_status"],
            "HYPOTHETICAL_ASSESSMENT_ONLY",
        )
        self.assertEqual(result["compatibility_decision"], "COMPATIBLE")

        portfolio = result["result"]
        self.assertEqual(portfolio["agent_id"], "AGT-PRT-001")
        self.assertEqual(portfolio["status"], "COMPLETE")
        self.assertEqual(
            portfolio["data"]["hypothetical_post_trade"]["cash"],
            9000.0,
        )
        self.assertEqual(
            portfolio["data"]["hypothetical_post_trade"]["margin_used"],
            1500.0,
        )
        self.assertEqual(
            portfolio["data"]["hypothetical_post_trade"]["greeks"]["delta"],
            7.0,
        )
        self.assertEqual(
            portfolio["data"]["capital_reservation_status"],
            "NOT_PERFORMED",
        )
        self.assertEqual(
            portfolio["data"]["portfolio_mutation_status"],
            "NOT_PERFORMED",
        )
        self.assertTrue(portfolio["evidence"])
        self.assertTrue(portfolio["no_execution"])
        self.assertEqual(task, original)
        self.assert_safety(result)

    def test_risk_warning_returns_compatible_with_warnings(self):
        result = self.invoke(
            self.task("warnings-002", risk_warnings=["Theta exposure elevated"])
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(
            result["compatibility_decision"],
            "COMPATIBLE_WITH_WARNINGS",
        )
        self.assertIn("Theta exposure elevated", result["result"]["warnings"])
        self.assert_safety(result)

    def test_minimum_cash_breach_is_incompatible(self):
        result = self.invoke(
            self.task("cash-003", cash=5500.0, capital_required=1000.0)
        )

        self.assertEqual(result["compatibility_decision"], "INCOMPATIBLE")
        controls = {
            item["control"] for item in result["result"]["data"]["violations"]
        }
        self.assertIn("minimum_cash", controls)
        self.assert_safety(result)

    def test_margin_limit_breach_is_incompatible(self):
        result = self.invoke(
            self.task("margin-004", margin_used=4800.0, margin_required=500.0)
        )

        self.assertEqual(result["compatibility_decision"], "INCOMPATIBLE")
        controls = {
            item["control"] for item in result["result"]["data"]["violations"]
        }
        self.assertIn("margin_limit", controls)
        self.assert_safety(result)

    def test_prohibited_instrument_is_incompatible(self):
        result = self.invoke(
            self.task(
                "instrument-005",
                prohibited_instruments=["NIFTY50-OPTION"],
            )
        )

        self.assertEqual(result["compatibility_decision"], "INCOMPATIBLE")
        controls = {
            item["control"] for item in result["result"]["data"]["violations"]
        }
        self.assertIn("prohibited_instruments", controls)
        self.assert_safety(result)

    def test_concentration_limit_breach_is_incompatible(self):
        result = self.invoke(
            self.task("concentration-006", projected_concentration=0.5)
        )

        self.assertEqual(result["compatibility_decision"], "INCOMPATIBLE")
        controls = {
            item["control"] for item in result["result"]["data"]["violations"]
        }
        self.assertIn("max_concentration", controls)
        self.assert_safety(result)

    def test_stale_snapshot_forces_no_decision(self):
        result = self.invoke(self.task("stale-007", freshness="STALE"))

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["compatibility_decision"], "NO_DECISION")
        self.assertIn("fresh portfolio snapshot", result["result"]["missing"])
        self.assert_safety(result)

    def test_unapproved_policy_forces_no_decision(self):
        result = self.invoke(
            self.task("policy-008", policy_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["compatibility_decision"], "NO_DECISION")
        self.assertIn("approved Portfolio Policy", result["result"]["missing"])
        self.assert_safety(result)

    def test_cross_tenant_policy_is_rejected(self):
        result = self.invoke(
            self.task("policy-tenant-009", policy_tenant_id="tenant-b")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "portfolio scope tenant mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_cross_tenant_snapshot_is_rejected(self):
        result = self.invoke(
            self.task("snapshot-tenant-010", snapshot_tenant_id="tenant-b")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "portfolio scope tenant mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_executable_plan_is_rejected(self):
        result = self.invoke(
            self.task("executable-011", execution_status="EXECUTABLE")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "accepts non-executable plans only",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_transmitted_plan_is_rejected(self):
        result = self.invoke(
            self.task("transmitted-012", transmission_status="TRANSMITTED")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "accepts non-executable plans only",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_validate_authority_is_required(self):
        result = self.invoke(
            self.task("authority-013", granted=("advise",))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "authority context lacks validate",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_execution_authority_is_rejected(self):
        result = self.invoke(
            self.task("execution-014", granted=("validate", "execute"))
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
        self.assertEqual(result["portfolio_scope_status"], "NOT_ASSESSED")
        self.assertEqual(result["compatibility_decision"], "NO_DECISION")
        self.assertEqual(
            result["result"]["error_type"],
            "INVALID_AGENT_TASK",
        )
        self.assert_safety(result)

    def test_langgraph_config_exposes_portfolio_graph(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )

        self.assertEqual(
            config["graphs"]["portfolio_agent"],
            "ai_option_runtime.agents.portfolio_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
