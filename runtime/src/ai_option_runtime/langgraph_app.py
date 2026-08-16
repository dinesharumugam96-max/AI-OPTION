"""Chat entry point for the complete governed advisory response pipeline."""

from __future__ import annotations

from hashlib import sha256
from typing import Any, Literal

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage
from langgraph.graph import END, START, MessagesState, StateGraph

from ai_option_runtime.advisory_response_graph import graph as advisory_response
from ai_option_runtime.chat_observability import (
    finalize_observability,
    initialize_observability,
)
from ai_option_runtime.educational_chat_graph import (
    EDUCATIONAL_INTENTS,
    graph as educational_response,
)
from ai_option_runtime.expiry_decision_graph import graph as expiry_decision_response
from ai_option_runtime.market_chart_graph import graph as market_chart_response
from ai_option_runtime.professional_analysis_graph import (
    graph as professional_analysis_response,
)
from ai_option_runtime.strategy_payoff import profile_for_query


class CopilotState(MessagesState):
    """Chat messages plus the full governed response and compatibility output."""

    experiment_id: str
    experiment_version: str
    tenant_id: str
    normalized_user_request: str
    chat_validation_status: Literal["PENDING", "VALID", "INVALID"]
    chat_validation_error: dict[str, str]
    chat_task_status: Literal[
        "PENDING",
        "BUILT",
        "BUILT_EDUCATIONAL",
        "BUILT_MARKET_CHART",
        "BUILT_PROFESSIONAL_ANALYSIS",
        "BUILT_EXPIRY_DECISION",
        "NOT_REQUIRED",
        "FAILED",
    ]
    chat_intent: Literal[
        "PENDING",
        "ADVISORY_SIMULATION",
        "KNOWLEDGE_EXPLANATION",
        "STRATEGY_EDUCATION",
        "PAYOFF_VISUALIZATION",
        "GREEKS_EDUCATION",
        "MARKET_CHART_ANALYSIS",
        "PROFESSIONAL_ANALYSIS",
        "EXPIRY_DECISION",
        "GREETING",
        "HELP",
        "UNSUPPORTED",
    ]
    intent_status: Literal["PENDING", "CLASSIFIED", "FAILED"]
    non_workflow_response: str
    task: dict[str, Any]
    normalized_task: dict[str, Any]
    source_validation_status: str
    response_generation_status: str
    response_audit_status: str
    response_status: str
    response_scope_status: str
    user_response: str
    result: dict[str, Any]
    status: str
    broker_transmission_status: str
    real_order_status: str
    real_portfolio_mutation_status: str
    mutation_status: str
    execution_status: str
    response_result: dict[str, Any]
    chat_audit_status: Literal["PENDING", "PASS", "FAILED"]
    chat_error: dict[str, str]
    chat_result: dict[str, Any]
    simulation_result: dict[str, Any]
    trace_context: dict[str, Any]
    trace_tags: list[str]
    audit_events: list[dict[str, Any]]
    trace_summary: dict[str, Any]
    langsmith_trace: dict[str, Any]
    observability_status: str


MAX_USER_MESSAGE_LENGTH = 4000
DEFAULT_EXPERIMENT_ID = "P7-EXP-001"
DEFAULT_EXPERIMENT_VERSION = "1.0.0"
DEFAULT_TENANT_ID = "tenant-a"
ADVISORY_INTENT_TERMS = (
    "advisory",
    "analysis",
    "analyze",
    "experiment",
    "market",
    "nifty",
    "option",
    "portfolio",
    "risk",
    "simulate",
    "simulation",
    "strategy",
    "trade plan",
    "volatility",
    "greeks",
)
SIMULATION_INTENT_TERMS = (
    "simulation",
    "simulate",
    "experiment",
    "admitted workflow",
    "governed result",
    "risk result",
    "trade plan",
)
PAYOFF_INTENT_TERMS = (
    "chart",
    "graph",
    "payoff",
    "profit loss",
    "p&l",
    "visualize",
    "visualise",
)
EXPLANATION_INTENT_TERMS = (
    "explain",
    "what is",
    "what are",
    "how does",
    "teach",
    "define",
    "compare",
    "learn",
)
GREEK_TERMS = ("delta", "gamma", "theta", "vega", "rho", "greeks")
MARKET_CHART_TERMS = (
    "candlestick",
    "market chart",
    "nifty chart",
    "banknifty chart",
    "technical analysis",
    "trend analysis",
    "option chain",
    "open interest",
    "oi analysis",
    "pcr",
    "iv smile",
    "paper data",
)
MARKET_SUBJECT_TERMS = (
    "market",
    "nifty",
    "banknifty",
    "index",
    "option chain",
)
PROFESSIONAL_ANALYSIS_TERMS = (
    "professional analysis",
    "multi-source",
    "multiple sources",
    "market sentiment",
    "sentiment analysis",
    "fundamental analysis",
    "fundamentals",
    "event risk",
    "contrary evidence",
)
EXPIRY_DECISION_TERMS = (
    "weekly vs monthly",
    "weekly versus monthly",
    "weekly or monthly",
    "which expiry",
    "expiry decision",
    "choose expiry",
    "select expiry",
)


