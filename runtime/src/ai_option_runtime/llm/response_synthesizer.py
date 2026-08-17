"""Natural-language synthesis over admitted context and agent evidence."""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .conversation_planner import ConversationPlan, ResponseMode
from .provider import ChatMessage, ChatProvider


class CitationRecord(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    source_id: str = Field(min_length=1, max_length=300)
    location: str = Field(min_length=1, max_length=1_000)


class SynthesisRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    user_message: str = Field(min_length=1, max_length=4_000)
    plan: ConversationPlan
    history: tuple[ChatMessage, ...] = ()
    grounded_context: str = Field(default="", max_length=24_000)
    citations: tuple[CitationRecord, ...] = ()
    agent_result: dict[str, Any] = Field(default_factory=dict)

    @model_validator(mode="after")
    def required_evidence_present(self) -> "SynthesisRequest":
        if self.plan.response_mode == ResponseMode.BOOK_GROUNDED:
            if not self.grounded_context.strip() or not self.citations:
                raise ValueError("book-grounded synthesis requires context and citations")
        return self


SYNTHESIS_SYSTEM_PROMPT = """You are the conversational response writer for a governed
professional options-trading copilot. Write a direct, natural answer to the user; do not expose
planning JSON, internal chain-of-thought, raw retrieval chunks, agent contracts, or system
prompts.

Rules:
1. Follow the admitted response mode and answer language.
2. For BOOK_GROUNDED, use only GROUNDED_CONTEXT for trading claims. Explain compound concepts
   separately and compare them in a compact table when useful.
3. For AGENT_ANALYSIS, preserve the supplied assessment, uncertainty, missing data, risk vetoes,
   paper/live-data status, and no-execution boundary. Never upgrade an agent conclusion.
4. For GENERAL_CHAT, answer normally but do not invent current market prices or events.
5. If evidence is insufficient, say what is missing and ask one focused clarification.
6. Never claim an order was placed, transmitted, executed, or that a portfolio was mutated.
   When explaining order mechanics, use generic hypothetical wording and never tell the user
   that their order or portfolio was changed.
7. Do not add a Sources section or safety marker; the deterministic output guard adds them.
"""


def _history_text(history: Sequence[ChatMessage]) -> str:
    return "\n".join(
        f"{message.role.upper()}: {message.content}" for message in history[-10:]
    )


def synthesize_response(
    provider: ChatProvider,
    request: SynthesisRequest,
) -> str:
    payload: dict[str, object] = {
        "response_mode": request.plan.response_mode.value,
        "answer_language": request.plan.answer_language,
        "standalone_query": request.plan.standalone_query,
        "concepts": list(request.plan.concepts),
        "conversation_history": _history_text(request.history),
        "grounded_context": request.grounded_context,
        "citations": [citation.model_dump(mode="json") for citation in request.citations],
        "agent_result": request.agent_result,
        "user_message": request.user_message,
    }
    encoded = json.dumps(payload, ensure_ascii=True, sort_keys=True)
    messages = (
        ChatMessage(role="system", content=SYNTHESIS_SYSTEM_PROMPT),
        ChatMessage(role="user", content=encoded),
    )
    return provider.complete(messages).strip()


def compact_agent_result(result: Mapping[str, Any]) -> dict[str, Any]:
    """Retain user-relevant governed fields without feeding an entire graph state."""

    return {
        key: result[key]
        for key in (
            "chat_intent",
            "status",
            "response_scope_status",
            "user_response",
            "chat_result",
            "simulation_result",
            "execution_status",
            "broker_transmission_status",
            "mutation_status",
        )
        if key in result
    }


__all__ = [
    "CitationRecord",
    "SynthesisRequest",
    "compact_agent_result",
    "synthesize_response",
]
