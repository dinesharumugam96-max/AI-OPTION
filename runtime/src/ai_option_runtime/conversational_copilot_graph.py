"""LLM-led conversational entry point over governed retrieval and agent workflows."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from hashlib import sha256
from typing import Any, Literal, TypedDict

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage
from langgraph.graph import END, START, MessagesState, StateGraph

from runtime.retrieval import RetrievalQuery

from ai_option_runtime.llm import (
    ChatProvider,
    ConversationMemory,
    ConversationPlan,
    ConversationTurn,
    ResponseMode,
    SynthesisRequest,
    build_chat_provider,
    guard_response,
    plan_conversation,
    synthesize_response,
)
from ai_option_runtime.llm.provider import LLMProviderError
from ai_option_runtime.llm.response_synthesizer import (
    CitationRecord,
    compact_agent_result,
)
from ai_option_runtime.retrieval_factory import build_retrieval_pipeline


class ConversationalState(MessagesState):
    tenant_id: str
    thread_id: str
    normalized_user_request: str
    conversation_plan: dict[str, Any]
    grounded_context: str
    citation_package: list[dict[str, str]]
    knowledge_snapshot_version: str
    knowledge_snapshot_hash: str
    governed_agent_result: dict[str, Any]
    draft_response: str
    user_response: str
    response_audit_status: str
    response_mode: str
    provider_id: str
    model_id: str
    status: str
    execution_status: str
    broker_transmission_status: str
    mutation_status: str
    conversational_error: dict[str, str]


AnalysisRunner = Callable[[str], Mapping[str, Any]]


def _error(code: str, message: str) -> dict[str, str]:
    return {"error_type": code, "message": message}


def _message_text(message: BaseMessage | Mapping[str, Any] | None) -> str:
    if message is None:
        return ""
    if isinstance(message, Mapping):
        return str(message.get("content", "")).strip()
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


def _default_analysis_runner(query: str) -> Mapping[str, Any]:
    from ai_option_runtime.langgraph_app import graph as governed_graph

    return governed_graph.invoke({"messages": [HumanMessage(content=query)]})


def build_conversational_graph(
    *,
    provider: ChatProvider | None = None,
    retrieval: Any | None = None,
    memory: ConversationMemory | None = None,
    analysis_runner: AnalysisRunner | None = None,
):
    resolved_memory = memory or ConversationMemory(max_turns=20)
    resolved_analysis_runner = analysis_runner or _default_analysis_runner
    cached_provider: ChatProvider | None = provider
    cached_retrieval = retrieval

    def chat_provider() -> ChatProvider:
        nonlocal cached_provider
        if cached_provider is None:
            cached_provider = build_chat_provider()
        return cached_provider

    def retrieval_pipeline(tenant_id: str):
        nonlocal cached_retrieval
        if cached_retrieval is None:
            cached_retrieval = build_retrieval_pipeline(tenant_id=tenant_id)
        return cached_retrieval

    def validate_input(state: ConversationalState) -> dict[str, Any]:
        messages = state.get("messages", [])
        request = _message_text(messages[-1] if messages else None)
        if not request:
            return {
                "status": "FAILED",
                "conversational_error": _error(
                    "INVALID_CONVERSATIONAL_REQUEST",
                    "a non-empty user message is required",
                ),
            }
        if len(request) > 4_000:
            return {
                "status": "FAILED",
                "conversational_error": _error(
                    "CONVERSATIONAL_REQUEST_TOO_LONG",
                    "the user message exceeds 4000 characters",
                ),
            }
        return {
            "tenant_id": str(state.get("tenant_id", "tenant-a")).strip() or "tenant-a",
            "thread_id": str(state.get("thread_id", "local-default")).strip()
            or "local-default",
            "normalized_user_request": request,
            "status": "PLANNING",
            "response_audit_status": "PENDING",
            "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
            "conversational_error": {},
        }

    def route_after_validation(
        state: ConversationalState,
    ) -> Literal["plan_request", "format_failure"]:
        return "plan_request" if state.get("status") == "PLANNING" else "format_failure"

    def plan_request(state: ConversationalState) -> dict[str, Any]:
        try:
            active_provider = chat_provider()
            history = resolved_memory.chat_history(
                tenant_id=state["tenant_id"],
                thread_id=state["thread_id"],
            )
            plan = plan_conversation(
                active_provider,
                state["normalized_user_request"],
                history=history,
            )
            return {
                "conversation_plan": plan.model_dump(mode="json"),
                "response_mode": plan.response_mode.value,
                "provider_id": active_provider.provider_id,
                "model_id": active_provider.model_id,
                "status": "PLANNED",
                "conversational_error": {},
            }
        except LLMProviderError as exc:
            return {
                "status": "FAILED",
                "conversational_error": _error(exc.code, str(exc)),
            }

    def route_after_plan(
        state: ConversationalState,
    ) -> Literal[
        "retrieve_books",
        "run_agent_analysis",
        "synthesize",
        "clarify",
        "format_failure",
    ]:
        if state.get("status") != "PLANNED":
            return "format_failure"
        mode = ResponseMode(state["response_mode"])
        if mode == ResponseMode.BOOK_GROUNDED:
            return "retrieve_books"
        if mode == ResponseMode.AGENT_ANALYSIS:
            return "run_agent_analysis"
        if mode == ResponseMode.NEEDS_CLARIFICATION:
            return "clarify"
        return "synthesize"

    def retrieve_books(state: ConversationalState) -> dict[str, Any]:
        plan = ConversationPlan.model_validate(state["conversation_plan"])
        digest = sha256(
            f"{state['tenant_id']}|{plan.standalone_query}".encode("utf-8")
        ).hexdigest()[:16]
        result = retrieval_pipeline(state["tenant_id"]).retrieve(
            RetrievalQuery(
                query_id=f"conversation-{digest}",
                tenant_id=state["tenant_id"],
                text=plan.standalone_query,
                allowed_acl=frozenset({"education"}),
                metadata_filter={"status": "approved"},
                candidate_k=100,
                result_k=12,
                min_score=0.01,
                max_context_chars=16_000,
            )
        )
        citations = [
            {
                "source_id": evidence.provenance.source_id,
                "location": evidence.provenance.location,
            }
            for evidence in result.evidence
        ]
        if result.abstained or not citations:
            clarification = ConversationPlan(
                response_mode=ResponseMode.NEEDS_CLARIFICATION,
                standalone_query=plan.standalone_query,
                concepts=plan.concepts,
                required_agents=(),
                needs_retrieval=False,
                needs_market_data=False,
                needs_clarification=True,
                clarification_question=(
                    "I could not find sufficiently relevant approved material. "
                    "Can you restate the exact concept or provide its common abbreviation?"
                ),
                answer_language=plan.answer_language,
            )
            return {
                "conversation_plan": clarification.model_dump(mode="json"),
                "response_mode": clarification.response_mode.value,
                "citation_package": [],
                "grounded_context": "",
                "status": "PLANNED",
            }
        active_retrieval = retrieval_pipeline(state["tenant_id"])
        return {
            "grounded_context": result.context,
            "citation_package": citations,
            "knowledge_snapshot_version": getattr(
                active_retrieval, "knowledge_snapshot_version", "UNVERSIONED"
            ),
            "knowledge_snapshot_hash": getattr(
                active_retrieval, "knowledge_snapshot_hash", "UNAVAILABLE"
            ),
            "status": "EVIDENCE_READY",
        }

    def run_agent_analysis(state: ConversationalState) -> dict[str, Any]:
        plan = ConversationPlan.model_validate(state["conversation_plan"])
        try:
            result = resolved_analysis_runner(plan.standalone_query)
        except Exception as exc:
            return {
                "status": "FAILED",
                "conversational_error": _error(
                    "GOVERNED_AGENT_ANALYSIS_FAILED",
                    f"the admitted agent workflow failed safely: {type(exc).__name__}",
                ),
            }
        return {
            "governed_agent_result": compact_agent_result(result),
            "status": "EVIDENCE_READY",
        }

    def route_after_evidence(
        state: ConversationalState,
    ) -> Literal["synthesize", "clarify", "format_failure"]:
        if state.get("status") == "FAILED":
            return "format_failure"
        if state.get("response_mode") == ResponseMode.NEEDS_CLARIFICATION.value:
            return "clarify"
        return "synthesize"

    def clarify(state: ConversationalState) -> dict[str, Any]:
        plan = ConversationPlan.model_validate(state["conversation_plan"])
        return {
            "draft_response": plan.clarification_question
            or "Please provide one more detail so I can answer reliably.",
            "status": "DRAFTED",
        }

    def synthesize(state: ConversationalState) -> dict[str, Any]:
        try:
            active_provider = chat_provider()
            plan = ConversationPlan.model_validate(state["conversation_plan"])
            history = resolved_memory.chat_history(
                tenant_id=state["tenant_id"],
                thread_id=state["thread_id"],
            )
            citations = tuple(
                CitationRecord.model_validate(item)
                for item in state.get("citation_package", [])
            )
            request = SynthesisRequest(
                user_message=state["normalized_user_request"],
                plan=plan,
                history=history,
                grounded_context=state.get("grounded_context", ""),
                citations=citations,
                agent_result=state.get("governed_agent_result", {}),
            )
            return {
                "draft_response": synthesize_response(active_provider, request),
                "status": "DRAFTED",
                "conversational_error": {},
            }
        except (LLMProviderError, ValueError) as exc:
            code = getattr(exc, "code", "CONVERSATIONAL_SYNTHESIS_FAILED")
            return {
                "status": "FAILED",
                "conversational_error": _error(code, str(exc)),
            }

    def audit_response(state: ConversationalState) -> dict[str, Any]:
        plan = ConversationPlan.model_validate(state["conversation_plan"])
        citations = tuple(
            CitationRecord.model_validate(item)
            for item in state.get("citation_package", [])
        )
        audit = guard_response(
            state.get("draft_response", ""),
            mode=plan.response_mode,
            citations=citations,
        )
        return {
            "response_audit_status": audit.status,
            "user_response": audit.response,
            "status": "COMPLETE" if audit.status == "PASS" else "FAILED",
            "conversational_error": (
                {}
                if audit.status == "PASS"
                else _error(
                    "CONVERSATIONAL_OUTPUT_REJECTED",
                    ", ".join(audit.violations),
                )
            ),
        }

    def format_success(state: ConversationalState) -> dict[str, Any]:
        user_response = state["user_response"]
        resolved_memory.append(
            tenant_id=state["tenant_id"],
            thread_id=state["thread_id"],
            turn=ConversationTurn(
                role="user",
                content=state["normalized_user_request"],
            ),
        )
        resolved_memory.append(
            tenant_id=state["tenant_id"],
            thread_id=state["thread_id"],
            turn=ConversationTurn(role="assistant", content=user_response),
        )
        return {
            "messages": [AIMessage(content=user_response)],
            "status": "COMPLETE",
            "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        }

    def format_failure(state: ConversationalState) -> dict[str, Any]:
        error = state.get(
            "conversational_error",
            _error("CONVERSATIONAL_FAILURE", "the conversational workflow failed safely"),
        )
        error_type = error.get("error_type", "CONVERSATIONAL_FAILURE")
        if error_type.startswith("OPENAI_"):
            response = (
                "The OpenAI conversational model is unavailable or not configured. "
                "Verify OPENAI_API_KEY, LLM_MODEL, network access, and API billing, then retry. "
                f"Status: {error_type}."
            )
        elif error_type == "LLM_PLAN_INVALID":
            response = (
                "The local model could not produce a valid governed request plan. "
                "Retry the question with slightly clearer wording. "
                f"Status: {error_type}."
            )
        elif error_type == "CONVERSATIONAL_OUTPUT_REJECTED":
            response = (
                "The generated answer was withheld by the deterministic safety guard. "
                f"Guard details: {error.get('message', 'UNAVAILABLE')}. "
                f"Status: {error_type}."
            )
        else:
            response = (
                "The conversational workflow failed safely. "
                f"Status: {error_type}."
            )
        return {
            "messages": [AIMessage(content=response)],
            "user_response": response,
            "response_audit_status": "FAILED",
            "status": "FAILED",
            "execution_status": "EXECUTION_PROHIBITED_AND_UNAVAILABLE",
            "broker_transmission_status": "NOT_SENT_TO_BROKER",
            "mutation_status": "NO_REAL_MUTATION_PERFORMED",
        }

    builder = StateGraph(ConversationalState)
    builder.add_node("validate_input", validate_input)
    builder.add_node("plan_request", plan_request)
    builder.add_node("retrieve_books", retrieve_books)
    builder.add_node("run_agent_analysis", run_agent_analysis)
    builder.add_node("clarify", clarify)
    builder.add_node("synthesize", synthesize)
    builder.add_node("audit_response", audit_response)
    builder.add_node("format_success", format_success)
    builder.add_node("format_failure", format_failure)
    builder.add_edge(START, "validate_input")
    builder.add_conditional_edges("validate_input", route_after_validation)
    builder.add_conditional_edges("plan_request", route_after_plan)
    builder.add_conditional_edges("retrieve_books", route_after_evidence)
    builder.add_conditional_edges("run_agent_analysis", route_after_evidence)
    builder.add_edge("clarify", "audit_response")
    builder.add_edge("synthesize", "audit_response")
    builder.add_conditional_edges(
        "audit_response",
        lambda state: (
            "format_success"
            if state.get("response_audit_status") == "PASS"
            else "format_failure"
        ),
    )
    builder.add_edge("format_success", END)
    builder.add_edge("format_failure", END)
    return builder.compile()


graph = build_conversational_graph()


__all__ = ["ConversationalState", "build_conversational_graph", "graph"]
