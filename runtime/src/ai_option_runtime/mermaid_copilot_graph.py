"""Phase 7 user-facing copilot graph aligned to the approved Mermaid topology.

User -> Chief -> Workflow -> specialist simulation -> Analysis Join -> Risk ->
Trade Planner -> Portfolio -> Chief synthesis -> User.

The existing Phase 7 workflow remains authoritative for specialist evaluation,
Risk validation, planning, Portfolio validation and paper simulation.
This graph adds the governed user-facing orchestration layer only.
"""
from __future__ import annotations

from hashlib import sha256
from typing import Any, Literal, TypedDict

from langchain_core.messages import HumanMessage
from langgraph.graph import END, START, StateGraph

from ai_option_runtime.phase7 import AdvisorySimulationWorkflow


class MermaidCopilotState(TypedDict, total=False):
    messages: list[Any]
    tenant_id: str
    user_request: str
    request_id: str
    experiment_id: str
    experiment_version: str
    status: str
    error: dict[str, str]
    workflow_result: dict[str, Any]
    specialist_join: dict[str, Any]
    risk_gate: dict[str, Any]
    trade_plan: dict[str, Any]
    portfolio_review: dict[str, Any]
    research_result: dict[str, Any]
    learning_result: dict[str, Any]
    user_response: str
    execution_status: str
    broker_transmission_status: str
    mutation_status: str


DEFAULT_EXPERIMENT_ID = "P7-EXP-001"
DEFAULT_EXPERIMENT_VERSION = "1.0.0"
EXPECTED_AGENTS = {
    "market": "AGT-MKT-001",
    "volatility": "AGT-VOL-001",
    "greeks": "AGT-GRK-001",
    "strategy": "AGT-STR-001",
    "risk": "AGT-RSK-001",
    "planner": "AGT-PLN-001",
    "portfolio": "AGT-PRT-001",
}


def _text(value: Any) -> str:
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, dict):
        return str(value.get("content", "")).strip()
    return str(value or "").strip()


def chief_intake(state: MermaidCopilotState) -> dict[str, Any]:
    messages = state.get("messages", [])
    request = _text(messages[-1] if messages else state.get("user_request"))
    if not request:
        return {
            "status": "REJECTED",
            "error": {
                "error_type": "EMPTY_REQUEST",
                "message": "A non-empty user request is required.",
            },
        }
    digest = sha256(request.encode("utf-8")).hexdigest()[:16]
    return {
        "user_request": request[:4000],
        "request_id": f"mermaid-{digest}",
        "tenant_id": str(state.get("tenant_id", "tenant-a")),
        "experiment_id": str(state.get("experiment_id", DEFAULT_EXPERIMENT_ID)),
        "experiment_version": str(
            state.get("experiment_version", DEFAULT_EXPERIMENT_VERSION)
        ),
        "status": "ADMITTED",
        "error": {},
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
    }


def route_after_intake(
    state: MermaidCopilotState,
) -> Literal["run_workflow", "format_failure"]:
    return "run_workflow" if state.get("status") == "ADMITTED" else "format_failure"


def run_workflow(state: MermaidCopilotState) -> dict[str, Any]:
    try:
        result = AdvisorySimulationWorkflow().run(
            state["experiment_id"],
            state["experiment_version"],
        )
        return {
            "workflow_result": result.model_dump(mode="json"),
            "status": "WORKFLOW_COMPLETE",
            "error": {},
        }
    except Exception as exc:
        return {
            "status": "FAILED_CLOSED",
            "error": {
                "error_type": type(exc).__name__,
                "message": "The admitted Phase 7 workflow failed closed.",
            },
        }


def route_after_workflow(
    state: MermaidCopilotState,
) -> Literal["join_analysis", "format_failure"]:
    return (
        "join_analysis"
        if state.get("status") == "WORKFLOW_COMPLETE"
        else "format_failure"
    )


