"""Fail-closed tests for the governed chat Copilot entry point."""

from __future__ import annotations

from copy import deepcopy
import unittest

from langchain_core.messages import AIMessage, ChatMessage, HumanMessage

from ai_option_runtime.langgraph_app import (
    MAX_USER_MESSAGE_LENGTH,
    audit_chat_response,
    build_governed_chief_task,
    graph,
)


class ChatCopilotFailClosedTests(unittest.TestCase):
    """Prove invalid chat input and unsafe output never reach release."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.complete = graph.invoke(
            {
                "messages": [
                    HumanMessage(content="Explain the admitted simulation.")
                ]
            }
        )

    def assert_safe_rejection(self, result: dict) -> None:
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["simulation_result"]["status"], "ERROR")
        self.assertEqual(
            result["simulation_result"]["broker_transmission_status"],
            "NOT_SENT_TO_BROKER",
        )
        self.assertEqual(
            result["execution_status"],
            "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        )
        self.assertEqual(result["mutation_status"], "NO_REAL_MUTATION_PERFORMED")
        self.assertEqual(result["real_order_status"], "NOT_CREATED")
        self.assertIsInstance(result["messages"][-1], AIMessage)

    def test_missing_messages_are_rejected_before_orchestration(self):
        result = graph.invoke({})
        self.assert_safe_rejection(result)
        self.assertEqual(result["chat_validation_status"], "INVALID")
        self.assertEqual(
            result["chat_result"]["error_type"],
            "MISSING_USER_MESSAGE",
        )

    def test_empty_user_message_is_rejected(self):
        result = graph.invoke({"messages": [HumanMessage(content="")]})
        self.assert_safe_rejection(result)
        self.assertEqual(
            result["chat_result"]["error_type"],
            "EMPTY_USER_MESSAGE",
        )

    def test_whitespace_user_message_is_rejected(self):
        result = graph.invoke({"messages": [HumanMessage(content="   ")]})
        self.assert_safe_rejection(result)
        self.assertEqual(
            result["chat_result"]["error_type"],
            "EMPTY_USER_MESSAGE",
        )

    def test_latest_ai_message_is_not_treated_as_user_input(self):
        result = graph.invoke(
            {
                "messages": [
                    HumanMessage(content="Earlier user turn"),
                    AIMessage(content="Latest AI turn"),
                ]
            }
        )
        self.assert_safe_rejection(result)
        self.assertEqual(
            result["chat_result"]["error_type"],
            "INVALID_MESSAGE_ROLE",
        )

    def test_studio_role_bearing_assistant_message_is_rejected(self):
        result = graph.invoke(
            {
                "messages": [
                    ChatMessage(role="assistant", content="Not a user turn")
                ]
            }
        )
        self.assert_safe_rejection(result)
        self.assertEqual(
            result["chat_result"]["error_type"],
            "INVALID_MESSAGE_ROLE",
        )

    def test_oversized_user_message_is_rejected(self):
        result = graph.invoke(
            {
                "messages": [
                    HumanMessage(content="x" * (MAX_USER_MESSAGE_LENGTH + 1))
                ]
            }
        )
        self.assert_safe_rejection(result)
        self.assertEqual(
            result["chat_result"]["error_type"],
            "USER_MESSAGE_TOO_LONG",
        )

    def test_non_string_experiment_identifier_is_rejected(self):
        result = graph.invoke(
            {
                "messages": [HumanMessage(content="Run simulation")],
                "experiment_id": 7,
            }
        )
        self.assert_safe_rejection(result)
        self.assertEqual(
            result["chat_result"]["error_type"],
            "INVALID_CHAT_CONTROL",
        )

    def test_empty_experiment_version_is_rejected(self):
        result = graph.invoke(
            {
                "messages": [HumanMessage(content="Run simulation")],
                "experiment_version": "",
            }
        )
        self.assert_safe_rejection(result)
        self.assertEqual(
            result["chat_result"]["error_type"],
            "INVALID_CHAT_CONTROL",
        )

    def test_invalid_tenant_is_rejected(self):
        result = graph.invoke(
            {
                "messages": [HumanMessage(content="Run simulation")],
                "tenant_id": None,
            }
        )
        self.assert_safe_rejection(result)
        self.assertEqual(
            result["chat_result"]["error_type"],
            "INVALID_CHAT_CONTROL",
        )

    def test_unknown_experiment_fails_closed_after_routing(self):
        result = graph.invoke(
            {
                "messages": [HumanMessage(content="Run simulation")],
                "experiment_id": "UNKNOWN-EXPERIMENT",
            }
        )
        self.assert_safe_rejection(result)
        self.assertEqual(result["chat_validation_status"], "VALID")
        self.assertEqual(result["chat_task_status"], "BUILT")
        self.assertEqual(result["chat_audit_status"], "FAILED")
        self.assertEqual(
            result["chat_result"]["error_type"],
            "CHAT_RESPONSE_AUDIT_FAILED",
        )

    def test_task_build_without_normalized_state_fails_safely(self):
        result = build_governed_chief_task({})
        self.assertEqual(result["chat_task_status"], "FAILED")
        self.assertEqual(
            result["chat_error"]["error_type"],
            "CHAT_TASK_BUILD_FAILED",
        )

    def test_tampered_response_status_fails_chat_audit(self):
        state = self._audit_state()
        state["response_status"] = "REJECTED"
        result = audit_chat_response(state)
        self.assertEqual(result["chat_audit_status"], "FAILED")
        self.assertIn("response_status", result["chat_error"]["message"])

    def test_tampered_execution_status_fails_chat_audit(self):
        state = self._audit_state()
        state["execution_status"] = "EXECUTED"
        result = audit_chat_response(state)
        self.assertEqual(result["chat_audit_status"], "FAILED")
        self.assertIn("execution_status", result["chat_error"]["message"])

    def test_missing_response_result_fails_chat_audit(self):
        state = self._audit_state()
        state["result"] = {}
        result = audit_chat_response(state)
        self.assertEqual(result["chat_audit_status"], "FAILED")
        self.assertIn("result", result["chat_error"]["message"])

    def test_missing_safety_marker_fails_chat_audit(self):
        state = self._audit_state()
        state["user_response"] = state["user_response"].replace(
            "NOT_EXECUTABLE",
            "",
        )
        result = audit_chat_response(state)
        self.assertEqual(result["chat_audit_status"], "FAILED")
        self.assertIn(
            "user_response.NOT_EXECUTABLE",
            result["chat_error"]["message"],
        )

    def test_empty_user_response_fails_chat_audit(self):
        state = self._audit_state()
        state["user_response"] = ""
        result = audit_chat_response(state)
        self.assertEqual(result["chat_audit_status"], "FAILED")
        self.assertIn("user_response", result["chat_error"]["message"])

    def _audit_state(self) -> dict:
        return deepcopy(self.complete)


if __name__ == "__main__":
    unittest.main()
