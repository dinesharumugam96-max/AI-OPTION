"""Thread-isolated bounded memory for local conversational development."""

from __future__ import annotations

from datetime import UTC, datetime
from threading import RLock
from typing import Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field

from .provider import ChatMessage


class ConversationTurn(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=40_000)
    created_at: AwareDatetime = Field(default_factory=lambda: datetime.now(UTC))

    def as_chat_message(self) -> ChatMessage:
        return ChatMessage(role=self.role, content=self.content)


class ConversationMemory:
    """In-memory development store; deployment can inject a durable implementation."""

    def __init__(self, *, max_turns: int = 20) -> None:
        if max_turns < 1 or max_turns > 200:
            raise ValueError("max_turns must be between 1 and 200")
        self.max_turns = max_turns
        self._threads: dict[tuple[str, str], list[ConversationTurn]] = {}
        self._lock = RLock()

    @staticmethod
    def _key(tenant_id: str, thread_id: str) -> tuple[str, str]:
        tenant = tenant_id.strip()
        thread = thread_id.strip()
        if not tenant or not thread:
            raise ValueError("tenant_id and thread_id are required")
        return tenant, thread

    def append(
        self,
        *,
        tenant_id: str,
        thread_id: str,
        turn: ConversationTurn,
    ) -> None:
        key = self._key(tenant_id, thread_id)
        with self._lock:
            turns = self._threads.setdefault(key, [])
            turns.append(turn)
            maximum_messages = self.max_turns * 2
            if len(turns) > maximum_messages:
                del turns[:-maximum_messages]

    def history(
        self,
        *,
        tenant_id: str,
        thread_id: str,
    ) -> tuple[ConversationTurn, ...]:
        key = self._key(tenant_id, thread_id)
        with self._lock:
            return tuple(self._threads.get(key, ()))

    def chat_history(
        self,
        *,
        tenant_id: str,
        thread_id: str,
    ) -> tuple[ChatMessage, ...]:
        return tuple(
            turn.as_chat_message()
            for turn in self.history(tenant_id=tenant_id, thread_id=thread_id)
        )

    def clear(self, *, tenant_id: str, thread_id: str) -> None:
        key = self._key(tenant_id, thread_id)
        with self._lock:
            self._threads.pop(key, None)


__all__ = ["ConversationMemory", "ConversationTurn"]
