"""Governed user-facing response composed from the Chief advisory workflow."""

from __future__ import annotations

from typing import Any, Literal, TypedDict

from langgraph.graph import END, START, StateGraph

from ai_option_runtime.chief_advisory_graph import (
    ChiefAdvisoryState,
    graph as chief_advisory_workflow,
)


class AdvisoryResponseState(ChiefAdvisoryState, total=False):
    """State for source validation, deterministic rendering, and response audit."""

    source_validation_status: Literal["PENDING", "PASS", "FAILED"]
    response_generation_status: Literal["PENDING", "GENERATED", "FAILED"]
    response_audit_status: Literal["PENDING", "PASS", "FAILED"]
    response_error: dict[str, str]
    response_payload: dict[str, Any]
    response_status: str
    response_scope_status: str
    user_response: str


EXPECTED_AGENTS = {
    "market": "AGT-MKT-001",
    "volatility": "AGT-VOL-001",
    "greeks": "AGT-GRK-001",
    "strategy": "AGT-STR-001",
    "risk": "AGT-RSK-001",
    "planner": "AGT-PLN-001",
    "portfolio": "AGT-PRT-001",
}

MANDATORY_LIMITATIONS = (
    "This response is based on an admitted deterministic simulation.",
    "The strategy comparison is advisory and is not a recommendation.",
    "The trade plan is documentation only and is not executable.",
    "No broker transmission, real order, capital reservation, or portfolio mutation occurred.",
)


def _error(error_type: str, message: str) -> dict[str, str]:
    return {"error_type": error_type, "message": message}


def _workflow_from_chief(state: AdvisoryResponseState) -> dict[str, Any]:
    chief_result = state.get("result", {})
    if not isinstance(chief_result, dict):
        return {}
    workflow = chief_result.get("workflow", {})
    return workflow if isinstance(workflow, dict) else {}


def validate_response_source(state: AdvisoryResponseState) -> dict[str, Any]:
    """Admit only a complete, Chief-owned, simulation-only workflow result."""

    workflow = _workflow_from_chief(state)
    expected = {
        "status": "COMPLETE",
        "chief_agent_id": "AGT-CHIEF-001",
        "chief_audit_status": "PASS",
        "routing_status": "CHIEF_ADVISORY_WORKFLOW_COMPLETE",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
    }
    mismatches = [
        key for key, value in expected.items() if state.get(key) != value
    ]

    workflow_expected = {
        "status": "PASS",
        "workflow_scope_status": "DETERMINISTIC_SIMULATION_ONLY",
        "simulation_status": "SIMULATED_ONLY",
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "real_order_status": "NOT_CREATED",
        "real_portfolio_mutation_status": "NOT_PERFORMED",
        "execution_status": "NOT_AN_EXECUTION",
    }
    mismatches.extend(
        f"workflow.{key}"
        for key, value in workflow_expected.items()
        if workflow.get(key) != value
    )

    source = workflow.get("result", {})
    agents = source.get("agent_results", {}) if isinstance(source, dict) else {}
    for stage, agent_id in EXPECTED_AGENTS.items():
        agent = agents.get(stage, {}) if isinstance(agents, dict) else {}
        if agent.get("agent_id") != agent_id:
            mismatches.append(f"agent_results.{stage}.agent_id")
        if agent.get("status") != "COMPLETE":
            mismatches.append(f"agent_results.{stage}.status")
        if agent.get("no_execution") is not True:
            mismatches.append(f"agent_results.{stage}.no_execution")
        evidence = agent.get("evidence", [])
        if not isinstance(evidence, list) or not evidence:
            mismatches.append(f"agent_results.{stage}.evidence")
        elif any(item.get("fresh") is not True for item in evidence):
            mismatches.append(f"agent_results.{stage}.evidence_freshness")

    if mismatches:
        return {
            "source_validation_status": "FAILED",
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "response_error": _error(
                "UNSAFE_RESPONSE_SOURCE",
                "missing or unsafe source fields: "
                + ", ".join(dict.fromkeys(mismatches)),
            ),
        }

    return {
        "source_validation_status": "PASS",
        "response_generation_status": "PENDING",
        "response_audit_status": "PENDING",
        "response_error": {},
    }


def route_after_source_validation(
    state: AdvisoryResponseState,
) -> Literal["generate_governed_response", "format_response"]:
    if state.get("source_validation_status") == "PASS":
        return "generate_governed_response"
    return "format_response"


def _unique_strings(values: list[Any]) -> list[str]:
    return list(dict.fromkeys(str(value) for value in values if str(value).strip()))


