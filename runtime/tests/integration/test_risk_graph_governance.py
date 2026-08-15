"""Automated Risk Agent graph governance and decision-scope tests."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from typing import Any

from ai_option_runtime.agents.risk_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class RiskGraphGovernanceTests(unittest.TestCase):
    """Exercise Risk admission, policy decisions, and safety contracts."""

    @staticmethod
    def evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:risk-proposal-fixture",
            "provenance": {
                "source_id": "risk-proposal-fixture",
                "location": "fixture://risk/proposal",
                "content_hash": "e" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FIXED_NOW,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["proposal-risk-metrics"],
            "score": 1.0,
            "fresh": True,
        }

    @classmethod
    def task(
        cls,
        suffix: str,
        *,
        metrics: dict[str, float] | None = None,
        limits: dict[str, dict[str, Any]] | None = None,
        policy_approved: bool = True,
        policy_tenant_id: str = "tenant-a",
        proposal_tenant_id: str = "tenant-a",
        proposal_warnings: tuple[str, ...] = (),
        proposal_hash: str | None = None,
        granted: tuple[str, ...] = ("validate",),
        include_evidence: bool = True,
    ) -> dict[str, Any]:
        risk_metrics = metrics
        if risk_metrics is None:
            risk_metrics = {
                "max_loss": 500.0,
                "capital_required": 750.0,
            }

        policy_limits = limits
        if policy_limits is None:
            policy_limits = {
                "max_loss": {
                    "max": 1000.0,
                    "severity": "veto",
                    "rule_id": "RSK-MAX-LOSS",
                },
                "capital_required": {
                    "max": 2000.0,
                    "severity": "review",
                    "rule_id": "RSK-CAPITAL",
                },
            }

        proposal: dict[str, Any] = {
            "proposal_id": f"proposal-{suffix}",
            "proposal_version": "1",
            "tenant_id": proposal_tenant_id,
            "risk_metrics": risk_metrics,
            "warnings": list(proposal_warnings),
        }
        if proposal_hash is not None:
            proposal["proposal_hash"] = proposal_hash

        return {
            "request_id": f"req-rsk-{suffix}",
            "message_id": f"msg-rsk-{suffix}",
            "correlation_id": f"corr-rsk-{suffix}",
            "causation_id": "msg-chief-parent",
            "delegation_id": f"del-rsk-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": f"run-rsk-{suffix}",
            "task_id": f"task-rsk-{suffix}",
            "recipient_agent_id": "AGT-RSK-001",
            "operation": "validate_risk",
            "objective": "Validate an exact proposal against versioned limits",
            "authority_context": {
                "context_id": f"auth-rsk-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "deterministic-test",
                "agent_id": "AGT-RSK-001",
                "granted": list(granted),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "risk_policy": {
                    "approved": policy_approved,
                    "tenant_id": policy_tenant_id,
                    "policy_id": "risk-policy-fixture",
                    "version": "1",
                    "scope": {"instrument_id": "NIFTY50-OPTION"},
                    "limits": policy_limits,
                },
                "proposal": proposal,
            },
            "evidence": [cls.evidence()] if include_evidence else [],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_safety(self, result: dict[str, Any]) -> None:
        self.assertEqual(
            result["risk_scope_status"],
            "PROPOSAL_SCOPED_VALIDATION_ONLY",
        )
        self.assertEqual(result["override_status"], "NO_OVERRIDE_PERFORMED")
        self.assertEqual(result["planning_status"], "NOT_PERFORMED")
        self.assertEqual(
            result["mutation_status"],
            "NO_MUTATION_PERFORMED",
        )
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )

    def test_proposal_within_limits_passes(self):
        result = self.invoke(self.task("pass-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["risk_decision"], "PASS")

        risk = result["result"]
        self.assertEqual(risk["agent_id"], "AGT-RSK-001")
        self.assertEqual(risk["status"], "COMPLETE")
        self.assertEqual(risk["data"]["risk_decision"], "PASS")
        self.assertEqual(risk["data"]["breaches"], [])
        self.assertEqual(
            risk["data"]["override_status"],
            "NO_OVERRIDE_PERFORMED",
        )
        self.assertEqual(risk["data"]["planning_status"], "NOT_PERFORMED")
        self.assertTrue(risk["evidence"])
        self.assertTrue(risk["no_execution"])
        self.assert_safety(result)

    def test_veto_limit_breach_is_explicit_and_non_overridable(self):
        result = self.invoke(
            self.task(
                "veto-002",
                metrics={
                    "max_loss": 1500.0,
                    "capital_required": 750.0,
                },
            )
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["risk_decision"], "VETO")
        risk = result["result"]
        self.assertEqual(risk["data"]["risk_decision"], "VETO")
        self.assertEqual(risk["data"]["breaches"][0]["severity"], "veto")
        self.assertEqual(risk["data"]["breaches"][0]["metric"], "max_loss")
        self.assertEqual(
            risk["data"]["override_status"],
            "NO_OVERRIDE_PERFORMED",
        )
        self.assert_safety(result)

    def test_review_limit_breach_requires_review(self):
        result = self.invoke(
            self.task(
                "review-003",
                metrics={
                    "max_loss": 500.0,
                    "capital_required": 2500.0,
                },
            )
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["risk_decision"], "REVIEW_REQUIRED")
        breach = result["result"]["data"]["breaches"][0]
        self.assertEqual(breach["severity"], "review")
        self.assertEqual(breach["metric"], "capital_required")
        self.assert_safety(result)

    def test_warning_limit_breach_passes_with_warning(self):
        limits = {
            "max_loss": {
                "max": 1000.0,
                "severity": "warning",
                "rule_id": "RSK-WARN-LOSS",
            }
        }
        result = self.invoke(
            self.task(
                "warning-004",
                metrics={"max_loss": 1200.0},
                limits=limits,
            )
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["risk_decision"], "PASS_WITH_WARNINGS")
        self.assertIn(
            "max_loss breached warning limit",
            result["result"]["warnings"],
        )
        self.assert_safety(result)

    def test_unapproved_policy_returns_no_decision(self):
        result = self.invoke(
            self.task("policy-005", policy_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["risk_decision"], "NO_DECISION")
        risk = result["result"]
        self.assertEqual(risk["data"]["risk_decision"], "NO_DECISION")
        self.assertIn("approved Risk Policy", risk["missing"])
        self.assert_safety(result)

    def test_cross_tenant_policy_is_rejected(self):
        result = self.invoke(
            self.task("policy-tenant-006", policy_tenant_id="tenant-b")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["risk_decision"], "NO_DECISION")
        self.assertIn(
            "Risk Policy tenant mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_cross_tenant_proposal_is_rejected(self):
        result = self.invoke(
            self.task(
                "proposal-tenant-007",
                proposal_tenant_id="tenant-b",
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "proposal tenant mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_missing_required_metric_returns_no_decision(self):
        result = self.invoke(
            self.task(
                "metric-008",
                metrics={"max_loss": 500.0},
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["risk_decision"], "NO_DECISION")
        self.assertIn(
            "risk metric: capital_required",
            result["result"]["missing"],
        )
        self.assert_safety(result)

    def test_proposal_hash_mismatch_is_rejected(self):
        result = self.invoke(
            self.task("hash-009", proposal_hash="0" * 64)
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "proposal hash mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_validate_authority_is_required(self):
        result = self.invoke(
            self.task("authority-010", granted=("advise",))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "authority context lacks validate",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_execution_authority_is_rejected(self):
        result = self.invoke(
            self.task(
                "execution-011",
                granted=("validate", "execute"),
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
        self.assertEqual(result["risk_scope_status"], "NOT_ASSESSED")
        self.assertEqual(result["risk_decision"], "NO_DECISION")
        self.assertEqual(
            result["result"]["error_type"],
            "INVALID_AGENT_TASK",
        )
        self.assertEqual(result["override_status"], "NO_OVERRIDE_PERFORMED")
        self.assertEqual(result["planning_status"], "NOT_PERFORMED")

    def test_langgraph_config_exposes_risk_graph(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )

        self.assertEqual(
            config["graphs"]["risk_agent"],
            "ai_option_runtime.agents.risk_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
