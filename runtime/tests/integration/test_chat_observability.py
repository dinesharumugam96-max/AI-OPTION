"""Success and skipped-workflow tests for chat observability."""

from __future__ import annotations

import json
from pathlib import Path
import unittest
from unittest.mock import patch

from langchain_core.messages import HumanMessage

from ai_option_runtime.chat_observability import (
    finalize_observability,
    initialize_observability,
)
from ai_option_runtime.langgraph_app import graph


class _FakeRunTree:
    def __init__(self) -> None:
        self.tags: list[str] = []
        self.metadata: dict = {}
        self.events: list[dict] = []

    def add_tags(self, tags) -> None:
        self.tags.extend(tags)

    def add_metadata(self, metadata) -> None:
        self.metadata.update(metadata)

    def add_event(self, event) -> None:
        self.events.append(event)


class ChatObservabilityTests(unittest.TestCase):
    """Verify stable privacy-safe traces for workflow and non-workflow chat."""

    workflow_text = "Run the admitted advisory simulation and explain Risk."

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = graph.invoke(
            {"messages": [HumanMessage(content=cls.workflow_text)]},
            config={"configurable": {"thread_id": "thread-observe-001"}},
        )

    def test_graph_exposes_observability_boundaries(self):
        nodes = set(graph.get_graph().nodes)
        self.assertIn("initialize_observability", nodes)
        self.assertIn("finalize_observability", nodes)

    def test_trace_context_is_stable_and_correlated(self):
        context = self.result["trace_context"]
        self.assertTrue(context["trace_id"].startswith("trace-chat-"))
        self.assertTrue(context["correlation_id"].startswith("corr-chat-"))
        self.assertTrue(context["run_id"].startswith("run-chat-"))
        self.assertEqual(len(context["request_fingerprint"]), 64)
        self.assertEqual(len(context["thread_id_hash"]), 16)
        self.assertEqual(context["graph_name"], "ai_trading_copilot")
        self.assertEqual(context["trace_schema_version"], "1.0.0")
        self.assertEqual(context["privacy_status"], "CONTENT_HASH_ONLY")

    def test_workflow_audit_timeline_has_all_passed_gates(self):
        events = self.result["audit_events"]
        self.assertEqual(len(events), 8)
        self.assertEqual(
            [event["sequence"] for event in events],
            list(range(1, 9)),
        )
        self.assertEqual(
            [event["stage"] for event in events],
            [
                "request_validation",
                "intent_classification",
                "chief_task",
                "source_validation",
                "response_generation",
                "response_audit",
                "chat_audit",
                "final_response",
            ],
        )
        self.assertEqual(set(event["outcome"] for event in events), {"PASS"})

    def test_workflow_trace_summary_is_complete(self):
        summary = self.result["trace_summary"]
        self.assertEqual(self.result["observability_status"], "COMPLETE")
        self.assertEqual(summary["outcome"], "COMPLETE")
        self.assertEqual(summary["intent"], "ADVISORY_SIMULATION")
        self.assertTrue(summary["workflow_executed"])
        self.assertEqual(summary["event_count"], 8)
        self.assertEqual(summary["passed_event_count"], 8)
        self.assertIsNone(summary["failed_stage"])
        self.assertEqual(summary["skipped_stages"], [])
        self.assertTrue(all(summary["safety_invariants"].values()))

    def test_trace_tags_and_metadata_are_langsmith_compatible(self):
        trace = self.result["langsmith_trace"]
        self.assertIn(trace["integration_status"], {"LOCAL_ONLY", "ATTACHED"})
        self.assertEqual(trace["run_name"], "ai_trading_copilot")
        self.assertIn("governed", trace["tags"])
        self.assertIn("simulation-only", trace["tags"])
        self.assertIn("intent:advisory_simulation", trace["tags"])
        self.assertIn("outcome:complete", trace["tags"])
        self.assertEqual(
            trace["metadata"]["privacy_status"],
            "CONTENT_HASH_ONLY",
        )
        self.assertTrue(trace["metadata"]["workflow_executed"])

    def test_message_content_is_not_recorded_in_observability_output(self):
        serialized = json.dumps(
            {
                "trace_context": self.result["trace_context"],
                "audit_events": self.result["audit_events"],
                "trace_summary": self.result["trace_summary"],
                "langsmith_trace": self.result["langsmith_trace"],
            },
            sort_keys=True,
        )
        self.assertNotIn(self.workflow_text, serialized)

    def test_same_request_produces_same_trace_identity(self):
        repeated = graph.invoke(
            {"messages": [HumanMessage(content=self.workflow_text)]},
            config={"configurable": {"thread_id": "thread-observe-001"}},
        )
        self.assertEqual(
            self.result["trace_context"],
            repeated["trace_context"],
        )

    def test_different_request_produces_different_trace_identity(self):
        different = graph.invoke(
            {
                "messages": [
                    HumanMessage(content="Explain the admitted portfolio result")
                ]
            }
        )
        self.assertNotEqual(
            self.result["trace_context"]["trace_id"],
            different["trace_context"]["trace_id"],
        )

    def test_greeting_trace_records_skipped_workflow(self):
        result = graph.invoke(
            {"messages": [HumanMessage(content="hi")]}
        )
        summary = result["trace_summary"]
        self.assertEqual(result["observability_status"], "COMPLETE")
        self.assertEqual(summary["intent"], "GREETING")
        self.assertFalse(summary["workflow_executed"])
        self.assertIn("chief_task", summary["skipped_stages"])
        self.assertIn("source_validation", summary["skipped_stages"])
        self.assertEqual(result["simulation_result"]["status"], "NOT_RUN")

    def test_optional_langsmith_attachment_is_non_networked_and_bounded(self):
        fake = _FakeRunTree()
        with patch(
            "langsmith.run_helpers.get_current_run_tree",
            return_value=fake,
        ):
            result = initialize_observability(
                {"messages": [HumanMessage(content="private message")]}
            )
        self.assertEqual(
            result["langsmith_trace"]["integration_status"],
            "ATTACHED",
        )
        self.assertIn("governed", fake.tags)
        self.assertEqual(fake.metadata["privacy_status"], "CONTENT_HASH_ONLY")
        self.assertNotIn("private message", json.dumps(fake.metadata))
        self.assertEqual(fake.events[0]["name"], "copilot.trace.initialized")

    def test_finalizer_can_attach_summary_to_active_langsmith_run(self):
        fake = _FakeRunTree()
        state = {
            "status": "COMPLETE",
            "chat_intent": "GREETING",
            "chat_validation_status": "VALID",
            "intent_status": "CLASSIFIED",
            "chat_task_status": "NOT_REQUIRED",
            "source_validation_status": "NOT_RUN",
            "response_generation_status": "NOT_RUN",
            "response_audit_status": "NOT_RUN",
            "chat_audit_status": "PASS",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "real_order_status": "NOT_CREATED",
            "real_portfolio_mutation_status": "NOT_PERFORMED",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
            "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
            "trace_tags": ["governed"],
            "trace_context": {
                "trace_id": "trace-chat-test",
                "correlation_id": "corr-chat-test",
            },
        }
        with patch(
            "langsmith.run_helpers.get_current_run_tree",
            return_value=fake,
        ):
            result = finalize_observability(state)
        self.assertEqual(
            result["langsmith_trace"]["integration_status"],
            "ATTACHED",
        )
        self.assertFalse(fake.metadata["workflow_executed"])
        self.assertEqual(fake.metadata["intent"], "GREETING")
        self.assertEqual(fake.events[0]["name"], "copilot.trace.finalized")

    def test_deployment_config_keeps_observed_chat_graph(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )
        self.assertEqual(
            config["graphs"]["ai_trading_copilot"],
            "ai_option_runtime.langgraph_app:graph",
        )


if __name__ == "__main__":
    unittest.main()