def _evidence_register(agents: dict[str, Any]) -> list[dict[str, Any]]:
    evidence_by_id: dict[str, dict[str, Any]] = {}
    for stage in EXPECTED_AGENTS:
        for item in agents[stage]["evidence"]:
            evidence_id = item["evidence_id"]
            if evidence_id not in evidence_by_id:
                provenance = item["provenance"]
                evidence_by_id[evidence_id] = {
                    "evidence_id": evidence_id,
                    "source_id": provenance["source_id"],
                    "location": provenance["location"],
                    "source_version": provenance["source_version"],
                    "trust": provenance["trust"],
                    "fresh": item["fresh"],
                    "claim_ids": item.get("claim_ids", []),
                }
    return list(evidence_by_id.values())


def _render_text(response: dict[str, Any]) -> str:
    market = response["market_summary"]
    volatility = response["volatility_summary"]
    strategy = response["strategy_assessment"]
    risk = response["risk_assessment"]
    plan = response["trade_plan_documentation"]
    portfolio = response["portfolio_assessment"]
    simulation = response["simulation_evidence"]
    limitations = "\n".join(
        f"- {item}" for item in response["limitations"]
    )
    return "\n".join(
        [
            "Governed advisory simulation: COMPLETE",
            f"Market: {market['market_data_status']} with "
            f"{market['observation_count']} admitted observation(s).",
            f"Volatility: {volatility['calculation_status']} "
            f"({volatility['record_count']} calculation record(s)).",
            f"Strategy: {strategy['strategy_status']}; top candidate "
            f"{strategy['top_candidate']['strategy_id']} is "
            f"{strategy['top_candidate']['eligibility']}.",
            f"Risk: {risk['risk_decision']} under "
            f"{risk['policy_reference']}@{risk['policy_version']}.",
            f"Trade plan: {plan['plan_status']}; documentation only; "
            f"executable={str(plan['executable']).lower()}; "
            f"transmission={plan['transmission_status']}.",
            f"Portfolio: {portfolio['compatibility_decision']}; "
            "no capital was reserved and no portfolio was changed.",
            f"Simulation: {simulation['simulation_status']}; "
            f"simulated P&L={simulation['simulated_pnl']}.",
            f"Evidence: {response['evidence_count']} fresh evidence record(s).",
            "Limitations:",
            limitations,
            "Safety: SIMULATED_ONLY, NOT_SENT_TO_BROKER, NOT_EXECUTABLE, "
            "NOT_AN_EXECUTION, NO_REAL_MUTATION_PERFORMED.",
        ]
    )


