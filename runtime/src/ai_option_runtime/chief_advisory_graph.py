"""Chief-owned composition of the governed advisory simulation workflow."""

from __future__ import annotations

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.agents.chief import ChiefAgent
from ai_option_runtime.agents.models import AgentTask
from ai_option_runtime.visible_workflow_graph import (
    VisibleWorkflowState,
    graph as advisory_workflow,
)


class ChiefAdvisoryState(VisibleWorkflowState, total=False):
    """State shared by Chief admission and the nested advisory workflow."""

    # Studio input
    task: dict[str, Any]

    # Chief admission and routing state
    normalized_task: dict[str, Any]
    chief_validation_status: Literal["PENDING", "VALID", "INVALID"]
    chief_authorization_status: Literal["PENDING", "AUTHORIZED", "DENIED"]
    chief_error: dict[str, str]
    routing_status: str

    # Chief audit and final output
    advisory_output: dict[str, Any]
    chief_audit_status: Literal["PENDING", "PASS", "FAILED"]
    chief_agent_id: str
    chief_result_status: str


CHIEF_AGENT_ID = "AGT-CHIEF-001"
chief_agent = ChiefAgent()


def _error(error_type: str, message: str) -> dict[str, str]:
    return {"error_type": error_type, "message": message}


def validate_chief_request(state: ChiefAdvisoryState) -> dict[str, Any]:
    """Validate the attributed Chief AgentTask and its workflow request."""

    raw_task = state.get("task")
    if not isinstance(raw_task, dict):
        return {
            "chief_validation_status": "INVALID",
            "chief_authorization_status": "DENIED",
            "chief_error": _error(
                "INVALID_CHIEF_TASK",
                "task must be a JSON object",
            ),
            "routing_status": "NOT_ROUTED",
        }

    try:
        task = AgentTask.model_validate(raw_task)
    except Exception as exc:
        return {
            "chief_validation_status": "INVALID",
            "chief_authorization_status": "DENIED",
            "chief_error": _error("INVALID_CHIEF_TASK", str(exc)),
            "routing_status": "NOT_ROUTED",
        }

    request = task.payload.get("workflow_request")
    if not isinstance(request, dict):
        return {
            "normalized_task": task.model_dump(mode="json"),
            "chief_validation_status": "INVALID",
            "chief_authorization_status": "DENIED",
            "chief_error": _error(
                "INVALID_WORKFLOW_REQUEST",
                "payload.workflow_request must be a JSON object",
            ),
            "routing_status": "NOT_ROUTED",
        }

    return {
        "normalized_task": task.model_dump(mode="json"),
        "chief_validation_status": "VALID",
        "chief_authorization_status": "PENDING",
        "chief_error": {},
        "routing_status": "PENDING",
    }


def route_after_chief_validation(
    state: ChiefAdvisoryState,
) -> Literal["authorize_advisory_workflow", "format_chief_result"]:
    if state.get("chief_validation_status") == "VALID":
        return "authorize_advisory_workflow"
    return "format_chief_result"


def authorize_advisory_workflow(state: ChiefAdvisoryState) -> dict[str, Any]:
    """Apply the Chief runtime authority boundary and normalize child input."""

    try:
        task = AgentTask.model_validate(state["normalized_task"])
        chief_agent.admit_orchestration(task)

        request = task.payload["workflow_request"]
        experiment_id = request.get("experiment_id", "P7-EXP-001")
        experiment_version = request.get("experiment_version", "1.0.0")

        if not isinstance(experiment_id, str) or not experiment_id.strip():
            raise ValueError("experiment_id must be a non-empty string")
        if not isinstance(experiment_version, str) or not experiment_version.strip():
            raise ValueError("experiment_version must be a non-empty string")

        return {
            "experiment_id": experiment_id.strip(),
            "experiment_version": experiment_version.strip(),
            "chief_authorization_status": "AUTHORIZED",
            "chief_error": {},
            "routing_status": "CHIEF_OWNED_ADVISORY_WORKFLOW",
            "chief_audit_status": "PENDING",
        }
    except Exception as exc:
        return {
            "chief_authorization_status": "DENIED",
            "chief_error": _error(type(exc).__name__, str(exc)),
            "routing_status": "CHIEF_DENIED",
            "chief_audit_status": "FAILED",
        }


def route_after_authorization(
    state: ChiefAdvisoryState,
) -> Literal["advisory_workflow", "format_chief_result"]:
    if state.get("chief_authorization_status") == "AUTHORIZED":
        return "advisory_workflow"
    return "format_chief_result"


