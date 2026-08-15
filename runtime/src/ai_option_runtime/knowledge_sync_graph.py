"""Visible LangGraph workflow for governed knowledge snapshot synchronization."""

from __future__ import annotations

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.knowledge_sync import KnowledgeSyncError, get_knowledge_service


class KnowledgeSyncState(TypedDict, total=False):
    sync_request: dict[str, Any]
    normalized_request: dict[str, Any]
    request_validation_status: str
    scan_status: str
    candidate_status: str
    candidate_validation_status: str
    promotion_status: str
    previous_snapshot_version: str | None
    candidate_snapshot_version: str | None
    active_snapshot_version: str | None
    active_snapshot_hash: str | None
    candidate_token: str
    change_summary: dict[str, Any]
    candidate_summary: dict[str, Any]
    validation_summary: dict[str, Any]
    failed_stage: str | None
    sync_error: str | None
    status: str
    sync_status: str
    result: dict[str, Any]
    source_mutation_status: str
    index_mutation_status: str
    execution_status: str


service = get_knowledge_service(tenant_id="tenant-a")


def _active_identity() -> tuple[str | None, str | None]:
    try:
        snapshot = service.active_snapshot
    except KnowledgeSyncError:
        return None, None
    return snapshot.version, snapshot.snapshot_hash


def validate_sync_request(state: KnowledgeSyncState) -> dict[str, Any]:
    request = state.get("sync_request")
    if not isinstance(request, dict):
        return {
            "request_validation_status": "INVALID",
            "failed_stage": "validate_sync_request",
            "sync_error": "sync_request must be a JSON object",
        }
    if request.get("operation") != "sync_knowledge":
        return {
            "request_validation_status": "INVALID",
            "failed_stage": "validate_sync_request",
            "sync_error": "operation must be sync_knowledge",
        }
    if request.get("tenant_id") != "tenant-a":
        return {
            "request_validation_status": "INVALID",
            "failed_stage": "validate_sync_request",
            "sync_error": "knowledge sync tenant mismatch",
        }
    if not str(request.get("requested_by", "")).strip():
        return {
            "request_validation_status": "INVALID",
            "failed_stage": "validate_sync_request",
            "sync_error": "requested_by is required",
        }
    if request.get("execution_requested") is True:
        return {
            "request_validation_status": "INVALID",
            "failed_stage": "validate_sync_request",
            "sync_error": "execution authority is prohibited for knowledge sync",
        }
    return {
        "normalized_request": {
            "operation": "sync_knowledge",
            "tenant_id": "tenant-a",
            "requested_by": str(request["requested_by"]),
            "reason": str(request.get("reason", "scheduled knowledge refresh")),
            "approve_promotion": request.get("approve_promotion") is True,
        },
        "request_validation_status": "VALID",
        "failed_stage": None,
        "sync_error": None,
    }


def route_after_request_validation(
    state: KnowledgeSyncState,
) -> Literal["scan_approved_manifest", "format_sync_result"]:
    if state.get("request_validation_status") == "VALID":
        return "scan_approved_manifest"
    return "format_sync_result"


def scan_approved_manifest(state: KnowledgeSyncState) -> dict[str, Any]:
    previous_version, _ = _active_identity()
    try:
        plan = service.inspect_changes()
    except Exception as exc:
        return {
            "scan_status": "FAILED",
            "previous_snapshot_version": previous_version,
            "failed_stage": "scan_approved_manifest",
            "sync_error": f"{type(exc).__name__}: {exc}",
        }

    scan_status = "CHANGES_DETECTED" if plan.has_changes else "NO_CHANGES"
    return {
        "scan_status": scan_status,
        "previous_snapshot_version": previous_version,
        "candidate_snapshot_version": plan.snapshot_version,
        "change_summary": {
            "manifest_id": plan.manifest_id,
            "manifest_version": plan.manifest_version,
            "source_count": len(plan.sources),
            "added_sources": list(plan.added_sources),
            "changed_sources": list(plan.changed_sources),
            "removed_sources": list(plan.removed_sources),
            "unchanged_source_count": len(plan.unchanged_sources),
            "metadata_changed": plan.metadata_changed,
        },
        "failed_stage": None,
        "sync_error": None,
    }


def route_after_scan(
    state: KnowledgeSyncState,
) -> Literal["build_candidate_snapshot", "format_sync_result"]:
    if state.get("scan_status") == "CHANGES_DETECTED":
        return "build_candidate_snapshot"
    return "format_sync_result"


def build_candidate_snapshot(state: KnowledgeSyncState) -> dict[str, Any]:
    try:
        plan = service.inspect_changes()
        token, candidate = service.build_candidate(plan)
        return {
            "candidate_status": "BUILT",
            "candidate_token": token,
            "candidate_snapshot_version": candidate.version,
            "candidate_summary": {
                "source_count": candidate.source_count,
                "record_count": candidate.record_count,
                "rebuilt_record_count": candidate.rebuilt_record_count,
                "reused_record_count": candidate.reused_record_count,
                "duplicate_chunk_count": candidate.duplicate_chunk_count,
            },
            "failed_stage": None,
            "sync_error": None,
        }
    except Exception as exc:
        return {
            "candidate_status": "FAILED",
            "failed_stage": "build_candidate_snapshot",
            "sync_error": f"{type(exc).__name__}: {exc}",
        }


