"""Context-local trace/span correlation without a vendor dependency."""

from contextlib import contextmanager
from contextvars import ContextVar
from datetime import UTC, datetime
from time import perf_counter
from typing import Any, Iterator
from pydantic import BaseModel, ConfigDict
from ..schemas.identity import new_id

_trace_id: ContextVar[str | None] = ContextVar("runtime_trace_id", default=None)
_span_id: ContextVar[str | None] = ContextVar("runtime_span_id", default=None)


class Span(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    trace_id: str
    span_id: str
    parent_span_id: str | None
    name: str
    started_at: datetime
    duration_ms: float
    attributes: dict[str, Any]
    status: str


class Tracer:
    def __init__(self) -> None:
        self.finished: list[Span] = []

    @contextmanager
    def span(self, name: str, **attributes: Any) -> Iterator[tuple[str, str]]:
        trace = _trace_id.get() or new_id("trace")
        parent = _span_id.get()
        span = new_id("span")
        trace_token = _trace_id.set(trace)
        span_token = _span_id.set(span)
        started = datetime.now(UTC)
        clock = perf_counter()
        status = "ok"
        try:
            yield trace, span
        except Exception:
            status = "error"
            raise
        finally:
            self.finished.append(Span(trace_id=trace, span_id=span, parent_span_id=parent, name=name, started_at=started, duration_ms=(perf_counter() - clock) * 1000, attributes=attributes, status=status))
            _span_id.reset(span_token)
            _trace_id.reset(trace_token)

    @staticmethod
    def current() -> tuple[str | None, str | None]:
        return _trace_id.get(), _span_id.get()