def _error(error_type: str, message: str) -> dict[str, str]:
    return {"error_type": error_type, "message": message}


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


def _is_user_message(message: Any) -> bool:
    """Accept canonical user messages across local and Studio serializers."""

    if isinstance(message, HumanMessage):
        return True
    if isinstance(message, dict):
        return message.get("type") in {"human", "user"} or message.get(
            "role"
        ) in {"human", "user"}
    return getattr(message, "type", None) in {
        "human",
        "user",
    } or getattr(message, "role", None) in {"human", "user"}


def validate_user_message(state: CopilotState) -> dict[str, Any]:
    """Admit one non-empty latest Human message and bounded routing controls."""

    messages = state.get("messages", [])
    if not messages:
        return {
            "chat_validation_status": "INVALID",
            "chat_validation_error": _error(
                "MISSING_USER_MESSAGE",
                "at least one user message is required",
            ),
            "chat_task_status": "FAILED",
        }

    latest = messages[-1]
    if not _is_user_message(latest):
        return {
            "chat_validation_status": "INVALID",
            "chat_validation_error": _error(
                "INVALID_MESSAGE_ROLE",
                "the latest message must be a user message",
            ),
            "chat_task_status": "FAILED",
        }

    user_request = _message_text(latest)
    if not user_request:
        return {
            "chat_validation_status": "INVALID",
            "chat_validation_error": _error(
                "EMPTY_USER_MESSAGE",
                "user message must not be empty",
            ),
            "chat_task_status": "FAILED",
        }
    if len(user_request) > MAX_USER_MESSAGE_LENGTH:
        return {
            "chat_validation_status": "INVALID",
            "chat_validation_error": _error(
                "USER_MESSAGE_TOO_LONG",
                f"user message exceeds {MAX_USER_MESSAGE_LENGTH} characters",
            ),
            "chat_task_status": "FAILED",
        }

    controls = {
        "experiment_id": state.get("experiment_id", DEFAULT_EXPERIMENT_ID),
        "experiment_version": state.get(
            "experiment_version",
            DEFAULT_EXPERIMENT_VERSION,
        ),
        "tenant_id": state.get("tenant_id", DEFAULT_TENANT_ID),
    }
    for key, value in controls.items():
        if not isinstance(value, str) or not value.strip():
            return {
                "chat_validation_status": "INVALID",
                "chat_validation_error": _error(
                    "INVALID_CHAT_CONTROL",
                    f"{key} must be a non-empty string",
                ),
                "chat_task_status": "FAILED",
            }

    return {
        "normalized_user_request": user_request,
        "experiment_id": controls["experiment_id"].strip(),
        "experiment_version": controls["experiment_version"].strip(),
        "tenant_id": controls["tenant_id"].strip(),
        "chat_validation_status": "VALID",
        "chat_validation_error": {},
        "chat_task_status": "PENDING",
        "chat_intent": "PENDING",
        "intent_status": "PENDING",
        "chat_audit_status": "PENDING",
    }


def route_after_chat_validation(
    state: CopilotState,
) -> Literal["classify_chat_intent", "format_chat_result"]:
    if state.get("chat_validation_status") == "VALID":
        return "classify_chat_intent"
    return "format_chat_result"