def join_analysis(state: MermaidCopilotState) -> dict[str, Any]:
    workflow = state.get("workflow_result", {})
    agents = workflow.get("agent_results", {})
    missing: list[str] = []
    joined: dict[str, Any] = {}

    for name, agent_id in EXPECTED_AGENTS.items():
        result = agents.get(name)
        if not isinstance(result, dict) or result.get("agent_id") != agent_id:
            missing.append(name)
            continue
        joined[name] = result

    if missing:
        return {
            "status": "FAILED_CLOSED",
            "error": {
                "error_type": "SPECIALIST_JOIN_FAILED",
                "message": (
                    "Missing or invalid specialist results: "
                    + ", ".join(missing)
                ),
            },
        }

    return {
        "specialist_join": {
            "status": "PASS",
            "specialists": joined,
            "count": len(joined),
            "research_path": "OPTIONAL_NOT_INVOKED",
            "learning_path": "OPTIONAL_NOT_INVOKED",
        },
        "status": "ANALYSIS_JOINED",
    }


def route_after_join(
    state: MermaidCopilotState,
) -> Literal["risk_gate", "format_failure"]:
    return (
        "risk_gate"
        if state.get("status") == "ANALYSIS_JOINED"
        else "format_failure"
    )


def risk_gate(state: MermaidCopilotState) -> dict[str, Any]:
    risk = state["specialist_join"]["specialists"]["risk"]
    decision = risk.get("data", {}).get("risk_decision", "UNKNOWN")
    valid = decision in {
        "PASS",
        "PASS_WITH_WARNINGS",
        "REVIEW_REQUIRED",
        "VETO",
    }
    return {
        "risk_gate": {
            "status": "PASS" if valid else "FAILED",
            "decision": decision,
            "agent_id": "AGT-RSK-001",
        },
        "status": "RISK_VALIDATED" if valid else "FAILED_CLOSED",
    }


def route_after_risk(
    state: MermaidCopilotState,
) -> Literal["trade_planner", "format_failure"]:
    return (
        "trade_planner"
        if state.get("status") == "RISK_VALIDATED"
        else "format_failure"
    )


def trade_planner(state: MermaidCopilotState) -> dict[str, Any]:
    planner = state["specialist_join"]["specialists"]["planner"]
    data = planner.get("data", {})
    order_intent = data.get("order_intent", {})

    if (
        order_intent.get("executable") is not False
        or order_intent.get("transmission_status") != "NOT_TRANSMITTED"
    ):
        return {
            "status": "FAILED_CLOSED",
            "error": {
                "error_type": "PLANNER_BOUNDARY_FAILED",
                "message": "Trade Planner produced an unsafe execution claim.",
            },
        }

    return {
        "trade_plan": {
            "status": "PASS",
            "agent_id": "AGT-PLN-001",
            "plan": data,
        },
        "status": "PLAN_VALIDATED",
    }


def route_after_planner(
    state: MermaidCopilotState,
) -> Literal["portfolio_review", "format_failure"]:
    return (
        "portfolio_review"
        if state.get("status") == "PLAN_VALIDATED"
        else "format_failure"
    )


def portfolio_review(state: MermaidCopilotState) -> dict[str, Any]:
    portfolio = state["specialist_join"]["specialists"]["portfolio"]
    data = portfolio.get("data", {})

    if (
        data.get("capital_reservation_status") != "NOT_PERFORMED"
        or data.get("portfolio_mutation_status") != "NOT_PERFORMED"
    ):
        return {
            "status": "FAILED_CLOSED",
            "error": {
                "error_type": "PORTFOLIO_BOUNDARY_FAILED",
                "message": "Portfolio validation reported a prohibited mutation.",
            },
        }

    return {
        "portfolio_review": {
            "status": "PASS",
            "agent_id": "AGT-PRT-001",
            "decision": data.get("compatibility_decision"),
            "mutation": "NOT_PERFORMED",
        },
        "status": "PORTFOLIO_VALIDATED",
    }


