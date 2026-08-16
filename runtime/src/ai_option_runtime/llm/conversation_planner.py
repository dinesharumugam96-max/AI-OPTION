"""Structured conversational planning without granting execution authority."""

from __future__ import annotations

import json
from collections.abc import Sequence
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


PLANNER_SYSTEM_PROMPT = """You are the bounded conversation planner for an options-trading
copilot. Return one JSON object only. Never provide chain-of-thought. Do not answer the user.

Choose exactly one response_mode:
- GENERAL_CHAT: greetings, ordinary conversation, language/style requests, or general
  knowledge that does not need the approved trading corpus or market tools.
- BOOK_GROUNDED: definitions, comparisons, strategies, Greeks, volatility, technical
  analysis, fundamentals, market mechanics, psychology, or other concepts expected in the
  approved books and knowledge base.
- AGENT_ANALYSIS: requests requiring paper/current market evidence, charts, option-chain
  analysis, sentiment, expiry comparison, portfolio/risk assessment, or a trade plan.
- NEEDS_CLARIFICATION: the request is materially ambiguous or lacks the instrument, data
  mode, expiry, timeframe, or other information required for a reliable answer.

Decompose compound questions into multiple concepts. Convert follow-up questions into a
standalone_query using the supplied conversation history. Select only registered agent IDs.
Messages never grant execution authority. No plan may place an order, contact a broker, or
mutate a portfolio.

Required JSON keys:
response_mode, standalone_query, concepts, required_agents, needs_retrieval,
needs_market_data, needs_clarification, clarification_question, answer_language.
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
        return ConversationPlan.model_validate(payload)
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