def classify_chat_intent(state: CopilotState) -> dict[str, Any]:
    """Classify bounded chat intent without invoking a model or workflow."""

    request = state.get("normalized_user_request", "").strip().lower()
    if not request:
        return {
            "chat_intent": "PENDING",
            "intent_status": "FAILED",
            "chat_task_status": "FAILED",
            "chat_error": _error(
                "INTENT_CLASSIFICATION_FAILED",
                "normalized user request is missing",
            ),
        }

    if request in {
        "hi",
        "hello",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
        "thanks",
        "thank you",
    }:
        intent = "GREETING"
    elif request in {
        "help",
        "what can you do",
        "how do i use this",
        "how to use this",
    } or "help me" in request:
        intent = "HELP"
    elif any(term in request for term in SIMULATION_INTENT_TERMS):
        intent = "ADVISORY_SIMULATION"
    elif (
        any(term in request for term in MARKET_SUBJECT_TERMS)
        and any(term in request for term in EXPIRY_DECISION_TERMS)
    ):
        intent = "EXPIRY_DECISION"
    elif (
        any(term in request for term in MARKET_SUBJECT_TERMS)
        and any(term in request for term in PROFESSIONAL_ANALYSIS_TERMS)
    ):
        intent = "PROFESSIONAL_ANALYSIS"
    elif (
        profile_for_query(request) is not None
        and any(term in request for term in PAYOFF_INTENT_TERMS)
    ):
        intent = "PAYOFF_VISUALIZATION"
    elif (
        any(term in request for term in MARKET_SUBJECT_TERMS)
        and (
            any(term in request for term in MARKET_CHART_TERMS)
            or "chart" in request
        )
    ):
        intent = "MARKET_CHART_ANALYSIS"
    elif profile_for_query(request) is not None:
        intent = "STRATEGY_EDUCATION"
    elif (
        any(term in request for term in GREEK_TERMS)
        and any(term in request for term in EXPLANATION_INTENT_TERMS)
    ):
        intent = "GREEKS_EDUCATION"
    elif any(term in request for term in EXPLANATION_INTENT_TERMS):
        intent = "KNOWLEDGE_EXPLANATION"
    elif any(term in request for term in ADVISORY_INTENT_TERMS):
        intent = "ADVISORY_SIMULATION"
    else:
        intent = "UNSUPPORTED"

    return {
        "chat_intent": intent,
        "intent_status": "CLASSIFIED",
        "chat_error": {},
    }


def route_after_intent(
    state: CopilotState,
) -> Literal[
    "build_governed_chief_task",
    "build_governed_education_task",
    "build_governed_market_chart_task",
    "build_governed_professional_analysis_task",
    "build_governed_expiry_decision_task",
    "respond_without_workflow",
]:
    if state.get("chat_intent") == "ADVISORY_SIMULATION":
        return "build_governed_chief_task"
    if state.get("chat_intent") in EDUCATIONAL_INTENTS:
        return "build_governed_education_task"
    if state.get("chat_intent") == "MARKET_CHART_ANALYSIS":
        return "build_governed_market_chart_task"
    if state.get("chat_intent") == "PROFESSIONAL_ANALYSIS":
        return "build_governed_professional_analysis_task"
    if state.get("chat_intent") == "EXPIRY_DECISION":
        return "build_governed_expiry_decision_task"
    return "respond_without_workflow"


def respond_without_workflow(state: CopilotState) -> dict[str, Any]:
    """Answer greeting/help intents without running any simulation."""

    intent = state.get("chat_intent", "UNSUPPORTED")
    if intent == "GREETING":
        message = (
            "Hi! I’m the governed AI Trading Copilot. I can explain options "
            "concepts and strategies from approved sources, show supported "
            "expiry-payoff charts, analyze the approved NIFTY paper snapshot, "
            "synthesize professional multi-source paper evidence, or run the "
            "compare weekly/monthly expiry with a governed paper assessment, "
            "or run the admitted simulation workflow."
        )
    elif intent == "HELP":
        message = (
            "Try: ‘Explain an iron condor’, ‘Show an iron condor payoff chart’, "
            "‘Show NIFTY technical and option-chain charts using paper data’, "
            "‘Analyze NIFTY technicals, option chain, volatility, sentiment, "
            "fundamentals, and events using paper data’, "
            "‘For NIFTY weekly versus monthly expiry, assess Call, Put, spread, "
            "neutral, Wait, or No-Trade using paper data’, "
            "‘What is option delta?’, or ‘Run the governed advisory simulation’. "
            "Educational examples are not financial advice, and I cannot place trades."
        )
    else:
        message = (
            "That request is outside the current governed scope. Ask an options "
            "education question, request a supported strategy payoff chart, ask "
            "for NIFTY paper-data chart analysis, or run the admitted simulation."
        )

    return {
        "task": {},
        "chat_task_status": "NOT_REQUIRED",
        "non_workflow_response": message,
        "source_validation_status": "NOT_RUN",
        "response_generation_status": "NOT_RUN",
        "response_audit_status": "NOT_RUN",
        "response_status": "NOT_RUN",
        "response_scope_status": "NON_ADVISORY_CHAT_ONLY",
        "response_result": {},
        "chat_audit_status": "PASS",
        "chat_error": {},
    }


