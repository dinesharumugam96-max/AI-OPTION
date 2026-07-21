# AI System Architecture

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Top-level (parent architecture doc)

## 1. Purpose & Scope

This document defines the overall architecture of our AI agent platform: the
major components, the layers they belong to, the rules that govern their
dependencies, and the decisions that shaped them. It is the **parent** document —
it describes the whole; the sibling documents describe the parts in depth.

Read this first if you are new to the platform or need a mental model of how a
request flows from a user channel to a language model and back. It assumes a
general software background (services, APIs, databases) but **no prior
experience with LLM systems**. Terms specific to this domain are defined inline.

It is intentionally not a build guide, an API reference, or a runbook. When a
topic has a dedicated document, this one summarizes and links rather than
duplicates.

**Document map:**

```mermaid
flowchart TD
    ROOT["AI_ARCHITECTURE.md<br/>(this document — the whole)"]
    ROOT --> AGENT["AGENT_ARCHITECTURE.md<br/>orchestration & agent loops"]
    ROOT --> RAG["RAG_ARCHITECTURE.md<br/>retrieval & grounding"]
    ROOT --> MEM["MEMORY_ARCHITECTURE.md<br/>short/long-term state"]
    ROOT --> TOOL["TOOL_ARCHITECTURE.md<br/>tools & MCP integration"]
    ROOT --> SEC["SECURITY.md<br/>authz, isolation, secrets"]
```

- [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) — agent loop, planning, sub-agents.
- [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) — chunking, embeddings, retrieval, grounding.
- [MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md) — conversation state and persistent memory.
- [TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md) — tool schemas, MCP servers, execution sandbox.
- [SECURITY.md](SECURITY.md) — authentication, authorization, tenant isolation, secrets.

## 2. Architecture Principles

1. **Model-agnostic core.** Orchestration logic depends on an internal LLM
   interface, never on a provider SDK. *Rationale:* models and vendors change
   faster than business logic; the core must outlive both.
2. **Separation of orchestration from inference.** The service that decides
   *what to do* (the agent loop) is distinct from the process that *runs the
   model*. *Rationale:* inference is stateless and horizontally scalable;
   orchestration is stateful and control-flow heavy — different scaling and
   failure profiles.
3. **Least-privilege tool access.** Every tool call is authorized against the
   caller's identity and scoped to the minimum permissions required.
   *Rationale:* the model proposes tool calls, but the harness authorizes them;
   the model is never a trust boundary.
4. **Deterministic control flow around a non-deterministic core.** Loops,
   retries, and fan-out are code, not model decisions, wherever possible.
   *Rationale:* predictability, testability, and bounded cost.
5. **Observability by default.** Every request emits traces, token usage, and
   tool outcomes without opt-in. *Rationale:* LLM behavior is emergent; you
   cannot debug what you did not record.
6. **Human-in-the-loop for high-risk actions.** Irreversible or outward-facing
   actions require explicit approval. *Rationale:* the cost of a wrong
   autonomous action (sent email, deleted record) exceeds the cost of a
   confirmation prompt.
7. **Grounded generation over free recall.** Prefer retrieval and tools over the
   model's parametric memory for facts. *Rationale:* reduces hallucination and
   makes answers auditable to a source.
8. **Start simple, escalate deliberately.** Default to a single call or a fixed
   workflow; use an autonomous agent only when the task is genuinely open-ended
   (per *Building Effective Agents*). *Rationale:* autonomy adds latency, cost,
   and failure surface.

## 3. System Overview

```mermaid
flowchart TD
    subgraph Channels["Client / Channel Layer"]
        WEB["Web / Chat UI"]
        API_CLIENT["Programmatic clients"]
        BOT["Slack / Teams bots"]
    end

    GW["API Gateway<br/>authn · rate limit · routing"]

    subgraph Orchestration["Orchestration / Agent Layer"]
        AGENT["Agent loop & workflow engine"]
        RAGSVC["Retrieval service (RAG)"]
        MEMSVC["Memory service"]
    end

    ABST["LLM Provider Abstraction<br/>unified interface · routing · fallback"]

    subgraph Tools["Tools / MCP Layer"]
        MCP["MCP servers"]
        FUNCS["Native tool adapters"]
        SANDBOX["Code-exec sandbox"]
    end

    subgraph Data["Data Layer"]
        VEC["Vector DB"]
        REL["Relational DB"]
        CACHE["Cache"]
    end

    OBS["Observability Plane<br/>tracing · metrics · logs · evals"]

    Channels --> GW --> Orchestration
    AGENT --> ABST
    AGENT --> Tools
    RAGSVC --> VEC
    RAGSVC --> ABST
    MEMSVC --> REL
    Orchestration --> CACHE
    ABST -.-> OBS
    Orchestration -.-> OBS
    Tools -.-> OBS
    GW -.-> OBS
```

