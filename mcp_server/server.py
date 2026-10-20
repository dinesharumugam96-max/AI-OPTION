"""AI-OPTION MCP server: governed, read-only tools plus synthetic paper simulation.

This server intentionally does not expose broker orders, live execution, or portfolio mutation.
Run with Streamable HTTP for Docker and remote MCP hosts.
"""
from __future__ import annotations

import json
import logging
import os
import sys
from pathlib import Path
from typing import Any
from uuid import uuid4

from mcp.server.fastmcp import FastMCP

# The runtime package is installed by the Dockerfile. The repository-root path is
# also explicit so local development works when launched from the repository root.
REPOSITORY_ROOT = Path(os.getenv("AI_OPTION_REPOSITORY_ROOT", Path(__file__).resolve().parents[1])).resolve()
TENANT_ID = os.getenv("AI_OPTION_MCP_TENANT_ID", "tenant-a")

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"), stream=sys.stderr)
logger = logging.getLogger("ai_option_mcp")

mcp = FastMCP(
    "AI_MCP",
    instructions=(
        "AI-OPTION educational and paper-simulation tools. Ground knowledge answers in returned "
        "evidence. Do not claim data is live unless a tool explicitly says so. All simulations are "
        "synthetic/advisory: no broker transmission, real orders, or real portfolio mutation."
    ),
    host=os.getenv("MCP_HOST", "0.0.0.0"),
    port=int(os.getenv("MCP_PORT", "8000")),
)


def _to_jsonable(value: Any) -> Any:
    if hasattr(value, "model_dump"):
        return value.model_dump(mode="json")
    if hasattr(value, "__dataclass_fields__"):
        from dataclasses import asdict
        return asdict(value)
    if isinstance(value, dict):
        return {str(k): _to_jsonable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [_to_jsonable(item) for item in value]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)


@mcp.tool()
def search_trading_knowledge(query: str, result_count: int = 5) -> dict[str, Any]:
    """Search the approved AI-OPTION knowledge corpus and return evidence snippets.

    Use for source-grounded questions about options, volatility, technical analysis,
    strategy construction, risk, and trading psychology. This is not live market data.
    """
    clean_query = " ".join(query.split())
    if not clean_query:
        raise ValueError("query must not be empty")
    if len(clean_query) > 1500:
        raise ValueError("query must be 1500 characters or fewer")
    if not 1 <= result_count <= 10:
        raise ValueError("result_count must be between 1 and 10")

    try:
        from ai_option_runtime.retrieval_factory import build_retrieval_pipeline
        from runtime.retrieval import RetrievalQuery

        adapter = build_retrieval_pipeline(tenant_id=TENANT_ID)
        request = RetrievalQuery(
            query_id=f"mcp:{uuid4()}",
            tenant_id=TENANT_ID,
            text=clean_query,
            allowed_acl=frozenset({"public", "educational", "internal"}),
            result_k=result_count,
            max_context_chars=8000,
        )
        result = adapter.retrieve(request)
        return {
            "status": "ok",
            "query": clean_query,
            "live_market_data": False,
            "evidence": _to_jsonable(result),
        }
    except Exception as exc:
        logger.exception("Knowledge retrieval failed")
        return {
            "status": "unavailable",
            "query": clean_query,
            "error_code": "KNOWLEDGE_RETRIEVAL_UNAVAILABLE",
            "message": "The approved knowledge snapshot could not be queried. Check knowledge sync and source-manifest configuration.",
        }


@mcp.tool()
def explain_option_type(option_type: str) -> dict[str, Any]:
    """Explain CE (call) or PE (put) in simple terms, with a clearly illustrative NIFTY example."""
    kind = option_type.strip().upper()
    if kind in {"CE", "CALL"}:
        return {
            "option_type": "CE",
            "meaning": "A call buyer has the right, but not the obligation, to buy the underlying at the strike, subject to contract terms.",
            "illustrative_example": {
                "assumed_nifty_at_entry": 25000,
                "strike": 25200,
                "premium_per_unit": 100,
                "assumed_nifty_at_expiry": 25500,
                "intrinsic_value_per_unit_at_expiry": 300,
                "approx_profit_per_unit_before_costs": 200,
            },
            "assumptions": "Illustrative numbers only; not current NIFTY data or a trade recommendation.",
            "risk": "A long option buyer can lose the premium paid and costs.",
        }
    if kind in {"PE", "PUT"}:
        return {
            "option_type": "PE",
            "meaning": "A put buyer has the right, but not the obligation, to sell the underlying at the strike, subject to contract terms.",
            "illustrative_example": {
                "assumed_nifty_at_entry": 25000,
                "strike": 24800,
                "premium_per_unit": 100,
                "assumed_nifty_at_expiry": 24400,
                "intrinsic_value_per_unit_at_expiry": 400,
                "approx_profit_per_unit_before_costs": 300,
            },
            "assumptions": "Illustrative numbers only; not current NIFTY data or a trade recommendation.",
            "risk": "A long option buyer can lose the premium paid and costs.",
        }
    raise ValueError("option_type must be CE/CALL or PE/PUT")


@mcp.tool()
def get_supported_strategy_profile(strategy: str) -> dict[str, Any]:
    """Return a supported strategy's documented educational profile, risks, and source references."""
    clean = " ".join(strategy.split())
    if not clean or len(clean) > 120:
        raise ValueError("strategy must be 1–120 characters")
    from ai_option_runtime.strategy_payoff import profile_for_query

    profile = profile_for_query(clean)
    if profile is None:
        return {
            "status": "unsupported",
            "requested_strategy": clean,
            "supported_strategies": ["Iron Condor"],
            "message": "This runtime currently exposes only the Iron Condor profile through this tool. No profile was inferred.",
        }
    return {"status": "ok", "profile": _to_jsonable(profile), "illustrative_only": True}


@mcp.tool()
def run_admitted_paper_simulation(experiment_id: str = "P7-EXP-001", version: str = "1.0.0") -> dict[str, Any]:
    """Run the repository's admitted synthetic Phase 7 replay/paper simulation.

    This never sends an order to a broker and never mutates a real portfolio.
    """
    if not experiment_id or len(experiment_id) > 100:
        raise ValueError("experiment_id must be 1–100 characters")
    if not version or len(version) > 40:
        raise ValueError("version must be 1–40 characters")
    try:
        from ai_option_runtime.phase7.workflow import AdvisorySimulationWorkflow

        result = AdvisorySimulationWorkflow().run(experiment_id=experiment_id, version=version)
        payload = _to_jsonable(result)
        return {
            "status": "ok",
            "simulation": payload,
            "execution_status": "NOT_AN_EXECUTION",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "portfolio_mutation_status": "NOT_PERFORMED",
            "live_market_data": False,
        }
    except Exception as exc:
        logger.exception("Paper simulation failed")
        return {
            "status": "failed",
            "error_code": "PAPER_SIMULATION_FAILED",
            "message": "The admitted simulation did not complete. Check experiment manifests, dataset versions, and runtime configuration.",
            "execution_status": "NOT_AN_EXECUTION",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "portfolio_mutation_status": "NOT_PERFORMED",
        }


if __name__ == "__main__":
    # Keep stdout reserved for MCP protocol messages.
    mcp.run(transport="streamable-http")