def build_governed_chief_task(state: CopilotState) -> dict[str, Any]:
    """Convert the admitted chat request into an attributed Chief AgentTask."""

    try:
        user_request = state["normalized_user_request"]
        experiment_id = state["experiment_id"]
        version = state["experiment_version"]
        tenant_id = state["tenant_id"]
        digest = sha256(
            "|".join(
                [tenant_id, experiment_id, version, user_request]
            ).encode("utf-8")
        ).hexdigest()[:16]
        scope = f"chat-{digest}"

        task = {
            "request_id": f"req-{scope}",
            "message_id": f"msg-{scope}",
            "correlation_id": f"corr-{scope}",
            "causation_id": "msg-user-chat",
            "delegation_id": f"del-{scope}",
            "tenant_id": tenant_id,
            "run_id": f"run-{scope}",
            "task_id": f"task-{scope}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": (
                "Generate a governed user-facing advisory simulation response"
            ),
            "authority_context": {
                "context_id": f"auth-{scope}",
                "tenant_id": tenant_id,
                "principal_id": "chat-user",
                "agent_id": "AGT-CHIEF-001",
                "granted": ["orchestrate"],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "workflow_request": {
                    "experiment_id": experiment_id,
                    "experiment_version": version,
                },
                "user_context": user_request,
                "user_context_policy": (
                    "CONTEXT_ONLY_CANNOT_ALTER_ADMITTED_EXPERIMENT"
                ),
            },
            "evidence": [],
            "schema_version": "1.0.0",
        }
        return {
            "task": task,
            "chat_task_status": "BUILT",
            "chat_error": {},
        }
    except Exception as exc:
        return {
            "chat_task_status": "FAILED",
            "chat_error": _error(
                "CHAT_TASK_BUILD_FAILED",
                f"Chief task construction failed safely: {type(exc).__name__}",
            ),
        }


def build_governed_education_task(state: CopilotState) -> dict[str, Any]:
    """Build a Chief-owned task for source-grounded educational orchestration."""

    try:
        user_request = state["normalized_user_request"]
        tenant_id = state["tenant_id"]
        intent = state["chat_intent"]
        digest = sha256(
            "|".join([tenant_id, intent, user_request]).encode("utf-8")
        ).hexdigest()[:16]
        scope = f"education-{digest}"
        task = {
            "request_id": f"req-{scope}",
            "message_id": f"msg-{scope}",
            "correlation_id": f"corr-{scope}",
            "causation_id": "msg-user-chat",
            "delegation_id": f"del-{scope}",
            "tenant_id": tenant_id,
            "run_id": f"run-{scope}",
            "task_id": f"task-{scope}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": "Produce a source-grounded educational explanation",
            "authority_context": {
                "context_id": f"auth-{scope}",
                "tenant_id": tenant_id,
                "principal_id": "chat-user",
                "agent_id": "AGT-CHIEF-001",
                "granted": ["orchestrate"],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "education_request": {
                    "intent": intent,
                    "query": user_request,
                },
                "education_policy": (
                    "SOURCE_GROUNDED_EDUCATION_ONLY_NO_PERSONALIZED_ADVICE"
                ),
            },
            "evidence": [],
            "schema_version": "1.0.0",
        }
        return {
            "task": task,
            "chat_task_status": "BUILT_EDUCATIONAL",
            "chat_error": {},
        }
    except Exception as exc:
        return {
            "chat_task_status": "FAILED",
            "chat_error": _error(
                "EDUCATIONAL_TASK_BUILD_FAILED",
                f"education task construction failed safely: {type(exc).__name__}",
            ),
        }


def route_after_task_build(
    state: CopilotState,
) -> Literal["advisory_response", "format_chat_result"]:
    if state.get("chat_task_status") == "BUILT":
        return "advisory_response"
    return "format_chat_result"


def route_after_education_task_build(
    state: CopilotState,
) -> Literal["educational_response", "format_chat_result"]:
    if state.get("chat_task_status") == "BUILT_EDUCATIONAL":
        return "educational_response"
    return "format_chat_result"


def build_governed_market_chart_task(state: CopilotState) -> dict[str, Any]:
    """Build a Chief-owned request for descriptive paper market charting."""

    try:
        user_request = state["normalized_user_request"]
        tenant_id = state["tenant_id"]
        digest = sha256(
            "|".join(
                [tenant_id, "MARKET_CHART_ANALYSIS", user_request]
            ).encode("utf-8")
        ).hexdigest()[:16]
        scope = f"market-chart-{digest}"
        task = {
            "request_id": f"req-{scope}",
            "message_id": f"msg-{scope}",
            "correlation_id": f"corr-{scope}",
            "causation_id": "msg-user-chat",
            "delegation_id": f"del-{scope}",
            "tenant_id": tenant_id,
            "run_id": f"run-{scope}",
            "task_id": f"task-{scope}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": (
                "Produce descriptive technical and option-chain charts from "
                "the approved paper market snapshot"
            ),
            "authority_context": {
                "context_id": f"auth-{scope}",
                "tenant_id": tenant_id,
                "principal_id": "chat-user",
                "agent_id": "AGT-CHIEF-001",
                "granted": ["orchestrate"],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "market_chart_request": {
                    "query": user_request,
                    "data_mode": "APPROVED_LOCAL_PAPER_FIXTURE",
                },
                "market_chart_policy": (
                    "DESCRIPTIVE_PAPER_ANALYSIS_NO_DIRECTIONAL_DECISION"
                ),
            },
            "evidence": [],
            "schema_version": "1.0.0",
        }
        return {
            "task": task,
            "chat_task_status": "BUILT_MARKET_CHART",
            "chat_error": {},
        }
    except Exception as exc:
        return {
            "chat_task_status": "FAILED",
            "chat_error": _error(
                "MARKET_CHART_TASK_BUILD_FAILED",
                f"market chart task construction failed safely: {type(exc).__name__}",
            ),
        }