**Component walkthrough.**

- **Client / channel layer** — how requests enter: web chat, API clients,
  messaging bots. Each channel normalizes input into a common request envelope.
- **API gateway** — the single ingress. Authenticates the caller, enforces rate
  limits and quotas, and routes to orchestration. The first security boundary.
- **Orchestration / agent layer** — the platform's brain. Runs the agent loop
  (plan → call model → execute tools → observe → repeat), coordinates retrieval
  and memory, and owns all control flow. Holds request state.
- **LLM provider abstraction** — a unified interface over OpenAI, Anthropic, and
  Azure OpenAI. Handles model routing, fallback, and streaming normalization
  (see §5).
- **Tools / MCP layer** — capabilities the model can invoke: MCP servers
  (Model Context Protocol, an open, provider-neutral standard), native tool
  adapters, and a sandbox for code execution. Tool-call JSON schema validation
  happens here.
- **Data layer** — the **vector DB** (embeddings for retrieval), the
  **relational DB** (conversations, users, audit records), and the **cache**
  (prompt/response caching, session state, hot config).
- **Observability plane** — spans every layer, capturing distributed traces,
  token usage, latency, and tool outcomes.

## 4. Layered Architecture

Components map onto four layers, following the Clean Architecture **dependency
rule**: source-code dependencies point *inward only*. Inner layers know nothing
about outer ones.

```mermaid
flowchart TD
    P["Presentation<br/>channels, gateway, response formatting"]
    A["Application / Orchestration<br/>agent loop, use cases, policies"]
    D["Domain<br/>entities, tool contracts, LLM interface"]
    I["Infrastructure<br/>provider SDKs, DB drivers, MCP transports"]

    P --> A --> D
    I --> D
```

- **Presentation** — channels, gateway, request/response shaping. Depends on
  application; knows nothing of provider SDKs.
- **Application / orchestration** — use cases and the agent loop. Depends on
  domain abstractions only.
- **Domain** — the stable center: entities, the LLM interface (§5), tool
  contracts, and grounding policies. Depends on nothing.
- **Infrastructure** — concrete adapters: provider SDKs (Anthropic, OpenAI,
  Azure), database drivers, MCP transports. Depends *inward* on domain
  interfaces, satisfying them via dependency inversion.

The rule in one line: **the domain never imports infrastructure.** Swapping
Pinecone for pgvector, or Anthropic for Azure OpenAI, is an infrastructure edit
that leaves domain and application untouched — the mechanism behind Principle 1.

## 5. LLM Provider Abstraction

The platform stays multi-provider through one internal interface —
`generate(request) -> stream`— that every provider adapter implements. Callers
in the orchestration layer never import a vendor SDK.

**Unified interface.** A provider-neutral request carries messages, a tool list
(name, description, JSON Schema parameters), and generation settings. Each
adapter translates to and from its wire format:

- **Tool-calling format.** (OpenAI) `tools[].function` with a `parameters`
  schema; the model returns `tool_calls[]` whose `arguments` is a **JSON
  string**. (Anthropic) `tools[].input_schema`; the model returns `tool_use`
  content blocks whose `input` is a **parsed object**, and results return as
  `tool_result` blocks. (Azure) same wire shape as OpenAI. The adapter is
  responsible for **tool-call JSON schema validation** and for normalizing these
  into one internal `ToolCall` type.
- **Context window.** Differs by model and must be tracked **per-model, not
  per-provider** — limits vary across model generations and tiers for
  (Anthropic), (OpenAI), and (Azure) alike, and change with new releases;
  consult the provider's current model documentation rather than hard-coding
  figures. The abstraction exposes the active model's limit so orchestration
  can trigger compaction or truncation before overflow.
- **Streaming.** All three stream over Server-Sent Events, but event schemas
  differ — (Anthropic) emits typed `content_block_delta` / `message_delta`
  events; (OpenAI/Azure) emit `chat.completion.chunk` deltas. Adapters normalize
  to one internal token/event stream.

