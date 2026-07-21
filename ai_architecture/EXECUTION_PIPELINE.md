# Execution Pipeline — The Runtime Hot Path

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

[AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) §3 shows the components as a **static**
picture — boxes and arrows. This document shows **one request crossing them in
order** — the **dynamic** view: the request-scoped pipeline a single turn
traverses, from admission to the last streamed token and the emitted run record.

It is the **stitching document.** It owns no policy of its own; it **invokes what
its siblings own** and adds the four things that live only between stages:
**sequencing, streaming, budget enforcement points, and error propagation.**

Boundaries — each stage *delegates* to its owner:

- **What the next step is** (loop decisions, termination) →
  [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §4. The pipeline *hosts* loop
  iterations; it does not decide them.
- **Prompt assembly internals** → [PROMPT_ARCHITECTURE.md](PROMPT_ARCHITECTURE.md)
  §2/§4. The pipeline *calls* the assembler as a stage.
- **Tool execution internals** → [TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md) §5.
  The tool stage *delegates* to that executor.
- **Durability, checkpoints, resumption** →
  [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md). The async path *hands off* there; the
  sync path is deliberately non-durable (§2).
- **Queue infra, autoscaling, rate-limit budgeting** →
  [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §3/§6. This doc owns the per-request
  *enforcement points* of those budgets (§5).
- **Provider adapter internals** (wire formats, event normalization) →
  [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) §5. The pipeline consumes the
  *normalized* stream.

If a section here defines a budget or a loop rule, it has leaked scope.

## 2. The Two Paths

Every request is dispatched to one of two pipelines:

- **Sync** (interactive chat): request → stream → done, in **seconds**,
  **non-durable by design**.
- **Async** (agent runs): enqueue → [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md),
  **minutes to days**, **durable**.

```mermaid
flowchart TD
    R([Request]) --> Q{Long-running,<br/>needs durability,<br/>or performs<br/>irreversible actions?}
    Q -->|no — short & interactive| SYNC["Sync pipeline<br/>stream · non-durable"]
    Q -->|yes| ASYNC["Async pipeline<br/>enqueue → WORKFLOW_ENGINE"]
```

**Dispatch rule:** task class, expected duration, and — decisively — whether the
turn may perform an **irreversible action** ([TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md)
§3). Any of "long," "needs durability," or "irreversible side effect" forces the
async path.

**Why sync is honestly non-durable.** A crashed interactive turn is retried by
**the user** (they resend), not the platform — cheap, and it needs no checkpoint
machinery. This is safe *only because* the dispatch rule routes every
irreversible action to the durable async path: a sync turn is **side-effect-free
by construction**, so re-running it duplicates nothing. Sync buys latency by
giving up durability it does not need.

> **Decision needed:** the concrete duration threshold that tips a borderline
> task from sync to async (irreversibility is absolute; duration is a dial).

## 3. Sync Pipeline, Stage by Stage

```mermaid
sequenceDiagram
    participant C as Client
    participant P as Pipeline
    participant M as Memory (§4/§6)
    participant A as Assembler (PROMPT §2/§4)
    participant L as Provider (AI §5)
    participant T as Tool executor (TOOL §5)
    participant O as Observability (§6)
    C->>P: request (authn done at gateway)
    P->>P: admission — per-tenant quota (SYSTEM_DESIGN §6)
    P->>M: load session + scoped memories
    P->>A: assemble prompt → prompt_version
    P->>L: model call (first-token deadline; turn deadline)
    L-->>C: stream tokens (pass-through, §4)
    L-->>P: tool-call deltas (stop: tool_use)
    P->>T: tool stage (pause client stream)
    T-->>P: observation
    P->>L: resume generation with observation
    L-->>C: stream remaining tokens
    P->>P: post-process — schema / citations / provenance
    P->>O: emit run record + trace (§6)
    P-->>C: end of stream
```

| Stage | Consumes | Can reject | Failure behavior |
|---|---|---|---|
| **Admission** | Authn'd request | Over-quota tenant (SYSTEM_DESIGN §6) | Typed 429; may shed to async queue |
| **Session/context load** | Session id | Expired/unknown session (MEMORY §4) | Start fresh session or typed error |
| **Assembly** | Query, memories, context | Context over budget (AGENT §7) | Compact; reject overflow if still over |
| **Model call** | Compiled prompt | First-token/turn deadline exceeded | Retry (SYSTEM_DESIGN §4) → fallback (AI §5) → typed error |
| **Stream processing** | Normalized event stream (AI §5) | — | See §4 / §7 |
| **Post-processing** | Full/partial output | Schema-invalid output | One repair attempt, then typed error (§7) |
| **Emission** | Run outcome | — | Best-effort; never blocks the response |

Loop iterations (model → tool → model) repeat here, but **whether to iterate is
[AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §4's call**, checked between
iterations (§5) — the pipeline only hosts the cycle.

## 4. Streaming Architecture

**Pass-through is the default.** The first token reaches the client as soon as
the provider yields it — the **TTFT SLO in [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md)
§2 (p95 ≤ 2 s) depends on not buffering.** The pipeline forwards normalized
deltas without holding them.

**What forces buffering** — anything that must inspect the *whole* output before
the client sees *any* of it: **output-schema validation** (you cannot confirm
valid JSON mid-object) and **redaction/moderation hold-back**. The honest cost:
**TTFT collapses toward total-completion time** — the client waits for the full
generation. This is a **per-task-class choice, not a global one**: a
schema-constrained extraction buffers; a chat answer streams.

**Mid-stream tool calls.** When the model emits tool-call deltas, the pipeline
**pauses the client stream, runs the tool stage** ([TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md)
§5), then **resumes generation**. The normalized trigger is
**(Anthropic)** a `tool_use` content block / `stop_reason: "tool_use"` and
**(OpenAI)** `tool_calls` chunk deltas / `finish_reason: "tool_calls"`,
flattened by the provider abstraction ([AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) §5).

**Parallel tool calls.** A single turn may emit **several** tool calls at once —
**(OpenAI)** multiple entries in `tool_calls` (unless `parallel_tool_calls:
false`), **(Anthropic)** multiple `tool_use` blocks. The tool stage dispatches
them **concurrently**, bounded by the per-dependency bulkhead
([TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md) §5 / [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md)
§3), collects **all** observations, and resumes generation once — a partial
result set would desync the model's view of what it asked for.

**Heartbeats.** During a tool stage no tokens flow, so the pipeline sends
**keep-alive pings** (SSE comment frames) to stop the client connection idling
out while the tool runs.

**Client disconnect.** Because sync turns are side-effect-free (§2), an abandoned
turn can be cancelled cheaply.

> **Decision needed:** on client disconnect, cancel generation (default —
> reclaims tokens/compute, user re-asks) vs. finish-and-store (spends tokens for
> an answer nobody may read, but survives a flaky connection). Default cancel for
> sync; async always finishes (it is durable).

## 5. Budget Enforcement Points

The pipeline sets **no budgets** — it is where budgets set elsewhere are
**enforced** on the hot path.

| Budget | Set by | Enforced at | On breach |
|---|---|---|---|
| Per-tenant quota (RPM/TPM share) | SYSTEM_DESIGN §6 | Admission | Typed 429; optionally shed to async queue |
| Provider TPM ≤ 70% aggregate | SYSTEM_DESIGN §6 | Provider concurrency limiter (SYSTEM_DESIGN §3) | Backpressure / queue |
| Context input ≤ 60% of window | AGENT §7 | Assembly (assembler enforces) | Compact; pipeline rejects overflow if still over |
| Per-run 50K tokens / 10 iterations | AGENT §4 | Between loop iterations | Terminate with partial output + `reason` (AGENT §4 degradation) |
| Tool timeout 30 s | TOOL §5 | Inside the tool stage | Error-as-observation to the loop (TOOL §6) |
| Turn wall-clock 120 s | AGENT §4 | Across the whole turn | Terminate with partial + `reason` |
| First-token deadline (~10 s) | derived above SYSTEM_DESIGN §2 TTFT p99 (4 s) | Model-call stage | Abort call → retry (SYSTEM_DESIGN §4) → typed error |

All numeric values are the ones committed by the cited siblings; the pipeline
reuses them rather than defining its own.

> **Decision needed:** the first-token *deadline* (a hard timeout) is the one
> value not pre-set by a sibling — ~10 s is a placeholder chosen to sit above the
> §2 TTFT p99 target (4 s), not a competing SLO. Validate against measured tails.

## 6. Run Record & Trace Emission

The pipeline is **where observability is emitted** — it spans every stage, so it
is the only place with the whole turn in view.

- **One trace per turn**, spanning admission → emission, with a span per stage
  and a `request_id` for correlation (parent observability principle).
- **Token usage** is read from provider **usage fields**: **(OpenAI)** the
  `usage` object (`prompt_tokens` / `completion_tokens` / `total_tokens`;
  streaming requires opting into usage on the final chunk), **(Anthropic)**
  message `usage` (`input_tokens` / `output_tokens`, plus cache-read/creation
  counts). The pipeline records what the provider reports; it does not re-count.
  **Usage is recorded even on a failed or dropped turn** — tokens generated
  before an error are still consumed and billed, so the run record and the
  per-tenant quota accounting (SYSTEM_DESIGN §6) must capture them regardless of
  stop reason.
- **Versions stamped on the record:** `prompt_version`
  ([PROMPT_ARCHITECTURE.md](PROMPT_ARCHITECTURE.md) §6), tool + schema versions
  ([TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md) §8), and the `model` id — so any
  output is attributable to the exact configuration behind it.
- **Stop reason recorded verbatim:** **(Anthropic)** `stop_reason`
  (`end_turn` / `max_tokens` / `tool_use` / `refusal`), **(OpenAI)**
  `finish_reason` (`stop` / `length` / `tool_calls`). Never normalized away —
  the raw reason is the first thing a debugger reads.

The run record is the **debugging artifact**: inputs, stamped versions, and
recorded action outputs — everything needed to reconstruct a turn. For durable
(async) runs this is the same recorded-results material
[WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md) persists for replay; the sync pipeline
emits it for observability only (it is not a checkpoint).

## 7. Error Propagation

Every failure class has a defined route to the client. **Errors are typed and
machine-readable at the API; turning a code into user-facing prose is the
client's job.**

- **Provider 429 / timeout** → retry per [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §4
  (exponential backoff + full jitter, max 3 attempts), then fallback
  ([AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) §5); if all fail, a typed
  `provider_unavailable` error.
- **Budget breach** → a typed `budget_exceeded` carrying the **partial output**
  and the `reason` ([AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §4 graceful
  degradation) — never a bare failure.
- **Tool failure** → absorbed by the loop as an **error-as-observation**
  ([TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md) §6); the model may recover and
  the **client may never see it**.
- **Schema-validation failure** → **one repair attempt** (re-prompt to fix), then
  a typed `invalid_output` error.
- **Mid-stream provider drop** → **restart is the sync default.** A resume would
  need recorded-generation state the sync path deliberately lacks (§2); since the
  turn is side-effect-free and idempotent, regenerating is safe and simpler. The
  client replaces any partial already shown. (Durable resume of a dropped stream
  is [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md)'s job on the async path.)

## 8. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Path split criterion | Duration only · irreversibility + duration + durability | **Irreversibility forces async; duration/durability tip the rest** | Keeps sync side-effect-free, so non-durability is safe | A borderline-duration dial to tune |
| Sync durability | Durable · non-durable | **Non-durable** | User retries a lost turn; no side effects to lose | No server-side recovery of an interactive turn |
| Streaming default | Buffer-then-send · pass-through | **Pass-through** | TTFT SLO (SYSTEM_DESIGN §2) depends on not buffering | Cannot inspect output before the client sees it |
| Structured-output validation | Inline while streaming · post-stream buffer | **Buffer + validate only for schema-constrained tasks; pass-through otherwise** | Correctness where required, latency everywhere else | Two streaming modes to support |
| Client-disconnect policy | Finish-and-store · cancel | **Cancel (sync); finish (async)** | Sync work is disposable; async is durable | Sync loses a near-done answer on a flaky link |
| Mid-stream drop | Resume · restart | **Restart (sync)** | Sync keeps no generation state; regeneration is idempotent | Wastes the tokens already generated |
| Error surface | Prose messages · typed codes | **Typed, machine-readable** | Clients localize/render; platform stays UI-neutral | Clients must map codes to text |

## 9. Non-Goals

- **Not loop control** — iteration and termination decisions are
  [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §4; the pipeline only hosts the
  cycle.
- **Not durability** — checkpoints, resumption, and recorded-intent are
  [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md); the sync path is non-durable by design.
- **Not prompt, tool, or memory internals** — those stages delegate to their
  owning docs.
- **Not budget definition** — the pipeline enforces budgets others set (§5); it
  invents none.
- **Not provider wire handling** — it consumes the normalized stream from
  [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) §5.
- **Not the async execution semantics** — enqueue-and-handoff only; the run's
  durable life is [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md).

## 10. References

**Primary (official)**

- OpenAI API Docs — streaming semantics, structured outputs, usage/token
  accounting, `finish_reason` — https://platform.openai.com/docs
- LangGraph — execution model, streaming modes, node-level execution —
  https://langchain-ai.github.io/langgraph/
- Anthropic Docs — streaming events, stop reasons, usage reporting —
  https://docs.anthropic.com

**Secondary (design rationale)**

- Microsoft AI Engineering Blog — practitioner streaming/pipeline patterns —
  https://devblogs.microsoft.com
