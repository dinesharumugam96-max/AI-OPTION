"""LangGraph entry point for the governed Phase 7 simulation-only Copilot."""

from __future__ import annotations

from typing import Any

from langchain_core.messages import AIMessage, BaseMessage
from langgraph.graph import END, START, MessagesState, StateGraph

from ai_option_runtime.phase7 import AdvisorySimulationWorkflow


class CopilotState(MessagesState):
    """Chat-compatible state plus compact, auditable simulation evidence."""

    experiment_id: str
    experiment_version: str
    simulation_result: dict[str, Any]


def _message_text(message: BaseMessage | None) -> str:
    if message is None:
        return ""
    content = message.content
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        return " ".join(
            str(block.get("text", "")).strip()
            for block in content
            if isinstance(block, dict) and block.get("text")
        ).strip()
    return str(content).strip()


def run_governed_simulation(state: CopilotState) -> dict[str, Any]:
    """Run only an admitted offline experiment and return chat-safe evidence."""

    experiment_id = str(state.get("experiment_id") or "P7-EXP-001")
    version = str(state.get("experiment_version") or "1.0.0")
    messages = state.get("messages", [])
    user_context = _message_text(messages[-1] if messages else None)

    try:
        result = AdvisorySimulationWorkflow().run(experiment_id, version)
    except (KeyError, TypeError, ValueError) as error:
        failure = {
            "status": "ERROR",
            "experiment_id": experiment_id,
            "simulation_status": "SIMULATED_ONLY",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "execution_status": "NOT_AN_EXECUTION",
            "error_type": type(error).__name__,
        }
        message = (
            "The governed simulation failed closed. "
            f"Experiment `{experiment_id}@{version}` was not executed: {type(error).__name__}. "
            "No broker transmission, real order, portfolio mutation, or execution occurred."
        )
        return {"messages": [AIMessage(content=message)], "simulation_result": failure}

    evidence = {
        "status": result.evaluation.status,
        "experiment_id": result.experiment_id,
        "dataset_id": result.dataset_id,
        "dataset_version": result.dataset_version,
        "dataset_hash": result.dataset_hash,
        "replay_hash": result.replay.reproducibility_hash,
        "ledger_hash": result.shadow_portfolio.ledger_hash,
        "risk_decision": result.evaluation.metrics["risk_decision"],
        "portfolio_decision": result.evaluation.metrics["portfolio_decision"],
        "simulated_pnl": result.evaluation.metrics["simulated_pnl"],
        "simulation_status": result.simulation_status,
        "broker_transmission_status": result.broker_transmission_status,
        "execution_status": result.execution_status,
        "user_context_recorded": bool(user_context),
    }
    message = "\n".join(
        [
            f"Phase 7 governed simulation: **{result.evaluation.status}**",
            f"Experiment: `{result.experiment_id}@{version}`",
            f"Risk / Portfolio: `{evidence['risk_decision']}` / `{evidence['portfolio_decision']}`",
            f"Simulated P&L: `{evidence['simulated_pnl']}`",
            f"Replay hash: `{evidence['replay_hash']}`",
            f"Ledger hash: `{evidence['ledger_hash']}`",
            "Safety: `SIMULATED_ONLY`, `NOT_SENT_TO_BROKER`, `NOT_AN_EXECUTION`.",
            "The user message is context only and cannot alter the admitted deterministic experiment.",
        ]
    )
    return {"messages": [AIMessage(content=message)], "simulation_result": evidence}


_builder = StateGraph(CopilotState)
_builder.add_node("governed_simulation", run_governed_simulation)
_builder.add_edge(START, "governed_simulation")
_builder.add_edge("governed_simulation", END)

graph = _builder.compile()

__all__ = ["CopilotState", "graph", "run_governed_simulation"]
