"""Deterministic historical replay with simulated time and no-lookahead frames."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from random import Random
from typing import Any, Callable

from runtime.schemas.identity import new_id
from runtime.schemas.phase7 import DatasetManifest, RawMarketEvidence, ReplayCheckpoint, ReplayManifest, ReplayRunResult

from .hashing import canonical_hash


class ReplayError(ValueError):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        super().__init__(message)


@dataclass(frozen=True)
class ReplayFrame:
    simulated_clock: datetime
    event: RawMarketEvidence
    visible_evidence_ids: tuple[str, ...]
    random_draw: float

    def assert_visible(self, evidence: RawMarketEvidence) -> None:
        if evidence.received_at > self.simulated_clock or evidence.evidence_id not in self.visible_evidence_ids:
            raise ReplayError("LOOKAHEAD", "evidence is not visible at the simulated clock")


ReplayHandler = Callable[[ReplayFrame], Any]


class HistoricalReplayEngine:
    def run(self, manifest: ReplayManifest, dataset: DatasetManifest, events: tuple[RawMarketEvidence, ...], handler: ReplayHandler, *, cancel_after: int | None = None, expires_at: datetime | None = None) -> ReplayRunResult:
        if (manifest.dataset_id, manifest.dataset_version, manifest.dataset_hash) != (dataset.dataset_id, dataset.version, dataset.content_hash):
            raise ReplayError("DATASET_MANIFEST_MISMATCH", "Replay Manifest and Dataset Manifest conflict")
        rng = Random(manifest.random_seed)
        seen: dict[str, str] = {}
        visible: list[str] = []
        processed: list[str] = []
        duplicates: list[str] = []
        output_hashes: list[str] = []
        checkpoints: list[ReplayCheckpoint] = []
        last_key = None
        status = "COMPLETE"
        for event in events:
            previous_hash = seen.get(event.event_id)
            if previous_hash is not None:
                if previous_hash != event.raw_hash:
                    raise ReplayError("DUPLICATE_CONFLICT", "duplicate event identity has changed content")
                duplicates.append(event.event_id)
                continue
            key = (event.received_at, event.sequence, event.event_id)
            if last_key is not None and key < last_key:
                if manifest.late_event_policy == "DROP":
                    continue
                raise ReplayError("LATE_EVENT", "event violates strict replay ordering")
            if event.event_time > event.received_at:
                raise ReplayError("LOOKAHEAD", "event time is later than its availability time")
            if expires_at is not None and event.received_at > expires_at:
                status = "EXPIRED"
                break
            if cancel_after is not None and len(processed) >= cancel_after:
                status = "CANCELLED"
                break
            seen[event.event_id] = event.raw_hash
            last_key = key
            visible.append(event.evidence_id)
            frame = ReplayFrame(simulated_clock=event.received_at, event=event, visible_evidence_ids=tuple(visible), random_draw=rng.random())
            output_hashes.append(canonical_hash(handler(frame)))
            processed.append(event.event_id)
            if len(processed) % manifest.checkpoint_interval == 0:
                state_hash = canonical_hash({"processed": processed, "outputs": output_hashes, "seed": manifest.random_seed})
                checkpoints.append(ReplayCheckpoint(checkpoint_id=new_id("replay_checkpoint"), sequence=len(processed), simulated_at=event.received_at, processed_event_ids=tuple(processed), state_hash=state_hash))
        reproducibility_hash = canonical_hash({"replay_id": manifest.replay_id, "version": manifest.version, "dataset_hash": dataset.content_hash, "seed": manifest.random_seed, "status": status, "processed": processed, "duplicates": duplicates, "outputs": output_hashes, "checkpoints": [item.state_hash for item in checkpoints]})
        return ReplayRunResult(replay_id=manifest.replay_id, status=status, processed_event_ids=tuple(processed), duplicate_event_ids=tuple(duplicates), checkpoints=tuple(checkpoints), output_hashes=tuple(output_hashes), reproducibility_hash=reproducibility_hash, random_seed=manifest.random_seed)