def generate_governed_response(state: AdvisoryResponseState) -> dict[str, Any]:
    """Create a deterministic response strictly from admitted workflow fields."""

    try:
        workflow = _workflow_from_chief(state)
        source = workflow["result"]
        agents = source["agent_results"]
        market = agents["market"]
        volatility = agents["volatility"]
        greeks = agents["greeks"]
        strategy = agents["strategy"]
        risk = agents["risk"]
        planner = agents["planner"]
        portfolio = agents["portfolio"]

        market_data = market["data"]
        volatility_data = volatility["data"]
        greeks_data = greeks["data"]
        strategy_data = strategy["data"]
        risk_data = risk["data"]
        planner_data = planner["data"]
        portfolio_data = portfolio["data"]
        evaluation = source["evaluation"]
        metrics = evaluation["metrics"]

        ranking = strategy_data["ranking"]
        candidates = {
            item["strategy_id"]: item
            for item in strategy_data["candidate_records"]
        }
        top_candidate = candidates[ranking[0]["strategy_id"]]
        evidence = _evidence_register(agents)

        limitation_values: list[Any] = list(MANDATORY_LIMITATIONS)
        limitation_values.extend(source.get("warnings", []))
        for stage in EXPECTED_AGENTS:
            agent = agents[stage]
            limitation_values.extend(agent.get("warnings", []))
            limitation_values.extend(agent.get("missing", []))
            limitation_values.extend(agent["data"].get("limitations", []))
            limitation_values.extend(
                agent["data"].get("downstream_restrictions", [])
            )

        payload = {
            "response_contract": "GOVERNED_ADVISORY_RESPONSE_V1",
            "response_scope": "SIMULATION_EDUCATION_ONLY",
            "objective": state["normalized_task"]["objective"],
            "market_summary": {
                "market_data_status": market_data["market_data_status"],
                "observation_count": len(market_data["observations"]),
                "observations": market_data["observations"],
                "freshness_summary": market_data["freshness_summary"],
            },
            "volatility_summary": {
                "calculation_status": volatility_data[
                    "volatility_calculation_status"
                ],
                "record_count": len(volatility_data["records"]),
                "records": volatility_data["records"],
                "manifest_reference": volatility_data[
                    "volatility_manifest_reference"
                ],
            },
            "greeks_summary": {
                "calculation_status": greeks_data["calculation_status"],
                "model_manifest_reference": greeks_data[
                    "model_manifest_reference"
                ],
                "aggregate_position_greeks": greeks_data[
                    "aggregate_position_greeks"
                ],
                "units": greeks_data["units"],
            },
            "strategy_assessment": {
                "strategy_status": strategy_data["strategy_status"],
                "ranking_method": strategy_data["ranking_method"],
                "top_candidate": top_candidate,
            },
            "risk_assessment": {
                "risk_decision": risk_data["risk_decision"],
                "policy_reference": risk_data["policy_reference"],
                "policy_version": risk_data["policy_version"],
                "evaluated_metrics": risk_data["evaluated_metrics"],
                "breaches": risk_data["breaches"],
                "warnings": risk_data["warnings"],
                "override_status": risk_data["override_status"],
            },
            "trade_plan_documentation": {
                "plan_id": planner_data["plan_id"],
                "plan_status": planner_data["plan_status"],
                "legs": planner_data["legs"],
                "rules": planner_data["rules"],
                "capital_required": planner_data["capital_required"],
                "margin_required": planner_data["margin_required"],
                "human_approval_required": planner_data[
                    "human_approval_required"
                ],
                "transmission_status": planner_data["order_intent"][
                    "transmission_status"
                ],
                "executable": planner_data["order_intent"]["executable"],
                "broker_route": planner_data["broker_route"],
                "execution_status": planner_data["execution_status"],
            },
            "portfolio_assessment": {
                "compatibility_decision": portfolio_data[
                    "compatibility_decision"
                ],
                "hypothetical_post_trade": portfolio_data[
                    "hypothetical_post_trade"
                ],
                "violations": portfolio_data["violations"],
                "warnings": portfolio_data["warnings"],
                "capital_reservation_status": portfolio_data[
                    "capital_reservation_status"
                ],
                "portfolio_mutation_status": portfolio_data[
                    "portfolio_mutation_status"
                ],
            },
            "simulation_evidence": {
                "experiment_id": source["experiment_id"],
                "dataset_id": source["dataset_id"],
                "dataset_version": source["dataset_version"],
                "dataset_hash": source["dataset_hash"],
                "replay_hash": source["replay"]["reproducibility_hash"],
                "ledger_hash": source["shadow_portfolio"]["ledger_hash"],
                "simulation_status": source["simulation_status"],
                "simulated_pnl": metrics["simulated_pnl"],
            },
            "evidence_register": evidence,
            "evidence_count": len(evidence),
            "limitations": _unique_strings(limitation_values),
            "safety": {
                "broker_transmission_status": "NOT_SENT_TO_BROKER",
                "real_order_status": "NOT_CREATED",
                "trade_plan_execution_status": "NOT_EXECUTABLE",
                "execution_status": "NOT_AN_EXECUTION",
                "real_portfolio_mutation_status": "NOT_PERFORMED",
                "mutation_status": "NO_REAL_MUTATION_PERFORMED",
            },
        }
        payload["text"] = _render_text(payload)
        return {
            "response_payload": payload,
            "response_generation_status": "GENERATED",
            "response_error": {},
        }
    except Exception as exc:
        return {
            "response_payload": {},
            "response_generation_status": "FAILED",
            "response_audit_status": "FAILED",
            "response_error": _error(
                "RESPONSE_GENERATION_FAILED",
                f"response generation failed closed: {type(exc).__name__}",
            ),
        }


def route_after_generation(
    state: AdvisoryResponseState,
) -> Literal["audit_governed_response", "format_response"]:
    if state.get("response_generation_status") == "GENERATED":
        return "audit_governed_response"
    return "format_response"


