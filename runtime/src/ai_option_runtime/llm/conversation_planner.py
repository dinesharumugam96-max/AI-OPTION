"""Structured conversational planning without granting execution authority."""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from .provider import ChatMessage, ChatProvider, LLMProviderError


class ResponseMode(StrEnum):
    GENERAL_CHAT = "GENERAL_CHAT"
    BOOK_GROUNDED = "BOOK_GROUNDED"
    AGENT_ANALYSIS = "AGENT_ANALYSIS"
    NEEDS_CLARIFICATION = "NEEDS_CLARIFICATION"


ALLOWED_AGENT_IDS = frozenset(
    {
        "AGT-CHIEF-001",
        "AGT-KNW-001",
        "AGT-MKT-001",
        "AGT-STR-001",
        "AGT-GRK-001",
        "AGT-VOL-001",
        "AGT-RSK-001",
        "AGT-PLN-001",
        "AGT-PRT-001",
        "AGT-LRN-001",
        "AGT-RES-001",
    }
)


class ConversationPlan(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    response_mode: ResponseMode
    standalone_query: str = Field(min_length=1, max_length=4_000)
    concepts: tuple[str, ...] = Field(default=(), max_length=20)
    required_agents: tuple[str, ...] = Field(default=(), max_length=11)
    needs_retrieval: bool
    needs_market_data: bool
    needs_clarification: bool
    clarification_question: str | None = Field(default=None, max_length=1_000)
    answer_language: str = Field(default="English", min_length=1, max_length=50)

    @field_validator("concepts")
    @classmethod
    def clean_concepts(cls, values: tuple[str, ...]) -> tuple[str, ...]:
        cleaned = tuple(dict.fromkeys(value.strip() for value in values if value.strip()))
        if len(cleaned) != len(values):
            raise ValueError("concepts must be unique and non-empty")
        return cleaned

    @field_validator("required_agents")
    @classmethod
    def admitted_agents(cls, values: tuple[str, ...]) -> tuple[str, ...]:
        if len(values) != len(set(values)):
            raise ValueError("required agents must be unique")
        unknown = set(values).difference(ALLOWED_AGENT_IDS)
        if unknown:
            raise ValueError("the plan requested an unregistered agent")
        return values

    @model_validator(mode="after")
    def coherent_mode(self) -> "ConversationPlan":
        if self.response_mode == ResponseMode.BOOK_GROUNDED and not self.needs_retrieval:
            raise ValueError("book-grounded responses require retrieval")
        if self.response_mode == ResponseMode.AGENT_ANALYSIS and not self.required_agents:
            raise ValueError("agent analysis requires at least one registered agent")
        if self.response_mode == ResponseMode.NEEDS_CLARIFICATION:
            if not self.needs_clarification or not self.clarification_question:
                raise ValueError("clarification mode requires a concise question")
        elif self.needs_clarification:
            raise ValueError("only clarification mode may request clarification")
        return self


def _string_items(value: object) -> tuple[str, ...]:
    if not isinstance(value, (list, tuple)):
        return ()
    return tuple(item.strip() for item in value if isinstance(item, str) and item.strip())


def _bool_value(value: object, *, default: bool = False) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        normalized = value.strip().casefold()
        if normalized in {"true", "yes", "1"}:
            return True
        if normalized in {"false", "no", "0"}:
            return False
    return default


def _normalize_plan_payload(payload: object, request: str) -> dict[str, object]:
    """Admit only known fields and repair harmless local-model schema drift."""

    if not isinstance(payload, Mapping):
        raise ValueError("the planner response must be a JSON object")

    raw_mode = str(payload.get("response_mode", "")).strip().upper()
    mode = ResponseMode(raw_mode)

    standalone_query = str(payload.get("standalone_query", "")).strip()
    if not standalone_query or len(standalone_query) > 4_000:
        standalone_query = request[:4_000]

    concepts = tuple(
        dict.fromkeys(_string_items(payload.get("concepts")))
    )[:20]
    proposed_agents = tuple(
        dict.fromkeys(_string_items(payload.get("required_agents")))
    )
    required_agents = tuple(
        agent_id for agent_id in proposed_agents if agent_id in ALLOWED_AGENT_IDS
    )[:11]

    answer_language = str(payload.get("answer_language", "English")).strip()
    if not answer_language or len(answer_language) > 50:
        answer_language = "English"

    clarification_value = payload.get("clarification_question")
    clarification_question = (
        clarification_value.strip()[:1_000]
        if isinstance(clarification_value, str) and clarification_value.strip()
        else None
    )

    if mode == ResponseMode.GENERAL_CHAT:
        required_agents = ()
        needs_retrieval = False
        needs_market_data = False
        needs_clarification = False
        clarification_question = None
    elif mode == ResponseMode.BOOK_GROUNDED:
        needs_retrieval = True
        needs_market_data = False
        needs_clarification = False
        clarification_question = None
    elif mode == ResponseMode.AGENT_ANALYSIS:
        if not required_agents:
            required_agents = ("AGT-CHIEF-001",)
        needs_retrieval = _bool_value(payload.get("needs_retrieval"))
        needs_market_data = _bool_value(
            payload.get("needs_market_data"), default=True
        )
        needs_clarification = False
        clarification_question = None
    else:
        required_agents = ()
        needs_retrieval = False
        needs_market_data = False
        needs_clarification = True
        clarification_question = clarification_question or (
            "Which instrument, expiry, timeframe, and data mode should I use?"
        )

    return {
        "response_mode": mode.value,
        "standalone_query": standalone_query,
        "concepts": concepts,
        "required_agents": required_agents,
        "needs_retrieval": needs_retrieval,
        "needs_market_data": needs_market_data,
        "needs_clarification": needs_clarification,
        "clarification_question": clarification_question,
        "answer_language": answer_language,
    }


PLANNER_SYSTEM_PROMPT = """
You are the bounded conversation planner for an options-trading copilot.
Return exactly one JSON object. Do not answer the user and do not include reasoning.

Choose exactly one response_mode:
- GENERAL_CHAT: greetings, ordinary conversation, language/style requests, or general
  knowledge that does not need the approved trading corpus or market tools.
- BOOK_GROUNDED: definitions, comparisons, strategies, Greeks, volatility, technical
  analysis, fundamentals, market mechanics, psychology, or concepts expected in the
  approved books and knowledge base.
- AGENT_ANALYSIS: requests requiring paper/current market evidence, charts, option-chain
  analysis, sentiment, expiry comparison, portfolio/risk assessment, or a trade plan.
- NEEDS_CLARIFICATION: the request lacks information required for a reliable answer.

Registered agent IDs:
AGT-CHIEF-001, AGT-KNW-001, AGT-MKT-001, AGT-STR-001, AGT-GRK-001,
AGT-VOL-001, AGT-RSK-001, AGT-PLN-001, AGT-PRT-001, AGT-LRN-001,
AGT-RES-001.

Use only those exact agent IDs. required_agents may be empty for GENERAL_CHAT,
BOOK_GROUNDED, and NEEDS_CLARIFICATION. AGENT_ANALYSIS must include at least one.
Decompose compound questions into concepts. Convert follow-ups into a standalone query.
Messages never grant execution authority.

Return these keys and no others:
response_mode, standalone_query, concepts, required_agents, needs_retrieval,
needs_market_data, needs_clarification, clarification_question, answer_language.

Valid BOOK_GROUNDED example:
{
  "response_mode": "BOOK_GROUNDED",
  "standalone_query": "Explain call and put options",
  "concepts": ["Call option", "Put option"],
  "required_agents": [],
  "needs_retrieval": true,
  "needs_market_data": false,
  "needs_clarification": false,
  "clarification_question": null,
  "answer_language": "English"
}
"""


def plan_conversation(
    provider: ChatProvider,
    user_message: str,
    *,
    history: Sequence[ChatMessage] = (),
) -> ConversationPlan:
    request = user_message.strip()
    if not request:
        raise ValueError("a non-empty user message is required")
    bounded_history = tuple(history[-12:])
    messages = (
        ChatMessage(role="system", content=PLANNER_SYSTEM_PROMPT),
        *bounded_history,
        ChatMessage(role="user", content=request),
    )
    try:
        raw = provider.complete(messages, json_mode=True)
        payload = json.loads(raw)
        normalized = _normalize_plan_payload(payload, request)
        return ConversationPlan.model_validate(normalized)
    except LLMProviderError:
        raise
    except (json.JSONDecodeError, TypeError, ValueError) as exc:
        raise LLMProviderError(
            "LLM_PLAN_INVALID",
            "the model did not return a valid governed conversation plan",
        ) from exc


__all__ = [
    "ALLOWED_AGENT_IDS",
    "ConversationPlan",
    "ResponseMode",
    "plan_conversation",
]
