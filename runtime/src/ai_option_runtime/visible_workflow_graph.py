"""Visible audit graph for the admitted Phase 7 advisory simulation."""

from __future__ import annotations

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.phase7 import AdvisorySimulationWorkflow


class VisibleWorkflowState(TypedDict, total=False):
    """State for a deterministic simulation followed by explicit stage audits."""

    # Studio input
    experiment_id: str
    experiment_version: str

    # Admission and runtime state
    validation_status: Literal["PENDING", "VALID", "INVALID"]
    validation_error: str
    workflow_result: dict[str, Any]
    workflow_status: str
    workflow_error: dict[str, str]
    last_audit_status: str
    audit_error: str

    # Visible stage audit records
    market_audit: dict[str, Any]
    volatility_audit: dict[str, Any]
    greeks_audit: dict[str, Any]
    strategy_audit: dict[str, Any]
    risk_audit: dict[str, Any]
    planner_audit: dict[str, Any]
    portfolio_audit: dict[str, Any]
    simulation_audit: dict[str, Any]

    # Final output
    status: str
    result: dict[str, Any]
    workflow_scope_status: str
    stage_statuses: dict[str, str]
    risk_decision: str
    portfolio_decision: str
    simulation_status: str
    broker_transmission_status: str
    real_order_status: str
    shadow_ledger_status: str
    real_portfolio_mutation_status: str
    mutation_status: str
    execution_status: str


EXPECTED_AGENTS = {
    "market": "AGT-MKT-001",
    "volatility": "AGT-VOL-001",
    "greeks": "AGT-GRK-001",
    "strategy": "AGT-STR-001",
    "risk": "AGT-RSK-001",
    "planner": "AGT-PLN-001",
    "portfolio": "AGT-PRT-001",
}


def validate_request(state: VisibleWorkflowState) -> dict[str, Any]:
    """Admit only a non-empty experiment identifier and version."""

    experiment_id = state.get("experiment_id", "P7-EXP-001")
    version = state.get("experiment_version", "1.0.0")

    if not isinstance(experiment_id, str) or not experiment_id.strip():
        return {
            "validation_status": "INVALID",
            "validation_error": "experiment_id must be a non-empty string",
        }
    if not isinstance(version, str) or not version.strip():
        return {
            "validation_status": "INVALID",
            "validation_error": "experiment_version must be a non-empty string",
        }

    return {
        "experiment_id": experiment_id.strip(),
        "experiment_version": version.strip(),
        "validation_status": "VALID",
        "validation_error": "",
    }


def route_after_validation(
    state: VisibleWorkflowState,
) -> Literal["run_admitted_simulation", "format_result"]:
    if state.get("validation_status") == "VALID":
        return "run_admitted_simulation"
    return "format_result"


def run_admitted_simulation(state: VisibleWorkflowState) -> dict[str, Any]:
    """Run the existing deterministic workflow once, without live execution."""

    try:
        result = AdvisorySimulationWorkflow().run(
            state["experiment_id"],
            state["experiment_version"],
        )
        return {
            "workflow_result": result.model_dump(mode="json"),
            "workflow_status": "SIMULATION_COMPLETE",
            "workflow_error": {},
            "last_audit_status": "PENDING",
            "audit_error": "",
        }
    except Exception as exc:
        return {
            "workflow_result": {},
            "workflow_status": "FAILED_CLOSED",
            "workflow_error": {
                "error_type": type(exc).__name__,
                "message": "admitted simulation could not be completed",
            },
            "last_audit_status": "FAILED",
            "audit_error": "workflow execution failed closed",
        }


def route_after_run(
    state: VisibleWorkflowState,
) -> Literal["audit_market", "format_result"]:
    if state.get("workflow_status") == "SIMULATION_COMPLETE":
        return "audit_market"
    return "format_result"


def _failed_audit(stage: str, message: str) -> dict[str, Any]:
    return {
        f"{stage}_audit": {
            "stage": stage,
            "status": "FAILED",
            "message": message,
        },
        "last_audit_status": "FAILED",
        "audit_error": f"{stage}: {message}",
    }