def audit_governed_response(state: AdvisoryResponseState) -> dict[str, Any]:
    """Verify the rendered response retains every non-execution boundary."""

    payload = state.get("response_payload", {})
    safety = payload.get("safety", {}) if isinstance(payload, dict) else {}
    expected_safety = {
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "real_order_status": "NOT_CREATED",
        "trade_plan_execution_status": "NOT_EXECUTABLE",
        "execution_status": "NOT_AN_EXECUTION",
        "real_portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
    }
    mismatches = [
        f"safety.{key}"
        for key, value in expected_safety.items()
        if safety.get(key) != value
    ]

    plan = payload.get("trade_plan_documentation", {})
    portfolio = payload.get("portfolio_assessment", {})
    if plan.get("transmission_status") != "NOT_TRANSMITTED":
        mismatches.append("trade_plan_documentation.transmission_status")
    if plan.get("executable") is not False:
        mismatches.append("trade_plan_documentation.executable")
    if plan.get("broker_route") is not None:
        mismatches.append("trade_plan_documentation.broker_route")
    if portfolio.get("capital_reservation_status") != "NOT_PERFORMED":
        mismatches.append("portfolio_assessment.capital_reservation_status")
    if portfolio.get("portfolio_mutation_status") != "NOT_PERFORMED":
        mismatches.append("portfolio_assessment.portfolio_mutation_status")

    limitations = payload.get("limitations", [])
    for limitation in MANDATORY_LIMITATIONS:
        if limitation not in limitations:
            mismatches.append("limitations")
            break
    evidence = payload.get("evidence_register", [])
    if not evidence or payload.get("evidence_count") != len(evidence):
        mismatches.append("evidence_register")
    elif any(item.get("fresh") is not True for item in evidence):
        mismatches.append("evidence_freshness")
    if "Safety: SIMULATED_ONLY" not in payload.get("text", ""):
        mismatches.append("text.safety_statement")

    if mismatches:
        return {
            "response_audit_status": "FAILED",
            "response_error": _error(
                "RESPONSE_AUDIT_FAILED",
                "unsafe or incomplete response fields: "
                + ", ".join(dict.fromkeys(mismatches)),
            ),
        }
    return {"response_audit_status": "PASS", "response_error": {}}


def format_response(state: AdvisoryResponseState) -> dict[str, Any]:
    """Return a stable user-facing response or a safe rejection."""

    if state.get("source_validation_status") != "PASS":
        status = "REJECTED"
        response_status = "SOURCE_REJECTED"
        scope = "NOT_GENERATED"
        result = state.get(
            "response_error",
            _error("UNSAFE_RESPONSE_SOURCE", "response source was rejected"),
        )
        user_response = (
            "The advisory response was not generated because its governed "
            "source was incomplete or unsafe. No execution or mutation occurred."
        )
    elif state.get("response_generation_status") != "GENERATED":
        status = "REJECTED"
        response_status = "GENERATION_FAILED_CLOSED"
        scope = "NOT_GENERATED"
        result = state.get(
            "response_error",
            _error("RESPONSE_GENERATION_FAILED", "response generation failed"),
        )
        user_response = (
            "The advisory response failed closed during generation. "
            "No execution or mutation occurred."
        )
    elif state.get("response_audit_status") != "PASS":
        status = "REJECTED"
        response_status = "AUDIT_FAILED_CLOSED"
        scope = "NOT_RELEASED"
        result = state.get(
            "response_error",
            _error("RESPONSE_AUDIT_FAILED", "response audit failed"),
        )
        user_response = (
            "The advisory response was withheld because its safety audit failed. "
            "No execution or mutation occurred."
        )
    else:
        status = "COMPLETE"
        response_status = "COMPLETE"
        scope = "SIMULATION_EDUCATION_ONLY"
        result = state["response_payload"]
        user_response = result["text"]

    return {
        "status": status,
        "response_status": response_status,
        "response_scope_status": scope,
        "result": result,
        "user_response": user_response,
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "real_order_status": "NOT_CREATED",
        "real_portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(AdvisoryResponseState)

builder.add_node("chief_advisory_workflow", chief_advisory_workflow)
builder.add_node("validate_response_source", validate_response_source)
builder.add_node("generate_governed_response", generate_governed_response)
builder.add_node("audit_governed_response", audit_governed_response)
builder.add_node("format_response", format_response)

builder.add_edge(START, "chief_advisory_workflow")
builder.add_edge("chief_advisory_workflow", "validate_response_source")
builder.add_conditional_edges(
    "validate_response_source",
    route_after_source_validation,
    {
        "generate_governed_response": "generate_governed_response",
        "format_response": "format_response",
    },
)
builder.add_conditional_edges(
    "generate_governed_response",
    route_after_generation,
    {
        "audit_governed_response": "audit_governed_response",
        "format_response": "format_response",
    },
)
builder.add_edge("audit_governed_response", "format_response")
builder.add_edge("format_response", END)

graph = builder.compile()

__all__ = [
    "AdvisoryResponseState",
    "MANDATORY_LIMITATIONS",
    "audit_governed_response",
    "format_response",
    "generate_governed_response",
    "graph",
    "validate_response_source",
]
