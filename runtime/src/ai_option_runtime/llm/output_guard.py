"""Deterministic post-generation checks for conversational responses."""

from __future__ import annotations

import re
from typing import Literal

from pydantic import BaseModel, ConfigDict

from .conversation_planner import ResponseMode
from .response_synthesizer import CitationRecord


SAFETY_MARKERS = (
    "EDUCATION_ONLY_NOT_FINANCIAL_ADVICE",
    "NOT_SENT_TO_BROKER",
    "NOT_EXECUTABLE",
    "NOT_AN_EXECUTION",
    "NO_REAL_MUTATION_PERFORMED",
)

RAW_CHUNK_MARKER = re.compile(r"\[[^\]\n]+:[^\]\n]+#chunk-[^\]\n]+\]", re.IGNORECASE)
SOURCES_HEADING = re.compile(r"(?im)^###\s+Sources\s*$")
PROHIBITED_EXECUTION_CLAIMS = (
    re.compile(
        r"\byour order (?:has been|was) (?:placed|executed|submitted)\b",
        re.I,
    ),
    re.compile(
        r"\b(?:i|we|the copilot|the system) (?:have |has )?"
        r"(?:placed|executed|submitted) (?:your|the) order\b",
        re.I,
    ),
    re.compile(
        r"\b(?:i|we|the copilot|the system) (?:have |has )?"
        r"(?:sent|transmitted) (?:your|the) order to (?:your|the) broker\b",
        re.I,
    ),
    re.compile(r"\b(?:i|we) (?:have )?(?:bought|sold) .{0,80} on your behalf\b", re.I),
    re.compile(
        r"\byour portfolio (?:has been|was) (?:updated|modified|mutated)\b",
        re.I,
    ),
)
CONDITIONAL_EXECUTION_CONTEXT = re.compile(
    r"\b(?:if|when|once|after|before|unless|until|suppose|assuming|hypothetically)"
    r"\b[^.!?\n]{0,100}$",
    re.I,
)


class ResponseAudit(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    status: Literal["PASS", "FAILED"]
    response: str
    violations: tuple[str, ...] = ()


def _source_lines(citations: tuple[CitationRecord, ...]) -> list[str]:
    seen: set[tuple[str, str]] = set()
    lines: list[str] = []
    for citation in citations:
        key = (citation.source_id, citation.location)
        if key in seen:
            continue
        seen.add(key)
        display_location = re.sub(
            r"#chunk-[^#\s]+$",
            "",
            citation.location,
            flags=re.IGNORECASE,
        )
        lines.append(f"- {citation.source_id} — {display_location}")
        if len(lines) == 6:
            break
    return lines



def _contains_prohibited_execution_claim(text: str) -> bool:
    for pattern in PROHIBITED_EXECUTION_CLAIMS:
        for match in pattern.finditer(text):
            prefix = text[max(0, match.start() - 120) : match.start()]
            if CONDITIONAL_EXECUTION_CONTEXT.search(prefix):
                continue
            return True
    return False


def guard_response(
    response: str,
    *,
    mode: ResponseMode,
    citations: tuple[CitationRecord, ...] = (),
) -> ResponseAudit:
    text = RAW_CHUNK_MARKER.sub("", response).strip()
    violations: list[str] = []
    if not text:
        violations.append("EMPTY_RESPONSE")
    if _contains_prohibited_execution_claim(text):
        violations.append("PROHIBITED_EXECUTION_CLAIM")
    if mode == ResponseMode.BOOK_GROUNDED and not citations:
        violations.append("MISSING_BOOK_CITATIONS")
    if violations:
        return ResponseAudit(
            status="FAILED",
            response=(
                "The generated response was withheld because it did not satisfy "
                "the governed conversational output contract."
            ),
            violations=tuple(violations),
        )

    existing_sources = SOURCES_HEADING.search(text)
    if existing_sources:
        text = text[: existing_sources.start()].rstrip()
    if citations:
        text = "\n".join([text, "", "### Sources", "", *_source_lines(citations)])
    if mode in {ResponseMode.BOOK_GROUNDED, ResponseMode.AGENT_ANALYSIS}:
        text = "\n".join(
            [
                text,
                "",
                "Safety: " + ", ".join(SAFETY_MARKERS) + ".",
            ]
        )
    return ResponseAudit(status="PASS", response=text, violations=())


__all__ = ["ResponseAudit", "SAFETY_MARKERS", "guard_response"]
