"""Agent-facing projection with no mutation methods."""

from collections.abc import Iterator
from .interfaces import MemoryReader, TurnRecord


class ReadOnlyContext:
    def __init__(self, reader: MemoryReader, *, tenant_id: str, user_id: str, session_id: str) -> None:
        self._reader = reader
        self._scope = {"tenant_id": tenant_id, "user_id": user_id, "session_id": session_id}

    def turns(self) -> tuple[TurnRecord, ...]:
        return self._reader.list_turns(**self._scope)

    def __iter__(self) -> Iterator[TurnRecord]:
        return iter(self.turns())

    def __len__(self) -> int:
        return len(self.turns())
