"""End-to-end education and payoff-visualization chat tests."""

from __future__ import annotations

from copy import deepcopy
import unittest

from langchain_core.messages import HumanMessage

from ai_option_runtime.educational_chat_graph import audit_educational_response
from ai_option_runtime.langgraph_app import graph
from ai_option_runtime.strategy_payoff import IRON_CONDOR, payoff_at_expiry


class EducationalChatWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.explanation = graph.invoke(
            {"messages": [HumanMessage(content="iron condor explain")]}
        )
        cls.chart = graph.invoke(
            {
                "messages": [
                    HumanMessage(content="show iron condor payoff chart")
                ]
            }
        )
        cls.open_interest = graph.invoke(
            {"messages": [HumanMessage(content="what is option interest?")]}
        )

    def test_exact_strategy_request_uses_education_not_simulation(self):
        result = self.explanation
        self.assertEqual(result["chat_intent"], "STRATEGY_EDUCATION")
        self.assertEqual(result["chat_task_status"], "BUILT_EDUCATIONAL")
        self.assertEqual(result["response_scope_status"], "EDUCATION_ONLY")
        self.assertEqual(result["simulation_result"]["status"], "NOT_RUN")
        self.assertEqual(result["status"], "COMPLETE")

    def test_strategy_response_is_grounded_and_chief_owned(self):
        response = self.explanation["chat_result"]
        self.assertEqual(
            response["response_contract"],
            "GOVERNED_EDUCATIONAL_RESPONSE_V1",
        )
        self.assertEqual(response["orchestration"]["owner"], "AGT-CHIEF-001")
        self.assertEqual(
            response["orchestration"]["specialists"],
            ["AGT-KNW-001", "AGT-LRN-001"],
        )
        self.assertTrue(response["citation_package"])
        self.assertTrue(response["knowledge_snapshot_version"])
        self.assertTrue(response["knowledge_snapshot_hash"])

    def test_strategy_response_explains_payoff_and_risk(self):
        response = self.explanation["chat_result"]
        lesson = response["lesson"]
        self.assertEqual(lesson["strategy_name"], "Iron Condor")
        self.assertEqual(lesson["maximum_profit"], "2 price units")
        self.assertEqual(lesson["maximum_loss"], "3 price units")
        self.assertEqual(lesson["break_evens"], [93.0, 107.0])
        self.assertIn("negative gamma", lesson["greek_profile"])
        self.assertTrue(lesson["primary_risks"])

    def test_chart_request_returns_render_ready_exact_data(self):
        self.assertEqual(self.chart["chat_intent"], "PAYOFF_VISUALIZATION")
        visualization = self.chart["chat_result"]["payoff_visualization"]
        self.assertEqual(visualization["visualization_status"], "RENDER_READY")
        self.assertEqual(
            visualization["visualization_type"],
            "EXPIRY_PAYOFF_LINE_CHART",
        )
        self.assertTrue(visualization["series"][0]["points"])
        self.assertIn("xychart-beta", visualization["mermaid"])
        self.assertEqual(visualization["break_evens"], [93.0, 107.0])

    def test_iron_condor_payoff_math(self):
        expected = {
            80.0: -3.0,
            90.0: -3.0,
            93.0: 0.0,
            95.0: 2.0,
            100.0: 2.0,
            105.0: 2.0,
            107.0: 0.0,
            110.0: -3.0,
            120.0: -3.0,
        }
        for underlying, profit_loss in expected.items():
            with self.subTest(underlying=underlying):
                self.assertEqual(
                    payoff_at_expiry(IRON_CONDOR, underlying),
                    profit_loss,
                )

    def test_greek_question_returns_a_clean_educational_answer(self):
        result = graph.invoke(
            {"messages": [HumanMessage(content="what is option delta?")]}
        )
        self.assertEqual(result["chat_intent"], "GREEKS_EDUCATION")
        self.assertEqual(result["chat_result"]["topic"], "Delta")
        self.assertIn("directional exposure", result["user_response"])
        self.assertEqual(result["simulation_result"]["status"], "NOT_RUN")

    def test_option_interest_alias_returns_open_interest_answer(self):
        result = self.open_interest
        response = result["chat_result"]
        lesson = response["lesson"]
        text = result["user_response"]

        self.assertEqual(result["chat_intent"], "KNOWLEDGE_EXPLANATION")
        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(response["topic"], "Open Interest")
        self.assertEqual(lesson["topic"], "Open Interest")
        self.assertEqual(lesson["resolved_query"], "Open Interest")
        self.assertEqual(lesson["query_resolution_status"], "NORMALIZED_ALIAS")
        self.assertEqual(lesson["relevance_status"], "FOCUSED")
        self.assertIn("Open Interest", text)
        self.assertIn("outstanding", text.casefold())
        self.assertIn("contracts", text.casefold())
        self.assertNotIn("central idea of the book", text.casefold())
        self.assertNotIn("variance premium", text.casefold())
        self.assertNotIn("meta risks", text.casefold())
        self.assertTrue(response["citation_package"])
        self.assertEqual(result["simulation_result"]["status"], "NOT_RUN")

    def test_educational_output_has_all_safety_markers(self):
        text = self.explanation["user_response"]
        for marker in (
            "EDUCATION_ONLY_NOT_FINANCIAL_ADVICE",
            "NOT_SENT_TO_BROKER",
            "NOT_EXECUTABLE",
            "NOT_AN_EXECUTION",
            "NO_REAL_MUTATION_PERFORMED",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, text)

    def test_educational_observability_marks_workflow_kind(self):
        summary = self.explanation["trace_summary"]
        self.assertTrue(summary["workflow_executed"])
        self.assertEqual(summary["workflow_kind"], "EDUCATIONAL")

    def test_missing_chart_data_fails_educational_audit(self):
        state = deepcopy(self.chart)
        state["result"]["payoff_visualization"]["series"] = []
        audit = audit_educational_response(state)
        self.assertEqual(audit["response_audit_status"], "FAILED")
        self.assertIn(
            "payoff_visualization.data",
            audit["educational_error"]["message"],
        )

    def test_missing_education_safety_marker_fails_audit(self):
        state = deepcopy(self.explanation)
        state["user_response"] = state["user_response"].replace(
            "EDUCATION_ONLY_NOT_FINANCIAL_ADVICE", ""
        )
        audit = audit_educational_response(state)
        self.assertEqual(audit["response_audit_status"], "FAILED")
        self.assertIn(
            "user_response.EDUCATION_ONLY_NOT_FINANCIAL_ADVICE",
            audit["educational_error"]["message"],
        )


if __name__ == "__main__":
    unittest.main()