def route_after_portfolio(
    state: MermaidCopilotState,
) -> Literal["chief_synthesis", "format_failure"]:
    return (
        "chief_synthesis"
        if state.get("status") == "PORTFOLIO_VALIDATED"
        else "format_failure"
    )


def chief_synthesis(state: MermaidCopilotState) -> dict[str, Any]:
    workflow = state["workflow_result"]
    evaluation = workflow.get("evaluation", {})
    risk = state["risk_gate"]["decision"]
    portfolio = state["portfolio_review"]["decision"]
    replay = workflow.get("replay", {})
    shadow = workflow.get("shadow_portfolio", {})

    response = (
        "## Phase 7 Copilot Assessment\n\n"
        f"Request: {state['user_request']}\n\n"
        f"Risk gate: {risk}\n"
        f"Portfolio compatibility: {portfolio}\n"
        f"Simulation: {workflow.get('simulation_status', 'SIMULATED_ONLY')}\n"
        f"Evaluation: {evaluation.get('status', 'UNKNOWN')}\n\n"
        "### Mermaid agent path\n"
        "- Chief -> Workflow / Routing\n"
        "- Market + Volatility + Greeks + Strategy -> Analysis Join\n"
        "- Analysis Join -> Risk Gate\n"
        "- Risk Gate -> Trade Planner\n"
        "- Trade Planner -> Portfolio Review\n"
        "- Portfolio Review -> Chief Synthesis\n\n"
        "### Evidence\n"
        f"Dataset hash: {workflow.get('dataset_hash', 'UNAVAILABLE')}\n"
        f"Replay hash: {replay.get('reproducibility_hash', 'UNAVAILABLE')}\n"
        f"Ledger hash: {shadow.get('ledger_hash', 'UNAVAILABLE')}\n"
        f"Simulated fills: {evaluation.get('metrics', {}).get('simulated_fills', 'N/A')}\n\n"
        "### Boundary\n"
        "Paper/simulation only. No broker transmission. No real order. "
        "No real portfolio mutation. This is not an execution."
    )

    return {
        "user_response": response,
        "status": "COMPLETE",
        "execution_status": "NOT_AN_EXECUTION",
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        "learning_result": {"status": "OPTIONAL_NOT_INVOKED"},
        "research_result": {"status": "OPTIONAL_NOT_INVOKED"},
    }


def format_failure(state: MermaidCopilotState) -> dict[str, Any]:
    error = state.get("error") or {
        "error_type": "COPILOT_FAILED_CLOSED",
        "message": "The copilot failed closed.",
    }
    response = (
        "Copilot failed safely. Status: "
        f"{error.get('error_type')}. {error.get('message')}"
    )
    return {
        "user_response": response,
        "status": "FAILED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
    }


builder = StateGraph(MermaidCopilotState)
builder.add_node("chief_intake", chief_intake)
builder.add_node("run_workflow", run_workflow)
builder.add_node("join_analysis", join_analysis)
builder.add_node("risk_gate", risk_gate)
builder.add_node("trade_planner", trade_planner)
builder.add_node("portfolio_review", portfolio_review)
builder.add_node("chief_synthesis", chief_synthesis)
builder.add_node("format_failure", format_failure)

builder.add_edge(START, "chief_intake")
builder.add_conditional_edges("chief_intake", route_after_intake)
builder.add_conditional_edges("run_workflow", route_after_workflow)
builder.add_conditional_edges("join_analysis", route_after_join)
builder.add_conditional_edges("risk_gate", route_after_risk)
builder.add_conditional_edges("trade_planner", route_after_planner)
builder.add_conditional_edges("portfolio_review", route_after_portfolio)
builder.add_edge("chief_synthesis", END)
builder.add_edge("format_failure", END)

graph = builder.compile()

__all__ = ["MermaidCopilotState", "graph"]
