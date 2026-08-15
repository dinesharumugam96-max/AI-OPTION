import json
from pathlib import Path
import unittest


try:
    from langchain_core.messages import HumanMessage
    from ai_option_runtime.langgraph_app import graph
except ModuleNotFoundError as error:
    if error.name not in {"langgraph", "langchain_core"}:
        raise
    HumanMessage = None
    graph = None


class LangGraphApplicationTests(unittest.TestCase):
    def test_deployment_config_points_to_the_runtime_graph(self):
        repository_root = Path(__file__).resolve().parents[3]
        config = json.loads(
            (repository_root / "langgraph.json").read_text(encoding="utf-8")
        )

        self.assertEqual(config["dependencies"], ["./runtime"])

        self.assertEqual(
            config["graphs"]["ai_trading_copilot"],
            "ai_option_runtime.langgraph_app:graph",
        )

        self.assertEqual(
            config["graphs"]["knowledge_agent"],
            "ai_option_runtime.agents.knowledge_graph:graph",
        )

        self.assertEqual(config["env"], ".env")

    @unittest.skipUnless(graph is not None, "LangGraph dependency is unavailable")
    def test_graph_returns_simulation_only_chat_and_evidence(self):
        result = graph.invoke(
            {
                "messages": [
                    HumanMessage(
                        content="Run the admitted Phase 7 simulation only."
                    )
                ]
            }
        )

        evidence = result["simulation_result"]

        self.assertEqual(evidence["status"], "PASS")
        self.assertEqual(
            evidence["simulation_status"],
            "SIMULATED_ONLY",
        )
        self.assertEqual(
            evidence["broker_transmission_status"],
            "NOT_SENT_TO_BROKER",
        )
        self.assertEqual(
            evidence["execution_status"],
            "NOT_AN_EXECUTION",
        )
        self.assertIn(
            "SIMULATED_ONLY",
            result["messages"][-1].content,
        )
        self.assertIn(
            "NOT_SENT_TO_BROKER",
            result["messages"][-1].content,
        )


if __name__ == "__main__":
    unittest.main()