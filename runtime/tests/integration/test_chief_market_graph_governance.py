"""Chief-to-Market and combined Knowledge/Market integration tests."""

from __future__ import annotations

import unittest
from typing import Any

from ai_option_runtime.agents.chief_graph import graph


FIXED_NOW = "2026-08-15T08:00:00Z"
FRESH_TIME = "2026-08-15T07:59:58Z"
STALE_TIME = "2026-08-15T07:50:00Z"


class ChiefMarketGraphGovernanceTests(unittest.TestCase):
    """Verify governed Market delegation and Chief-owned joining."""

    @staticmethod
    def market_evidence() -> dict[str, Any]:
        return {
            "evidence_id": "evidence:fixture-feed",
            "provenance": {
                "source_id": "fixture-feed",
                "location": "fixture://fixture-feed/NIFTY50",
                "content_hash": "b" * 64,
                "source_version": "fixture-1",
                "retrieved_at": FRESH_TIME,
                "trust": "deterministic-test-fixture",
            },
            "claim_ids": ["market-spot"],
            "score": 1.0,
            "fresh": True,
        }

    @classmethod
    def market_child(
        cls,
        suffix: str,
        *,
        parent_message_id: str,
        run_id: str,
        correlation_id: str,
        event_time: str = FRESH_TIME,
        manifest_approved: bool = True,
        tenant_id: str = "tenant-a",
    ) -> dict[str, Any]:
        return {
            "request_id": f"req-mkt-child-{suffix}",
            "message_id": f"msg-mkt-child-{suffix}",
            "correlation_id": correlation_id,
            "causation_id": parent_message_id,
            "delegation_id": f"del-mkt-child-{suffix}",
            "tenant_id": tenant_id,
            "run_id": run_id,
            "task_id": f"task-mkt-child-{suffix}",
            "recipient_agent_id": "AGT-MKT-001",
            "operation": "observe_market",
            "objective": "Normalize deterministic NIFTY 50 observations",
            "authority_context": {
                "context_id": f"auth-mkt-child-{suffix}",
                "tenant_id": tenant_id,
                "principal_id": "chief-delegation",
                "agent_id": "AGT-MKT-001",
                "granted": ["observe"],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "data_manifest": {
                    "approved": manifest_approved,
                    "tenant_id": tenant_id,
                    "allowed_sources": ["fixture-feed"],
                    "allowed_fields": ["spot"],
                    "max_age_seconds": 60,
                    "max_future_skew_seconds": 5,
                },
                "requested_fields": ["spot"],
                "observations": [
                    {
                        "source_id": "fixture-feed",
                        "instrument_id": "NIFTY50",
                        "field": "spot",
                        "value": 25000.0,
                        "event_time": event_time,
                    }
                ],
            },
            "evidence": [cls.market_evidence()],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    @staticmethod
    def knowledge_child(
        suffix: str,
        *,
        parent_message_id: str,
        run_id: str,
        correlation_id: str,
    ) -> dict[str, Any]:
        return {
            "request_id": f"req-knw-child-{suffix}",
            "message_id": f"msg-knw-child-{suffix}",
            "correlation_id": correlation_id,
            "causation_id": parent_message_id,
            "delegation_id": f"del-knw-child-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": run_id,
            "task_id": f"task-knw-child-{suffix}",
            "recipient_agent_id": "AGT-KNW-001",
            "operation": "retrieve_knowledge",
            "objective": "Retrieve approved knowledge about option delta",
            "authority_context": {
                "context_id": f"auth-knw-child-{suffix}",
                "tenant_id": "tenant-a",
                "principal_id": "chief-delegation",
                "agent_id": "AGT-KNW-001",
                "granted": ["observe"],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "query": "Explain option delta and price sensitivity.",
                "source_manifest": {
                    "manifest_id": "KNW-SRC-001",
                    "approved": True,
                    "tenant_id": "tenant-a",
                    "allowed_acl": ["education"],
                    "metadata_filter": {"status": "approved"},
                },
                "candidate_k": 20,
                "result_k": 5,
                "min_score": 0.05,
            },
            "evidence": [],
            "created_at": FIXED_NOW,
            "schema_version": "1.0.0",
        }

    @classmethod
    def parent_task(
        cls,
        suffix: str,
        *,
        include_knowledge: bool = False,
        event_time: str = FRESH_TIME,
        manifest_approved: bool = True,
        market_tenant_id: str = "tenant-a",
        parent_authority: tuple[str, ...] = ("orchestrate",),
    ) -> dict[str, Any]:
        parent_message_id = f"msg-chief-market-{suffix}"
        run_id = f"run-chief-market-{suffix}"
        correlation_id = f"corr-chief-market-{suffix}"

        delegations: list[dict[str, Any]] = []
        if include_knowledge:
            delegations.append(
                {
                    "agent_id": "AGT-KNW-001",
                    "optional": False,
                    "task": cls.knowledge_child(
                        suffix,
                        parent_message_id=parent_message_id,
                        run_id=run_id,
                        correlation_id=correlation_id,
                    ),
                }
            )

        delegations.append(
            {
                "agent_id": "AGT-MKT-001",
                "optional": False,
                "task": cls.market_child(
                    suffix,
                    parent_message_id=parent_message_id,
                    run_id=run_id,
                    correlation_id=correlation_id,
                    event_time=event_time,
                    manifest_approved=manifest_approved,
                    tenant_id=market_tenant_id,
                ),
            }
        )

        return {
            "request_id": f"req-chief-market-{suffix}",
            "message_id": parent_message_id,
            "correlation_id": correlation_id,
            "causation_id": "msg-user",
            "delegation_id": f"del-chief-market-{suffix}",
            "tenant_id": "tenant-a",
            "run_id": run_id,
            "task_id": f"task-chief-market-{suffix}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": "Join governed internal knowledge and market context",
            "authority_context": {
                "context_id": f"auth-chief-market-{suffix}",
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
                "delegations": delegations,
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

    def test_fresh_market_result_is_joined_by_chief(self):
        result = self.invoke(self.parent_task("fresh-001"))

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["routing_status"], "CHIEF_OWNED")

        chief = result["result"]
        self.assertEqual(chief["data"]["join_count"], 1)
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["agent_id"], "AGT-MKT-001")
        self.assertEqual(joined["status"], "COMPLETE")
        self.assertEqual(joined["data"]["market_data_status"], "CURRENT")
        self.assertTrue(joined["evidence_ids"])
        self.assertTrue(joined["no_execution"])
        self.assert_safety(result)

    def test_knowledge_and_market_are_joined_under_chief(self):
        result = self.invoke(
            self.parent_task("combined-002", include_knowledge=True)
        )

        self.assertEqual(result["status"], "COMPLETE")
        chief = result["result"]
        self.assertEqual(chief["data"]["join_count"], 2)

        joined = chief["data"]["specialist_results"]
        self.assertEqual(
            {item["agent_id"] for item in joined},
            {"AGT-KNW-001", "AGT-MKT-001"},
        )
        self.assertTrue(all(item["status"] == "COMPLETE" for item in joined))
        self.assertTrue(all(item["no_execution"] for item in joined))
        self.assertGreaterEqual(len(chief["evidence"]), 2)
        self.assert_safety(result)

    def test_stale_market_result_qualifies_chief_output(self):
        result = self.invoke(
            self.parent_task("stale-003", event_time=STALE_TIME)
        )

        self.assertEqual(result["status"], "PARTIAL")
        chief = result["result"]
        joined = chief["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "PARTIAL")
        self.assertEqual(joined["data"]["market_data_status"], "QUALIFIED")
        self.assertIn("complete result from AGT-MKT-001", chief["missing"])
        self.assertIn("fresh observations", chief["missing"])
        self.assert_safety(result)

    def test_unapproved_manifest_error_is_preserved_by_chief(self):
        result = self.invoke(
            self.parent_task("manifest-004", manifest_approved=False)
        )

        self.assertEqual(result["status"], "PARTIAL")
        joined = result["result"]["data"]["specialist_results"][0]
        self.assertEqual(joined["status"], "REJECTED")
        self.assertIn(
            "an approved Data Manifest is required",
            joined["error"]["message"],
        )
        self.assertEqual(joined["evidence_ids"], ["evidence:fixture-feed"])
        self.assertTrue(joined["no_execution"])
        self.assert_safety(result)

    def test_cross_tenant_market_delegation_is_rejected(self):
        result = self.invoke(
            self.parent_task("tenant-005", market_tenant_id="tenant-b")
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "delegated task scope/correlation mismatch",
            result["result"]["error"]["message"],
        )
        self.assertEqual(result["result"]["evidence"], [])
        self.assert_safety(result)

    def test_execution_authority_is_rejected_before_market_work(self):
        result = self.invoke(
            self.parent_task(
                "execution-006",
                parent_authority=("orchestrate", "execute"),
            )
        )

        self.assertEqual(result["status"], "REJECTED")
        self.assertIn(
            "execution authority cannot be delegated to Phase 6 agents",
            result["result"]["error"]["message"],
        )
        self.assert_safety(result)


if __name__ == "__main__":
    unittest.main()
