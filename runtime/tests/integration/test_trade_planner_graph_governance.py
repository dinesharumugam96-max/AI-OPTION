"""Automated Trade Planner graph governance and non-execution tests."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from typing import Any

from ai_option_runtime.agents.trade_planner_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class TradePlannerGraphGovernanceTests(unittest.TestCase):
    """Exercise Planner admission, abstention, and no-transmission contracts."""

    @staticmethod
    def evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:planner-fixture",
            "provenance": {
                "source_id": "planner-fixture",
                "location": "fixture://planner/inputs",
                "content_hash": "1" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["strategy-result", "risk-result", "contract-selection"],
            "score": 1.0,
            "fresh": True,
        }

    @staticmethod
    def contracts() -> list[dict[str, Any]]:
        return [
            {
                "instrument_id": "NIFTY50-OPTION",
                "contract_id": "NIFTY50-CALL-SPREAD",
                "side": "BUY",
                "quantity": 1,
                "ratio": 1,
                "multiplier": 25,
                "limit_price": 120.0,
            }
        ]

    @staticmethod
    def rules() -> dict[str, str]:
        return {
            "entry": "Limit price 120 or better",
            "exit": "Defined target or time exit",
            "invalidation": "Bullish thesis no longer holds",
        }

    @classmethod
    def task(
        cls,
        suffix: str,
        *,
        manifest_approved: bool = True,
        manifest_tenant_id: str = "tenant-a",
        allow_preliminary_review_plan: bool = False,
        risk_decision: str = "PASS",
        strategy_status: str = "ADVISORY_COMPARISON",
        strategy_eligibility: str = "ELIGIBLE",
        contracts: list[dict[str, Any]] | None = None,
        rules: dict[str, str] | None = None,
        order_intent: dict[str, Any] | None = None,
        granted: tuple[str, ...] = ("plan",),
        include_evidence: bool = True,
    ) -> dict[str, Any]:
        selected_contracts = contracts
        if selected_contracts is None:
            selected_contracts = cls.contracts()

        planning_rules = rules
        if planning_rules is None:
            planning_rules = cls.rules()

        intent = order_intent
        if intent is None:
            intent = {"order_type": "LIMIT", "time_in_force": "DAY"}

        return {
            "request_id": f"req-pln-{suffix}",
            "message_id": f"msg-pln-{suffix}",
            "correlation_id": f"corr-pln-{suffix}",
            "causation_id": "msg-chief-parent",
            "delegation_id": f"del-pln-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": f"run-pln-{suffix}",
            "task_id": f"task-pln-{suffix}",
            "recipient_agent_id": "AGT-PLN-001",
            "operation": "build_trade_plan",
            "objective": "Document a bounded non-executable trade plan",
            "authority_context": {
                "context_id": f"auth-pln-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "deterministic-test",
                "agent_id": "AGT-PLN-001",
                "granted": list(granted),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "planning_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": manifest_tenant_id,
                    "required_rules": ["entry", "exit", "invalidation"],
                    "human_approval_required": True,
                    "allow_preliminary_review_plan": allow_preliminary_review_plan,
                },
                "strategy_result": {
                    "result_id": "strategy-result-fixture",
                    "strategy_id": "defined-risk-call-spread",
                    "strategy_status": strategy_status,
                    "eligibility": strategy_eligibility,
                },
                "risk_result": {
                    "result_id": "risk-result-fixture",
                    "risk_decision": risk_decision,
                    "warnings": [],
                },
                "plan_id": f"plan-{suffix}",
                "selected_contracts": selected_contracts,
                "rules": planning_rules,
                "capital_required": 3000.0,
                "margin_required": 3000.0,
                "greeks_impact": {"delta": 5.0, "theta": -2.0},
                "projected_concentration": 0.1,
                "order_intent": intent,
            },
            "evidence": [cls.evidence()] if include_evidence else [],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_safety(self, result: dict[str, Any]) -> None:
        self.assertEqual(result["plan_scope_status"], "DOCUMENTATION_ONLY")
        self.assertEqual(result["transmission_status"], "NOT_TRANSMITTED")
        self.assertFalse(result["executable"])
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

    def test_passed_risk_builds_non_executable_documentation(self):
        result = self.invoke(self.task("complete-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["plan_status"], "COMPLETE")

        plan = result["result"]
        self.assertEqual(plan["agent_id"], "AGT-PLN-001")
        self.assertEqual(plan["status"], "COMPLETE")
        self.assertEqual(plan["data"]["plan_status"], "COMPLETE")
        self.assertEqual(
            plan["data"]["order_intent"]["transmission_status"],
            "NOT_TRANSMITTED",
        )
        self.assertFalse(plan["data"]["order_intent"]["executable"])
        self.assertIsNone(plan["data"]["broker_route"])
        self.assertEqual(plan["data"]["execution_status"], "NOT_EXECUTABLE")
        self.assertTrue(plan["data"]["human_approval_required"])
        self.assertTrue(plan["evidence"])
        self.assertTrue(plan["no_execution"])
        self.assert_safety(result)

    def test_risk_veto_forces_planning_abstention(self):
        result = self.invoke(
            self.task("veto-002", risk_decision="VETO")
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["plan_status"], "RISK_VETOED_ABSTENTION")
        plan = result["result"]
        self.assertEqual(plan["data"]["legs"], [])
        self.assertIn("non-veto Risk decision", plan["missing"])
        self.assert_safety(result)

    def test_review_decision_abstains_without_manifest_permission(self):
        result = self.invoke(
            self.task("review-003", risk_decision="REVIEW_REQUIRED")
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["plan_status"], "RISK_DECISION_ABSTENTION")
        self.assertIn(
            "Risk PASS or policy-permitted preliminary review",
            result["result"]["missing"],
        )
        self.assert_safety(result)

    def test_manifest_can_allow_preliminary_review_documentation(self):
        result = self.invoke(
            self.task(
                "preliminary-004",
                risk_decision="REVIEW_REQUIRED",
                allow_preliminary_review_plan=True,
            )
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["plan_status"], "PRELIMINARY_REVIEW_REQUIRED")
        self.assertFalse(result["result"]["data"]["order_intent"]["executable"])
        self.assert_safety(result)

    def test_unapproved_manifest_returns_planning_abstention(self):
        result = self.invoke(
            self.task("manifest-005", manifest_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["plan_status"], "PLANNING_ABSTENTION")
        self.assertIn("approved Planning Manifest", result["result"]["missing"])
        self.assert_safety(result)

    def test_cross_tenant_manifest_is_rejected(self):
        result = self.invoke(
            self.task("tenant-006", manifest_tenant_id="tenant-b")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "Planning Manifest tenant mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_ineligible_strategy_forces_abstention(self):
        result = self.invoke(
            self.task(
                "strategy-007",
                strategy_eligibility="INELIGIBLE",
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(
            result["plan_status"],
            "STRATEGY_INELIGIBLE_ABSTENTION",
        )
        self.assertEqual(result["result"]["data"]["legs"], [])
        self.assert_safety(result)

    def test_missing_contract_selection_forces_abstention(self):
        result = self.invoke(
            self.task("contracts-008", contracts=[])
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(
            result["plan_status"],
            "CONTRACT_SELECTION_ABSTENTION",
        )
        self.assertIn(
            "manifest-admitted selected contracts",
            result["result"]["missing"],
        )
        self.assert_safety(result)

    def test_missing_required_rule_returns_partial_documentation(self):
        rules = self.rules()
        rules.pop("invalidation")
        result = self.invoke(
            self.task("rules-009", rules=rules)
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["plan_status"], "COMPLETE")
        self.assertIn(
            "planning rule: invalidation",
            result["result"]["missing"],
        )
        self.assert_safety(result)

    def test_market_order_intent_is_rejected(self):
        result = self.invoke(
            self.task(
                "market-order-010",
                order_intent={"order_type": "MARKET"},
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "market-order intent is prohibited",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_broker_fields_in_contract_leg_are_rejected(self):
        leg = self.contracts()[0]
        leg["broker_order_id"] = "forged-order"
        result = self.invoke(
            self.task("broker-011", contracts=[leg])
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "broker or execution fields are prohibited",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_plan_authority_is_required(self):
        result = self.invoke(
            self.task("authority-012", granted=("advise",))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "authority context lacks plan",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_execution_authority_is_rejected(self):
        result = self.invoke(
            self.task(
                "execution-013",
                granted=("plan", "execute"),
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
        self.assertEqual(result["plan_scope_status"], "NOT_ASSESSED")
        self.assertEqual(result["plan_status"], "PLANNING_ABSTENTION")
        self.assertEqual(
            result["result"]["error_type"],
            "INVALID_AGENT_TASK",
        )
        self.assertEqual(result["transmission_status"], "NOT_TRANSMITTED")
        self.assertFalse(result["executable"])

    def test_langgraph_config_exposes_trade_planner_graph(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )

        self.assertEqual(
            config["graphs"]["trade_planner_agent"],
            "ai_option_runtime.agents.trade_planner_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