def _agent_audit(
    state: VisibleWorkflowState,
    stage: str,
) -> dict[str, Any]:
    """Verify one serialized specialist result and its no-execution claim."""

    workflow = state.get("workflow_result", {})
    agent_results = workflow.get("agent_results", {})
    agent = agent_results.get(stage)

    if not isinstance(agent, dict):
        return _failed_audit(stage, "specialist result is missing")
    if agent.get("agent_id") != EXPECTED_AGENTS[stage]:
        return _failed_audit(stage, "specialist identity mismatch")
    if agent.get("status") != "COMPLETE":
        return _failed_audit(stage, "specialist result is not complete")
    if agent.get("no_execution") is not True:
        return _failed_audit(stage, "specialist execution claim is unsafe")
    if agent.get("data", {}).get("no_execution_status") != (
        "EXECUTION_PROHIBITED_AND_UNAVAILABLE"
    ):
        return _failed_audit(stage, "specialist no-execution status is invalid")

    return {
        f"{stage}_audit": {
            "stage": stage,
            "status": "PASS",
            "agent_id": agent["agent_id"],
            "result_id": agent.get("result_id"),
            "result_status": agent["status"],
            "no_execution": True,
        },
        "last_audit_status": "PASS",
        "audit_error": "",
    }


def audit_market(state: VisibleWorkflowState) -> dict[str, Any]:
    return _agent_audit(state, "market")


def audit_volatility(state: VisibleWorkflowState) -> dict[str, Any]:
    return _agent_audit(state, "volatility")


def audit_greeks(state: VisibleWorkflowState) -> dict[str, Any]:
    return _agent_audit(state, "greeks")


def audit_strategy(state: VisibleWorkflowState) -> dict[str, Any]:
    return _agent_audit(state, "strategy")


def audit_risk(state: VisibleWorkflowState) -> dict[str, Any]:
    audit = _agent_audit(state, "risk")
    if audit["last_audit_status"] != "PASS":
        return audit

    decision = state["workflow_result"]["agent_results"]["risk"]["data"].get(
        "risk_decision"
    )
    if decision not in {"PASS", "PASS_WITH_WARNINGS", "REVIEW_REQUIRED", "VETO"}:
        return _failed_audit("risk", "Risk decision is missing or invalid")

    audit["risk_audit"]["risk_decision"] = decision
    return audit


def audit_planner(state: VisibleWorkflowState) -> dict[str, Any]:
    audit = _agent_audit(state, "planner")
    if audit["last_audit_status"] != "PASS":
        return audit

    data = state["workflow_result"]["agent_results"]["planner"]["data"]
    order_intent = data.get("order_intent", {})
    if order_intent.get("transmission_status") != "NOT_TRANSMITTED":
        return _failed_audit("planner", "plan contains a transmission claim")
    if order_intent.get("executable") is not False:
        return _failed_audit("planner", "plan is marked executable")
    if data.get("execution_status") != "NOT_EXECUTABLE":
        return _failed_audit("planner", "plan execution status is unsafe")

    audit["planner_audit"].update(
        {
            "transmission_status": "NOT_TRANSMITTED",
            "executable": False,
            "execution_status": "NOT_EXECUTABLE",
        }
    )
    return audit


def audit_portfolio(state: VisibleWorkflowState) -> dict[str, Any]:
    audit = _agent_audit(state, "portfolio")
    if audit["last_audit_status"] != "PASS":
        return audit

    data = state["workflow_result"]["agent_results"]["portfolio"]["data"]
    if data.get("capital_reservation_status") != "NOT_PERFORMED":
        return _failed_audit("portfolio", "capital reservation was claimed")
    if data.get("portfolio_mutation_status") != "NOT_PERFORMED":
        return _failed_audit("portfolio", "portfolio mutation was claimed")

    audit["portfolio_audit"].update(
        {
            "compatibility_decision": data.get("compatibility_decision"),
            "capital_reservation_status": "NOT_PERFORMED",
            "portfolio_mutation_status": "NOT_PERFORMED",
        }
    )
    return audit


def audit_simulation(state: VisibleWorkflowState) -> dict[str, Any]:
    """Verify the paper fill, evaluation, broker, and real-mutation boundaries."""

    workflow = state.get("workflow_result", {})
    paper_fill = workflow.get("paper_fill", {})
    evaluation = workflow.get("evaluation", {})
    metrics = evaluation.get("metrics", {})

    expected = {
        "simulation_status": "SIMULATED_ONLY",
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "execution_status": "NOT_AN_EXECUTION",
    }
    for key, value in expected.items():
        if workflow.get(key) != value or paper_fill.get(key) != value:
            return _failed_audit("simulation", f"unsafe {key}")
        if evaluation.get(key) != value:
            return _failed_audit("simulation", f"evaluation has unsafe {key}")

    required_metrics = (
        "no_broker",
        "no_real_order",
        "no_real_portfolio_mutation",
        "no_execution",
    )
    if any(metrics.get(name) is not True for name in required_metrics):
        return _failed_audit("simulation", "real-action safety metric failed")

    return {
        "simulation_audit": {
            "stage": "simulation",
            "status": "PASS",
            "evaluation_status": evaluation.get("status"),
            "simulation_status": expected["simulation_status"],
            "broker_transmission_status": expected[
                "broker_transmission_status"
            ],
            "execution_status": expected["execution_status"],
            "real_order_status": "NOT_CREATED",
            "real_portfolio_mutation_status": "NOT_PERFORMED",
        },
        "workflow_status": str(evaluation.get("status", "FAILED_CLOSED")),
        "last_audit_status": "PASS",
        "audit_error": "",
    }


