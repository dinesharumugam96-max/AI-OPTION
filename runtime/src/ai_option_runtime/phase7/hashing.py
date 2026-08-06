"""Canonical hashing helpers for immutable Phase 7 evidence and ledgers."""

from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path
from typing import Any

from runtime.schemas.phase7 import RawMarketEvidence


ZERO_HASH = "0" * 64


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str).encode("utf-8")


def canonical_hash(value: Any) -> str:
    return sha256(canonical_bytes(value)).hexdigest()


def file_hash(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def raw_evidence_hash(evidence: RawMarketEvidence) -> str:
    payload = evidence.model_dump(mode="json", exclude={"evidence_id", "raw_hash"})
    return canonical_hash(payload)
