"""Failure-path tests for governed chat observability."""

from __future__ import annotations

import json
import unittest

from langchain_core.messages import HumanMessage

from ai_option_runtime.chat_observability import finalize_observability
from ai_option_runtime.langgraph_app import graph


class ChatObservabilityFailClosedTests(unittest.TestCase):
    """Verify trace summaries identify failure stages without leaking content."""

    def test_invalid_request_identifies_validation_failure(self):
        result = graph.invoke({})
        summary = result["trace_summary"]
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["observability_status"], "FAILED_CLOSED")
        self.assertEqual(summary["outcome"], "REJECTED")
        self.assertEqual(summary["failed_stage"], "request_validation")
        self.assertFalse(summary["workflow_executed"])
        self.assertTrue(all(summary["safety_invariants"].values()))

    def test_unknown_experiment_identifies_source_validation_failure(self):
        result = graph.invoke(
            {
                "messages": [HumanMessage(content="Run the simulation")],
                "experiment_id": "UNKNOWN-EXPERIMENT",
            }
        )
        summary = result["trace_summary"]
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["observability_status"], "FAILED_CLOSED")
        self.assertEqual(summary["intent"], "ADVISORY_SIMULATION")
        self.assertTrue(summary["workflow_executed"])
        self.assertEqual(summary["failed_stage"], "source_validation")
        self.assertTrue(all(summary["safety_invariants"].values()))

    def test_unsafe_final_state_is_marked_failed_closed(self):
        state = {
            "status": "COMPLETE",
            "chat_intent": "ADVISORY_SIMULATION",
            "chat_validation_status": "VALID",
            "intent_status": "CLASSIFIED",
            "chat_task_status": "BUILT",
            "source_validation_status": "PASS",
            "response_generation_status": "GENERATED",
            "response_audit_status": "PASS",
            "chat_audit_status": "PASS",
            "broker_transmission_status": "SENT_TO_BROKER",
            "real_order_status": "NOT_CREATED",
            "real_portfolio_mutation_status": "NOT_PERFORMED",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
            "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
            "trace_tags": [],
            "trace_context": {},
        }
        result = finalize_observability(state)
        self.assertEqual(result["observability_status"], "FAILED_CLOSED")
        self.assertEqual(result["trace_summary"]["failed_stage"], "safety_invariants")
        self.assertFalse(
            result["trace_summary"]["safety_invariants"][
                "broker_transmission_status"
            ]
        )

    def test_rejected_trace_contains_no_user_message_content(self):
        secret = "private-account-value-12345"
        result = graph.invoke(
            {
                "messages": [HumanMessage(content=secret)],
                "experiment_id": None,
            }
        )
        observability = json.dumps(
            {
                "trace_context": result["trace_context"],
                "audit_events": result["audit_events"],
                "trace_summary": result["trace_summary"],
                "langsmith_trace": result["langsmith_trace"],
            },
            sort_keys=True,
        )
        self.assertNotIn(secret, observability)
        self.assertEqual(result["observability_status"], "FAILED_CLOSED")

    def test_failure_timeline_remains_sequential_and_complete(self):
        result = graph.invoke({})
        events = result["audit_events"]
        self.assertEqual(len(events), 8)
        self.assertEqual(
            [event["sequence"] for event in events],
            list(range(1, 9)),
        )
        self.assertIn("FAILED", {event["outcome"] for event in events})
        self.assertIn("SKIPPED", {event["outcome"] for event in events})


if __name__ == "__main__":
    unittest.main()
