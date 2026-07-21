# Workflow Engine — Durable Execution

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

This document owns **durable execution**: how agent runs and workflows survive
crashes, restarts, deploys, and time — everything that makes a multi-step run
reliable across process boundaries.

Durability is not optional for agents. A run spans **minutes to days**, crosses
**deploys**, **waits on humans**, and performs **irreversible side effects**
(sends, payments, deletes). A worker crash mid-run must not mean lost work — or,
far worse, a side effect performed **twice**. That single risk, a crash between
"I'm about to do this" and "I did it," is the reason this layer exists (§4).

**Three debts its siblings deferred here, collected explicitly:**

- **From [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §4** — it owns the
  *logical* control flow (the loop, patterns, termination). This doc owns
  **executing that control flow durably**: checkpointing, resumption, retry
  across restarts.
- **From [TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md)** — it owns a *single* tool
  call's execution. This doc owns **long-running tool calls and retries across
  process restarts**, and **consumes TOOL §3's side-effect taxonomy** rather than
  restating it (at-most-once for irreversible writes must survive a crash, too).
- **From [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §3/§4** — they own the queue
  infrastructure and the in-process retry policy. This doc owns the **execution
  semantics** on top: what "resume" *means*, what state is replayed vs.
  re-executed.

**Boundaries:** the loop's logic/termination/budgets →
[AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §4; queue infra, autoscaling,
backoff/jitter → [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §3/§4; tool mechanics and
side-effect classes → [TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md);
conversation/memory persistence → [MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md).
**Workflow state is *execution* state — where a run is, not what it learned —
and is not memory** (§2).

## 2. Execution Model

Durable execution rests on one split, stated neutrally and labeled where
framework-specific:

- **Deterministic orchestration** — the control flow: branching, sequencing,
  waiting. It must be reproducible. **(Temporal)** the *workflow*; **(LangGraph)**
  the *graph*, persisted by a checkpointer.
- **Non-deterministic actions** — everything that touches the outside world: LLM
  calls, tool calls, I/O. Their results are **recorded**. **(Temporal)** the
  *activity*; **(LangGraph)** *node* execution.

**Recovery semantics — two models:**

- **History/replay** — re-execute the orchestration code from the start, feeding
  each action its *recorded* result, until it reaches the pre-crash position.
  Requires strict determinism in orchestration code.
- **Checkpoint/resume** — persist a state snapshot after each step; on restart,
  restore the last snapshot and continue. No re-derivation, so no determinism
  requirement on prior code — but the snapshot must be complete and remain
  schema-compatible across deploys (§8).

**The platform adopts checkpoint/resume** as its default contract, because agent
control flow is **LLM-directed and therefore non-deterministic** — a poor fit for
replay-determinism — and it composes with the existing queue and a checkpoint
store. History/replay remains the stronger model for *fixed* workflows and is an
option for that subset. This is the load-bearing decision, argued in §9.

**Determinism rule for orchestration code** (both models depend on it): **no
wall-clock, no random, no direct I/O in the workflow body.** Time comes from a
durable timer (§6), identifiers from a recorded action, all outside contact from
recorded actions. **LLM corollary:** an LLM call is an **action whose result is
recorded**; on resume the platform **reuses the recorded output and never
re-calls the model** — a re-call would return different text and diverge the
run's history from what already happened downstream.

## 3. Run Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Queued
    Queued --> Running
    Running --> Running: checkpoint after each action
    Running --> Waiting: pause on human / timer / event
    Waiting --> Running: resumed (signal / timeout)
    Running --> Completed
    Running --> Failed
    Running --> Cancelled: cooperative
    Failed --> Compensating: undo prior steps (§7)
    Compensating --> Failed: report unresolved
    Completed --> [*]
    Failed --> [*]
    Cancelled --> [*]
```

**Persisted at each checkpoint** (default: **after every action**): the **step
position** (where the run is), the **recorded results** of completed actions, and
any **pending side-effect intents** (§4). This snapshot is the run's durable
truth; the in-memory worker is disposable.

**Resumption.** After a **worker crash**, the run is redelivered from the queue
([SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §3) and restored from its last checkpoint by
another worker — the code is unchanged, so it simply continues. After a
**deploy**, the same restore happens against *new* code, which raises the
version-compatibility question (§8).

**Cancellation is cooperative.** A cancel marks the run; the orchestrator stops
at the next checkpoint boundary. An **in-flight action is never killed
mid-side-effect** — it completes (and is recorded) or is compensated (§7). There
is no "hard kill" that could abandon a half-done irreversible write.

> **Decision needed:** checkpoint granularity — "after every action" is the safe
> default; batching checkpoints cuts store writes but widens the replay/redo
> window on crash. Tune per workflow class.

## 4. Retries Across Restarts

A **cross-restart retry** (this doc) is not an **in-process retry**
([SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §4). In-process retry re-attempts a failed
call within one live worker (backoff + jitter). Cross-restart retry is what
happens on **resume**: a new worker restores the checkpoint and must decide, per
action, whether to **re-execute or reuse**. That decision is driven by
[TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md) §3's side-effect classes:

- **Read-only** and **keyed reversible-writes** → **re-execute** on resume
  (idempotent, or made so by an idempotency key). Cheap and safe.
- **Irreversible writes** → the **recorded-intent pattern**, because re-executing
  one doubles the side effect:
  1. **Persist the intent** (idempotency key + args) *before* executing.
  2. **Execute** the action.
  3. **Persist the outcome** (result / ack).

On resume, the run inspects each irreversible action:

| State at resume | Meaning | Action |
|---|---|---|
| intent **absent** | never started | execute fresh |
| intent + outcome **present** | already done | reuse recorded outcome |
| intent present, outcome **absent** | **UNKNOWN** — crash mid-action | **reconcile, never blind-retry** |

The UNKNOWN case is the whole point. The platform **does not re-execute** — it
**reconciles**: query the downstream by idempotency key if it supports one
(turning UNKNOWN into done/not-done), otherwise **escalate to a human**. Blind
re-execution is forbidden here.

**The honest guarantee is at-least-once + idempotency**, not exactly-once.
Exactly-once across a process boundary *and* an external system is an illusion;
the platform does not promise it (consistent with the
[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) non-goal). Idempotency keys and reconciliation
are how at-least-once is made *safe*, not a hedge.

## 5. Human-in-the-Loop as Durable Waits

The approval gate for irreversible actions
([AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §8, parent **Principle 6**) is
implemented as a **durable pause**, not a blocked thread:

- On reaching a gate, the run **checkpoints and enters `Waiting`**; the worker is
  **released** (§6 — a waiting run consumes no worker).
- An **approve / reject** event resumes the run from the checkpoint;
  **(Temporal)** delivers this as a *signal*, **(LangGraph)** as an *interrupt*
  resumed with input.
- **Timeout policy:** default **24 h**, then **escalate** (re-notify / route to a
  fallback approver). **Never auto-approve on timeout** — the safe default for an
  unanswered irreversible action is to *withhold* it, optionally auto-reject after
  a hard deadline.

Because the wait is durable, an approval that arrives after a deploy or a
worker restart still resumes correctly — the pending decision is part of the
persisted state, not in-memory.

> **Decision needed:** per-action-class timeout + escalation chains (a payment
> approval and a doc-edit approval likely differ). 24 h is a placeholder.

## 6. Time, Timers & Schedules

- **Durable timers.** "Retry after 1 h," "SLA breached after 15 min" — these are
  **persisted timers that survive restarts**, not `sleep()` calls. A timer set
  before a crash still fires after recovery. **(Temporal)** durable timers;
  **(LangGraph)** the equivalent is a scheduled resume of a checkpointed graph.
- **Long waits are first-class states, not held threads.** A run waiting **3
  days** on a human (§5) or a timer **consumes no worker** — it lives entirely in
  the state store and is rehydrated only when the timer fires or an event
  arrives. This is what makes days-long runs affordable.
- **Scheduled / recurring runs.** Cron-style schedules launch new runs; each is
  an independent durable execution. Schedule *infrastructure* is
  [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md); the durability of each launched run is
  this doc.

The determinism rule (§2) makes this work: because orchestration code never reads
the wall clock directly, a timer's fire time is recorded state, identical before
and after a restart.

## 7. Failure Semantics & Compensation

When a multi-step run fails partway, earlier **irreversible** steps have already
happened. Undoing them is **saga-style compensation**:

- Each irreversible step **declares a compensating action** where one exists
  (charge → refund, create → delete, provision → deprovision). On failure, the
  run executes the compensations for completed steps in reverse
  ([Azure](https://learn.microsoft.com/azure/architecture/) saga/compensation
  pattern).
- **Some effects are genuinely uncompensatable** — a sent email cannot be unsent.
  These are **flagged for human reconciliation**, not silently swallowed. This is
  the same UNKNOWN-outcome path from §4: the recorded-intent log is what tells
  reconciliation *what* happened and *what* could not be undone.

**Failed-run disposition** — three options, chosen by cause:

- **Resume from checkpoint** — transient fault (worker died); just continue.
- **Retry the run** — the whole run is safe to re-drive (all steps idempotent).
- **Terminate with report** — unrecoverable; compensate what's compensatable,
  hand the rest to reconciliation.

**Poison-run handling.** A run that repeatedly crashes its worker is
**quarantined after a default 3 consecutive failures** — moved off the hot path
to a dead-letter/quarantine queue so it stops taking down workers, consistent
with the bulkheads in [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §3/§4. Quarantined runs
are inspected, not auto-retried.

## 8. Workflow Versioning & Deploys

The in-flight-run problem: a **deploy changes workflow code while runs are
mid-flight.** The recovery model sets the constraint — replay demands the new
code still produce the **same history** for already-recorded steps
(**(Temporal)** versioning / patching / worker build IDs); checkpoint/resume (our
default) demands the persisted snapshot **still deserializes and remains
semantically valid** under new code.

**Policy, per change class:**

- **Pin-to-version (default).** A run finishes on the code version it started
  with; new runs use the new version. Multiple versions run concurrently until
  old runs drain.
- **Drain.** For breaking changes, stop starting new runs on the old version and
  let in-flight ones complete before removing it. Safest; slowest.
- **Patch / version-gate.** When a change *must* reach in-flight runs, branch the
  code by a version marker so old runs take the old path and new runs the new one.

All of this rides on **expand-then-contract** state discipline
([SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7): make checkpoint-state changes additive
and backward-compatible so a resumed (or rolled-back) run never meets a snapshot
it cannot read.

> **Decision needed:** the default retention window for pinned old code versions —
> long enough to drain the longest expected run (days for human-gated runs).

## 9. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Durability substrate | Adopt Temporal-class engine · build checkpoint/resume on the SYSTEM_DESIGN queue · LangGraph checkpointers | **Checkpoint/resume on our queue + checkpoint store (LangGraph-style)**; engine reserved for fixed high-durability workflows | Reuses existing queue; fits LLM-directed flow; lower adoption cost | We build timers, versioning, poison-handling an engine gives free |
| Recovery model | History/replay · checkpoint/resume | **Checkpoint/resume** | Agent control flow is non-deterministic; replay-determinism is a poor fit | Full state snapshots; steps must be idempotent or recorded-intent; snapshot-schema compatibility |
| Irreversible writes | Blind retry on resume · **recorded-intent + reconciliation** | **Recorded-intent** (intent → execute → outcome) | A crash between intent and outcome must never double a side effect | Two persists per action + a reconciliation/human path |
| Delivery guarantee | Exactly-once · at-least-once + idempotency | **At-least-once + idempotency** | Exactly-once across process + external boundary is unachievable honestly | Downstreams must be idempotent or reconcilable |
| In-flight versioning | Mutate in place · pin/drain/patch per change class | **Pin-to-version default; drain or patch by class** | Resumed runs must never meet incompatible code/state | Several code versions live at once |
| HITL wait | Held thread/poll · durable pause | **Durable pause** | A 3-day wait must not hold a worker | Waiting runs live in the state store |
| Cancellation | Hard kill · cooperative | **Cooperative** | Never abandon a half-done irreversible write | Cancel is not instantaneous |

## 10. Non-Goals

- **Not the loop's logic** — control flow, termination, and iteration budgets are
  [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §4; this doc only *executes* them
  durably.
- **Not queue or retry infrastructure** — queues, autoscaling, and backoff/jitter
  are [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §3/§4.
- **Not tool mechanics or side-effect classification** — owned by
  [TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md); this doc consumes the taxonomy.
- **Not memory** — execution state is where a run *is*, discarded (or archived for
  audit) when it ends; durable knowledge that outlives runs is
  [MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md). A checkpoint is not a memory.
- **Not an exactly-once promise** — the platform guarantees at-least-once with
  idempotency and reconciliation, and says so plainly (§4).
- **Not authoring a workflow engine from scratch as a product** — it builds the
  execution *semantics* it needs on proven primitives.

## 11. References

**Primary (official)**

- Temporal — durable execution: event history & replay, determinism constraints,
  workflow vs. activity, signals/queries/timers, versioning/patching —
  https://docs.temporal.io
- LangGraph — persistence/checkpointing, human-in-the-loop interrupts, durability
  modes — https://langchain-ai.github.io/langgraph/

**Secondary (design rationale)**

- Microsoft — agent workflow & orchestration guidance, saga/compensation pattern —
  https://learn.microsoft.com/azure/architecture/
