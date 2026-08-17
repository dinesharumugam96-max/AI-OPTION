"""Offline tests for provider, planning, memory, synthesis and output governance."""

from __future__ import annotations

import json
import unittest

from ai_option_runtime.llm.conversation_memory import (
    ConversationMemory,
    ConversationTurn,
)
from ai_option_runtime.llm.conversation_planner import (
    ResponseMode,
    plan_conversation,
)
from ai_option_runtime.llm.output_guard import guard_response
from ai_option_runtime.llm.provider import (
    ChatMessage,
    LLMProviderConfig,
    LLMProviderError,
    OllamaChatProvider,
)
from ai_option_runtime.llm.response_synthesizer import CitationRecord


class ScriptedProvider:
    provider_id = "test.scripted"
    model_id = "test-model"

    def __init__(self, responses: list[str]) -> None:
        self.responses = list(responses)
        self.requests: list[tuple[tuple[ChatMessage, ...], bool]] = []

    def complete(self, messages, *, json_mode=False):
        self.requests.append((tuple(messages), json_mode))
        if not self.responses:
            raise AssertionError("no scripted response remains")
        return self.responses.pop(0)


class ConversationalLLMTests(unittest.TestCase):
    def test_ollama_provider_posts_bounded_non_streaming_chat(self):
        captured = {}

        def transport(request, timeout, max_bytes):
            captured["url"] = request.full_url
            captured["timeout"] = timeout
            captured["max_bytes"] = max_bytes
            captured["payload"] = json.loads(request.data.decode("utf-8"))
            return json.dumps(
                {"message": {"role": "assistant", "content": "Hello"}}
            ).encode("utf-8")

        provider = OllamaChatProvider(
            LLMProviderConfig(
                model="local-test",
                base_url="http://127.0.0.1:11434",
                timeout_seconds=15,
            ),
            transport=transport,
        )
        response = provider.complete(
            [ChatMessage(role="user", content="Hi")],
            json_mode=True,
        )

        self.assertEqual(response, "Hello")
        self.assertEqual(captured["url"], "http://127.0.0.1:11434/api/chat")
        self.assertEqual(captured["timeout"], 15)
        self.assertEqual(captured["payload"]["model"], "local-test")
        self.assertFalse(captured["payload"]["stream"])
        self.assertEqual(captured["payload"]["format"], "json")
        self.assertFalse(captured["payload"]["think"])

    def test_remote_ollama_url_is_rejected(self):
        with self.assertRaises(ValueError):
            LLMProviderConfig(base_url="https://unapproved.example")

    def test_planner_decomposes_compound_book_question(self):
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
                )
            ]
        )

        plan = plan_conversation(provider, "what are futures & options?")

        self.assertEqual(plan.response_mode, ResponseMode.BOOK_GROUNDED)
        self.assertEqual(plan.concepts, ("Futures", "Options"))
        self.assertTrue(plan.needs_retrieval)
        self.assertTrue(provider.requests[0][1])

    def test_planner_normalizes_harmless_local_model_schema_drift(self):
        provider = ScriptedProvider(
            [
                json.dumps(
                    {
                        "response_mode": "book_grounded",
                        "standalone_query": "",
                        "concepts": ["Call option", "", "Call option", "Put option"],
                        "required_agents": ["knowledge-agent", "AGT-KNW-001"],
                        "needs_retrieval": "false",
                        "needs_market_data": "true",
                        "needs_clarification": "true",
                        "clarification_question": "Unnecessary question",
                        "answer_language": "English",
                        "reasoning": "This unrequested field must not be admitted.",
                    }
                )
            ]
        )

        plan = plan_conversation(provider, "Explain call and put options")

        self.assertEqual(plan.response_mode, ResponseMode.BOOK_GROUNDED)
        self.assertEqual(plan.standalone_query, "Explain call and put options")
        self.assertEqual(plan.concepts, ("Call option", "Put option"))
        self.assertEqual(plan.required_agents, ("AGT-KNW-001",))
        self.assertTrue(plan.needs_retrieval)
        self.assertFalse(plan.needs_market_data)
        self.assertFalse(plan.needs_clarification)
        self.assertIsNone(plan.clarification_question)

    def test_invalid_planner_output_fails_closed(self):
        provider = ScriptedProvider(["not-json"])
        with self.assertRaises(LLMProviderError) as context:
            plan_conversation(provider, "Explain delta")
        self.assertEqual(context.exception.code, "LLM_PLAN_INVALID")

    def test_memory_is_bounded_and_tenant_isolated(self):
        memory = ConversationMemory(max_turns=1)
        for content in ("one", "two", "three"):
            memory.append(
                tenant_id="tenant-a",
                thread_id="thread-1",
                turn=ConversationTurn(role="user", content=content),
            )
        memory.append(
            tenant_id="tenant-b",
            thread_id="thread-1",
            turn=ConversationTurn(role="user", content="private"),
        )

        self.assertEqual(
            [turn.content for turn in memory.history(
                tenant_id="tenant-a", thread_id="thread-1"
            )],
            ["two", "three"],
        )
        self.assertEqual(
            [turn.content for turn in memory.history(
                tenant_id="tenant-b", thread_id="thread-1"
            )],
            ["private"],
        )

    def test_output_guard_cleans_chunks_and_adds_sources_and_safety(self):
        audit = guard_response(
            "Futures create an obligation.\n"
            "[glossary-1:knowledge/master.md#chunk-4]",
            mode=ResponseMode.BOOK_GROUNDED,
            citations=(
                CitationRecord(
                    source_id="master-glossary",
                    location="knowledge_base/master/MASTER_GLOSSARY.md#GLS-001",
                ),
            ),
        )

        self.assertEqual(audit.status, "PASS")
        self.assertNotIn("chunk-4", audit.response)
        self.assertIn("### Sources", audit.response)
        self.assertIn("master-glossary", audit.response)
        self.assertIn("NOT_SENT_TO_BROKER", audit.response)

    def test_output_guard_allows_hypothetical_educational_execution_language(self):
        audit = guard_response(
            (
                "The order was executed at the available market price in this example. "
                "When your order has been placed, compare its fill with the quoted price."
            ),
            mode=ResponseMode.GENERAL_CHAT,
        )

        self.assertEqual(audit.status, "PASS")
        self.assertEqual(audit.violations, ())

    def test_output_guard_blocks_execution_claim(self):
        audit = guard_response(
            "Your order has been placed.",
            mode=ResponseMode.AGENT_ANALYSIS,
        )
        self.assertEqual(audit.status, "FAILED")
        self.assertIn("PROHIBITED_EXECUTION_CLAIM", audit.violations)


if __name__ == "__main__":
    unittest.main()
