# Agent Architecture — Orchestration Layer

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

This document owns the **orchestration / agent layer**: how the platform decides
*what to do* — the agent loop, planning, workflow composition, and multi-agent
coordination. It is the control-flow brain named in [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md).

It deliberately stops at four boundaries:

- **[TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md)** — tool schemas, MCP servers,
  the execution sandbox. This doc covers *when and why* a tool is invoked; that
  doc covers *how* it runs.
- **[MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md)** — conversation state and
  persistent memory storage. This doc covers *what context enters the loop*;
  that doc covers where it lives.
- **[WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md)** — durable execution, retries,
  crash recovery, long-running runs. This doc covers the *logical* control flow;
  that doc covers *surviving crashes* while executing it.
- **[RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md)** — retrieval internals. This doc
  treats retrieved chunks as an input to the loop.

The stance throughout, inherited from Anthropic's *Building Effective Agents* and
Principle 8 of the parent doc, is **the simplest composition that meets the
task** — not the most autonomous.

## 2. Workflows vs. Agents

The foundational distinction (*Building Effective Agents*):

- **Workflow** — LLM calls orchestrated through **predefined code paths**. The
  control flow is written by an engineer; the model fills in steps.
- **Agent** — the model **dynamically directs its own process**, choosing tools
  and deciding when it is done. The control flow emerges at runtime.

**Platform default posture: workflows first, agents when open-ended.** A workflow
is predictable, testable, cheap, and easy to debug. An agent trades all four for
flexibility. Reach for an agent only when the task genuinely cannot be expressed
as a fixed path.

**Decision checklist** — prefer a **workflow** if any of these hold:

- The steps are known in advance and the count is bounded.
- The task decomposes into a fixed pipeline or a finite set of routes.
- Errors are costly or irreversible (favor a workflow + human gate).

Prefer an **agent** only when **all** of these hold:

- The number and order of steps genuinely cannot be predicted.
- The task benefits from open-ended tool use of unknown depth.
- Errors are recoverable and observable (tests, review, rollback).
- The value justifies the added latency, token cost, and failure surface.

> **Decision needed:** the per-task-class default (which product surfaces run as
> fixed workflows vs. agent loops) — set during task onboarding, not globally.

## 3. Composition Patterns

Five workflow patterns plus the autonomous agent, ordered simplest first. Each
lists **use when / avoid when**.

### 3.1 Prompt chaining

Decompose a task into a fixed sequence of steps, optionally gated between them.

```mermaid
flowchart LR
    IN([Input]) --> S1["LLM step 1"] --> G{Gate} --> S2["LLM step 2"] --> OUT([Output])
```

- **Use when:** the task splits cleanly into ordered subtasks (outline → draft).
- **Avoid when:** steps are conditional on runtime content — use routing instead.

### 3.2 Routing

Classify the input, then dispatch to a specialized handler.

```mermaid
flowchart LR
    IN([Input]) --> R{Classifier}
    R --> A["Handler A"]
    R --> B["Handler B"]
    R --> C["Handler C"]
```

- **Use when:** distinct input categories need distinct handling or models.
- **Avoid when:** categories overlap heavily — misroutes dominate.

### 3.3 Parallelization (sectioning + voting)

Run independent LLM calls concurrently, then aggregate. **Sectioning** splits a
task into independent parts; **voting** runs the same task N times for consensus.

```mermaid
flowchart LR
    IN([Input]) --> F(("fan out"))
    F --> W1["Call 1"]
    F --> W2["Call 2"]
    F --> W3["Call 3"]
    W1 --> AGG["Aggregate / vote"]
    W2 --> AGG
    W3 --> AGG
```

- **Use when:** subtasks are independent, or confidence needs multiple votes.
- **Avoid when:** subtasks depend on each other's output (sequential instead).

### 3.4 Orchestrator–workers

An orchestrator LLM decomposes the task **at runtime** and delegates to workers,
then synthesizes. Unlike parallelization, the subtasks are not fixed in advance.

```mermaid
flowchart TD
    O["Orchestrator"] --> W1["Worker"]
    O --> W2["Worker"]
    W1 --> S["Synthesize"]
    W2 --> S
```

- **Use when:** the number/shape of subtasks depends on the input.
- **Avoid when:** the decomposition is static — use fixed parallelization.

### 3.5 Evaluator–optimizer

A generator produces output; an evaluator critiques it in a loop until it passes.

```mermaid
flowchart LR
    GEN["Generator"] --> EV{Evaluator}
    EV -->|reject + feedback| GEN
    EV -->|accept| OUT([Output])
```

- **Use when:** clear evaluation criteria exist and iteration measurably helps.
- **Avoid when:** criteria are vague — the loop spins without converging.

### 3.6 Autonomous agent loop

The model plans, acts via tools, observes results, and repeats until done — the
subject of §4.

