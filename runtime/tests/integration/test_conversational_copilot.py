"""End-to-end offline conversational graph tests with injected providers."""

from __future__ import annotations

import json
import unittest

from langchain_core.messages import HumanMessage

from runtime.retrieval.result_builder import RetrievalResult
from runtime.schemas.evidence import EvidenceRef, Provenance

from ai_option_runtime.conversational_copilot_graph import (
    build_conversational_graph,
)
from ai_option_runtime.llm.conversation_memory import ConversationMemory


class ScriptedProvider:
    provider_id = "test.scripted"
    model_id = "test-model"

    def __init__(self, responses: list[str]) -> None:
        self.responses = list(responses)

    def complete(self, messages, *, json_mode=False):
        if not self.responses:
            raise AssertionError("no scripted response remains")
        return self.responses.pop(0)


class FakeRetrieval:
    knowledge_snapshot_version = "test-snapshot-v1"
    knowledge_snapshot_hash = "a" * 64

    def __init__(self) -> None:
        self.queries = []

    def retrieve(self, request):
        self.queries.append(request)
        return RetrievalResult(
            query_id=request.query_id,
            context=(
                "[master-glossary:knowledge_base/master/MASTER_GLOSSARY.md#chunk-1]\n"
                "Futures are standardized contracts that obligate the parties to transact "
                "at an agreed price on a future date.\n\n"
                "[master-mechanics:knowledge_base/master/MASTER_MARKET_MECHANICS.md#chunk-2]\n"
                "An option gives its buyer a right, but not an obligation, to buy or sell "
                "the underlying under the contract terms."
            ),
            evidence=(
                EvidenceRef(
                    evidence_id="evidence-futures",
                    provenance=Provenance(
                        source_id="master-glossary",
                        location="knowledge_base/master/MASTER_GLOSSARY.md#chunk-1",
                    ),
                    score=0.92,
                ),
                EvidenceRef(
                    evidence_id="evidence-options",
                    provenance=Provenance(
                        source_id="master-mechanics",
                        location="knowledge_base/master/MASTER_MARKET_MECHANICS.md#chunk-2",
                    ),
                    score=0.90,
                ),
            ),
            abstained=False,
        )


class ConversationalCopilotTests(unittest.TestCase):
    def test_compound_futures_options_question_is_synthesized_from_sources(self):
        provider = ScriptedProvider(
            [
                json.dumps(
                    {
                        "response_mode": "BOOK_GROUNDED",
                        "standalone_query": "Define and compare futures and options",
                        "concepts": ["Futures", "Options"],
                        "required_agents": ["AGT-KNW-001", "AGT-LRN-001"],
                        "needs_retrieval": True,
                        "needs_market_data": False,
                        "needs_clarification": False,
                        "clarification_question": None,
                        "answer_language": "English",
                    }
                ),
                (
                    "## Futures and Options\n\n"
                    "A futures contract creates an obligation for both parties. "
                    "An option gives the buyer a right without an obligation.\n\n"
                    "| Feature | Futures | Options |\n"
                    "|---|---|---|\n"
                    "| Buyer commitment | Obligation | Right, not obligation |"
                ),
            ]
        )
        retrieval = FakeRetrieval()
        graph = build_conversational_graph(
            provider=provider,
            retrieval=retrieval,
            memory=ConversationMemory(),
        )

        result = graph.invoke(
            {
                "messages": [
                    HumanMessage(content="what are futures & options?")
                ],
                "thread_id": "thread-fno",
                "tenant_id": "tenant-a",
            }
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["response_mode"], "BOOK_GROUNDED")
        self.assertEqual(result["response_audit_status"], "PASS")
        self.assertEqual(
            retrieval.queries[0].text,
            "Define and compare futures and options",
        )
        self.assertIn("Futures and Options", result["user_response"])
        self.assertIn("right without an obligation", result["user_response"])
        self.assertIn("### Sources", result["user_response"])
        self.assertIn("master-glossary", result["user_response"])
        self.assertIn("NOT_SENT_TO_BROKER", result["user_response"])
        self.assertNotIn("RSI", result["user_response"])
        self.assertNotIn("#chunk-", result["user_response"])

    def test_general_chat_does_not_require_retrieval(self):
        provider = ScriptedProvider(
            [
                json.dumps(
                    {
                        "response_mode": "GENERAL_CHAT",
                        "standalone_query": "Hello",
                        "concepts": [],
                        "required_agents": [],
                        "needs_retrieval": False,
                        "needs_market_data": False,
                        "needs_clarification": False,
                        "clarification_question": None,
                        "answer_language": "English",
                    }
                ),
                "Hello! What would you like to discuss?",
            ]
        )
        retrieval = FakeRetrieval()
        graph = build_conversational_graph(
            provider=provider,
            retrieval=retrieval,
            memory=ConversationMemory(),
        )

        result = graph.invoke(
            {
                "messages": [HumanMessage(content="hello")],
                "thread_id": "thread-general",
                "tenant_id": "tenant-a",
            }
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["response_mode"], "GENERAL_CHAT")
        self.assertEqual(retrieval.queries, [])
        self.assertEqual(
            result["user_response"],
            "Hello! What would you like to discuss?",
        )


if __name__ == "__main__":
    unittest.main()