def validate_candidate_snapshot(state: KnowledgeSyncState) -> dict[str, Any]:
    token = state.get("candidate_token", "")
    try:
        summary = service.validate_candidate(token)
        return {
            "candidate_validation_status": "PASS",
            "validation_summary": summary,
            "failed_stage": None,
            "sync_error": None,
        }
    except Exception as exc:
        service.discard_candidate(token)
        return {
            "candidate_validation_status": "FAIL",
            "failed_stage": "validate_candidate_snapshot",
            "sync_error": f"{type(exc).__name__}: {exc}",
        }


def route_after_candidate_validation(
    state: KnowledgeSyncState,
) -> Literal["promote_candidate_snapshot", "format_sync_result"]:
    if state.get("candidate_validation_status") == "PASS":
        return "promote_candidate_snapshot"
    return "format_sync_result"


def promote_candidate_snapshot(state: KnowledgeSyncState) -> dict[str, Any]:
    token = state.get("candidate_token", "")
    request = state.get("normalized_request", {})
    if request.get("approve_promotion") is not True:
        service.discard_candidate(token)
        return {
            "promotion_status": "WITHHELD",
            "failed_stage": "promote_candidate_snapshot",
            "sync_error": "explicit candidate promotion approval is required",
        }
    try:
        snapshot = service.promote_candidate(token)
        return {
            "promotion_status": "PROMOTED",
            "active_snapshot_version": snapshot.version,
            "active_snapshot_hash": snapshot.snapshot_hash,
            "failed_stage": None,
            "sync_error": None,
        }
    except Exception as exc:
        service.discard_candidate(token)
        return {
            "promotion_status": "FAILED",
            "failed_stage": "promote_candidate_snapshot",
            "sync_error": f"{type(exc).__name__}: {exc}",
        }


def format_sync_result(state: KnowledgeSyncState) -> dict[str, Any]:
    active_version, active_hash = _active_identity()
    error = state.get("sync_error")
    if error:
        status = "FAILED_CLOSED"
        sync_status = "FAILED"
        index_mutation_status = "LAST_VALID_SNAPSHOT_RETAINED"
    elif state.get("scan_status") == "NO_CHANGES":
        status = "COMPLETE"
        sync_status = "NO_CHANGES"
        index_mutation_status = "NO_ACTIVE_INDEX_MUTATION"
    elif state.get("promotion_status") == "PROMOTED":
        status = "COMPLETE"
        sync_status = "PROMOTED"
        index_mutation_status = "ACTIVE_INDEX_ATOMICALLY_REPLACED"
    else:
        status = "FAILED_CLOSED"
        sync_status = "FAILED"
        index_mutation_status = "LAST_VALID_SNAPSHOT_RETAINED"

    result = {
        "sync_status": sync_status,
        "previous_snapshot_version": state.get("previous_snapshot_version"),
        "candidate_snapshot_version": state.get("candidate_snapshot_version"),
        "active_snapshot_version": active_version,
        "active_snapshot_hash": active_hash,
        "change_summary": state.get("change_summary", {}),
        "candidate_summary": state.get("candidate_summary", {}),
        "validation_summary": state.get("validation_summary", {}),
        "failed_stage": state.get("failed_stage"),
        "error": error,
        "rollback_status": (
            "NOT_REQUIRED" if not error else "LAST_VALID_SNAPSHOT_RETAINED"
        ),
    }
    return {
        "status": status,
        "sync_status": sync_status,
        "result": result,
        "active_snapshot_version": active_version,
        "active_snapshot_hash": active_hash,
        "source_mutation_status": "NO_SOURCE_FILES_CHANGED",
        "index_mutation_status": index_mutation_status,
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(KnowledgeSyncState)
builder.add_node("validate_sync_request", validate_sync_request)
builder.add_node("scan_approved_manifest", scan_approved_manifest)
builder.add_node("build_candidate_snapshot", build_candidate_snapshot)
builder.add_node("validate_candidate_snapshot", validate_candidate_snapshot)
builder.add_node("promote_candidate_snapshot", promote_candidate_snapshot)
builder.add_node("format_sync_result", format_sync_result)

builder.add_edge(START, "validate_sync_request")
builder.add_conditional_edges(
    "validate_sync_request",
    route_after_request_validation,
    {
        "scan_approved_manifest": "scan_approved_manifest",
        "format_sync_result": "format_sync_result",
    },
)
builder.add_conditional_edges(
    "scan_approved_manifest",
    route_after_scan,
    {
        "build_candidate_snapshot": "build_candidate_snapshot",
        "format_sync_result": "format_sync_result",
    },
)
builder.add_edge("build_candidate_snapshot", "validate_candidate_snapshot")
builder.add_conditional_edges(
    "validate_candidate_snapshot",
    route_after_candidate_validation,
    {
        "promote_candidate_snapshot": "promote_candidate_snapshot",
        "format_sync_result": "format_sync_result",
    },
)
builder.add_edge("promote_candidate_snapshot", "format_sync_result")
builder.add_edge("format_sync_result", END)

graph = builder.compile()


__all__ = ["KnowledgeSyncState", "graph"]