```mermaid
flowchart LR
    LLM["Model"] --> ACT["Act (tool)"]
    ACT --> ENV["Observe result"]
    ENV --> LLM
    LLM --> DONE([Done])
```

- **Use when:** the path is unknowable up front and tool use is open-ended.
- **Avoid when:** any workflow above expresses the task — it is cheaper and safer.

## 4. The Agent Loop

The platform's canonical loop. Each cycle: **gather context → call model →
validate the proposed action → execute (via the [tool layer](TOOL_ARCHITECTURE.md)) → observe →
check termination.**

```mermaid
stateDiagram-v2
    [*] --> GatherContext
    GatherContext --> CallModel
    CallModel --> ValidateAction
    ValidateAction --> Execute: valid
    ValidateAction --> CallModel: invalid / repair
    Execute --> Observe
    Observe --> CheckTermination
    CheckTermination --> GatherContext: continue
    CheckTermination --> [*]: terminate
```

**Termination conditions** — the loop exits on the first of:

- **Success** — the model emits a final answer (no tool call).
- **Max iterations** — default **10 cycles per run**.
- **Budget exhaustion** — default **50K tokens** or a **120 s wall-clock**
  ceiling per run, whichever comes first.
- **Human abort** — an operator cancels; the run stops at the next safe boundary.

**Iteration budgets** are hard limits enforced by the loop code, not suggestions
to the model — they cap cost and prevent runaway loops. Every terminal state is
recorded on the trace (see AI_ARCHITECTURE.md observability principle).

**Graceful degradation.** On hitting a limit, the loop does not simply drop the
request: it returns the best partial result plus an explicit
`reason: max_iterations | budget | aborted`, so the caller can retry with a
higher budget, escalate to a human, or surface a partial answer. A tool failure
returns an error observation *into* the loop rather than crashing it — the model
gets a chance to recover or route around it.

> **Decision needed:** whether the 10-iteration / 50K-token defaults are global or
> per-task-class — long research tasks may justify higher ceilings.

## 5. Planning & Reasoning Strategies

Two strategies, chosen by task horizon:

- **Incremental (ReAct-style)** — the model interleaves reasoning and action one
  step at a time, deciding the next move from the latest observation. Best for
  **short tasks** (≤ ~3–4 steps) where an upfront plan would be overhead.
- **Explicit upfront plan** — the model first produces a plan, then executes it,
  **revising the plan** when new information contradicts it. Best for **long,
  multi-step tasks** where drift is likely without a written plan to anchor to.

**Default:** act directly for short tasks; **force an explicit plan** once a task
crosses a step or token threshold, and re-plan on any observation that
invalidates a prior assumption. Plan revision is first-class — a plan that cannot
change is just a slower workflow.

Framework mechanisms that express these (the platform's own loop stays
framework-neutral):

- **(LangGraph)** control flow is a graph of **nodes** (steps) and **edges**
  (transitions), including conditional edges and cycles — well suited to explicit
  plans with branches.
- **(Agent Framework)** conversation and reasoning state ride on **agent
  threads**; the successor to **AutoGen** (now legacy) and Semantic Kernel,
  unifying their agent and workflow models.
- **(OpenAI SDK)** a `Runner` drives the loop; **handoffs** transfer control
  between agents (see §6).
- **(CrewAI)** a **hierarchical process** puts a manager agent over a crew; a
  **sequential process** is prompt chaining by another name.

## 6. Multi-Agent Architecture

A single agent stops scaling when its context bloats, its **tool set sprawls**
past what the model reliably selects from (roughly 15–20 tools), or its system
prompt accumulates **conflicting instructions** for unrelated concerns. Split
only when one of these is actually hurting — multi-agent adds coordination cost
and new failure modes.

Two topologies:

- **Supervisor (hierarchical)** — a coordinator decomposes work and delegates to
  focused sub-agents, then synthesizes. Predictable and easy to trace.
- **Peer (network)** — agents hand off to each other directly. More flexible,
  harder to reason about and to bound.

**Platform choice: supervisor by default.** It keeps control flow centralized and
observable.

```mermaid
flowchart TD
    SUP["Supervisor"] --> R["Sub-agent: research"]
    SUP --> C["Sub-agent: code"]
    SUP --> V["Sub-agent: review"]
    R --> SUP
    C --> SUP
    V --> SUP
```

**Sub-agent context isolation** is the point of the split: each sub-agent runs
its own loop with its own trimmed context and tool subset, so the supervisor's
window stays lean and each sub-agent sees only what its job needs.

**Handoff semantics** — define explicitly what crosses the boundary. **Crosses:**
the task assignment and the sub-agent's *result* (a summary, not its full
transcript). **Does not cross:** the sub-agent's intermediate reasoning, tool
call history, or scratch context. **(OpenAI SDK)** models this as a **handoff**;
**(CrewAI)** as task delegation under a manager; **(Agent Framework)** as
multi-agent workflows over threads.