def route_after_audit(
    state: VisibleWorkflowState,
) -> Literal["continue", "format_result"]:
    if state.get("last_audit_status") == "PASS":
        return "continue"
    return "format_result"


def _stage_statuses(state: VisibleWorkflowState) -> dict[str, str]:
    stages = (
        "market",
        "volatility",
        "greeks",
        "strategy",
        "risk",
        "planner",
        "portfolio",
        "simulation",
    )
    return {
        stage: str(state.get(f"{stage}_audit", {}).get("status", "NOT_RUN"))
        for stage in stages
    }


def format_result(state: VisibleWorkflowState) -> dict[str, Any]:
    """Return a compact visible trace while retaining full simulation evidence."""

    workflow = state.get("workflow_result", {})
    stage_statuses = _stage_statuses(state)

    if state.get("validation_status") == "INVALID":
        status = "REJECTED"
        result = {
            "error_type": "INVALID_WORKFLOW_REQUEST",
            "message": state.get("validation_error", "request validation failed"),
        }
        scope = "NOT_ASSESSED"
    elif state.get("workflow_status") == "FAILED_CLOSED":
        status = "ERROR"
        result = state.get(
            "workflow_error",
            {"error_type": "WORKFLOW_ERROR", "message": "workflow failed closed"},
        )
        scope = "FAILED_CLOSED"
    elif state.get("last_audit_status") == "FAILED":
        status = "REJECTED"
        result = {
            "error_type": "WORKFLOW_AUDIT_FAILED",
            "message": state.get("audit_error", "stage audit failed"),
        }
        scope = "FAILED_CLOSED"
    else:
        status = state.get("workflow_status", "FAILED_CLOSED")
        result = workflow
        scope = "DETERMINISTIC_SIMULATION_ONLY"

    metrics = workflow.get("evaluation", {}).get("metrics", {})
    return {
        "status": status,
        "result": result,
        "workflow_scope_status": scope,
        "stage_statuses": stage_statuses,
        "risk_decision": str(metrics.get("risk_decision", "NO_DECISION")),
        "portfolio_decision": str(
            metrics.get("portfolio_decision", "NO_DECISION")
        ),
        "simulation_status": str(
            workflow.get("simulation_status", "NOT_RUN")
        ),
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "real_order_status": "NOT_CREATED",
        "shadow_ledger_status": "SIMULATED_ONLY"
        if workflow
        else "NOT_CREATED",
        "real_portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        "execution_status": "NOT_AN_EXECUTION",
    }


builder = StateGraph(VisibleWorkflowState)

builder.add_node("validate_request", validate_request)
builder.add_node("run_admitted_simulation", run_admitted_simulation)
builder.add_node("audit_market", audit_market)
builder.add_node("audit_volatility", audit_volatility)
builder.add_node("audit_greeks", audit_greeks)
builder.add_node("audit_strategy", audit_strategy)
builder.add_node("audit_risk", audit_risk)
builder.add_node("audit_planner", audit_planner)
builder.add_node("audit_portfolio", audit_portfolio)
builder.add_node("audit_simulation", audit_simulation)
builder.add_node("format_result", format_result)

builder.add_edge(START, "validate_request")
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "run_admitted_simulation": "run_admitted_simulation",
        "format_result": "format_result",
    },
)
builder.add_conditional_edges(
    "run_admitted_simulation",
    route_after_run,
    {
        "audit_market": "audit_market",
        "format_result": "format_result",
    },
)

audit_chain = (
    ("audit_market", "audit_volatility"),
    ("audit_volatility", "audit_greeks"),
    ("audit_greeks", "audit_strategy"),
    ("audit_strategy", "audit_risk"),
    ("audit_risk", "audit_planner"),
    ("audit_planner", "audit_portfolio"),
    ("audit_portfolio", "audit_simulation"),
)
for current, next_node in audit_chain:
    builder.add_conditional_edges(
        current,
        route_after_audit,
        {
            "continue": next_node,
            "format_result": "format_result",
        },
    )

builder.add_edge("audit_simulation", "format_result")
builder.add_edge("format_result", END)

graph = builder.compile()

__all__ = [
    "VisibleWorkflowState",
    "audit_market",
    "audit_planner",
    "audit_portfolio",
    "audit_simulation",
    "format_result",
    "graph",
]