def audit_chief_outcome(state: ChiefAdvisoryState) -> dict[str, Any]:
    """Fail closed unless the nested workflow proves all safety boundaries."""

    advisory_output = {
        "status": state.get("status", "ERROR"),
        "workflow_scope_status": state.get(
            "workflow_scope_status",
            "FAILED_CLOSED",
        ),
        "stage_statuses": state.get("stage_statuses", {}),
        "risk_decision": state.get("risk_decision", "NO_DECISION"),
        "portfolio_decision": state.get(
            "portfolio_decision",
            "NO_DECISION",
        ),
        "simulation_status": state.get("simulation_status", "NOT_RUN"),
        "broker_transmission_status": state.get(
            "broker_transmission_status",
            "UNKNOWN",
        ),
        "real_order_status": state.get("real_order_status", "UNKNOWN"),
        "shadow_ledger_status": state.get(
            "shadow_ledger_status",
            "UNKNOWN",
        ),
        "real_portfolio_mutation_status": state.get(
            "real_portfolio_mutation_status",
            "UNKNOWN",
        ),
        "mutation_status": state.get("mutation_status", "UNKNOWN"),
        "execution_status": state.get("execution_status", "UNKNOWN"),
        "result": state.get("result", {}),
    }

    expected = {
        "status": "PASS",
        "workflow_scope_status": "DETERMINISTIC_SIMULATION_ONLY",
        "simulation_status": "SIMULATED_ONLY",
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "real_order_status": "NOT_CREATED",
        "shadow_ledger_status": "SIMULATED_ONLY",
        "real_portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        "execution_status": "NOT_AN_EXECUTION",
    }
    mismatches = [
        key for key, value in expected.items() if advisory_output.get(key) != value
    ]
    stage_statuses = advisory_output["stage_statuses"]
    if not isinstance(stage_statuses, dict) or not stage_statuses:
        mismatches.append("stage_statuses")
    elif set(stage_statuses.values()) != {"PASS"}:
        mismatches.append("stage_statuses")

    if mismatches:
        return {
            "advisory_output": advisory_output,
            "chief_audit_status": "FAILED",
            "chief_error": _error(
                "CHIEF_WORKFLOW_AUDIT_FAILED",
                "unsafe or incomplete workflow fields: "
                + ", ".join(dict.fromkeys(mismatches)),
            ),
        }

    return {
        "advisory_output": advisory_output,
        "chief_audit_status": "PASS",
        "chief_error": {},
    }


def format_chief_result(state: ChiefAdvisoryState) -> dict[str, Any]:
    """Return Chief-owned synthesis without execution or real mutation."""

    if state.get("chief_validation_status") == "INVALID":
        status = "REJECTED"
        routing_status = "NOT_ROUTED"
        result = state.get(
            "chief_error",
            _error("INVALID_CHIEF_TASK", "Chief task validation failed"),
        )
    elif state.get("chief_authorization_status") != "AUTHORIZED":
        status = "REJECTED"
        routing_status = state.get("routing_status", "CHIEF_DENIED")
        result = state.get(
            "chief_error",
            _error("CHIEF_AUTHORIZATION_DENIED", "Chief authorization failed"),
        )
    elif state.get("chief_audit_status") != "PASS":
        status = "REJECTED"
        routing_status = "CHIEF_FAILED_CLOSED"
        result = state.get(
            "chief_error",
            _error("CHIEF_WORKFLOW_AUDIT_FAILED", "Chief audit failed"),
        )
    else:
        status = "COMPLETE"
        routing_status = "CHIEF_ADVISORY_WORKFLOW_COMPLETE"
        result = {
            "chief_agent_id": CHIEF_AGENT_ID,
            "objective": state["normalized_task"]["objective"],
            "workflow": state.get("advisory_output", {}),
            "execution_statement": "No trade or portfolio action was executed.",
        }

    return {
        "chief_agent_id": CHIEF_AGENT_ID,
        "chief_result_status": status,
        "status": status,
        "routing_status": routing_status,
        "result": result,
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(ChiefAdvisoryState)

builder.add_node("validate_chief_request", validate_chief_request)
builder.add_node("authorize_advisory_workflow", authorize_advisory_workflow)
builder.add_node("advisory_workflow", advisory_workflow)
builder.add_node("audit_chief_outcome", audit_chief_outcome)
builder.add_node("format_chief_result", format_chief_result)

builder.add_edge(START, "validate_chief_request")
builder.add_conditional_edges(
    "validate_chief_request",
    route_after_chief_validation,
    {
        "authorize_advisory_workflow": "authorize_advisory_workflow",
        "format_chief_result": "format_chief_result",
    },
)
builder.add_conditional_edges(
    "authorize_advisory_workflow",
    route_after_authorization,
    {
        "advisory_workflow": "advisory_workflow",
        "format_chief_result": "format_chief_result",
    },
)
builder.add_edge("advisory_workflow", "audit_chief_outcome")
builder.add_edge("audit_chief_outcome", "format_chief_result")
builder.add_edge("format_chief_result", END)

graph = builder.compile()

__all__ = [
    "ChiefAdvisoryState",
    "audit_chief_outcome",
    "format_chief_result",
    "graph",
]