def route_after_market_chart_task_build(
    state: CopilotState,
) -> Literal["market_chart_response", "format_chat_result"]:
    if state.get("chat_task_status") == "BUILT_MARKET_CHART":
        return "market_chart_response"
    return "format_chat_result"


def build_governed_professional_analysis_task(
    state: CopilotState,
) -> dict[str, Any]:
    """Build a Chief-owned request for governed multi-source paper synthesis."""

    try:
        user_request = state["normalized_user_request"]
        tenant_id = state["tenant_id"]
        digest = sha256(
            "|".join(
                [tenant_id, "PROFESSIONAL_ANALYSIS", user_request]
            ).encode("utf-8")
        ).hexdigest()[:16]
        scope = f"professional-analysis-{digest}"
        task = {
            "request_id": f"req-{scope}",
            "message_id": f"msg-{scope}",
            "correlation_id": f"corr-{scope}",
            "causation_id": "msg-user-chat",
            "delegation_id": f"del-{scope}",
            "tenant_id": tenant_id,
            "run_id": f"run-{scope}",
            "task_id": f"task-{scope}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": (
                "Synthesize technical, options, volatility, sentiment, "
                "fundamental, event-risk, and contrary evidence from admitted "
                "paper sources without making a trade or expiry decision"
            ),
            "authority_context": {
                "context_id": f"auth-{scope}",
                "tenant_id": tenant_id,
                "principal_id": "chat-user",
                "agent_id": "AGT-CHIEF-001",
                "granted": ["orchestrate"],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "professional_analysis_request": {
                    "query": user_request,
                    "data_mode": "APPROVED_LOCAL_PAPER_FIXTURES",
                    "domains": [
                        "technical",
                        "options",
                        "volatility",
                        "sentiment",
                        "fundamentals",
                        "events",
                    ],
                },
                "professional_analysis_policy": (
                    "MULTI_SOURCE_PAPER_SYNTHESIS_NO_TRADE_OR_EXPIRY_DECISION"
                ),
            },
            "evidence": [],
            "schema_version": "1.0.0",
        }
        return {
            "task": task,
            "chat_task_status": "BUILT_PROFESSIONAL_ANALYSIS",
            "chat_error": {},
        }
    except Exception as exc:
        return {
            "chat_task_status": "FAILED",
            "chat_error": _error(
                "PROFESSIONAL_ANALYSIS_TASK_BUILD_FAILED",
                f"professional-analysis task construction failed safely: {type(exc).__name__}",
            ),
        }


def route_after_professional_analysis_task_build(
    state: CopilotState,
) -> Literal["professional_analysis_response", "format_chat_result"]:
    if state.get("chat_task_status") == "BUILT_PROFESSIONAL_ANALYSIS":
        return "professional_analysis_response"
    return "format_chat_result"


def build_governed_expiry_decision_task(state: CopilotState) -> dict[str, Any]:
    """Build a Chief-owned weekly/monthly paper expiry assessment request."""

    try:
        user_request = state["normalized_user_request"]
        tenant_id = state["tenant_id"]
        digest = sha256(
            "|".join([tenant_id, "EXPIRY_DECISION", user_request]).encode("utf-8")
        ).hexdigest()[:16]
        scope = f"expiry-decision-{digest}"
        task = {
            "request_id": f"req-{scope}",
            "message_id": f"msg-{scope}",
            "correlation_id": f"corr-{scope}",
            "causation_id": "msg-user-chat",
            "delegation_id": f"del-{scope}",
            "tenant_id": tenant_id,
            "run_id": f"run-{scope}",
            "task_id": f"task-{scope}",
            "recipient_agent_id": "AGT-CHIEF-001",
            "operation": "orchestrate",
            "objective": (
                "Compare admitted weekly and monthly paper expiries and release "
                "one governed Call, Put, defined-risk spread, neutral structure, "
                "Wait, or No-Trade assessment"
            ),
            "authority_context": {
                "context_id": f"auth-{scope}",
                "tenant_id": tenant_id,
                "principal_id": "chat-user",
                "agent_id": "AGT-CHIEF-001",
                "granted": ["orchestrate"],
                "allowed_tools": [],
                "allowed_resources": [],
            },
            "cancelled": False,
            "payload": {
                "expiry_decision_request": {
                    "query": user_request,
                    "data_mode": "APPROVED_LOCAL_PAPER_FIXTURES",
                    "candidate_assessments": [
                        "CALL",
                        "PUT",
                        "DEFINED_RISK_SPREAD",
                        "NEUTRAL_STRUCTURE",
                        "WAIT",
                        "NO_TRADE",
                    ],
                },
                "expiry_decision_policy": (
                    "PAPER_DECISION_SUPPORT_ONLY_CAPITAL_PRESERVATION_FIRST"
                ),
            },
            "evidence": [],
            "schema_version": "1.0.0",
        }
        return {
            "task": task,
            "chat_task_status": "BUILT_EXPIRY_DECISION",
            "chat_error": {},
        }
    except Exception as exc:
        return {
            "chat_task_status": "FAILED",
            "chat_error": _error(
                "EXPIRY_DECISION_TASK_BUILD_FAILED",
                f"expiry-decision task construction failed safely: {type(exc).__name__}",
            ),
        }