**Model routing.** A routing policy selects a model per request by task class,
cost tier, and required capability (e.g., vision, long context). (Azure) routes
by **deployment name** against a regional endpoint with an `api-version`, not by
a bare model ID.

**Fallback.** On provider error, overload (HTTP 429/529), or timeout, the router
retries with backoff, then fails over to a configured alternate model/provider.
Failover invalidates provider-scoped prompt caches, so the first post-failover
request pays a cold cache.

> **Decision needed:** whether fallback across *providers* (vs. same-provider
> models) is enabled by default per environment — output quality and tool-format
> parity vary, so this is a per-team risk call.

## 6. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Provider strategy | Single provider; multi-provider abstraction | Multi-provider abstraction | Avoids lock-in; enables fallback and cost routing | Lowest-common-denominator interface; adapter maintenance |
| Orchestration | Heavy framework; thin custom orchestrator | Thin custom orchestrator over provider primitives | Full control of control flow, cost, and observability | We own the loop; less off-the-shelf tooling |
| Default execution mode | Autonomous agent; fixed workflows | Workflows by default, agents where warranted | Predictability and bounded cost (*Building Effective Agents*) | Some tasks need manual escalation to agent mode |
| External tool integration | Bespoke per-tool adapters; MCP | MCP for external tools; native adapters for core | Standard, provider-neutral protocol; reusable servers | MCP is comparatively young; transport ops overhead |
| Vector store | Managed (Azure AI Search, Pinecone); self-hosted (pgvector) | Start with pgvector | Reuses existing Postgres ops; no new vendor | May need managed store at higher scale/recall |
| Response delivery | Request/response; streaming | Streaming by default | Lower perceived latency; avoids long-request timeouts | Client and gateway must handle partial output |
| High-risk actions | Fully autonomous; human approval gate | Approval gate on irreversible actions | Bounds blast radius of a wrong action | Added latency on gated flows |

> **Decision needed:** managed vs. self-hosted vector store at production scale —
> revisit once retrieval QPS and recall targets are measured.

## 7. Cross-Cutting Concerns

**Security.** The gateway authenticates callers; the orchestration layer
authorizes each tool call under the caller's identity (least privilege). Tenant
data is isolated at the data layer, and the code-exec sandbox runs untrusted,
model-directed commands with no ambient credentials. The model is never a trust
boundary. → [SECURITY.md](SECURITY.md).

**Observability.** Every request produces a distributed trace spanning gateway →
orchestration → provider → tools, plus token usage, latency, cache hit rate, and
per-tool outcomes. Traces carry a request ID for correlation. This is the
primary debugging surface for emergent model behavior. → observability plane in §3.

**Cost management.** Token usage is metered per request, tenant, and model.
Levers: prompt caching for stable prefixes, model routing to cheaper tiers for
simple tasks, retrieval to shrink prompts, and per-tenant quotas at the gateway.
Cost is a first-class metric on every trace, not a monthly surprise.

**Evaluation.** Offline eval suites score retrieval quality, tool-call accuracy,
and end-to-end task success against fixed datasets; online sampling grades a
slice of production traffic. Evals gate model and prompt changes before rollout.
→ [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) for retrieval metrics.

## 8. Non-Goals

- **Not a model training or fine-tuning platform.** We consume hosted inference
  APIs; training pipelines are out of scope.
- **Not a general workflow/BPM engine.** Orchestration serves AI agent flows,
  not arbitrary enterprise process automation.
- **No self-hosted model serving** (GPU fleets, inference servers). We rely on
  managed provider APIs.
- **Not a vendor benchmarking harness.** The abstraction enables provider choice;
  it does not aim to rank providers.
- **No guarantee of bit-for-bit determinism.** Outputs are probabilistic; we
  bound and observe behavior rather than fix it.

## 9. References

**Primary (official)**

- OpenAI Platform Docs — https://platform.openai.com/docs
- Anthropic Docs — https://docs.anthropic.com
- Microsoft Azure AI Architecture Center — https://learn.microsoft.com/azure/architecture/ai-ml/
- Model Context Protocol specification — https://modelcontextprotocol.io

**Secondary (design rationale)**

- Anthropic, *Building Effective Agents* — https://www.anthropic.com/engineering/building-effective-agents
- *The System Design Primer* — https://github.com/donnemartin/system-design-primer
- Robert C. Martin, *Clean Architecture* — dependency rule and separation of
  concerns (principles cited, not reproduced).