> **Decision needed:** whether any product surface justifies the peer topology —
> keep to supervisor until a concrete case demands otherwise.

## 7. Context Management in the Loop

Each iteration assembles a bounded window. Storage is
[MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md)'s concern; the **in-loop
assembly policy** is here.

**What enters the window, in priority order:**

1. **System prompt** — stable, cached; defines role, tools, and guardrails.
2. **Retrieved chunks** — top-k grounding from [RAG](RAG_ARCHITECTURE.md), capped
   at a token budget.
3. **Recent history slice** — the last N turns verbatim.
4. **Tool results** — most recent first; older results are candidates for
   compaction.

**Context budget per iteration:** target **≤ 60%** of the model's context window
for input, leaving headroom for output and thinking. When assembly would exceed
the budget:

- **Compaction trigger** — at the threshold, summarize the oldest tool
  results/turns into a compact form and drop the originals from the window.
- **Truncation policy** — if still over budget, drop **oldest-first**, but
  **never** the system prompt or the current task instruction. Retrieved chunks
  are re-fetched rather than retained across many turns.

The system prompt and tool list are kept **byte-stable within a run** so prompt
caching stays valid (see AI_ARCHITECTURE.md).

## 8. Guardrails & Failure Handling in the Loop

Guardrails run *inside* the loop, before and after the model acts:

- **Action validation before execution** — the proposed tool call is checked
  against the tool's schema (**tool-call JSON schema validation**) and against an
  authorization policy for the caller's identity, *before* the tool layer runs
  it. Invalid calls return a repair observation to the model, not an execution.
- **Output schema checks** — structured outputs are validated against their
  schema; a mismatch triggers one repair attempt, then escalation.
- **Loop detection** — **3 identical consecutive tool calls** (same name + args)
  breaks the loop as a stuck state rather than burning the full budget.
- **Stuck-state escalation** — on repeated failures, budget exhaustion with no
  progress, or a detected loop, the run **escalates to a human** with its
  partial state instead of failing silently.
- **Human-in-the-loop approval gate** — inheriting **Principle 6** of
  [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md), irreversible or outward-facing
  actions (send, pay, delete) pause the loop for explicit approval. The model
  *proposes*; the harness *authorizes*. **(OpenAI SDK)** and **(LangGraph)** both
  expose native interrupt/guardrail hooks for this; the platform's gate is
  implemented in loop code regardless of framework.

## 9. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Framework adoption | Full framework · thin custom loop · hybrid | Thin custom loop; frameworks as reference/optional for complex graphs | Full control of control flow, cost, and observability; avoids lock-in | Reimplement patterns frameworks give free |
| Default composition | Agent-first · workflow-first | Workflow-first, escalate to agent | Predictable, testable, cheaper (*Building Effective Agents*) | Manual escalation step per task |
| Agent count default | Single · multi-agent | Single agent by default | Multi-agent adds coordination + failure surface | Must split when context/tools sprawl |
| Multi-agent topology | Supervisor · peer | Supervisor (hierarchical) | Centralized, observable control flow | Less flexible than peer networks |
| Planning strategy | Always plan · always ReAct · horizon-based | Horizon-based (plan long, act short) | Matches overhead to task length | A threshold to tune per task class |
| Iteration bounds | Unbounded · fixed caps | 10 iterations / 50K tokens / 120 s | Bounds cost; prevents runaway loops | May cut off legitimate long tasks |
| Handoff state | Full transcript · result only | Result only (summary crosses) | Keeps supervisor context lean | Sub-agent detail lost unless re-surfaced |

## 10. Non-Goals

- **Not a durable execution engine** — surviving crashes, checkpointing, and
  retry-across-restart belong to [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md).
- **Not tool implementation** — schemas, sandboxing, and MCP transport are
  [TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md).
- **Not memory storage** — persistence and recall are
  [MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md).
- **Not a framework** — the platform is not building a general agent framework;
  it borrows patterns and stays framework-neutral in its core loop.
- **No autonomy for its own sake** — autonomy is a cost, not a goal; the loop
  exists to run the *simplest* composition that meets the task.

## 11. References

**Primary (official)**

- LangGraph Docs — https://langchain-ai.github.io/langgraph/
- Microsoft Agent Framework (successor to AutoGen + Semantic Kernel) —
  https://learn.microsoft.com/agent-framework
- CrewAI Docs — https://docs.crewai.com
- OpenAI Agents SDK — https://openai.github.io/openai-agents-python/

**Secondary (design rationale)**

- Anthropic, *Building Effective Agents* —
  https://www.anthropic.com/engineering/building-effective-agents
- Anthropic Engineering Blog — https://www.anthropic.com/engineering