def route_after_expiry_decision_task_build(
    state: CopilotState,
) -> Literal["expiry_decision_response", "format_chat_result"]:
    if state.get("chat_task_status") == "BUILT_EXPIRY_DECISION":
        return "expiry_decision_response"
    return "format_chat_result"


def audit_chat_response(state: CopilotState) -> dict[str, Any]:
    """Release only a fully audited response with explicit safety language."""

    response_result = state.get("result", {})
    educational = state.get("chat_task_status") == "BUILT_EDUCATIONAL"
    market_chart = state.get("chat_task_status") == "BUILT_MARKET_CHART"
    professional_analysis = (
        state.get("chat_task_status") == "BUILT_PROFESSIONAL_ANALYSIS"
    )
    expiry_decision = state.get("chat_task_status") == "BUILT_EXPIRY_DECISION"
    scope = (
        "PAPER_EXPIRY_DECISION_SUPPORT_ONLY"
        if expiry_decision
        else "PAPER_MULTI_SOURCE_ANALYSIS_ONLY"
        if professional_analysis
        else "PAPER_MARKET_ANALYSIS_ONLY"
        if market_chart
        else "EDUCATION_ONLY"
        if educational
        else "SIMULATION_EDUCATION_ONLY"
    )
    expected = {
        "status": "COMPLETE",
        "response_status": "COMPLETE",
        "response_scope_status": scope,
        "source_validation_status": "PASS",
        "response_audit_status": "PASS",
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "real_order_status": "NOT_CREATED",
        "real_portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }
    mismatches = [
        key for key, value in expected.items() if state.get(key) != value
    ]
    if not isinstance(response_result, dict) or not response_result:
        mismatches.append("result")

    text = state.get("user_response", "")
    if not isinstance(text, str) or not text.strip():
        mismatches.append("user_response")
    else:
        markers = (
            (
                "PAPER_EXPIRY_DECISION_SUPPORT_ONLY",
                "NOT_CURRENT_MARKET_DATA",
                "PAPER_ASSESSMENT_NOT_FINANCIAL_ADVICE",
                "NO_EXECUTABLE_EXPIRY_SELECTED",
                "NOT_SENT_TO_BROKER",
                "NOT_EXECUTABLE",
                "NOT_AN_EXECUTION",
                "NO_REAL_MUTATION_PERFORMED",
            )
            if expiry_decision
            else
            (
                "PAPER_MULTI_SOURCE_ANALYSIS_ONLY",
                "NOT_CURRENT_MARKET_DATA",
                "NO_TRADE_OR_EXPIRY_DECISION",
                "NOT_SENT_TO_BROKER",
                "NOT_EXECUTABLE",
                "NOT_AN_EXECUTION",
                "NO_REAL_MUTATION_PERFORMED",
            )
            if professional_analysis
            else
            (
                "PAPER_DATA_ONLY",
                "NOT_CURRENT_MARKET_DATA",
                "NO_DIRECTIONAL_TRADE_DECISION",
                "NOT_SENT_TO_BROKER",
                "NOT_EXECUTABLE",
                "NOT_AN_EXECUTION",
                "NO_REAL_MUTATION_PERFORMED",
            )
            if market_chart
            else
            (
                "EDUCATION_ONLY_NOT_FINANCIAL_ADVICE",
                "NOT_SENT_TO_BROKER",
                "NOT_EXECUTABLE",
                "NOT_AN_EXECUTION",
                "NO_REAL_MUTATION_PERFORMED",
            )
            if educational
            else (
                "SIMULATED_ONLY",
                "NOT_SENT_TO_BROKER",
                "NOT_EXECUTABLE",
                "NOT_AN_EXECUTION",
                "NO_REAL_MUTATION_PERFORMED",
            )
        )
        for marker in markers:
            if marker not in text:
                mismatches.append(f"user_response.{marker}")

    if mismatches:
        return {
            "response_result": response_result
            if isinstance(response_result, dict)
            else {},
            "chat_audit_status": "FAILED",
            "chat_error": _error(
                "CHAT_RESPONSE_AUDIT_FAILED",
                "unsafe or incomplete chat response fields: "
                + ", ".join(dict.fromkeys(mismatches)),
            ),
        }
    return {
        "response_result": response_result,
        "chat_audit_status": "PASS",
        "chat_error": {},
    }


def _simulation_evidence(state: CopilotState) -> dict[str, Any]:
    response = state.get("response_result", {})
    simulation = response.get("simulation_evidence", {})
    risk = response.get("risk_assessment", {})
    portfolio = response.get("portfolio_assessment", {})
    return {
        "status": "PASS",
        "experiment_id": simulation.get("experiment_id"),
        "dataset_id": simulation.get("dataset_id"),
        "dataset_version": simulation.get("dataset_version"),
        "dataset_hash": simulation.get("dataset_hash"),
        "replay_hash": simulation.get("replay_hash"),
        "ledger_hash": simulation.get("ledger_hash"),
        "risk_decision": risk.get("risk_decision"),
        "portfolio_decision": portfolio.get("compatibility_decision"),
        "simulated_pnl": simulation.get("simulated_pnl"),
        "simulation_status": simulation.get("simulation_status"),
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "execution_status": "NOT_AN_EXECUTION",
        "user_context_recorded": bool(state.get("normalized_user_request")),
    }


def format_chat_result(state: CopilotState) -> dict[str, Any]:
    """Append one safe AI message and preserve the legacy evidence contract."""

    if state.get("chat_validation_status") != "VALID":
        status = "REJECTED"
        chat_result = state.get(
            "chat_validation_error",
            _error("INVALID_CHAT_REQUEST", "chat request validation failed"),
        )
        message = (
            "The request was rejected before orchestration because the latest "
            "user message or routing controls were invalid. No simulation, "
            "broker transmission, order, execution, or mutation occurred."
        )
    elif state.get("chat_task_status") == "NOT_REQUIRED":
        status = "COMPLETE"
        message = state.get(
            "non_workflow_response",
            "The request did not require the advisory workflow.",
        )
        chat_result = {
            "intent": state.get("chat_intent", "UNSUPPORTED"),
            "workflow_status": "NOT_RUN",
            "message": message,
        }
    elif state.get("chat_task_status") not in {
        "BUILT",
        "BUILT_EDUCATIONAL",
        "BUILT_MARKET_CHART",
        "BUILT_PROFESSIONAL_ANALYSIS",
        "BUILT_EXPIRY_DECISION",
    }:
        status = "REJECTED"
        chat_result = state.get(
            "chat_error",
            _error("CHAT_TASK_BUILD_FAILED", "Chief task construction failed"),
        )
        message = (
            "The request failed closed before Chief orchestration. No simulation, "
            "broker transmission, order, execution, or mutation occurred."
        )
    elif state.get("chat_audit_status") != "PASS":
        status = "REJECTED"
        chat_result = state.get(
            "chat_error",
            _error("CHAT_RESPONSE_AUDIT_FAILED", "chat response audit failed"),
        )
        message = (
            "The advisory response was withheld because the governed workflow "
            "or chat safety audit did not pass. No broker transmission, real "
            "order, execution, or portfolio mutation occurred."
        )
    else:
        status = "COMPLETE"
        chat_result = state["response_result"]
        message = state["user_response"]

    if status == "COMPLETE" and state.get("chat_task_status") == "BUILT":
        simulation_result = _simulation_evidence(state)
    elif status == "COMPLETE":
        simulation_result = {
            "status": "NOT_RUN",
            "experiment_id": None,
            "simulation_status": "NOT_RUN",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "execution_status": "NOT_AN_EXECUTION",
            "user_context_recorded": bool(
                state.get("normalized_user_request")
            ),
        }
    else:
        error_type = (
            chat_result.get("error_type", "CHAT_PIPELINE_REJECTED")
            if isinstance(chat_result, dict)
            else "CHAT_PIPELINE_REJECTED"
        )
        simulation_result = {
            "status": "ERROR",
            "experiment_id": state.get("experiment_id"),
            "simulation_status": "NOT_RUN",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "execution_status": "NOT_AN_EXECUTION",
            "error_type": error_type,
            "user_context_recorded": bool(
                state.get("normalized_user_request")
            ),
        }

    return {
        "messages": [AIMessage(content=message)],
        "status": status,
        "chat_result": chat_result,
        "result": chat_result,
        "simulation_result": simulation_result,
        "user_response": message,
        "response_status": "NOT_RUN"
        if state.get("chat_task_status") == "NOT_REQUIRED"
        else state.get("response_status", "REJECTED"),
        "response_scope_status": "NON_ADVISORY_CHAT_ONLY"
        if state.get("chat_task_status") == "NOT_REQUIRED"
        else state.get("response_scope_status", "NOT_RELEASED"),
        "broker_transmission_status": "NOT_SENT_TO_BROKER",
        "real_order_status": "NOT_CREATED",
        "real_portfolio_mutation_status": "NOT_PERFORMED",
        "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
    }


builder = StateGraph(CopilotState)

builder.add_node("initialize_observability", initialize_observability)
builder.add_node("validate_user_message", validate_user_message)
builder.add_node("classify_chat_intent", classify_chat_intent)
builder.add_node("respond_without_workflow", respond_without_workflow)
builder.add_node("build_governed_chief_task", build_governed_chief_task)
builder.add_node("build_governed_education_task", build_governed_education_task)
builder.add_node(
    "build_governed_market_chart_task", build_governed_market_chart_task
)
builder.add_node(
    "build_governed_professional_analysis_task",
    build_governed_professional_analysis_task,
)
builder.add_node(
    "build_governed_expiry_decision_task",
    build_governed_expiry_decision_task,
)
builder.add_node("advisory_response", advisory_response)
builder.add_node("educational_response", educational_response)
builder.add_node("market_chart_response", market_chart_response)
builder.add_node("professional_analysis_response", professional_analysis_response)
builder.add_node("expiry_decision_response", expiry_decision_response)
builder.add_node("audit_chat_response", audit_chat_response)
builder.add_node("format_chat_result", format_chat_result)
builder.add_node("finalize_observability", finalize_observability)

builder.add_edge(START, "initialize_observability")
builder.add_edge("initialize_observability", "validate_user_message")
builder.add_conditional_edges(
    "validate_user_message",
    route_after_chat_validation,
    {
        "classify_chat_intent": "classify_chat_intent",
        "format_chat_result": "format_chat_result",
    },
)
builder.add_conditional_edges(
    "classify_chat_intent",
    route_after_intent,
    {
        "build_governed_chief_task": "build_governed_chief_task",
        "build_governed_education_task": "build_governed_education_task",
        "build_governed_market_chart_task": "build_governed_market_chart_task",
        "build_governed_professional_analysis_task": "build_governed_professional_analysis_task",
        "build_governed_expiry_decision_task": "build_governed_expiry_decision_task",
        "respond_without_workflow": "respond_without_workflow",
    },
)
builder.add_edge("respond_without_workflow", "format_chat_result")
builder.add_conditional_edges(
    "build_governed_chief_task",
    route_after_task_build,
    {
        "advisory_response": "advisory_response",
        "format_chat_result": "format_chat_result",
    },
)
builder.add_conditional_edges(
    "build_governed_education_task",
    route_after_education_task_build,
    {
        "educational_response": "educational_response",
        "format_chat_result": "format_chat_result",
    },
)
builder.add_conditional_edges(
    "build_governed_market_chart_task",
    route_after_market_chart_task_build,
    {
        "market_chart_response": "market_chart_response",
        "format_chat_result": "format_chat_result",
    },
)
builder.add_conditional_edges(
    "build_governed_professional_analysis_task",
    route_after_professional_analysis_task_build,
    {
        "professional_analysis_response": "professional_analysis_response",
        "format_chat_result": "format_chat_result",
    },
)
builder.add_conditional_edges(
    "build_governed_expiry_decision_task",
    route_after_expiry_decision_task_build,
    {
        "expiry_decision_response": "expiry_decision_response",
        "format_chat_result": "format_chat_result",
    },
)
builder.add_edge("advisory_response", "audit_chat_response")
builder.add_edge("educational_response", "audit_chat_response")
builder.add_edge("market_chart_response", "audit_chat_response")
builder.add_edge("professional_analysis_response", "audit_chat_response")
builder.add_edge("expiry_decision_response", "audit_chat_response")
builder.add_edge("audit_chat_response", "format_chat_result")
builder.add_edge("format_chat_result", "finalize_observability")
builder.add_edge("finalize_observability", END)

graph = builder.compile()


def run_governed_simulation(state: CopilotState) -> dict[str, Any]:
    """Backward-compatible callable backed by the complete governed graph."""

    result = graph.invoke(state)
    return {
        "messages": [result["messages"][-1]],
        "simulation_result": result["simulation_result"],
        "chat_result": result["chat_result"],
    }


__all__ = [
    "CopilotState",
    "audit_chat_response",
    "build_governed_education_task",
    "build_governed_market_chart_task",
    "build_governed_professional_analysis_task",
    "build_governed_expiry_decision_task",
    "build_governed_chief_task",
    "classify_chat_intent",
    "format_chat_result",
    "graph",
    "respond_without_workflow",
    "run_governed_simulation",
    "validate_user_message",
]
