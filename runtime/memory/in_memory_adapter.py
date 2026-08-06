"""Thread-safe adapter for mock/test/development environments."""

from collections import defaultdict
from threading import RLock

from .interfaces import TurnRecord


class InMemorySessionAdapter:
    def __init__(self) -> None:
        self._turns: dict[tuple[str, str, str], list[TurnRecord]] = defaultdict(list)
        self._message_scope: dict[str, tuple[str, str, str]] = {}
        self._lock = RLock()

    def append_turn(self, turn: TurnRecord) -> None:
        scope = (turn.tenant_id, turn.user_id, turn.session_id)
        with self._lock:
            existing = self._message_scope.get(turn.message_id)
            if existing is not None:
                if existing != scope:
                    raise ValueError("message ID cannot cross scopes")
                if turn in self._turns[scope]:
                    return
                raise ValueError("message ID replay has changed payload")
            self._turns[scope].append(turn)
            self._message_scope[turn.message_id] = scope

    def list_turns(self, *, tenant_id: str, user_id: str, session_id: str) -> tuple[TurnRecord, ...]:
        with self._lock:
            return tuple(self._turns.get((tenant_id, user_id, session_id), ()))

    def delete_session(self, *, tenant_id: str, user_id: str, session_id: str) -> int:
        scope = (tenant_id, user_id, session_id)
        with self._lock:
            removed = self._turns.pop(scope, [])
            for turn in removed:
                self._message_scope.pop(turn.message_id, None)
            return len(removed)
