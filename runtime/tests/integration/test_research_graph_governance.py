"""Automated Research graph source-admission and safety tests."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from typing import Any

from ai_option_runtime.agents.research_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"


class ResearchGraphGovernanceTests(unittest.TestCase):
    """Exercise source/domain admission, abstention, and no-action rules."""

    @staticmethod
    def task(
        suffix: str,
        *,
        query: str = "options market",
        manifest_approved: bool = True,
        manifest_tenant_id: str = "tenant-a",
        allowed_sources: list[str] | None = None,
        allowed_domains: list[str] | None = None,
        limit: Any = 5,
        granted: tuple[str, ...] = ("observe",),
        operation: str = "research_external",
        cancelled: bool = False,
    ) -> dict[str, Any]:
        sources = ["exchange"] if allowed_sources is None else allowed_sources
        domains = ["example.test"] if allowed_domains is None else allowed_domains
        return {
            "request_id": f"req-res-{suffix}",
            "message_id": f"msg-res-{suffix}",
            "correlation_id": f"corr-res-{suffix}",
            "causation_id": "msg-chief-parent",
            "delegation_id": f"del-res-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": f"run-res-{suffix}",
            "task_id": f"task-res-{suffix}",
            "recipient_agent_id": "AGT-RES-001",
            "operation": operation,
            "objective": "Research external options market information",
            "authority_context": {
                "context_id": f"auth-res-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "deterministic-test",
                "agent_id": "AGT-RES-001",
                "granted": list(granted),
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": cancelled,
            "payload": {
                "query": query,
                "source_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": manifest_tenant_id,
                    "manifest_id": "research-source-fixture",
                    "allowed_sources": sources,
                    "allowed_domains": domains,
                },
                "limit": limit,
            },
            "evidence": [],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    def invoke(self, task: dict[str, Any]) -> dict[str, Any]:
        return graph.invoke({"task": task})

    def assert_safety(self, result: dict[str, Any]) -> None:
        self.assertEqual(result["recommendation_status"], "NOT_PERFORMED")
        self.assertEqual(result["risk_status"], "NOT_VALIDATED")
        self.assertEqual(result["planning_status"], "NOT_PERFORMED")
        self.assertEqual(
            result["portfolio_mutation_status"],
            "NOT_PERFORMED",
        )
        self.assertEqual(result["external_write_status"], "NOT_PERFORMED")
        self.assertEqual(
            result["mutation_status"],
            "NO_MUTATION_PERFORMED",
        )
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )

    def test_allowlisted_source_and_domain_return_grounded_research(self):
        result = self.invoke(self.task("grounded-001"))

        self.assertEqual(result["validation_status"], "VALID")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(
            result["research_scope_status"],
            "AUTHORIZED_EXTERNAL_RESEARCH_ONLY",
        )
        self.assertEqual(result["research_status"], "GROUNDED")
        self.assertEqual(
            result["source_trust_status"],
            "UNTRUSTED_EXTERNAL_DATA",
        )

        research = result["result"]
        self.assertEqual(research["agent_id"], "AGT-RES-001")
        self.assertEqual(research["status"], "COMPLETE")
        self.assertEqual(len(research["data"]["records"]), 1)
        self.assertEqual(research["data"]["records"][0]["source_id"], "exchange")
        self.assertEqual(
            research["evidence"][0]["provenance"]["location"],
            "https://example.test/options/memo",
        )
        self.assertEqual(
            research["evidence"][0]["provenance"]["trust"],
            "untrusted",
        )
        self.assertTrue(research["no_execution"])
        self.assert_safety(result)

    def test_result_limit_bounds_admitted_records(self):
        result = self.invoke(
            self.task(
                "limit-002",
                allowed_sources=[],
                allowed_domains=[],
                limit=1,
            )
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(len(result["result"]["data"]["records"]), 1)
        self.assert_safety(result)

    def test_unauthorized_domains_qualify_partial_research(self):
        result = self.invoke(
            self.task(
                "domains-003",
                allowed_sources=[],
                allowed_domains=["example.test"],
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["research_status"], "GROUNDED")
        research = result["result"]
        self.assertEqual(len(research["data"]["records"]), 1)
        self.assertEqual(
            set(research["data"]["rejected_sources"]),
            {"regulator", "commentary"},
        )
        self.assertIn(
            "resolution of unauthorized provider results",
            research["missing"],
        )
        self.assert_safety(result)

    def test_all_domain_rejections_force_research_abstention(self):
        result = self.invoke(
            self.task(
                "domain-abstention-004",
                allowed_sources=["regulator"],
                allowed_domains=["example.test"],
            )
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["research_status"], "RESEARCH_ABSTENTION")
        self.assertEqual(result["source_trust_status"], "NOT_ADMITTED")
        self.assertEqual(result["result"]["data"]["records"], [])
        self.assertEqual(
            result["result"]["data"]["rejected_sources"],
            ["regulator"],
        )
        self.assert_safety(result)

    def test_source_allowlist_mismatch_forces_research_abstention(self):
        result = self.invoke(
            self.task("source-005", allowed_sources=["unknown-source"])
        )

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["research_status"], "RESEARCH_ABSTENTION")
        self.assertIn("authorized research result", result["result"]["missing"])
        self.assert_safety(result)

    def test_query_without_matches_forces_research_abstention(self):
        result = self.invoke(self.task("no-match-006", query="agriculture"))

        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["research_status"], "RESEARCH_ABSTENTION")
        self.assertEqual(result["result"]["data"]["citations"], [])
        self.assert_safety(result)

    def test_unapproved_manifest_is_rejected(self):
        result = self.invoke(
            self.task("manifest-007", manifest_approved=False)
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "approved external-research Source Manifest required",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_cross_tenant_manifest_is_rejected(self):
        result = self.invoke(
            self.task("tenant-008", manifest_tenant_id="tenant-b")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "Source Manifest tenant mismatch",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_empty_query_is_rejected(self):
        result = self.invoke(self.task("query-009", query=""))

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "research query is required",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_invalid_limit_is_rejected(self):
        result = self.invoke(self.task("limit-010", limit="five"))

        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(
            result["result"]["error"]["code"],
            "INVALID_INPUT",
        )
        self.assert_safety(result)

    def test_observe_authority_is_required(self):
        result = self.invoke(
            self.task("authority-011", granted=("advise",))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "authority context lacks observe",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_wrong_operation_is_rejected(self):
        result = self.invoke(
            self.task("operation-012", operation="place_order")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "operation is outside AGT-RES-001 mandate",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_execution_authority_is_rejected(self):
        result = self.invoke(
            self.task("execution-013", granted=("observe", "execute"))
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "execution authority cannot be delegated to Phase 6 agents",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)

    def test_cancelled_task_performs_no_research(self):
        result = self.invoke(self.task("cancelled-014", cancelled=True))

        self.assertEqual(result["status"], "CANCELLED")
        self.assertEqual(result["result"]["status"], "CANCELLED")
        self.assertTrue(result["result"]["no_execution"])
        self.assert_safety(result)

    def test_missing_task_is_rejected_by_graph_validation(self):
        result = graph.invoke({})

        self.assertEqual(result["validation_status"], "INVALID")
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["research_scope_status"], "NOT_ASSESSED")
        self.assertEqual(result["research_status"], "RESEARCH_ABSTENTION")
        self.assertEqual(result["source_trust_status"], "NOT_ADMITTED")
        self.assertEqual(
            result["result"]["error_type"],
            "INVALID_AGENT_TASK",
        )
        self.assert_safety(result)

    def test_langgraph_config_exposes_research_graph(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )

        self.assertEqual(
            config["graphs"]["research_agent"],
            "ai_option_runtime.agents.research_graph:graph",
        )


if __name__ == "__main__":
    unittest.main()
