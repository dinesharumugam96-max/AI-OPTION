# Agent Lifecycle

> **Document ID:** AGF-LCY-001  
> **Phase:** Phase 4 — AI Agent Architecture and Specifications  
> **Wave:** Wave 1 — Agent Framework  
> **Version:** v0.1.0  
> **Status:** Draft  
> **Framework Scope:** Domain-agnostic agent and task lifecycle specification  
> **Maintainer:** AI Agent Architecture  
> **Repository Path:** agents/Agent_Framework/AGENT_LIFECYCLE.md  
> **Last Updated:** 2026-07-24  
> **Review Cycle:** Quarterly or after a lifecycle, reliability, security, or orchestration change  
> **Parent Documents:** [README.md](README.md), [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md), [AGENT_STANDARDS.md](AGENT_STANDARDS.md), [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md)  
> **Dependencies:** [WORKFLOW_ENGINE.md](../ai_architecture/WORKFLOW_ENGINE.md), [EXECUTION_PIPELINE.md](../ai_architecture/EXECUTION_PIPELINE.md), [DATA_MODEL.md](../ai_architecture/DATA_MODEL.md), [LOGGING.md](../ai_architecture/LOGGING.md), [SECURITY.md](../ai_architecture/SECURITY.md)  
> **Related Wave 1 Documents:** [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md), [AGENT_PRIORITY.md](AGENT_PRIORITY.md)  
> **Successor Documents:** future individual-agent specifications, Phase 5 runtime implementation

Normative terms in this document are **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, **MAY**, and **DEFERRED**. `DEFERRED` identifies an owned decision that this document does not resolve. Framework names are evidence labels only; none is selected as the runtime. [SRC-INT-001] [SRC-INT-003] [PROJECT-DECISION]

## 1. Purpose

Lifecycle rules make every specification, invocation, task, wait, approval, retry, checkpoint, branch, and terminal outcome explicit and reviewable. Prompt-controlled loops are insufficient because generated text is probabilistic, cannot atomically own state, cannot establish authorization, and cannot reliably prevent its own repetition. Deterministic infrastructure MUST therefore validate and persist lifecycle transitions around model behaviour. [SRC-INT-005] [SRC-INT-007] [SRC-INT-008] [SRC-ANT-001]

Every active run needs an authoritative state, owner, version, budget, deadline, and immutable transition history. Those controls prevent infinite loops, hidden retries, duplicate effects, abandoned approvals, stale resumptions, orphaned work, and fabricated completion. Durable state and checkpoints make interruption visible and recovery possible without pretending that work occurred or silently replaying a consequential operation. [SRC-INT-006] [SRC-INT-008] [SRC-INT-010] [SRC-LG-001] [SRC-LG-002]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-ID-001 | MUST | Every governed entity MUST have one explicit current lifecycle state and one authoritative state owner. | Implicit or multiply owned state cannot be recovered or audited safely. | Entity/state catalog and ownership test show exactly one current state and owner. | [SRC-INT-002] [SRC-INT-003] [SRC-INT-010] |
| AGF-LCY-ID-002 | MUST NOT | Generated text alone MUST NOT create, approve, retry, cancel, complete, or otherwise transition a governed entity. | A model is not a trust, authorization, or atomicity boundary. | Adversarial generated-transition requests are rejected and recorded. | [SRC-INT-005] [SRC-INT-016] [PROJECT-DECISION] |
| AGF-LCY-RUN-001 | MUST | Active execution MUST be bounded by finite work, time, retry, and delegation limits. | Bounded execution prevents uncontrolled cost and compounding error. | Boundary tests terminate at every configured limit. | [SRC-INT-006] [SRC-INT-007] [SRC-AUT-001] |
| AGF-LCY-OBS-010 | MUST | Lifecycle state and transition evidence MUST support diagnosis, recovery, and user-visible truth without requiring private model reasoning. | Outcomes and evidence are stable audit surfaces; private reasoning is not. | Event and checkpoint schemas contain evidence references and no mandatory reasoning field. | [SRC-INT-003] [SRC-INT-015] [SRC-OAI-005] |

## 2. Scope

### 2.1 In Scope

This document owns:

- agent-specification governance lifecycle;
- agent operational-availability lifecycle;
- runtime invocation lifecycle;
- delegated-task lifecycle;
- lifecycle state transitions and guards;
- retry eligibility, attempt counting, and backoff classes;
- timeouts, idle limits, and absolute deadlines;
- suspension and governed resumption;
- explicit approval waiting;
- checkpoint classes and minimum checkpoint content;
- recovery, replay, restart, reprocessing, compensation, and forking semantics;
- cancellation and propagation;
- terminal-state and result-finalization semantics;
- failure and qualified partial-result handling;
- parallel-branch and join lifecycle;
- parent–child propagation;
- stuck, orphaned, and stale-run detection;
- idempotency and duplicate suppression;
- lifecycle observability and audit evidence;
- lifecycle security; and
- lifecycle testing and category profiles.

### 2.2 Out of Scope

This document does not define:

- agent topology or category membership;
- final authority allocation or Risk Agent veto scope;
- the final communication, acknowledgement, handoff, error, or correlation envelope;
- final routing, conflict, or priority precedence;
- runtime code, persistence technology, scheduler, queue, database, or retry library;
- an orchestration framework, model provider, or adapter implementation;
- broker connectivity, order placement, or live execution;
- trading strategies, market thresholds, or live-order timing; or
- deployment configuration.

The lifecycle may name neutral records and references required for governance, but their final wire representation belongs to `AGENT_COMMUNICATION.md` and Phase 5. [SRC-INT-001] [SRC-INT-002] [SRC-INT-003] [SRC-INT-004]

## 3. Lifecycle Definitions

| Term | Definition |
|---|---|
| Lifecycle | The governed sequence of qualified states and legal transitions for one identified entity. |
| Lifecycle state | The authoritative, versioned condition of an entity at a point in time. |
| Document status | The governance status of a specification or other controlled document; it is not runtime state. |
| Operational status | The registered capability's availability to receive work; it is not specification approval or run state. |
| Run | One identified, bounded runtime execution that may contain turns, tasks, attempts, steps, branches, waits, and results. |
| Task | A bounded unit of work assigned within a run, with explicit acceptance and result semantics. |
| Attempt | One numbered execution opportunity for a run, task, step, or tool operation; retry creates a new attempt. |
| Turn | One logical model-facing interaction that may contain model calls, tool calls, and handoffs; it is not synonymous with a run. |
| Step | One ordered, observable unit of work or control evaluation within an attempt. |
| Transition | An atomic, authorized change from one declared state to another declared state. |
| Transition guard | A deterministic condition that must pass before a transition commits. |
| Terminal state | A final state for that entity identity; it cannot transition further. |
| Non-terminal state | A state from which at least one legal transition remains. |
| Transient failure | A failure reasonably expected to clear without changing objective or authority. |
| Permanent failure | A failure that cannot succeed unchanged or is prohibited from retry. |
| Retry | A new numbered attempt after an eligible failed attempt, subject to the same or tighter authority and budget. |
| Resume | Continuation of the same non-terminal run from a validated checkpoint after a governed wait or suspension. |
| Replay | Re-evaluation from recorded history or a prior checkpoint using recorded results where required. |
| Checkpoint | A durable, integrity-protected snapshot and references sufficient to govern continuation or reconciliation. |
| Compensation | A separately authorized action intended to mitigate a completed effect; it is not erasure of the original effect. |
| Cancellation | An attributable request and propagation process that stops future work at safe boundaries and ends as `CANCELLED` when successful. |
| Timeout | Expiry of an elapsed-time budget for a component, step, task, invocation, or run. |
| Deadline | An absolute time after which progression is prohibited unless an authorized, versioned extension decision exists. |
| Approval wait | A durable wait for an authenticated, scoped, attributable, time-limited human decision. |
| Suspension | A protected, checkpointed administrative or safety hold that prohibits ordinary execution. |
| Recovery | Governed restoration of a non-terminal entity after process, dependency, or ownership loss. |
| Partial result | A non-success result that identifies completed, missing, invalid, stale, and unverified portions. |
| Orphaned run | A non-terminal run with no valid owner or ownership lease and no completed transfer. |
| Stale run | A non-terminal run whose heartbeat, data, approval, checkpoint, policy, version, or deadline is no longer valid. |
| Idempotency key | A scoped identifier binding one logical operation and payload so duplicate delivery cannot duplicate its effect. |
| Result status | The validated disposition of an output, distinct from document, availability, run, task, and transport status. |

### 3.1 Status namespaces

| Namespace | Example values | Governs | Must not be inferred from |
|---|---|---|---|
| Document approval status | `DRAFT`, `IN_REVIEW`, `APPROVED` | Specification governance | Deployment or runtime success |
| Agent availability status | `AVAILABLE`, `DEGRADED`, `DRAINING` | Admission capability | Specification approval alone |
| Runtime invocation state | `RUNNING`, `WAITING`, `COMPLETED` | One run identity | Model wording or HTTP status |
| Task state | `ASSIGNED`, `IN_PROGRESS`, `PARTIAL` | One delegated task identity | Parent run state alone |
| Result status | success, partial, rejected, failed, cancelled, timed out, expired | Output usability and truth | Transport success or a generated final phrase |

An HTTP or stream transport may complete successfully while the lifecycle result is `PARTIAL`, `REJECTED`, `FAILED`, `CANCELLED`, `TIMED_OUT`, or `EXPIRED`. This distinction resolves the earlier API use of “qualified success”: transport delivery does not make a partial lifecycle result successful. [SRC-INT-009] [SRC-INT-011] [SRC-INT-015] [PROJECT-DECISION]

## 4. Lifecycle Design Principles

| Principle | Normative lifecycle rule | Traceability |
|---|---|---|
| Explicit state | Every active entity MUST have a named state and state version. | [SRC-INT-008] [SRC-INT-010] |
| One authoritative state owner | Exactly one control owner commits each transition. | [SRC-INT-002] [SRC-INT-003] |
| Deterministic transitions | Guards and transition selection MUST be infrastructure-enforced where possible. | [SRC-INT-005] [SRC-ANT-001] |
| Fail-closed consequential paths | Missing, failed, or inconclusive mandatory guards MUST block consequential progression. | [SRC-INT-003] [SRC-INT-016] |
| Bounded execution | Time, attempts, steps, turns, delegation, and waits MUST be finite. | [SRC-INT-006] [SRC-INT-007] [SRC-AUT-001] |
| Idempotent recovery | Recovery MUST reuse, revalidate, or reconcile work according to effect class. | [SRC-INT-008] [SRC-LG-005] |
| Checkpoint before waiting | A durable checkpoint MUST commit before `WAITING` or `SUSPENDED`. | [SRC-INT-008] [SRC-LG-001] [SRC-LG-002] |
| Cancellation propagation | Acknowledged cancellation MUST propagate to governed children and branches. | [PROJECT-DECISION] |
| No silent retries | Every retry MUST be eligible, counted, bounded, and observable. | [SRC-INT-006] [SRC-INT-003] |
| No fabricated completion | Generated final output is only a completion candidate until all finalization guards pass. | [SRC-INT-003] [SRC-INT-018] [SRC-ANT-002] |
| Minimum durable state | Checkpoints MUST contain enough referenced state for safe continuation without copying unnecessary content. | [SRC-INT-008] [SRC-INT-010] [SRC-ANT-003] |
| Immutable transition history | Prior states, decisions, approvals, and effects MUST remain append-only from the agent perspective. | [SRC-INT-010] [SRC-INT-016] |
| Human approval is explicit | Silence, inactivity, and timeout MUST NOT become approval. | [SRC-INT-003] [SRC-INT-008] |
| Terminal states are final | A terminal entity identity MUST NOT be reopened; retry or fork uses a new identity or attempt as specified. | [PROJECT-DECISION] |
| Framework neutrality | Shared lifecycle semantics MUST NOT require framework-specific classes or serialized state. | [SRC-INT-001] [SRC-INT-003] |
| Observability without private reasoning | Lifecycle evidence MUST record state, actors, reasons, controls, and outcomes, not private model reasoning. | [SRC-INT-003] [SRC-INT-015] [SRC-OAI-005] |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-TRN-001 | MUST | Legal transitions MUST be explicit, guarded, authorized, atomic, and version-checked. | State must not change through inference or race. | Transition-table, concurrency, and authorization tests pass. | [SRC-INT-010] [SRC-INT-016] [PROJECT-DECISION] |
| AGF-LCY-TRM-009 | MUST NOT | A terminal state MUST NOT be reopened or mutated. | Finality protects audit truth and consumers. | Mutation attempts return a typed conflict and durable event. | [SRC-INT-010] [PROJECT-DECISION] |
| AGF-LCY-PRO-024 | MUST NOT | A prompt-defined, implicit, unlimited, or unobservable lifecycle MUST NOT be used. | Such execution cannot be bounded or recovered reliably. | Design scan and adversarial runtime tests find no uncontrolled path. | [SRC-INT-005] [SRC-INT-007] [SRC-AUT-001] |

## 5. Lifecycle Layers

| Lifecycle layer | Entity governed | Owner | Main purpose |
|---|---|---|---|
| Agent specification lifecycle | One governed specification lineage with immutable version artefacts and at most one active revision candidate | Agent Architecture governance | Control proposal, review, approval, deprecation, and retirement. |
| Agent operational-availability lifecycle | One registered agent capability/version | Runtime operations with specification governance | Control whether a capability may admit new work. |
| Runtime run lifecycle | One `run_id` | Run lifecycle controller/orchestrator | Control admission, execution, waiting, finalization, and termination. |
| Delegated-task lifecycle | One `task_id` under a run | Parent orchestrator until acceptance; accepted task owner thereafter | Control assignment, acceptance, execution, and result propagation. |
| Approval lifecycle | One bounded approval request/action binding | Approval service and authorized approver | Control explicit human decisions and their validity. |
| Checkpoint/recovery lifecycle | One checkpoint lineage for a non-terminal run | Durable state/recovery owner | Control safe persistence, validation, continuation, and reconciliation. |

These six layers are related through references and guards, but state names MUST always be qualified by layer. For example, specification `APPROVED`, approval-request `APPROVED`, run `COMPLETED`, task `SUCCEEDED`, and availability `AVAILABLE` are different facts. [SRC-INT-002] [SRC-INT-003] [PROJECT-DECISION]

## 6. Agent Specification Lifecycle

The state belongs to the governed specification lineage/current candidate, not to mutable content inside an already approved version. Approved version artefacts are immutable: opening `IN_REVIEW` creates a new candidate version while the prior approved/deprecated artefact retains its recorded status and only the documented compatibility/admission policy determines continued use. [SRC-INT-003] [SRC-INT-012] [PROJECT-DECISION]

| State | Entry condition | Permitted activity | Prohibited activity | Exit condition / legal targets | Owner | Required evidence |
|---|---|---|---|---|---|---|
| `PROPOSED` | A distinct agent need and accountable sponsor are recorded. | Scope and agent-creation assessment. | Runtime registration or approval claim. | Proposal accepted for drafting → `DRAFT`. | Agent Architecture | Proposal, ownership, duplication review. |
| `DRAFT` | Proposal is accepted and document identity assigned. | Authoring, source review, internal validation. | Production invocation or approved-baseline label. | Minimum draft evidence complete → `IN_REVIEW`. | Specification author | Draft, source register, open decisions. |
| `IN_REVIEW` | Review package and applicable standards mapping are complete. | Architecture, standards, security, lifecycle, and evidence review. | Runtime admission before approval. | Pass → `APPROVED`; deficiencies → `CHANGES_REQUIRED`. | Review owner | Review record and test/evidence references. |
| `CHANGES_REQUIRED` | Review identifies one or more blocking deficiencies. | Correct deficiencies and update evidence. | Direct transition to `APPROVED`. | Corrections complete → `IN_REVIEW`. | Specification author | Change responses and updated evidence. |
| `APPROVED` | Every applicable mandatory standard passes and approval is attributable. | Registration and governed use of the immutable approved version; creation of a separately versioned revision candidate. | Silent mutation or misleading Draft/v1.0.0 labelling. | New candidate revision opens lineage `IN_REVIEW`; replacement/phase-out → `DEPRECATED`. | Agent Architecture approval owner | Signed/attributable approval, compliance report, passing tests, version identity. |
| `DEPRECATED` | Replacement or phase-out decision is approved. | Compatibility-only use of the immutable version; creation of a separately versioned reactivation/revision candidate. | Unbounded new adoption, silent mutation, or undisclosed use. | New candidate revision opens lineage `IN_REVIEW`; removal criteria met → `RETIRED`. | Specification governance | Replacement, notice, compatibility, migration, retirement criteria. |
| `RETIRED` | Retirement criteria are met and runtime registrations are drained/disabled. | Historical audit and reference resolution only. | New runtime invocation or re-enable under the retired lineage decision. | None; terminal for the specification lineage. | Specification governance | Retirement decision and registration closure evidence. |

```mermaid
stateDiagram-v2
    PROPOSED --> DRAFT
    DRAFT --> IN_REVIEW
    IN_REVIEW --> CHANGES_REQUIRED
    CHANGES_REQUIRED --> IN_REVIEW
    IN_REVIEW --> APPROVED
    APPROVED --> IN_REVIEW
    APPROVED --> DEPRECATED
    DEPRECATED --> IN_REVIEW
    DEPRECATED --> RETIRED
    classDef terminal fill:#4b5563,color:#fff,stroke:#111827,stroke-width:2px
    class RETIRED terminal
```

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-GOV-001 | MUST | `DRAFT` MUST remain distinguishable from `APPROVED`. | Review evidence and authority differ. | Metadata and admission tests reject Draft specifications. | [SRC-INT-003] [PROJECT-DECISION] |
| AGF-LCY-GOV-002 | MUST | `APPROVED` requires every applicable `MUST` and `MUST NOT` control to pass and every ordinary `SHOULD`/`SHOULD NOT` exception to be approved. | Approval cannot hide mandatory failure. | Compliance mapping has no failed mandatory row. | [SRC-INT-003] |
| AGF-LCY-GOV-003 | MUST | Corrected `CHANGES_REQUIRED` work MUST return to `IN_REVIEW`; it MUST NOT bypass review. | Corrections require independent confirmation. | Direct `CHANGES_REQUIRED → APPROVED` is rejected. | [PROJECT-DECISION] |
| AGF-LCY-GOV-004 | MUST | `DEPRECATED` use MUST be limited by a documented compatibility policy. | Deprecation is not ordinary availability. | Admission resolves an active compatibility decision. | [SRC-INT-003] |
| AGF-LCY-GOV-005 | MUST NOT | `RETIRED` specifications MUST NOT receive new runtime invocations. | Retirement is final for the identity/version. | Admission test rejects retired versions. | [SRC-INT-002] [SRC-INT-017] |
| AGF-LCY-GOV-006 | MUST NOT | A specification with document status `Draft` MUST NOT be labelled as an approved `v1.0.0` baseline. | Version/status contradiction misstates governance. | Metadata lint fails the combination. | [SRC-INT-003] [PROJECT-DECISION] |
| AGF-LCY-GOV-007 | MUST | Approval-policy evaluation MUST create each approval entity directly in exactly one initial classification, `NOT_REQUIRED` or `REQUESTED`, based on the recorded applicability decision. | An initial classification is entity creation, not an implicit transition, and must not be ambiguous. | Creation tests confirm exactly one initial classification, a recorded policy decision, and no pseudo-transition from an undefined state. | [SRC-INT-003] [SRC-INT-008] [PROJECT-DECISION] |

## 7. Agent Operational-Availability Lifecycle

Specification approval answers whether a design is governed. Registration answers whether the runtime knows the capability. Deployment answers whether an implementation is installed. Availability answers whether that registered implementation may admit work now. Run state answers what one admitted invocation is doing. None implies another without its own evidence. [SRC-INT-002] [SRC-INT-017] [PROJECT-DECISION]

| State | Meaning and entry guard | New work | Legal targets | Required evidence / owner |
|---|---|---|---|---|
| `UNREGISTERED` | No active registry record exists. | No | `REGISTERED` | Approved registration request; registry owner. |
| `REGISTERED` | Identity/version, approved specification reference, deployment evidence, and controls are registered. | No | `DISABLED`, `AVAILABLE`, `UNAVAILABLE` | Registry record and compatibility evidence; registry owner. |
| `DISABLED` | Administratively disabled with no work admitted. | No | `REGISTERED`, `RETIRED` | Disable reason and authorization; operations owner. |
| `AVAILABLE` | Admission, health, policy, and required capability checks pass. | Yes | `DEGRADED`, `SUSPENDED`, `DRAINING`, `UNAVAILABLE` | Health/capability evidence; operations owner. |
| `DEGRADED` | A declared subset remains safe while named capabilities are unavailable. | Only work not requiring unavailable capability | `AVAILABLE`, `SUSPENDED`, `DRAINING`, `UNAVAILABLE` | Capability-impact declaration; operations owner. |
| `SUSPENDED` | A security, policy, incident, or authorized hold blocks admission and ordinary progression. | No | `AVAILABLE`, `DEGRADED`, `UNAVAILABLE` | Hold, checkpoint/impact, explicit resume/containment authorization; hold owner. |
| `DRAINING` | New work is blocked while governed existing work reaches a safe outcome. | No | `UNAVAILABLE`, `DISABLED` | Drain decision and in-flight inventory; deployment/operations owner. |
| `UNAVAILABLE` | Capability cannot safely serve work because health, dependency, compatibility, or deployment checks fail. | No | `REGISTERED`, `RETIRED` | Failure reason and remediation evidence; operations owner. |
| `RETIRED` | Registration is permanently closed under an approved retirement decision. | No | None | Retirement decision and zero admitted work; governance owner. |

```mermaid
stateDiagram-v2
    UNREGISTERED --> REGISTERED
    REGISTERED --> DISABLED
    REGISTERED --> AVAILABLE
    REGISTERED --> UNAVAILABLE
    DISABLED --> REGISTERED
    DISABLED --> RETIRED
    AVAILABLE --> DEGRADED
    DEGRADED --> AVAILABLE
    AVAILABLE --> UNAVAILABLE
    DEGRADED --> UNAVAILABLE
    AVAILABLE --> SUSPENDED
    DEGRADED --> SUSPENDED
    SUSPENDED --> AVAILABLE
    SUSPENDED --> DEGRADED
    SUSPENDED --> UNAVAILABLE
    AVAILABLE --> DRAINING
    DEGRADED --> DRAINING
    DRAINING --> UNAVAILABLE
    DRAINING --> DISABLED
    UNAVAILABLE --> REGISTERED
    UNAVAILABLE --> RETIRED
    classDef terminal fill:#4b5563,color:#fff,stroke:#111827,stroke-width:2px
    class RETIRED terminal
```

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-RUN-002 | MUST | Only `APPROVED` specifications may normally become `AVAILABLE`; any compatibility exception MUST be separately governed and time-limited. | Availability must rest on approved design. | Admission/registration tests resolve the approved specification. | [SRC-INT-003] [PROJECT-DECISION] |
| AGF-LCY-RUN-003 | MUST | `DEGRADED` MUST declare unavailable capabilities and MUST reject work that requires them. | Degradation cannot be silent. | Capability-specific admission tests pass. | [SRC-INT-002] [SRC-INT-006] |
| AGF-LCY-RUN-004 | MUST NOT | `DRAINING` MUST NOT accept new work; governed in-flight work MAY finish, cancel, or checkpoint under policy. | Safe deployment requires bounded drain. | New-admission test fails while in-flight disposition remains observable. | [SRC-INT-017] |
| AGF-LCY-RUN-005 | MUST | `SUSPENDED` MUST accept no new work and MUST require explicit authorized resumption. | Holds cannot clear themselves. | Auto-resume test fails and approval evidence is required. | [SRC-INT-016] [PROJECT-DECISION] |
| AGF-LCY-RUN-006 | MUST NOT | Availability `RETIRED` MUST NOT be re-enabled without a new approved lifecycle decision and new registration path. | Retirement is final for the registration identity. | Re-enable attempt returns a typed conflict. | [PROJECT-DECISION] |

## 8. Runtime Run Lifecycle

The run lifecycle below supersedes legacy Phase 3 state vocabulary for new shared contracts. Legacy `queued` is an infrastructure disposition before `READY`/`RUNNING`; `compensating` is a controlled recovery activity, not a run state; and downstream Data/API mapping is owned by the Communication and API Architecture maintainers under `OPN-LCY-011`. [SRC-INT-008] [SRC-INT-010] [SRC-INT-011] [DEFERRED]

| State | Class | Definition | Entry guard | Permitted actions | Prohibited actions | Exit transitions | Checkpoint / observability |
|---|---|---|---|---|---|---|---|
| `CREATED` | Initial | Run identity and immutable creation intent exist. | Authenticated creation request and duplicate check pass. | Record request references, select validation owner, or honor cancellation/deadline. | Work execution or tool use. | `VALIDATING`, `CANCELLED`, `EXPIRED` | Creation record and event. |
| `VALIDATING` | Active | Admission, contract, authority, policy, security, dependency, profile, budget, and deadline guards are evaluated. | Current state/version match `CREATED`. | Validate, collect evidence, or honor cancellation/deadline. | Objective execution. | `READY`, `REJECTED`, `FAILED`, `CANCELLED`, `EXPIRED` | Validation events; checkpoint optional. |
| `READY` | Active | All admission guards pass and execution may be scheduled. | Section 13 admission set is complete. | Schedule/lease execution or accept cancellation. | Model/tool execution before ownership. | `RUNNING`, `CANCELLED`, `EXPIRED` | Admission decision and owner/lease event. |
| `RUNNING` | Active | An authorized owner is actively executing bounded work. | Valid lease, unexpired budgets/deadline, no acknowledged cancellation. | Execute permitted steps/tasks, checkpoint, propose effects. | Unguarded side effects, hidden retry, unlimited delegation. | `WAITING`, `SUSPENDED`, `COMPLETING`, `FAILED`, `CANCELLED`, `TIMED_OUT`, `EXPIRED` | Step/attempt events; checkpoint per policy. |
| `WAITING` | Waiting | The run is durably waiting for one enumerated external condition. | `CP-PRE-WAIT` committed with owner, event, and expiry. | Inspect, cancel, expire, receive expected event. | Consume a worker or perform ordinary work. | `RESUMING`, `CANCELLED`, `TIMED_OUT`, `EXPIRED` | Mandatory checkpoint and wait event. |
| `SUSPENDED` | Waiting | An authorized hold protects the run from ordinary progression. | Suspension record and checkpoint commit atomically. | Inspect, cancel, decide resumption. | Automatic or side-effecting progression. | `RESUMING`, `CANCELLED`, `EXPIRED` | Mandatory checkpoint and hold event. |
| `RESUMING` | Recovery | Checkpoint, versions, freshness, authority, approval, deadline, ownership, and budgets are revalidated. | Valid resume request for `WAITING` or `SUSPENDED`. | Validate, reconcile, migrate if approved, acquire owner, or honor cancellation/time controls. | Repeat completed non-idempotent effects. | `RUNNING`, `FAILED`, `CANCELLED`, `TIMED_OUT`, `EXPIRED` | Resume-decision event and pre-resume checkpoint. |
| `COMPLETING` | Active | Candidate output is being finalized against mandatory completion guards. | Objective candidate exists and no new ordinary work is admitted. | Validate result, joins, risk status, provenance, audit, persistence, or honor cancellation/time controls. | Claim completion before guards pass. | `COMPLETED`, `FAILED`, `CANCELLED`, `TIMED_OUT`, `EXPIRED` | Finalization evidence and checkpoint. |
| `COMPLETED` | Terminal | All completion guards passed and validated successful result is persisted. | Atomic finalization and terminal checkpoint succeed. | Read/audit only. | Retry, resume, mutation, or new work. | None | `CP-TERMINAL` and terminal event. |
| `REJECTED` | Terminal | Request was inadmissible or prohibited before ordinary execution. | Typed input, authority, policy, or admission rejection exists. | Read/audit; create corrected new run. | Retry unchanged under same identity. | None | `CP-TERMINAL` and rejection evidence. |
| `FAILED` | Terminal | A pre-admission lifecycle controller could not decide safely, or an admitted run encountered an unrecoverable/exhausted failure. | Typed pre-admission internal failure or admitted-run failure classification and final disposition exist. | Read/audit; create a separately authorized linked run where eligible. | Retry/reopen under the same run identity or relabel as completed. | None | `CP-TERMINAL`, failure and partial-result evidence. |
| `CANCELLED` | Terminal | Attributable cancellation completed and future work is stopped. | Cancellation propagation/cleanup reached `CANCELLED`. | Read/audit and reconciliation of identified unknown effects. | New tasks/tools or completion claim. | None | `CP-TERMINAL` and cancellation evidence. |
| `TIMED_OUT` | Terminal | An elapsed component/task/run time budget caused terminal stop. | Applicable timeout fired before lower-precedence progression. | Read/audit; separately authorized new run where eligible. | Approval inference or success claim. | None | `CP-TERMINAL`, timeout type and elapsed evidence. |
| `EXPIRED` | Terminal | Absolute deadline, wait expiry, suspension expiry, or validity window ended. | Expiry is authoritative and no valid extension decision exists. | Read/audit; create a newly validated run if allowed. | Resume, reuse stale approval, or reopen. | None | `CP-TERMINAL`, expiry and freshness evidence. |

```mermaid
stateDiagram-v2
    CREATED --> VALIDATING
    CREATED --> CANCELLED
    CREATED --> EXPIRED
    VALIDATING --> READY
    VALIDATING --> REJECTED
    VALIDATING --> FAILED
    VALIDATING --> CANCELLED
    VALIDATING --> EXPIRED
    READY --> RUNNING
    READY --> CANCELLED
    READY --> EXPIRED
    RUNNING --> WAITING
    RUNNING --> SUSPENDED
    RUNNING --> COMPLETING
    RUNNING --> FAILED
    RUNNING --> CANCELLED
    RUNNING --> TIMED_OUT
    RUNNING --> EXPIRED
    WAITING --> RESUMING
    WAITING --> CANCELLED
    WAITING --> TIMED_OUT
    WAITING --> EXPIRED
    SUSPENDED --> RESUMING
    SUSPENDED --> CANCELLED
    SUSPENDED --> EXPIRED
    RESUMING --> RUNNING
    RESUMING --> FAILED
    RESUMING --> CANCELLED
    RESUMING --> TIMED_OUT
    RESUMING --> EXPIRED
    COMPLETING --> COMPLETED
    COMPLETING --> FAILED
    COMPLETING --> CANCELLED
    COMPLETING --> TIMED_OUT
    COMPLETING --> EXPIRED
    classDef terminal fill:#4b5563,color:#fff,stroke:#111827,stroke-width:2px
    class COMPLETED,REJECTED,FAILED,CANCELLED,TIMED_OUT,EXPIRED terminal
```

Invalid transitions MUST be rejected as typed state conflicts and recorded with attempted source, target, actor, state version, and reason. [SRC-INT-010] [SRC-INT-016] [PROJECT-DECISION]

## 9. Delegated-Task Lifecycle

| State | Owner | Acceptance semantics | Completion semantics | Retry eligibility | Result expectation | Propagation to parent |
|---|---|---|---|---|---|---|
| `CREATED` | Parent orchestrator | Not offered or accepted. | May be cancelled or time out before assignment. | Not applicable. | Task intent/contract only. | Parent remains accountable for assignment, skip, cancellation, or timeout. |
| `ASSIGNED` | Parent orchestrator | Offered to a named eligible assignee; responsibility has not transferred. | None. | Reassignment only before acceptance under policy. | Assignment evidence. | Parent tracks pending acceptance. |
| `ACCEPTED` | Accepted task owner | Explicit acceptance binds owner, task contract, budgets, deadline, and context reference. | Not complete. | No retry; execution starts or cancellation/timeout occurs. | Acceptance evidence. | Parent may rely on bounded responsibility transfer. |
| `IN_PROGRESS` | Accepted task owner | Already accepted. | Candidate work is being produced and validated. | Eligible failures create a new attempt, not a state rewind. | Progress/evidence references. | Parent remains non-terminal for required task. |
| `WAITING_DEPENDENCY` | Accepted task owner | Acceptance remains active. | Incomplete pending a named dependency. | Dependency retry only if eligible and bounded. | Checkpoint, dependency, expiry. | Parent may wait, degrade, or cancel per task criticality. |
| `PARTIAL` | Task lifecycle owner | Acceptance history remains. | Terminal non-success with completed, missing, invalid, stale, and unverified portions. | No retry under the same task identity; a separately authorized linked task may be created. | Qualified partial result. | Required task blocks success unless approved degradation exists. |
| `SUCCEEDED` | Task lifecycle owner | Acceptance history remains. | All task contract, validation, evidence, and result requirements passed. | None under same task identity. | Validated success result. | Satisfies the child obligation, subject to parent joins. |
| `REJECTED` | Assignee/task lifecycle owner | Assignment was not accepted because contract, mandate, authority, or capacity was invalid. | Terminal without task execution. | Corrected reassignment/new task only. | Typed rejection. | Parent reroutes, skips if allowed, or fails. |
| `FAILED` | Task lifecycle owner | Acceptance history remains if accepted. | Terminal unrecoverable or exhausted task failure. | No retry under the same task identity; a separately authorized linked task may be created if eligible. | Failure plus available partial evidence. | Required failure blocks parent absent approved degradation. |
| `CANCELLED` | Task lifecycle owner | Acceptance/assignment history remains. | Terminal after attributable task cancellation. | No retry under same task identity. | Cancelled/incomplete status. | Parent records cancellation and applies policy. |
| `TIMED_OUT` | Task lifecycle owner | Prior ownership remains attributable. | Terminal after task deadline or timeout. | No retry under the same task identity; a separately authorized linked task may be created if timeout policy permits. | Typed timeout and partial evidence. | Required timeout blocks or degrades parent per policy. |
| `SKIPPED` | Parent orchestrator | Never accepted. | Terminal because a named governing condition made the task unnecessary/ineligible. | New task only if the governing condition changes. | Skip reason/evidence. | Allowed only where join/dependency policy permits. |

```mermaid
stateDiagram-v2
    CREATED --> ASSIGNED
    CREATED --> SKIPPED
    CREATED --> CANCELLED
    CREATED --> TIMED_OUT
    ASSIGNED --> ACCEPTED
    ASSIGNED --> REJECTED
    ASSIGNED --> CANCELLED
    ASSIGNED --> TIMED_OUT
    ACCEPTED --> IN_PROGRESS
    ACCEPTED --> CANCELLED
    ACCEPTED --> TIMED_OUT
    IN_PROGRESS --> WAITING_DEPENDENCY
    IN_PROGRESS --> PARTIAL
    IN_PROGRESS --> SUCCEEDED
    IN_PROGRESS --> FAILED
    IN_PROGRESS --> CANCELLED
    IN_PROGRESS --> TIMED_OUT
    WAITING_DEPENDENCY --> IN_PROGRESS
    WAITING_DEPENDENCY --> PARTIAL
    WAITING_DEPENDENCY --> FAILED
    WAITING_DEPENDENCY --> CANCELLED
    WAITING_DEPENDENCY --> TIMED_OUT
    classDef terminal fill:#4b5563,color:#fff,stroke:#111827,stroke-width:2px
    class PARTIAL,SUCCEEDED,REJECTED,FAILED,CANCELLED,TIMED_OUT,SKIPPED terminal
```

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-TSK-001 | MUST | `ASSIGNED` MUST remain distinct from `ACCEPTED`. | Offering work is not transfer of responsibility. | Handoff tests require an acceptance transition. | [SRC-INT-002] [PROJECT-DECISION] |
| AGF-LCY-TSK-002 | MUST | Acceptance MAY transfer bounded task responsibility only under the governing architecture and future communication contract. | Delegation cannot erase parent accountability or invent payload semantics. | Acceptance resolves owner, contract, context, budgets, and deadline references. | [SRC-INT-002] [SRC-INT-004] |
| AGF-LCY-TSK-003 | MUST NOT | `PARTIAL` MUST NOT be represented as success and MUST identify missing or unverified work. | Partial output is not completed work. | Result validation rejects success labels and checks portion classifications. | [SRC-INT-003] [SRC-INT-009] [PROJECT-DECISION] |
| AGF-LCY-TSK-004 | MUST | `SKIPPED` MUST record the governing condition and join/dependency policy that permitted it. | Skipping must not hide omitted work. | Skip event resolves condition and policy version. | [PROJECT-DECISION] |
| AGF-LCY-TSK-005 | MUST NOT | A task MUST NOT become `SUCCEEDED` while validation or mandatory evidence is incomplete. | Completion wording is not completion evidence. | Missing-evidence transition test fails. | [SRC-INT-018] [SRC-INT-020] [SRC-ANT-002] |

## 10. Lifecycle State Record

Every lifecycle state record is a neutral logical record, not a final API, message, serialization, or storage schema.

| Field | Requirement |
|---|---|
| Lifecycle record ID | Unique immutable record identity. |
| Entity type | Qualified layer/entity namespace. |
| Entity ID | Identity whose state is recorded. |
| Run ID | Governing run identity. |
| Parent run ID | Present when the run was forked or delegated from another run. |
| Task ID | Present for task-scoped state. |
| Attempt number | Positive, monotonic number within the governed operation. |
| Previous state | State before the transition; absent only for creation record. |
| Current state | State after the transition. |
| State version | Monotonic authoritative version before/after commit sufficient to reject stale writers. |
| Current state owner / lease generation | Authoritative control owner and lease/fencing generation after commit, when ownership applies. |
| Transition ID | Legal transition definition applied. |
| Transition reason | Typed reason plus bounded human-readable summary. |
| Transition source | Trigger class such as actor request, timer, guard, dependency, or recovery. |
| Actor/principal | Authenticated human, service, or lifecycle controller identity. |
| Agent ID and version | Runtime agent identity/version when applicable. |
| Timestamp | Authoritative transition commit time. |
| Deadline | Applicable absolute deadline reference/value. |
| Checkpoint reference | Durable state reference when applicable. |
| Approval reference | Approval identity when applicable. |
| Failure reference | Typed failure evidence when applicable. |
| Result status | Output disposition distinct from entity state and transport status. |
| Correlation reference | Trace/request/workflow correlation by reference. |
| Lifecycle-version reference | Version of this lifecycle contract/profile and transition set. |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-ID-003 | MUST | Each committed lifecycle record MUST contain all applicable fields above and MUST be append-only from the agent perspective. | Complete transition evidence enables audit and recovery. | Record-completeness and mutation-denial tests pass. | [SRC-INT-010] [SRC-INT-015] [SRC-INT-016] |
| AGF-LCY-ID-004 | MUST | Current state MAY be exposed through a mutable projection, but the projection MUST be derived from immutable transition history and protected by state version. | This reconciles efficient reads with immutable audit truth. | Projection rebuild equals authoritative history and stale writes fail. | [SRC-INT-010] [PROJECT-DECISION] |
| AGF-LCY-ID-005 | MUST NOT | This logical record definition MUST NOT be treated as the final communication envelope. | Envelope ownership belongs to a successor document. | Boundary review finds no transport-specific requirement. | [SRC-INT-004] [DEFERRED] |

## 11. Transition Model

The legal transition register contains **117 unique transitions** across specification, availability, run, task, approval, cancellation, and branch lifecycles. Diagram edges are a strict subset presentation of these same rows. A transition not present here is illegal. Sources establish the control patterns; exact shared state names and edges are project lifecycle decisions. [SRC-INT-003] [SRC-INT-008] [SRC-INT-010] [SRC-LG-002] [PROJECT-DECISION]

### 11.1 Specification transitions

| Transition ID | Source state | Target state | Guard | Owner | Side effects | Failure result |
|---|---|---|---|---|---|---|
| LCY-SPC-001 | `PROPOSED` | `DRAFT` | Distinct need, sponsor, owner, and no unresolved duplicate. | Agent Architecture governance | Assign document identity and author. | Remain `PROPOSED`; record rejection/gap. |
| LCY-SPC-002 | `DRAFT` | `IN_REVIEW` | Required draft sections, sources, decisions, and evidence package complete. | Specification author | Freeze review candidate/version. | Remain `DRAFT`; list missing evidence. |
| LCY-SPC-003 | `IN_REVIEW` | `CHANGES_REQUIRED` | At least one attributable blocking finding exists. | Review owner | Persist findings and correction owner. | Remain `IN_REVIEW`; escalate review-system failure. |
| LCY-SPC-004 | `CHANGES_REQUIRED` | `IN_REVIEW` | Every blocking finding has a response and updated evidence. | Specification author | Submit corrected candidate. | Remain `CHANGES_REQUIRED`. |
| LCY-SPC-005 | `IN_REVIEW` | `APPROVED` | All applicable mandatory controls pass; exceptions and approval are valid. | Agent Architecture approval owner | Persist approval and approved version. | `CHANGES_REQUIRED` if content fails; otherwise remain `IN_REVIEW`. |
| LCY-SPC-006 | `APPROVED` | `IN_REVIEW` | Material change or mandatory re-review creates a separately versioned candidate in the lineage. | Specification governance | Preserve the immutable approved artefact/status; open the new versioned review candidate. | Remain `APPROVED`; candidate not admitted. |
| LCY-SPC-007 | `APPROVED` | `DEPRECATED` | Replacement/phase-out decision, notice, and compatibility policy approved. | Specification governance | Mark new-use restrictions and migration path. | Remain `APPROVED`. |
| LCY-SPC-008 | `DEPRECATED` | `IN_REVIEW` | Authorized reactivation/new revision creates a separately versioned candidate with full review scope. | Specification governance | Preserve the immutable deprecated artefact/status; open the new versioned review candidate. | Remain `DEPRECATED`. |
| LCY-SPC-009 | `DEPRECATED` | `RETIRED` | Retirement criteria met; no active admission dependency remains. | Specification governance | Close runtime eligibility; retain audit. | Remain `DEPRECATED`; record blockers. |

### 11.2 Operational-availability transitions

| Transition ID | Source state | Target state | Guard | Owner | Side effects | Failure result |
|---|---|---|---|---|---|---|
| LCY-AVL-001 | `UNREGISTERED` | `REGISTERED` | Unique registry identity, approved specification, deployment and compatibility evidence pass. | Registry owner | Create versioned registry record. | Remain `UNREGISTERED`. |
| LCY-AVL-002 | `REGISTERED` | `DISABLED` | Authorized administrative disable decision exists. | Operations owner | Block admission and record reason. | Remain `REGISTERED`. |
| LCY-AVL-003 | `REGISTERED` | `AVAILABLE` | Approval, health, capability, policy, security, and admission checks pass. | Operations owner | Enable admission for eligible work. | `UNAVAILABLE` if unsafe; otherwise remain `REGISTERED`. |
| LCY-AVL-004 | `REGISTERED` | `UNAVAILABLE` | Deployment, dependency, health, or compatibility check fails. | Operations owner | Block admission and open remediation. | Remain `REGISTERED` if transition persistence fails. |
| LCY-AVL-005 | `DISABLED` | `REGISTERED` | Authorized enable request and disable cause resolved. | Operations owner | Re-enter pre-availability validation. | Remain `DISABLED`. |
| LCY-AVL-006 | `DISABLED` | `RETIRED` | Approved retirement and no admitted/in-flight work. | Governance owner | Close registration permanently. | Remain `DISABLED`. |
| LCY-AVL-007 | `AVAILABLE` | `DEGRADED` | Health/capability evidence identifies a safe supported subset. | Operations owner | Publish unavailable capabilities and restrict admission. | `SUSPENDED` if safe subset cannot be proven. |
| LCY-AVL-008 | `DEGRADED` | `AVAILABLE` | All required capabilities and health checks recover. | Operations owner | Restore ordinary admission. | Remain `DEGRADED`. |
| LCY-AVL-009 | `AVAILABLE` | `SUSPENDED` | Authorized hold or mandatory security/policy/incident trigger exists. | Hold owner | Stop admission; protect affected work. | `UNAVAILABLE` if hold persistence fails safely. |
| LCY-AVL-010 | `DEGRADED` | `SUSPENDED` | Authorized hold or degradation is no longer safely bounded. | Hold owner | Stop admission; protect affected work. | `UNAVAILABLE` if hold persistence fails safely. |
| LCY-AVL-011 | `SUSPENDED` | `AVAILABLE` | Explicit authorized release; all capability and admission checks pass. | Hold owner | Resume ordinary admission. | Remain `SUSPENDED`. |
| LCY-AVL-012 | `SUSPENDED` | `DEGRADED` | Explicit authorized release; only declared safe subset passes. | Hold owner | Admit only compatible work. | Remain `SUSPENDED`. |
| LCY-AVL-013 | `AVAILABLE` | `DRAINING` | Authorized deploy/retirement/maintenance drain with in-flight inventory. | Deployment/operations owner | Block new work; track in-flight disposition. | `SUSPENDED` if safe drain cannot start. |
| LCY-AVL-014 | `DEGRADED` | `DRAINING` | Authorized drain with in-flight inventory and capability impact. | Deployment/operations owner | Block new work; track in-flight disposition. | `SUSPENDED` if safe drain cannot start. |
| LCY-AVL-015 | `DRAINING` | `UNAVAILABLE` | All in-flight work is terminal/transferred and capability is not serviceable. | Operations owner | Remove serving allocation; retain registration. | Remain `DRAINING`. |
| LCY-AVL-016 | `DRAINING` | `DISABLED` | All in-flight work is terminal/transferred and administrative disable is approved. | Operations owner | Disable registration. | Remain `DRAINING`. |
| LCY-AVL-017 | `UNAVAILABLE` | `REGISTERED` | Failure cause remediated; revalidation is required before availability. | Operations owner | Return to pre-availability checks. | Remain `UNAVAILABLE`. |
| LCY-AVL-018 | `UNAVAILABLE` | `RETIRED` | Retirement approved and no active work remains. | Governance owner | Close registration permanently. | Remain `UNAVAILABLE`. |
| LCY-AVL-019 | `AVAILABLE` | `UNAVAILABLE` | Health, dependency, compatibility, deployment, or mandatory-control evidence proves no safe serving subset. | Operations owner | Immediately block admission and open remediation. | Remain admission-blocked; escalate persistence failure. |
| LCY-AVL-020 | `DEGRADED` | `UNAVAILABLE` | The declared safe subset is lost or can no longer be proven. | Operations owner | Block all admission and update capability impact. | Remain admission-blocked; escalate persistence failure. |
| LCY-AVL-021 | `SUSPENDED` | `UNAVAILABLE` | Authorized hold disposition proves no safe serving subset or requires remediation/retirement routing without resuming admission. | Hold and operations owners | Close or retain hold evidence, keep admission blocked, and open remediation/retirement path. | Remain `SUSPENDED`; escalate disposition failure. |

### 11.3 Runtime-run transitions

| Transition ID | Source state | Target state | Guard | Owner | Side effects | Failure result |
|---|---|---|---|---|---|---|
| LCY-RUN-001 | `CREATED` | `VALIDATING` | Creation record committed; actor and state version match. | Run lifecycle controller | Start validation evidence chain. | Remain `CREATED`; typed internal failure if persistence fails. |
| LCY-RUN-002 | `VALIDATING` | `READY` | Every Section 13 admission guard passes. | Admission controller | Persist admission, profile, budgets, owner eligibility. | `REJECTED` for inadmissible request; `FAILED` for internal validation failure. |
| LCY-RUN-003 | `VALIDATING` | `REJECTED` | Request itself is invalid, unauthorized, prohibited, or unsupported. | Admission controller | Persist typed rejection and terminal checkpoint. | `FAILED` only if rejection cannot be safely persisted. |
| LCY-RUN-004 | `VALIDATING` | `FAILED` | Validation infrastructure/contract fails after admission cannot be decided safely. | Admission controller | Persist failure and terminal checkpoint. | Hold/contain and escalate if persistence fails. |
| LCY-RUN-005 | `READY` | `RUNNING` | Valid execution owner/lease acquired; cancellation/deadline/budget rechecked. | Run orchestrator | Start attempt and active-time accounting. | Remain `READY` or `EXPIRED`/`CANCELLED` by precedence. |
| LCY-RUN-006 | `READY` | `CANCELLED` | Attributable cancellation completes before work starts. | Cancellation controller | Finalize cancellation and terminal checkpoint. | Record `CANCELLATION_FAILED`; remain safely blocked. |
| LCY-RUN-007 | `READY` | `EXPIRED` | Absolute deadline or admission validity expires before start. | Deadline controller | Finalize expiry and terminal checkpoint. | Remain non-executing; escalate persistence failure. |
| LCY-RUN-008 | `RUNNING` | `WAITING` | Enumerated wait reason, owner, event, expiry, and `CP-PRE-WAIT` are committed. | Run orchestrator | Release worker/lease as policy permits; arm event/timer. | `FAILED` or remain `RUNNING` without releasing ownership. |
| LCY-RUN-009 | `RUNNING` | `SUSPENDED` | Authorized suspension and protected checkpoint commit atomically. | Suspension controller | Stop ordinary progression and protect state. | `FAILED`/security containment if safe hold cannot be persisted. |
| LCY-RUN-010 | `RUNNING` | `COMPLETING` | Objective candidate exists; required work is at a finalizable boundary. | Run orchestrator | Freeze new ordinary work; begin completion guards. | `FAILED` if candidate/required state is invalid. |
| LCY-RUN-011 | `RUNNING` | `FAILED` | Unrecoverable or retry-exhausted failure is classified. | Run lifecycle controller | Stop new work; persist failure/partial evidence. | Security containment and escalation if finalization fails. |
| LCY-RUN-012 | `RUNNING` | `CANCELLED` | Cancellation phases completed at a safe boundary. | Cancellation controller | Stop future work; persist cleanup/unknown-effect evidence. | `CANCELLATION_FAILED`; run remains blocked from new work. |
| LCY-RUN-013 | `RUNNING` | `TIMED_OUT` | Applicable run/component timeout wins precedence and no recovery wait is permitted. | Timeout controller | Stop future work; persist elapsed/partial evidence. | `FAILED` if timeout finalization cannot commit. |
| LCY-RUN-014 | `WAITING` | `RESUMING` | Expected event received; wait unexpired; actor/event authentic; checkpoint exists. | Recovery controller | Close wait; acquire resume validation ownership. | Remain `WAITING`, or `EXPIRED`/`CANCELLED` by precedence. |
| LCY-RUN-015 | `WAITING` | `CANCELLED` | Cancellation phases complete while waiting. | Cancellation controller | Cancel timer/event subscription; terminal checkpoint. | `CANCELLATION_FAILED`; no ordinary resume. |
| LCY-RUN-016 | `WAITING` | `TIMED_OUT` | Waiting component/run timeout fires before absolute expiry. | Timeout controller | Close wait; terminal timeout evidence. | Remain `WAITING` with progression blocked and escalate if terminal record cannot persist. |
| LCY-RUN-017 | `WAITING` | `EXPIRED` | Wait/approval/deadline validity expires without permitted continuation. | Deadline/expiry controller | Close wait; invalidate pending authority; terminal checkpoint. | Remain blocked and escalate persistence failure. |
| LCY-RUN-018 | `SUSPENDED` | `RESUMING` | Explicit authorized release and resume request exist; hold conditions resolved. | Suspension/recovery controller | Close hold; begin full resume validation. | Remain `SUSPENDED`. |
| LCY-RUN-019 | `SUSPENDED` | `CANCELLED` | Cancellation phases complete under the hold. | Cancellation controller | Preserve hold history; terminal checkpoint. | `CANCELLATION_FAILED`; remain held. |
| LCY-RUN-020 | `SUSPENDED` | `EXPIRED` | Suspension expiry/deadline is reached without valid extension/release. | Expiry controller | Preserve hold history; terminal checkpoint. | Remain held and escalate persistence failure. |
| LCY-RUN-021 | `RESUMING` | `RUNNING` | All Section 22 resume guards pass and reconciliation is complete. | Recovery controller | Acquire active owner; continue pending work only. | `FAILED` or `CANCELLED`; never blind replay. |
| LCY-RUN-022 | `RESUMING` | `FAILED` | Checkpoint is corrupt/incompatible, migration fails, or reconciliation is impossible. | Recovery controller | Persist failure, incompatibility, and partial evidence. | Securely suspend/contain if failure cannot finalize. |
| LCY-RUN-023 | `RESUMING` | `CANCELLED` | Cancellation phases complete before ordinary execution resumes; acknowledgement alone blocks resume but does not finalize run state. | Cancellation controller | Stop resume and finalize cancellation. | `CANCELLATION_FAILED`; no execution. |
| LCY-RUN-024 | `COMPLETING` | `COMPLETED` | Every Section 27 completion guard and terminal persistence step passes atomically. | Result finalization controller | Persist success result, terminal checkpoint, audit and event. | `FAILED`; never emit successful lifecycle result. |
| LCY-RUN-025 | `COMPLETING` | `FAILED` | Any mandatory completion guard fails or finalization exhausts recovery. | Result finalization controller | Persist failure and qualified partial evidence. | Secure containment/escalation if terminal persistence fails. |
| LCY-RUN-026 | `CREATED` | `CANCELLED` | Attributable cancellation completes before validation starts. | Cancellation controller | Finalize cancellation without starting validation/work. | `CANCELLATION_FAILED`; remain blocked. |
| LCY-RUN-027 | `CREATED` | `EXPIRED` | Absolute deadline or creation validity expires before validation starts. | Deadline/expiry controller | Finalize expiry and terminal checkpoint. | Remain non-executing; escalate persistence failure. |
| LCY-RUN-028 | `VALIDATING` | `CANCELLED` | Attributable cancellation completes before admission is decided. | Cancellation controller | Stop validation and finalize cancellation. | `CANCELLATION_FAILED`; no admission progression. |
| LCY-RUN-029 | `VALIDATING` | `EXPIRED` | Absolute deadline or request validity expires during validation. | Deadline/expiry controller | Stop validation and finalize expiry. | Remain blocked; escalate persistence failure. |
| LCY-RUN-030 | `RUNNING` | `EXPIRED` | Absolute deadline wins precedence over active progression. | Deadline controller | Stop work, reconcile in-flight effects, and finalize expiry. | Secure containment/escalation; never continue past deadline. |
| LCY-RUN-031 | `RESUMING` | `TIMED_OUT` | Remaining run/resume active-time budget exhausts during validation or reconciliation. | Timeout controller | Stop recovery and persist timeout/partial evidence. | `FAILED` if terminal persistence cannot commit. |
| LCY-RUN-032 | `RESUMING` | `EXPIRED` | Absolute deadline, approval validity, or governed resume window expires before continuation. | Deadline/expiry controller | Stop recovery, invalidate stale authority, and finalize expiry. | Remain blocked; escalate persistence failure. |
| LCY-RUN-033 | `COMPLETING` | `CANCELLED` | Cancellation wins the finalization race before terminal commitment and its phases complete. | Cancellation controller | Abort completion, preserve candidate evidence, and finalize cancellation. | `CANCELLATION_FAILED`; completion remains blocked. |
| LCY-RUN-034 | `COMPLETING` | `TIMED_OUT` | Run/finalization active-time budget exhausts before terminal commitment. | Timeout controller | Preserve candidate/partial evidence and finalize timeout. | `FAILED` if terminal persistence cannot commit. |
| LCY-RUN-035 | `COMPLETING` | `EXPIRED` | Absolute deadline expires before terminal commitment. | Deadline controller | Preserve candidate evidence and finalize expiry. | Remain blocked; escalate persistence failure. |

### 11.4 Delegated-task transitions

| Transition ID | Source state | Target state | Guard | Owner | Side effects | Failure result |
|---|---|---|---|---|---|---|
| LCY-TSK-001 | `CREATED` | `ASSIGNED` | Assignee is eligible; task contract, context, budget, deadline, depth, and idempotency are valid. | Parent orchestrator | Persist assignment and notify assignee by future contract. | Remain `CREATED`; typed assignment failure. |
| LCY-TSK-002 | `CREATED` | `SKIPPED` | Named route/join/dependency condition proves task unnecessary. | Parent orchestrator | Persist skip reason. | Remain `CREATED`; unresolved condition blocks join. |
| LCY-TSK-003 | `ASSIGNED` | `ACCEPTED` | Assignee explicitly accepts exact task/version within mandate and availability. | Assignee/task lifecycle controller | Transfer bounded responsibility and start task budget. | `REJECTED` or remain `ASSIGNED` until expiry. |
| LCY-TSK-004 | `ASSIGNED` | `REJECTED` | Assignee identifies mandate, contract, authority, context, capacity, or version defect. | Assignee/task lifecycle controller | Persist typed rejection. | Remain `ASSIGNED` if rejection cannot commit. |
| LCY-TSK-005 | `ASSIGNED` | `CANCELLED` | Parent cancellation completes before acceptance. | Cancellation controller | Withdraw assignment and finalize task. | `CANCELLATION_FAILED`; no acceptance allowed. |
| LCY-TSK-006 | `ASSIGNED` | `TIMED_OUT` | Acceptance deadline expires. | Task timeout controller | Close assignment and persist timeout. | Remain blocked; escalate persistence failure. |
| LCY-TSK-007 | `ACCEPTED` | `IN_PROGRESS` | Task owner has valid lease; cancellation/deadline/profile guards pass. | Accepted task owner | Start task attempt and work accounting. | `TIMED_OUT`, `CANCELLED`, or remain `ACCEPTED`. |
| LCY-TSK-008 | `ACCEPTED` | `CANCELLED` | Cancellation completes before task work starts. | Cancellation controller | Finalize task cancellation. | `CANCELLATION_FAILED`; no work starts. |
| LCY-TSK-009 | `ACCEPTED` | `TIMED_OUT` | Task deadline expires before work starts. | Task timeout controller | Finalize timeout. | Escalate persistence failure. |
| LCY-TSK-010 | `IN_PROGRESS` | `WAITING_DEPENDENCY` | Named dependency, expected event, expiry, and task checkpoint are committed. | Accepted task owner | Release active resources as permitted. | Remain `IN_PROGRESS` or `FAILED`. |
| LCY-TSK-011 | `IN_PROGRESS` | `PARTIAL` | Work stops with usable but incomplete evidence and no success claim. | Task lifecycle controller | Persist portion classifications and terminal result. | `FAILED` if partial contract invalid. |
| LCY-TSK-012 | `IN_PROGRESS` | `SUCCEEDED` | Task contract, validation, evidence, and accepted result all pass. | Task lifecycle controller | Persist success and notify parent by reference. | `FAILED` or `PARTIAL`; never false success. |
| LCY-TSK-013 | `IN_PROGRESS` | `FAILED` | Failure is unrecoverable or attempts exhausted. | Task lifecycle controller | Persist failure and available partial evidence. | Secure containment/escalation. |
| LCY-TSK-014 | `IN_PROGRESS` | `CANCELLED` | Cancellation propagation/cleanup completes. | Cancellation controller | Stop future task work and persist result. | `CANCELLATION_FAILED`; no new work. |
| LCY-TSK-015 | `IN_PROGRESS` | `TIMED_OUT` | Task timeout/deadline wins precedence. | Task timeout controller | Stop future work; persist timeout/partial evidence. | `FAILED` if timeout finalization fails. |
| LCY-TSK-016 | `WAITING_DEPENDENCY` | `IN_PROGRESS` | Expected dependency arrives valid/fresh before expiry; owner reacquired. | Accepted task owner | Close dependency wait and continue pending work. | Remain waiting, or time out/cancel. |
| LCY-TSK-017 | `WAITING_DEPENDENCY` | `PARTIAL` | Dependency cannot complete, but qualified completed work may be returned. | Task lifecycle controller | Persist terminal partial result. | `FAILED` if partial contract invalid. |
| LCY-TSK-018 | `WAITING_DEPENDENCY` | `FAILED` | Required dependency permanently fails or retry budget exhausts. | Task lifecycle controller | Persist dependency failure. | Escalate if finalization fails. |
| LCY-TSK-019 | `WAITING_DEPENDENCY` | `CANCELLED` | Cancellation completes while waiting. | Cancellation controller | Cancel subscription/timer and task. | `CANCELLATION_FAILED`. |
| LCY-TSK-020 | `WAITING_DEPENDENCY` | `TIMED_OUT` | Dependency/task timeout expires. | Task timeout controller | Close wait and persist timeout. | Escalate persistence failure. |
| LCY-TSK-021 | `CREATED` | `CANCELLED` | Parent/task cancellation completes before assignment. | Cancellation controller | Finalize task cancellation without assigning work. | `CANCELLATION_FAILED`; no assignment allowed. |
| LCY-TSK-022 | `CREATED` | `TIMED_OUT` | Task assignment/deadline window expires before assignment. | Task timeout controller | Finalize timeout and persist unassigned disposition. | Remain blocked; escalate persistence failure. |

### 11.5 Approval transitions

| Transition ID | Source state | Target state | Guard | Owner | Side effects | Failure result |
|---|---|---|---|---|---|---|
| LCY-APR-001 | `REQUESTED` | `PENDING` | Authenticated request is delivered/registered with exact action binding, approver scope, and expiry. | Approval service | Start durable wait and notification. | `CANCELLED` or remain `REQUESTED`; no approval. |
| LCY-APR-002 | `REQUESTED` | `CANCELLED` | Parent/action is cancelled before pending delivery. | Approval service | Close request and preserve history. | Remain non-authorizing; escalate persistence failure. |
| LCY-APR-003 | `PENDING` | `APPROVED` | Authorized approver explicitly approves exact unchanged action before expiry. | Authorized approver; approval service commits | Persist scoped approval and decision audit. | Remain `PENDING`; no progression. |
| LCY-APR-004 | `PENDING` | `REJECTED` | Authorized approver explicitly rejects before expiry. | Authorized approver; approval service commits | Persist rejection and block action. | Remain `PENDING`; no progression. |
| LCY-APR-005 | `PENDING` | `EXPIRED` | Expiry occurs before valid decision. | Approval expiry controller | Close request and invalidate it. | Remain non-authorizing; escalate persistence failure. |
| LCY-APR-006 | `PENDING` | `CANCELLED` | Parent/action cancellation is attributable and committed. | Approval service | Close pending request. | Remain non-authorizing. |
| LCY-APR-007 | `APPROVED` | `REVOKED` | Authorized revocation occurs before action commitment. | Authorized approver/security owner | Block future progression and record revocation. | Fail closed; approval remains unusable. |
| LCY-APR-008 | `APPROVED` | `EXPIRED` | Approval validity period ends before action commitment. | Approval expiry controller | Invalidate future use. | Fail closed; approval remains unusable. |
| LCY-APR-009 | `REQUESTED` | `EXPIRED` | Request delivery/registration or action validity expires before the request becomes pending. | Approval expiry controller | Close the undelivered request and invalidate future use. | Remain non-authorizing; escalate persistence failure. |

Approval-policy evaluation creates each approval entity directly in exactly one initial classification: `NOT_REQUIRED` when the recorded policy decision finds approval inapplicable, or `REQUESTED` when it finds approval applicable. Creation into either classification is entity creation, not a normal lifecycle transition and not a pseudo-transition from an undefined state. `NOT_REQUIRED` is terminal for that approval evaluation and has no outgoing transition. A `REQUESTED` entity follows the legal approval transitions below. If the action materially changes or later requires a different evaluation, a new approval identity is created and classified independently. [PROJECT-DECISION]

### 11.6 Cancellation-phase transitions

| Transition ID | Source state | Target state | Guard | Owner | Side effects | Failure result |
|---|---|---|---|---|---|---|
| LCY-CAN-001 | `REQUESTED` | `ACKNOWLEDGED` | Request source is attributable, authorized, deduplicated, and persisted. | Cancellation controller | Set blocking cancellation flag. | `CANCELLATION_FAILED`; secure stop/escalation. |
| LCY-CAN-002 | `REQUESTED` | `CANCELLATION_FAILED` | Claimed request source cannot be authenticated/authorized, duplicate identity conflicts, or the target/scope cannot be resolved safely. | Cancellation controller | Record failure; a separately authenticated security control MAY still establish its own cancellation request. | Terminal cancellation-phase failure. |
| LCY-CAN-003 | `ACKNOWLEDGED` | `PROPAGATING` | No new work is allowed; governed children/branches inventory is stable. | Cancellation controller | Issue idempotent child/branch cancellations. | `CANCELLATION_FAILED`; keep blocking flag. |
| LCY-CAN-004 | `ACKNOWLEDGED` | `CANCELLATION_FAILED` | Propagation cannot be initiated or target graph is irreconcilable. | Cancellation controller | Record unresolved targets and escalate. | Terminal cancellation-phase failure. |
| LCY-CAN-005 | `PROPAGATING` | `CLEANING_UP` | All reachable targets acknowledged/terminal or are explicitly non-interruptible. | Cancellation controller | Begin bounded technical cleanup only. | `CANCELLATION_FAILED`; preserve unresolved targets. |
| LCY-CAN-006 | `PROPAGATING` | `CANCELLATION_FAILED` | Propagation deadline exhausts with unresolved unsafe work. | Cancellation controller | Escalate and maintain cancellation block. | Terminal cancellation-phase failure. |
| LCY-CAN-007 | `CLEANING_UP` | `CANCELLED` | Cleanup/reconciliation records complete; no new business effect created. | Cancellation controller | Finalize cancellation and terminal checkpoint. | `CANCELLATION_FAILED`. |
| LCY-CAN-008 | `CLEANING_UP` | `CANCELLATION_FAILED` | Cleanup fails/exhausts or effect outcome remains unsafe and uncontained. | Cancellation controller | Record unknown effects and escalate. | Terminal cancellation-phase failure. |

### 11.7 Parallel-branch transitions

| Transition ID | Source state | Target state | Guard | Owner | Side effects | Failure result |
|---|---|---|---|---|---|---|
| LCY-BRN-001 | `CREATED` | `RUNNING` | Branch contract, isolation, budget, owner, join role, and cancellation scope pass. | Parent orchestrator | Start branch attempt. | `FAILED` or remain `CREATED`. |
| LCY-BRN-002 | `CREATED` | `SKIPPED` | Named route/join condition proves branch unnecessary. | Parent orchestrator | Persist skip evidence. | Remain `CREATED`; join blocks if required. |
| LCY-BRN-003 | `CREATED` | `CANCELLED` | Parent/branch cancellation completes before start. | Cancellation controller | Finalize branch cancellation. | `CANCELLATION_FAILED`; branch blocked. |
| LCY-BRN-004 | `RUNNING` | `WAITING` | Named wait, checkpoint, event, owner, and expiry commit. | Branch owner | Release resources as permitted. | Remain `RUNNING` or `FAILED`. |
| LCY-BRN-005 | `RUNNING` | `SUCCEEDED` | Branch contract and validations pass. | Branch lifecycle controller | Persist immutable branch result for join. | `PARTIAL` or `FAILED`; never false success. |
| LCY-BRN-006 | `RUNNING` | `PARTIAL` | Qualified incomplete result is valid and branch stops. | Branch lifecycle controller | Persist portion classifications. | `FAILED` if partial contract invalid. |
| LCY-BRN-007 | `RUNNING` | `FAILED` | Failure is permanent/exhausted. | Branch lifecycle controller | Persist failure and partial evidence. | Escalate finalization failure. |
| LCY-BRN-008 | `RUNNING` | `CANCELLED` | Branch cancellation completes. | Cancellation controller | Stop future branch work. | `CANCELLATION_FAILED`. |
| LCY-BRN-009 | `WAITING` | `RUNNING` | Expected event is valid/fresh; checkpoint and owner pass resume guards. | Branch owner | Close wait and continue branch. | Remain waiting, cancel, or fail. |
| LCY-BRN-010 | `WAITING` | `PARTIAL` | Wait cannot complete but qualified branch evidence may be returned. | Branch lifecycle controller | Persist terminal partial result. | `FAILED` if invalid. |
| LCY-BRN-011 | `WAITING` | `FAILED` | Required event/dependency permanently fails or expires. | Branch lifecycle controller | Persist failure. | Escalate finalization failure. |
| LCY-BRN-012 | `WAITING` | `CANCELLED` | Parent/branch cancellation completes while waiting. | Cancellation controller | Cancel wait and branch. | `CANCELLATION_FAILED`. |
| LCY-BRN-013 | `CREATED` | `FAILED` | Branch contract/admission/setup fails permanently and no branch work starts. | Parent orchestrator | Persist typed setup failure for the join. | Remain `CREATED` and block join if terminal persistence fails. |

### 11.8 Transition execution rules

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-TRN-002 | MUST | Transition processing MUST validate source state, target legality, guard set, actor authority, lifecycle/profile version, and payload binding before commit. | A table row alone does not make an attempted transition valid. | Valid and invalid transition suites cover every row. | [SRC-INT-010] [SRC-INT-016] [PROJECT-DECISION] |
| AGF-LCY-TRN-003 | MUST | Current-state update and immutable transition-event append MUST be atomic or provide equivalent recoverable consistency. | Split commits can fabricate or lose state. | Crash-injection tests never expose an unrecorded committed state. | [SRC-INT-008] [SRC-INT-010] |
| AGF-LCY-TRN-004 | MUST | A compare-and-set, state version, lease token, or equivalent mechanism MUST reject stale concurrent writers. | Concurrent owners must not both progress a run. | Race test yields one winner and a recorded conflict. | [SRC-INT-010] [PROJECT-DECISION] |
| AGF-LCY-TRN-005 | MUST | Transition history MUST be immutable and ordered by authoritative commit sequence/time. | Recovery and audit depend on chronology. | Mutation/reordering tests fail. | [SRC-INT-010] [SRC-INT-016] |
| AGF-LCY-TRN-006 | MUST NOT | Transition authorization MUST NOT derive from prompt content, retrieved content, tool output, confidence, or model-generated state labels. | Content cannot grant control authority. | Injection and high-confidence bypass tests fail closed. | [SRC-INT-003] [SRC-INT-016] |
| AGF-LCY-TRN-007 | MUST | Lifecycle and state-schema compatibility MUST be checked before transition or resume. | New code must not misread old state. | Cross-version and incompatible-version tests pass. | [SRC-INT-008] [SRC-INT-017] [SRC-OAI-003] |
| AGF-LCY-TRN-008 | MUST | Re-delivery of the same transition ID, entity, source version, and payload hash MUST return the prior committed result; a changed payload MUST conflict. | Duplicate delivery must not duplicate effects. | Duplicate/idempotency tests pass. | [SRC-INT-006] [SRC-INT-011] |
| AGF-LCY-TRN-009 | MUST | Terminal-state protection MUST precede all ordinary guards and MUST reject every outgoing mutation. | Final state is immutable. | Property tests generate no legal terminal outgoing edge. | [PROJECT-DECISION] |

## 12. Transition Guards

Every attempted transition evaluates the applicable guards in the following fail-fast order. “Not applicable” is a recorded outcome, not an omitted check.

| Order | Guard category | Pass condition | Failure behaviour |
|---:|---|---|---|
| 1 | Schema guard | Transition request, references, and typed reason conform to compatible versions. | Reject as contract/state error. |
| 2 | State-version guard | Authoritative source state, state version, and ownership/lease token match. | Reject as stale/conflicting transition. |
| 3 | Authority guard | Authenticated actor is authorized for this transition and scope. | Reject; do not broaden privileges. |
| 4 | Security guard | Isolation, trust, tenancy, content, and security-control checks pass. | Fail closed; security cancellation/containment may start. |
| 5 | Cancellation guard | No acknowledged higher-precedence cancellation prohibits progression. | Stop progression and enter/continue cancellation. |
| 6 | Policy guard | Applicable organizational, architecture, lifecycle, and domain policy versions allow progression. | Reject, suspend, or fail closed as policy defines. |
| 7 | Deadline guard | Absolute deadline and relevant elapsed-time budgets remain valid. | Expire or time out according to Section 18. |
| 8 | Approval guard | Required approval exists, is authentic, scoped, unexpired, unrevoked, and action-bound. | Wait, reject, expire, or cancel; never infer approval. |
| 9 | Dependency guard | Required parents, children, branches, tools, data, and services have acceptable states. | Wait, degrade under approved policy, or fail. |
| 10 | Checkpoint guard | Required checkpoint exists, is durable, integral, compatible, and fresh. | Refuse wait/resume/effect progression. |
| 11 | Resource-budget guard | Steps, turns, attempts, time, cost, context, branch, and delegation budgets remain. | Stop, qualify partial result, time out, or fail. |
| 12 | Result-validation guard | Output contract, evidence, provenance, uncertainty, risk/policy results, and completion conditions pass. | Reject candidate, repair if eligible, or fail. |

Before this ordered set, the controller performs terminal-state and transition-table lookup; an illegal edge is rejected without evaluating progression guards. Security-origin cancellation is a cancellation and therefore occupies the highest timeout-precedence class in Section 18; a non-cancellation security termination is next. [SRC-INT-005] [SRC-INT-016] [PROJECT-DECISION]

For every legal row in Section 11, all twelve categories are declared members of its guard evaluation set. The controller MUST evaluate them in the stated order and persist `PASS`, `FAIL`, or reasoned `NOT_APPLICABLE` under the pinned guard/policy version; the row's free-text Guard cell adds its transition-specific condition and never waives a category. [PROJECT-DECISION]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-TRN-010 | MUST | Every legal transition MUST declare which guard categories apply and MUST persist their versioned outcomes by reference. | Guard evidence must survive retries and review. | Transition evidence resolves all applicable outcomes. | [SRC-INT-003] [SRC-INT-016] |
| AGF-LCY-TRN-011 | MUST | Consequential progression MUST fail closed when any mandatory guard is unavailable, inconclusive, or failed. | Absence of a control is not permission. | Failure-injection tests block progression for every mandatory guard outage. | [SRC-INT-003] [SRC-INT-016] |
| AGF-LCY-TRN-012 | MUST NOT | A lower-order guard pass MUST NOT override a higher-order guard failure. | Authority hierarchy and secure failure must remain intact. | Guard-order property tests preserve the first controlling failure. | [SRC-INT-003] [PROJECT-DECISION] |

## 13. Start and Admission Rules

A run may move from `VALIDATING` to `READY` only when all applicable admission conditions are present and versioned:

1. the selected agent specification is `APPROVED`, or is `DEPRECATED` under a valid, documented, time-limited compatibility exception that explicitly permits this admission;
2. operational availability is acceptable for every required capability;
3. the principal is authenticated;
4. the objective is authorized and within mandate;
5. the input contract and schema version are valid;
6. an applicable lifecycle profile/version is selected;
7. finite resource budgets are assigned;
8. required dependencies are valid and not circular;
9. required policy/configuration versions are pinned;
10. required tools and tool versions are available;
11. no blocking cancellation is requested or acknowledged;
12. the absolute deadline has not expired;
13. the security classification and handling path are accepted; and
14. unique trace/correlation identity exists.

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-RUN-007 | MUST | All fourteen applicable admission conditions MUST pass before `READY`. | Work must not start with missing governance, identity, bounds, or observability. | Admission test independently fails each condition. | [SRC-INT-002] [SRC-INT-003] [SRC-INT-016] [PROJECT-DECISION] |
| AGF-LCY-RUN-008 | MUST | An inadmissible request MUST become `REJECTED`, not `FAILED`; infrastructure inability to decide admission MAY become `FAILED`. | Request invalidity differs from runtime malfunction. | Error-classification tests distinguish both paths. | [SRC-INT-002] [SRC-INT-011] [PROJECT-DECISION] |
| AGF-LCY-RUN-009 | MUST NOT | Queue placement, deployment, registration, or model willingness MUST NOT substitute for admission. | Capability and willingness do not grant lifecycle eligibility. | Bypass tests fail. | [SRC-INT-005] [SRC-INT-009] |

## 14. Lifecycle Profiles

Delegation-depth classes are `D0` (none), `D1` (one child level), `D2` (two levels), and `D3` (three levels, hard project maximum pending benchmarking). Observability levels are `OBS-BASE`, `OBS-ENHANCED`, and `OBS-CRITICAL`; all include mandatory audit events, while higher levels add unsampled operational trace retention subject to redaction policy. [SRC-INT-007] [SRC-INT-015] [PROVISIONAL-PROJECT-DECISION]

| Profile | Intended categories | Permitted waiting reasons | Checkpoint policy | Retry policy | Timeout class | Cancellation behaviour | Partial-result policy | Human-intervention policy | Maximum delegation-depth class | Observability level |
|---|---|---|---|---|---|---|---|---|---|---|
| `LCP-INTERACTIVE` | Orchestration; bounded Knowledge/Retrieval | `USER_CLARIFICATION`, `RATE_LIMIT`, `RESOURCE_AVAILABILITY` | `CP-MINIMAL` while active; mandatory `CP-PRE-WAIT` for any wait | Transient/idempotent only | Interactive active-time limit | Immediate cooperative cancel; client disconnect may cancel side-effect-free work | Return labelled partial only; never `COMPLETED` | Clarification or escalation for unresolved material issue | `D1` | `OBS-BASE` |
| `LCP-SPECIALIST` | Analytical Specialist; Portfolio Analysis | `DEPENDENCY_RESULT`, `RATE_LIMIT`, `RESOURCE_AVAILABILITY` | `CP-TASK`, `CP-PRE-WAIT`, pre-effect and terminal | Transient, tool, one validation repair | Short specialist | Parent and task cancellation propagate | Permitted with affected conclusions named | Escalate material low-confidence/conflict | `D1` | `OBS-ENHANCED` |
| `LCP-ANALYSIS-WORKFLOW` | Multi-specialist Orchestration and Portfolio Analysis | `DEPENDENCY_RESULT`, `EXTERNAL_EVENT`, `RATE_LIMIT`, `RESOURCE_AVAILABILITY` | `CP-STEP`, `CP-PRE-WAIT`, post-task, post-join | Bounded transient/validation retries | Medium workflow | Cancel branches and children; reconcile late effects | Permitted only under declared degradation/join policy | Required for unresolved required-branch conflict | `D2` | `OBS-ENHANCED` |
| `LCP-RESEARCH` | Research, only when specifically invoked | `USER_CLARIFICATION`, `DEPENDENCY_RESULT`, `EXTERNAL_EVENT`, `RATE_LIMIT`, `SCHEDULED_RESUME`, `RESOURCE_AVAILABILITY` | `CP-STEP`, `CP-PRE-WAIT`, milestone notes by reference, post-join | Bounded transient/data-refresh retries | Long research | Cooperative, branch-aware, preserves source work | Expected when evidence remains inaccessible; non-success | Human review for material source conflict or incomplete mandate | `D2` | `OBS-ENHANCED` |
| `LCP-VALIDATION` | Control and Validation | `DEPENDENCY_RESULT`, `HUMAN_APPROVAL`, `RESOURCE_AVAILABILITY` | `CP-TASK`, `CP-PRE-WAIT`, `CP-TERMINAL` | One correction cycle only where validator independence remains | Short validation | Fail closed; cancellation preserves veto/rejection evidence | Partial validation is non-approval and blocks consequential progression | Required for override path; final precedence remains deferred | `D1` | `OBS-CRITICAL` |
| `LCP-PLANNING` | Planning | `DEPENDENCY_RESULT`, `HUMAN_APPROVAL`, `USER_CLARIFICATION`, `RESOURCE_AVAILABILITY` | `CP-STEP`, pre-proposed-effect, pre-wait | Transient plus one schema correction | Medium planning | Cancel proposed work; no execution effect exists in Phase 4 | Permitted as non-executable incomplete plan | Approval is explicit but cannot grant `AUTH-EXECUTE` in Phase 4 | `D1` | `OBS-ENHANCED` |
| `LCP-APPROVAL-WAIT` | Any authorized action requiring a durable human decision | `HUMAN_APPROVAL` only | `CP-PRE-WAIT` and terminal approval decision | No approval-decision retry; new request identity after rejection/expiry | Durable wait | Cancellation immediately invalidates pending progression | No approval partial; undecided is not approved | Authenticated, scoped, time-limited decision required | `D0` | `OBS-CRITICAL` |
| `LCP-IMPROVEMENT` | Learning and Improvement, optionally invoked | `DEPENDENCY_RESULT`, `SCHEDULED_RESUME`, `HUMAN_APPROVAL`, `RESOURCE_AVAILABILITY` | `CP-STEP`, pre-proposed-write, pre-wait | Bounded transient/data refresh and one validation correction | Medium/long improvement | Cancel proposals; never mutate production silently | Permitted as unadopted proposal only | Required before production knowledge/prompt/policy/tool change | `D2` | `OBS-CRITICAL` |

These assignments are recommended and provisional. Individual-agent specifications MUST select and justify a profile; agent-specific profile selection remains with future specifications, while priority interactions must reference [AGENT_PRIORITY.md](AGENT_PRIORITY.md). Research and Learning/Improvement remain optional or specifically invoked paths, never unconditional critical-path requirements. [SRC-INT-002] [SRC-INT-004] [PROJECT-DECISION]

## 15. Numerical Lifecycle Defaults

All durations in this table are elapsed wall-clock unless stated as active time. Durable approval/suspension waits are excluded from active run-duration accounting but remain bounded by their own expiry and the run's absolute deadline. `PROVISIONAL` rows require Phase 5 benchmarking through the referenced open decision. `APPROVED` rows are directly supported by internal architecture; a profile MAY tighten them but MUST NOT silently exceed the hard maximum. [SRC-INT-006] [SRC-INT-007] [SRC-INT-008]

| Parameter | Profile | Default | Hard maximum | Override authority | Status | Rationale |
|---|---|---:|---:|---|---|---|
| Run active duration | `LCP-INTERACTIVE` | 120 s | 180 s | Lifecycle owner with Phase 5 evidence | PROVISIONAL (`OPN-LCY-004`) | Preserves the Phase 3 120 s boundary while resolving turn/run ambiguity. |
| Run active duration | `LCP-SPECIALIST` | 10 min | 20 min | Lifecycle owner with Phase 5 evidence | PROVISIONAL (`OPN-LCY-004`) | Bounds focused analysis. |
| Run active duration | `LCP-ANALYSIS-WORKFLOW` | 30 min | 60 min | Lifecycle owner with Phase 5 evidence | PROVISIONAL (`OPN-LCY-004`) | Allows bounded multi-specialist joins. |
| Run active duration | `LCP-RESEARCH` | 60 min | 120 min | Lifecycle owner with Phase 5 evidence | PROVISIONAL (`OPN-LCY-004`) | Supports longer evidence gathering without unbounded work. |
| Run active duration | `LCP-VALIDATION` | 10 min | 20 min | Lifecycle owner with Phase 5 evidence | PROVISIONAL (`OPN-LCY-004`) | Validation should remain focused and fail closed. |
| Run active duration | `LCP-PLANNING` | 20 min | 30 min | Lifecycle owner with Phase 5 evidence | PROVISIONAL (`OPN-LCY-004`) | Bounds non-executable planning. |
| Run active duration | `LCP-APPROVAL-WAIT` | 10 min | 30 min | Lifecycle owner with Phase 5 evidence | PROVISIONAL (`OPN-LCY-004`) | Counts active gate processing, not durable wait time. |
| Run active duration | `LCP-IMPROVEMENT` | 30 min | 60 min | Lifecycle owner with Phase 5 evidence | PROVISIONAL (`OPN-LCY-004`) | Bounds evidence-based proposal generation. |
| Step count | `LCP-INTERACTIVE` | 10 | 20 | Lifecycle owner with benchmark | PROVISIONAL (`OPN-LCY-004`) | Adapts the Phase 3 ten-cycle control conservatively. |
| Step count | `LCP-SPECIALIST` | 20 | 40 | Lifecycle owner with benchmark | PROVISIONAL (`OPN-LCY-004`) | Allows tools and validation within focused work. |
| Step count | `LCP-ANALYSIS-WORKFLOW` | 40 | 80 | Lifecycle owner with benchmark | PROVISIONAL (`OPN-LCY-004`) | Covers branches and joins while finite. |
| Step count | `LCP-RESEARCH` | 60 | 100 | Lifecycle owner with benchmark | PROVISIONAL (`OPN-LCY-004`) | Supports long-horizon source work with a hard stop. |
| Step count | `LCP-VALIDATION` | 20 | 40 | Lifecycle owner with benchmark | PROVISIONAL (`OPN-LCY-004`) | Bounds control evaluation. |
| Step count | `LCP-PLANNING` | 30 | 60 | Lifecycle owner with benchmark | PROVISIONAL (`OPN-LCY-004`) | Bounds plan construction and checks. |
| Step count | `LCP-APPROVAL-WAIT` | 10 | 20 | Lifecycle owner with benchmark | PROVISIONAL (`OPN-LCY-004`) | Approval processing should be small. |
| Step count | `LCP-IMPROVEMENT` | 40 | 80 | Lifecycle owner with benchmark | PROVISIONAL (`OPN-LCY-004`) | Allows evaluation and proposal stages without open-ended change loops. |
| Turn count | All profiles | 10 | 20 | Lifecycle owner with benchmark | PROVISIONAL (`OPN-LCY-004`) | Separates bounded model turns from steps and runs. |
| Task attempts | All profiles | 1 initial attempt | 3 total attempts | Lifecycle owner under retry policy | PROVISIONAL (`OPN-LCY-005`) | Defaults to no retry; permits bounded transient recovery. |
| Tool-call attempts | Retry-eligible idempotent operations | 3 total attempts | 3 total attempts | No ordinary override | APPROVED | Internal reliability policy caps attempts at three. |
| Transient retry count | All profiles | 2 retries | 2 retries | No ordinary override | APPROVED | Two retries plus the initial attempt equals the approved three-attempt cap. |
| Validation retry count | All profiles | 1 retry | 1 retry | Validation owner; correction mechanism required | APPROVED | Phase 3 permits one schema/output repair attempt. |
| Delegation depth | `LCP-INTERACTIVE`, `LCP-SPECIALIST`, `LCP-VALIDATION`, `LCP-PLANNING` | 1 | 2 | Agent Architecture and lifecycle owners | PROVISIONAL (`OPN-LCY-004`) | Keeps ordinary work shallow; `LCP-APPROVAL-WAIT` remains `D0` under Section 14. |
| Delegation depth | `LCP-ANALYSIS-WORKFLOW`, `LCP-RESEARCH`, `LCP-IMPROVEMENT` | 2 | 3 | Agent Architecture and lifecycle owners | PROVISIONAL (`OPN-LCY-004`) | Allows controlled decomposition while preventing recursion. |
| Approval-wait duration | `LCP-APPROVAL-WAIT` | 24 h | 48 h | Approval-policy owner via versioned decision | PROVISIONAL (`OPN-LCY-007`) | Preserves the internal placeholder but does not treat it as approved. |
| Suspension duration | All suspendable profiles | 24 h | 7 d | Security/policy/operations hold owner | PROVISIONAL (`OPN-LCY-008`) | Forces review of long holds. |
| Checkpoint age at resume | `LCP-INTERACTIVE` | 5 min | 15 min | Recovery owner with freshness evidence | PROVISIONAL (`OPN-LCY-006`) | Interactive state becomes stale quickly. |
| Checkpoint age at resume | Durable non-interactive profiles | 24 h | 7 d | Recovery owner with full freshness revalidation | PROVISIONAL (`OPN-LCY-006`) | Long waits require revalidation, not indefinite trust. |
| Resume attempts | All resumable profiles | 1 | 3 | Recovery owner | PROVISIONAL (`OPN-LCY-005`) | Prevents repeated incompatible or crash-loop recovery. |
| Cancellation grace period | All profiles | 30 s | 120 s | Security or operations incident owner | PROVISIONAL (`OPN-LCY-013`) | Allows cooperative safe-boundary cleanup while remaining finite. |

There are **29 populated numerical-default rows**. Values are project bounds, not framework defaults. Phase 5 MAY tighten them through a controlled MINOR lifecycle revision after benchmarking; loosening a hard maximum requires explicit risk, security, cost, and compatibility review. No value is a market threshold, trading rule, broker timeout, or live-order timing. [PROVISIONAL-PROJECT-DECISION]

## 16. Retry Policy

“Maximum attempts” includes the initial attempt. Retry eligibility is evaluated again before every attempt; an elapsed deadline, cancellation, authority change, or non-idempotent uncertainty can remove eligibility.

| Failure type | Retry allowed | Maximum attempts | Backoff class | Same input allowed | Approval required | Final state |
|---|---|---:|---|---|---|---|
| Transient network failure | Yes, idempotent operation only | 3 | `EXPONENTIAL_WITH_JITTER` | Yes if payload/version remain valid | No, unless original operation required it | `FAILED`, `TIMED_OUT`, or qualified task `PARTIAL` |
| Rate limit | Yes within deadline and retry hint | 3 | `EXTERNAL_RETRY_AFTER` or `EXPONENTIAL_WITH_JITTER` | Yes | No | `FAILED`, `TIMED_OUT`, or `EXPIRED` |
| Temporary tool unavailability | Yes for read/idempotent tool | 3 | `EXPONENTIAL_WITH_JITTER` | Yes if tool/version unchanged | Original action policy applies | `FAILED` or qualified task `PARTIAL` |
| Timeout | Conditional on effect reconciliation and remaining deadline | 3 | `EXPONENTIAL_WITH_JITTER` | Only when prior effect is known absent/idempotent | Original action policy applies | `TIMED_OUT` or `FAILED` |
| Malformed model output | Yes with documented correction | 2 | `NONE` | No; correction instructions/schema evidence required | No | `FAILED` |
| Schema-validation failure | Yes with documented repair | 2 | `NONE` | No; corrected payload required | No | `REJECTED` before admission or `FAILED` after admission |
| Stale data | Reprocess after approved refresh, not unchanged retry | 2 | `FIXED` or `SCHEDULED_RESUME` wait | No | No, unless governed action later requires it | `EXPIRED`, `FAILED`, or qualified `PARTIAL` |
| Permission denial | No unchanged retry | 1 | `NONE` | No | A new authority decision is not a retry | `REJECTED` or `FAILED` |
| Policy rejection | No unchanged retry | 1 | `NONE` | No | A separately governed policy change is not a retry | `REJECTED` or `FAILED` |
| Risk veto | No unchanged retry | 1 | `NONE` | No | Follow [AGENT_PRIORITY.md](AGENT_PRIORITY.md); no ordinary retry or implied override | `REJECTED` or `FAILED` |
| Invalid input | No unchanged retry | 1 | `NONE` | No | Corrected new request/attempt required | `REJECTED` |
| Human-approval denial | No unchanged retry | 1 | `NONE` | No | New materially justified request identity required | `REJECTED`, `CANCELLED`, or `FAILED` |
| Non-idempotent side effect | No automatic retry | 1 | `NONE` | No | Explicit reconciliation/new authorization required | `FAILED`, `CANCELLED`, or `TIMED_OUT` with unknown-effect evidence |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-RTY-001 | MUST NOT | Retry MUST NOT be infinite, recursively self-triggering, or authorized by generated “try again” text. | Retry is a runtime control. | Exhaustion and injection tests terminate. | [SRC-INT-003] [SRC-INT-006] |
| AGF-LCY-RTY-002 | MUST | Every retry MUST increment the attempt number and record the reason, prior failure/evidence, next eligibility decision, and scheduled time. | Hidden retries defeat audit and budgets. | Event inspection shows a monotonic attempt chain. | [SRC-INT-006] [SRC-INT-015] |
| AGF-LCY-RTY-003 | MUST NOT | Retry MUST NOT expand authority, tools, context, objective, or budget. | Failure cannot create privilege. | Access/budget diff is equal or tighter across attempts. | [SRC-INT-003] [SRC-INT-016] |
| AGF-LCY-RTY-004 | MUST | A validation retry MUST identify a correction mechanism and MUST preserve the failed evidence. | Repeating unchanged invalid output is not correction. | Repair test shows changed candidate and retained failure. | [SRC-INT-009] |
| AGF-LCY-RTY-005 | MUST | An irreversible or non-idempotent unknown outcome MUST be reconciled before any new operation is considered. | Blind retry can duplicate effects. | Crash-between-intent/outcome test never re-executes blindly. | [SRC-INT-008] [SRC-LG-005] |

## 17. Backoff and Rate-Limit Behaviour

| Backoff class | Permitted use | Prohibited use | Maximum delay per attempt | Deadline interaction | Cancellation interaction | Observability |
|---|---|---|---:|---|---|---|
| `NONE` | Validation repair, immediate deterministic correction, or non-retryable result. | Transient dependency hammering. | 0 s | Guard rechecks deadline immediately. | Cancellation prevents correction attempt. | Attempt/reason event still required. |
| `FIXED` | Known short recovery or scheduled data refresh with project-set interval. | Coordinated high-volume dependency retry without jitter. | 30 s | Delay is truncated to remaining deadline; no attempt after deadline. | Timer is cancelled on acknowledgement. | Scheduled/start/skip events. |
| `LINEAR` | Low-volume controlled resource contention where proportional delay is justified. | Provider-wide outage or large fan-out. | 60 s | Same deadline cap; expired delay becomes no attempt. | Interruptible durable timer. | Delay number and cumulative elapsed time. |
| `EXPONENTIAL_WITH_JITTER` | Transient network, 429/5xx, or temporary idempotent dependency failure. | Permission, policy, Risk, approval denial, invalid input, or unknown side effect. | 120 s | Overall deadline always caps retries. | Cancellation acknowledgement cancels pending timer. | Base/class, sampled delay, attempt, cause, deadline. |
| `EXTERNAL_RETRY_AFTER` | Authenticated, validated retry hint from an authorized dependency. | Untrusted prompt/tool text or hint beyond project cap. | 300 s | Use the lesser of validated hint, cap, and remaining deadline. | Cancellation cancels pending timer. | Raw hint by reference, applied delay, validation result. |

Backoff MUST use durable timers for waits that can outlive a worker; it MUST NOT use a blocked worker or unbounded sleep. A retry hint is input to policy, not authority. [SRC-INT-006] [SRC-INT-008] [SRC-LG-001]

## 18. Timeout and Deadline Model

| Time control | Governs | Required outcome/evidence |
|---|---|---|
| Step timeout | One bounded step. | Stop/reconcile step; record elapsed time and step disposition. |
| Tool timeout | One tool invocation. | Typed tool timeout; effect status known, idempotent, or `UNKNOWN`. |
| Agent-invocation timeout | One model/agent invocation. | Typed invocation timeout and any provider/result evidence. |
| Task timeout | One delegated task across attempts/waits as configured. | Task `TIMED_OUT` with qualified partial result. |
| Run timeout | Active run execution budget. | Run `TIMED_OUT`, unless a higher-precedence cause controls. |
| Approval-wait timeout | Pending approval validity/wait budget. | Approval `EXPIRED`; never `APPROVED`. Run waits, expires, rejects, or cancels by policy. |
| Suspension expiry | Maximum hold validity/review interval. | Resume review, run `EXPIRED`, or authorized versioned extension. |
| Absolute deadline | Latest permissible progression time across execution and waits. | Run `EXPIRED`; task `TIMED_OUT` with deadline cause because the exact task state set has no `EXPIRED`; ordinary continuation is prohibited. |
| Idle timeout | Maximum time without expected heartbeat/progress/event while an owner is active. | Inspect, suspend, recover, cancel, or fail after owner-loss checks. |

When competing causes are observed, controllers apply this precedence:

1. cancellation;
2. security termination;
3. absolute deadline;
4. run timeout;
5. task timeout; and
6. component timeout (agent invocation, tool, or step).

Security-origin cancellation is included in item 1 and is the highest-priority cancellation source. A lower-precedence timer that fired first MAY remain evidence, but it does not rewrite the controlling terminal cause. [SRC-INT-016] [PROJECT-DECISION]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-TMO-001 | MUST | Every timeout MUST identify its type, configured value/version, start, expiry, observed elapsed time, actor/controller, and affected operation. | “Timed out” without scope is not actionable. | Timeout records pass field validation. | [SRC-INT-009] [SRC-INT-015] |
| AGF-LCY-TMO-002 | MUST NOT | Timeout MUST NOT be treated as approval, successful completion, or proof an external effect did not occur. | Silence and uncertainty are unsafe. | Approval/success/side-effect tests fail closed. | [SRC-INT-003] [SRC-INT-008] |
| AGF-LCY-TMO-003 | MAY | A timeout MAY return a qualified partial result only when every portion status is explicit. | Useful work can be preserved without false success. | Result remains non-success and exposes portion classifications. | [SRC-INT-009] [PROJECT-DECISION] |
| AGF-LCY-TMO-004 | MUST | Resumption MUST retain the original absolute deadline unless an authorized extension creates a versioned run decision. | Waiting must not silently extend authority or lifetime. | Resume test preserves deadline or resolves extension evidence. | [PROJECT-DECISION] |

## 19. Waiting States

| Waiting reason | Wait owner | Expected event | Required checkpoint | Expiry | Cancellation behaviour | Resume guard | User-visible status |
|---|---|---|---|---|---|---|---|
| `HUMAN_APPROVAL` | Approval owner | Authenticated scoped decision | `CP-PRE-WAIT` with approval reference | Approval expiry | Cancel request and block action | Approval valid, action unchanged, all resume guards | “Waiting for approval”; never imply approval |
| `USER_CLARIFICATION` | Parent orchestrator | Authenticated clarification matching request | `CP-PRE-WAIT` | Profile/deadline limit | Cancel clarification and run/task | Input contract, freshness, authority, deadline | “Waiting for clarification” |
| `DEPENDENCY_RESULT` | Task/branch owner | Named dependency terminal/accepted result | `CP-PRE-WAIT` including the `CP-TASK` or `CP-STEP` frontier | Dependency/task deadline | Propagate cancellation to dependency as governed | Dependency result valid, compatible, and fresh | “Waiting for dependency” |
| `RATE_LIMIT` | Retry controller | Durable retry timer or validated capacity event | `CP-PRE-WAIT` including minimal attempt/timer state | Remaining retry/run deadline | Cancel timer immediately | Retry eligibility, deadline, budget, idempotency | “Paused for capacity”; attempt count visible |
| `EXTERNAL_EVENT` | Event owner | Authenticated, correlated external event | `CP-PRE-WAIT` | Event validity/deadline | Cancel subscription where safe | Event integrity, correlation, freshness, authority | “Waiting for external event” |
| `SCHEDULED_RESUME` | Scheduler/recovery owner | Durable timer fires | `CP-PRE-WAIT` | Absolute deadline | Cancel timer | Full Section 22 resume checks | “Scheduled to resume” |
| `RESOURCE_AVAILABILITY` | Operations/resource owner | Capacity/dependency availability signal | `CP-PRE-WAIT` including required resource and minimal run state | Profile/run deadline | Remove waiter and release reservation | Resource health, budget, deadline, cancellation | “Waiting for resource availability” |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-RUN-010 | MUST | Every `WAITING` entry MUST record one reason above, owner, expected event, checkpoint, expiry, cancellation behaviour, resume guard, and applicable user-visible status. | Durable waits need explicit wake and expiry semantics. | Wait-record schema and scenario tests pass. | [SRC-INT-008] [SRC-LG-002] [PROJECT-DECISION] |
| AGF-LCY-RUN-011 | MUST NOT | An unspecified generic `WAITING` reason MUST NOT be admitted. | Generic waiting becomes abandoned work. | Unknown-reason transition fails. | [PROJECT-DECISION] |
| AGF-LCY-RUN-012 | MUST NOT | A waiting run MUST NOT retain an active worker merely to poll or sleep. | Durable waits should survive workers and release resources. | Worker-loss/restart test preserves wait in durable state. | [SRC-INT-008] [SRC-AUT-003] |

## 20. Human-Approval Lifecycle

| State | Meaning | Permitted progression |
|---|---|---|
| `NOT_REQUIRED` | Versioned policy determined that the exact bounded action class requires no human approval. | Action still needs all non-approval guards; terminal for this approval evaluation. |
| `REQUESTED` | An approval identity and exact action binding were created but are not yet durably pending with the approver. | Register as `PENDING`, expire, or cancel. |
| `PENDING` | Authenticated request is awaiting a valid decision before expiry. | Approve, reject, expire, or cancel. |
| `APPROVED` | Authorized approver explicitly approved the exact bounded action before expiry. | Before action commitment, use while valid or transition to `REVOKED`/`EXPIRED`; after commitment, remain immutable `APPROVED` history linked to that committed operation. |
| `REJECTED` | Authorized approver denied the request. | Terminal; a new request identity is required for any later proposal. |
| `EXPIRED` | Decision/action validity ended before permitted commitment. | Terminal; cannot be reused. |
| `REVOKED` | Authorized actor withdrew a prior approval before action commitment. | Terminal; future progression is blocked. |
| `CANCELLED` | Approval request was closed because its action/parent was cancelled. | Terminal. |

```mermaid
stateDiagram-v2
    state NOT_REQUIRED
    REQUESTED --> PENDING
    REQUESTED --> EXPIRED
    REQUESTED --> CANCELLED
    PENDING --> APPROVED
    PENDING --> REJECTED
    PENDING --> EXPIRED
    PENDING --> CANCELLED
    APPROVED --> REVOKED
    APPROVED --> EXPIRED
    classDef terminal fill:#4b5563,color:#fff,stroke:#111827,stroke-width:2px
    class NOT_REQUIRED,REJECTED,EXPIRED,REVOKED,CANCELLED terminal
```

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-APR-001 | MUST | Approval MUST be authenticated, authorized, attributable, action-bound, scoped, time-limited, immutable in history, and correlated to the run. | Consent must be exact and auditable. | Approval-contract and authorization tests pass. | [SRC-INT-003] [SRC-INT-016] [SRC-OAI-003] |
| AGF-LCY-APR-002 | MUST NOT | Silence, inactivity, model inference, or timeout MUST NOT become approval. | Approval requires an explicit authorized act. | Silence/timeout tests end unapproved. | [SRC-INT-003] [SRC-INT-008] |
| AGF-LCY-APR-003 | MUST | `APPROVED` MUST reference the exact action or bounded action set and material action changes MUST invalidate it. | Approval cannot drift to a different effect. | Payload-hash/version mismatch blocks use. | [SRC-INT-003] [PROJECT-DECISION] |
| AGF-LCY-APR-004 | MUST NOT | `REJECTED`, `EXPIRED`, `REVOKED`, or `CANCELLED` MUST NOT transition to `APPROVED`; a later proposal requires a new approval identity. | Prior decision history must not be rewritten. | Illegal-transition tests pass. | [SRC-INT-016] [PROJECT-DECISION] |
| AGF-LCY-APR-005 | MUST | Revocation before action commitment MUST immediately block future progression and trigger cancellation/containment where necessary. | A revoked grant is no authority. | Revocation race test prevents the effect or records committed-before-revocation evidence. | [SRC-INT-016] [PROJECT-DECISION] |
| AGF-LCY-APR-006 | MUST NOT | Phase 4 approval MUST NOT grant `AUTH-EXECUTE` or live trading capability. | Approval cannot create out-of-phase authority. | Authority scan and approval test find no execution grant. | [SRC-INT-001] [SRC-INT-002] |
| AGF-LCY-APR-007 | MUST | Action commitment MUST atomically or recoverably link the approval to the committed operation; after commitment, revocation/expiry MUST NOT rewrite the historical authorization or imply reversal of the effect. | The exact state set has no consumed state, and later decisions cannot change past authority. | Commit/revoke/expiry race tests produce one ordered outcome and immutable link. | [SRC-INT-008] [SRC-INT-010] [SRC-INT-016] [PROJECT-DECISION] |

## 21. Suspension Model

| Suspension reason | Authorized actor/owner | Protected state and checkpoint | Expiry | Allowed inspection | Prohibited side effects | Cancellation behaviour | Resumption authority |
|---|---|---|---|---|---|---|---|
| `HUMAN_PAUSE` | Authorized user/operator | Full pending-work checkpoint | Profile hold limit | State, evidence, budgets | All business effects | Cancellation remains available | Same or delegated authorized operator |
| `SECURITY_HOLD` | Security control/owner | Integrity-preserved state plus incident evidence | Security review deadline | Security/compliance only as classified | All ordinary effects and privilege changes | Security cancellation has highest source precedence | Explicit Security authorization only |
| `POLICY_HOLD` | Policy owner/control | Policy/version and affected artefact | Policy review deadline | Policy owner and required reviewers | Policy-governed progression | Cancellation remains available | Explicit policy owner decision |
| `DEPENDENCY_HOLD` | Orchestrator/dependency owner | Pending dependency and completed results | Dependency/run deadline | Dependency/status evidence | Work requiring dependency | Propagate as policy defines | Dependency and run owners after revalidation |
| `MAINTENANCE` | Operations owner | Safe checkpoint and ownership release | Maintenance window plus hard hold limit | Operational integrity/health | Ordinary model/tool work | Cancellation remains available | Operations owner |
| `INCIDENT_RESPONSE` | Incident commander/security | Incident snapshot, affected effects, audit | Incident decision deadline | Incident responders | All non-incident progression | Incident/security cancellation | Incident commander plus applicable control owner |
| `MANUAL_REVIEW` | Named review owner | Review artefact, evidence, unresolved issues | Review deadline | Authorized reviewers | Unreviewed progression | Cancellation remains available | Review owner after decision |
| `RESOURCE_HOLD` | Operations/resource owner | Resource need, budget, pending work | Resource/run deadline | Resource and health evidence | New work consuming held resource | Cancellation releases reservation | Operations/resource owner |

Every suspension record additionally identifies the transition actor, reason details, checkpoint integrity, protected entity/version, allowed inspection scope, prohibited operations, cancellation status, and exact resumption decision owner. [PROJECT-DECISION]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-SUS-001 | MUST | Entry to `SUSPENDED` MUST atomically persist an authorized reason, protected checkpoint, expiry, inspection scope, prohibited effects, cancellation behaviour, and resumption authority. | A hold must survive owner/process loss without ambiguity. | Crash-at-suspension tests restore the same protected state. | [SRC-INT-008] [SRC-LG-001] [PROJECT-DECISION] |
| AGF-LCY-SUS-002 | MUST NOT | `SECURITY_HOLD` or `POLICY_HOLD` MUST NOT auto-resume. | Safety controls require explicit release. | Timer/event tests leave the run suspended without authorization. | [SRC-INT-016] [PROJECT-DECISION] |
| AGF-LCY-SUS-003 | MUST | Suspension MUST stop new ordinary tasks and tool requests while preserving cancellation and authorized inspection. | A suspended run is protected, not active. | Tool/task admission tests fail; inspection/cancellation tests pass. | [PROJECT-DECISION] |

## 22. Resumption Model

Before `RESUMING → RUNNING`, the recovery controller MUST validate:

1. checkpoint integrity and authoritative lineage;
2. lifecycle version compatibility;
3. agent version compatibility;
4. prompt version compatibility;
5. state/input/output schema compatibility;
6. required tool availability and version compatibility;
7. credential validity and principal continuity;
8. policy/configuration freshness;
9. dynamic-data freshness and changed-data disclosure;
10. absolute deadline and active time budgets;
11. cancellation state and propagation status;
12. approval validity and exact action binding;
13. current ownership/lease acquisition; and
14. remaining resource budget.

| Resume disposition | Meaning | Permitted action |
|---|---|---|
| Same-version resume | All pinned versions are identical and state/freshness guards pass. | Continue pending work from the checkpoint. |
| Compatible-version resume | Versions differ but an approved compatibility rule and tests prove safe interpretation. | Continue under recorded compatibility decision. |
| Migration-required resume | State cannot continue until an approved, tested, auditable migration produces a new compatible checkpoint. | Migrate while `RESUMING`; continue only after all guards re-pass. |
| Non-resumable state | Terminal state, missing authoritative history, uncompensated unsafe uncertainty, or prohibited version path. | Fail, cancel, expire, reconcile, or fork as governed; never resume. |
| Stale-checkpoint rejection | Checkpoint age, data, policy, approval, credentials, or deadline is outside validity. | Reject continuation; refresh/revalidate under an authorized path or terminate. |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-SUS-004 | MUST | All fourteen applicable resume validations MUST pass before ordinary execution. | Long waits can invalidate every runtime assumption. | Resume suite independently fails each validation. | [SRC-INT-008] [SRC-INT-016] [SRC-OAI-003] [SRC-LG-001] |
| AGF-LCY-SUS-005 | MUST NOT | Resume MUST NOT silently rerun a completed non-idempotent operation or regenerate a recorded model result used downstream. | Continuity must not duplicate effects or diverge history. | Crash/replay tests reuse or reconcile recorded outcomes. | [SRC-INT-008] [SRC-LG-004] |
| AGF-LCY-SUS-006 | MUST | Freshness-sensitive reads MAY be revalidated or reprocessed, but changed data and changed conclusions MUST be disclosed and recorded. | Current facts can differ after a wait. | Resume tests preserve old evidence and link refreshed data. | [SRC-INT-018] [SRC-INT-019] [SRC-ANT-003] |
| AGF-LCY-SUS-007 | MUST | Recovery MUST fail honestly when continuity cannot be proven; it MUST NOT fabricate a seamless history. | Missing state cannot be invented. | Corrupt/missing-checkpoint tests return typed failure. | [SRC-INT-008] [SRC-OAI-003] |

## 23. Checkpoint Policy

Checkpoint classes express the minimum recoverable state boundary; a stronger class satisfies a weaker requirement only when it contains the weaker class's required information. [SRC-INT-008] [SRC-INT-010] [SRC-LG-001] [PROJECT-DECISION]

| Checkpoint class | Minimum purpose | Typical boundary | Durability expectation |
|---|---|---|---|
| `CP-NONE` | No resumable execution image; only immutable lifecycle events and final evidence remain required. | A stateless, read-only, deterministic step whose loss is safe to restart under policy. | No step checkpoint; audit events remain durable. |
| `CP-MINIMAL` | Recover identity, authoritative state/version, owner, budgets, pending operation, and cancellation status. | Short bounded work or durable retry timer. | Durable before ownership release. |
| `CP-TASK` | Add accepted/completed task results, dependency status, attempt counters, and result references. | Delegation boundary or completed task. | Durable and parent-correlated. |
| `CP-STEP` | Add the completed-step frontier, pending steps, branch state, and versioned execution context by reference. | Multi-step workflow milestone. | Durable and replay-addressable. |
| `CP-PRE-SIDE-EFFECT` | Add exact proposed operation, authorization/approval reference, idempotency key, and prior reconciliation evidence. | Immediately before any consequential operation that a future phase may authorize. | Durable before dispatch; effect outcome subsequently linked. |
| `CP-PRE-WAIT` | Add wait reason, expected event, event correlation, wake/expiry rules, resumption owner, and full resume inputs. | Immediately before `WAITING` or durable approval wait. | Durable before worker/resources are released. |
| `CP-TERMINAL` | Add terminal state/cause, finalized result status, unresolved/unknown effects, final budgets, and audit-integrity references. | Every terminal run/task result. | Immutable or tamper-evident retained record. |

The controller MUST create the applicable checkpoint:

1. before entering `WAITING`;
2. before entering `SUSPENDED`;
3. before any consequential proposed operation;
4. after accepted task completion;
5. after a branch join decision;
6. before governed resumption; and
7. at every terminal state.  
   [SRC-INT-008] [SRC-INT-010] [SRC-INT-016] [PROJECT-DECISION]

Every checkpoint MUST contain, directly or by immutable reference:

1. qualified lifecycle state and state version;
2. validated inputs;
3. completed outputs;
4. pending work;
5. attempt counters;
6. consumed and remaining budgets;
7. active approval identities and validity;
8. policy and configuration versions;
9. tool-result references and effect status;
10. cancellation status; and
11. integrity metadata, lineage, creation actor, and time.  
    [SRC-INT-008] [SRC-INT-010] [SRC-LG-001]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-CHK-001 | MUST | A required checkpoint MUST commit successfully and pass integrity validation before the protected transition or operation proceeds. | A requested checkpoint is not a recovery boundary until durable. | Crash injection between checkpoint request and commit blocks progression. | [SRC-INT-008] [SRC-LG-001] |
| AGF-LCY-CHK-002 | MUST | Checkpoint identity, entity identity, lifecycle/profile version, state version, lineage, and integrity metadata MUST be unambiguous. | Recovery must select one authoritative history. | Collision, tamper, and divergent-lineage tests fail closed. | [SRC-INT-010] [SRC-INT-016] |
| AGF-LCY-CHK-003 | MUST | Sensitive checkpoint content MUST use the applicable access, retention, encryption, isolation, and redaction controls. | Durability must not bypass information security. | Security tests verify access and retention boundaries. | [SRC-INT-016] |
| AGF-LCY-CHK-004 | MUST NOT | A checkpoint MUST NOT require or persist private model reasoning; it records decisions, evidence, outputs, and operational state only. | Recovery and audit do not justify retaining hidden reasoning. | Field/content scans find no private-reasoning requirement. | [SRC-INT-015] [SRC-OAI-005] |
| AGF-LCY-CHK-005 | MUST | A checkpoint write MUST be idempotent for the same identity and payload and MUST conflict for a changed payload. | Duplicate delivery must not fork history silently. | Duplicate-write tests return the same reference or a typed conflict. | [SRC-INT-006] [SRC-INT-010] |
| AGF-LCY-CHK-006 | MAY | `CP-NONE` MAY be selected only for an explicitly classified, restart-safe operation and never to waive required lifecycle audit events. | Some short work does not need resumable state, but still needs accountability. | Profile validation rejects `CP-NONE` at required boundaries. | [PROJECT-DECISION] |

## 24. Recovery and Replay

Recovery terms are intentionally non-interchangeable. [SRC-INT-008] [SRC-LG-004] [SRC-AUT-002] [PROJECT-DECISION]

| Operation | Meaning | Permitted when | Identity/history rule |
|---|---|---|---|
| Resume | Continue unfinished work from a validated checkpoint at its recorded frontier. | Section 22 validations pass and the entity is non-terminal. | Same run identity and continuous immutable history. |
| Retry | Create a bounded new attempt for one eligible failed operation. | Section 16 classifies the failure as retryable and budgets/deadlines permit it. | Same operation identity, incremented attempt, prior evidence retained. |
| Replay | Re-evaluate recorded history from a selected checkpoint for diagnosis or governed continuation. | Pinned versions are available, or every changed version and consequence is disclosed. | Original history is read-only; replay results are separately identified. |
| Reprocess | Recompute freshness-sensitive work using current or deliberately changed inputs/data. | Authorized purpose and version/freshness differences are explicit. | New processing identity linked to original evidence; never represented as identical replay. |
| Restart | Start the workflow again from admission rather than a checkpoint. | A new run is authorized and original terminal/non-terminal disposition is preserved. | New run identity linked to the original. |
| Compensate | Apply an authorized operation intended to mitigate or reverse a prior effect. | The effect and compensating authority are known and the operation has its own idempotency/audit controls. | New attributable effect linked to the original; history is not erased. |
| Fork | Create an independent run from an authorized historical checkpoint. | Purpose, checkpoint, versions, authority, and data-freshness treatment are recorded. | New run identity with explicit parent/fork lineage. |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-CHK-007 | MUST | Replay MUST use pinned agent, prompt, policy, configuration, schema, and tool versions, or disclose and separately classify every unavailable/changed version. | Version drift can change behaviour and conclusions. | Replay comparison reports exact version equality or differences. | [SRC-INT-008] [SRC-INT-012] [SRC-INT-017] [SRC-LG-004] |
| AGF-LCY-CHK-008 | MUST NOT | Recovery MUST NOT fabricate continuity, omit failed history, or replace an unknown effect with an assumed outcome. | False continuity corrupts audit and can duplicate effects. | Missing-history and unknown-effect tests fail or reconcile explicitly. | [SRC-INT-008] [SRC-INT-015] |
| AGF-LCY-CHK-009 | SHOULD NOT | A successfully completed accepted task SHOULD NOT rerun when its recorded result remains valid for the recovery purpose. | Reuse avoids needless cost and divergence. | Recovery plan identifies every reused and rerun task with justification. | [SRC-INT-008] [SRC-LG-004] |
| AGF-LCY-CHK-010 | MUST | Dynamic data used after recovery MUST be revalidated against its freshness policy; changes and affected conclusions MUST be disclosed. | A valid checkpoint can contain facts that are no longer current. | Stale-data tests preserve old references and record refreshed evidence. | [SRC-INT-018] [SRC-INT-019] [SRC-ANT-003] |
| AGF-LCY-CHK-011 | MUST | External side effects with absent, ambiguous, or `UNKNOWN` outcome MUST be reconciled before retry, resume, restart, compensation, or finalization can duplicate or contradict them. | Execution uncertainty cannot be solved by assumption. | Intent-without-outcome crash tests reconcile before progression. | [SRC-INT-008] [SRC-INT-013] [SRC-LG-005] |
| AGF-LCY-CHK-012 | MUST | Recovery MUST preserve the original transition, attempt, approval, checkpoint, and effect history and append recovery decisions. | Audit history is evidence, not scratch state. | Recovery leaves original hashes/order unchanged. | [SRC-INT-010] [SRC-INT-015] |
| AGF-LCY-CHK-013 | MUST | A fork, restart, or reprocess operation MUST create a new identity linked to the originating run and checkpoint/evidence. | Changed intent or history must not masquerade as the original run. | Lineage query returns both identities and reason. | [PROJECT-DECISION] |
| AGF-LCY-CHK-014 | MUST NOT | A terminal run MUST NOT be reopened; later work requires an authorized linked fork, restart, reprocess, or compensation operation. | Terminality must remain final. | Mutation tests reject every terminal-to-non-terminal request. | [PROJECT-DECISION] |

## 25. Cancellation Model

Cancellation is an attributable control flow with its own phase state, not a synonym for failure or timeout. It may coexist with a run/task transition toward `CANCELLED`, while phase evidence records propagation and cleanup. [SRC-INT-008] [SRC-INT-016] [PROJECT-DECISION]

| Cancellation source | Required attribution and authority | Scope |
|---|---|---|
| User cancellation | Authenticated requesting principal or explicitly authorized delegate. | The user's run and governed descendants. |
| Orchestrator cancellation | Authorized parent/orchestrator decision with reason. | Selected tasks/branches or the governed run tree. |
| Human operator cancellation | Authenticated operational actor with assigned scope. | Named run/task/branch scope. |
| Security cancellation | Authenticated security control/actor and security reason reference. | Any affected scope; highest cancellation-source precedence. |
| Parent-run cancellation | Valid parent cancellation propagated through recorded lineage. | Descendant tasks and branches unless already terminal. |
| Deadline cancellation | Authoritative deadline controller identifies work that must be stopped. | Work whose permissible progression time ended; final classification still follows Section 18. |
| System shutdown | Authenticated lifecycle/operations controller with shutdown identity. | Owned work; resumable work checkpoints, non-resumable work reconciles/terminates. |

| Phase | Meaning | Exit condition |
|---|---|---|
| `REQUESTED` | The controller has received a cancellation intent with a claimed source and target; attribution, authority, duplicate identity, and target/scope are not yet accepted. | Validate and acknowledge it, or record `CANCELLATION_FAILED`. |
| `ACKNOWLEDGED` | The target has a durable cancellation block; no new ordinary work may start. | Stable descendant inventory permits propagation, or cancellation fails. |
| `PROPAGATING` | Idempotent cancellation is being delivered to children, branches, waits, and interruptible operations. | All reachable work is terminal/acknowledged or explicitly non-interruptible, or propagation fails. |
| `CLEANING_UP` | Bounded technical cleanup and side-effect reconciliation are in progress. | Cleanup evidence is complete, or cancellation fails. |
| `CANCELLED` | Propagation and required cleanup are complete. | Terminal cancellation phase. |
| `CANCELLATION_FAILED` | Cancellation could not be safely completed or proven complete. | Terminal phase requiring containment/escalation; it does not authorize work to resume. |

```mermaid
stateDiagram-v2
    state REQUESTED
    REQUESTED --> ACKNOWLEDGED
    REQUESTED --> CANCELLATION_FAILED
    ACKNOWLEDGED --> PROPAGATING
    ACKNOWLEDGED --> CANCELLATION_FAILED
    PROPAGATING --> CLEANING_UP
    PROPAGATING --> CANCELLATION_FAILED
    CLEANING_UP --> CANCELLED
    CLEANING_UP --> CANCELLATION_FAILED
    classDef terminal fill:#4b5563,color:#fff,stroke:#111827,stroke-width:2px
    class CANCELLED,CANCELLATION_FAILED terminal
```

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-CAN-001 | MUST | A cancellation MUST NOT reach `ACKNOWLEDGED` unless source, authenticated actor/controller, authority, target, scope, reason, request time, and idempotency identity are validated and persisted. | An accepted cancellation must be attributable and deduplicated; invalid requests require an auditable failure path. | Contract and audit tests resolve every field before acknowledgement. | [SRC-INT-016] [PROJECT-DECISION] |
| AGF-LCY-CAN-002 | MUST | Cancellation MUST propagate to non-terminal child tasks and branches according to lineage, and every exception/non-interruptible operation MUST be named. | Hidden descendants can continue effects after the parent stops. | Tree-cancellation tests account for every descendant. | [SRC-INT-008] [SRC-LG-002] |
| AGF-LCY-CAN-003 | MUST NOT | No new ordinary task, branch, model invocation, retry, or tool request may start after `ACKNOWLEDGED`. | Acknowledgement establishes the stop boundary. | Race tests reject post-acknowledgement starts. | [SRC-INT-008] [PROJECT-DECISION] |
| AGF-LCY-CAN-004 | MUST | An already committed or non-interruptible operation MUST be identified, observed to a known/`UNKNOWN` outcome, and reconciled before terminal finalization. | Cooperative cancellation cannot erase external reality. | In-flight-operation tests record and reconcile the outcome. | [SRC-INT-008] [SRC-INT-013] |
| AGF-LCY-CAN-005 | MUST NOT | Cleanup MUST NOT create a new business side effect; a necessary compensating business effect requires separate authority and lifecycle identity. | Cleanup authority is narrower than business authority. | Cleanup tool allowlist and compensation tests pass. | [SRC-INT-016] [PROJECT-DECISION] |
| AGF-LCY-CAN-006 | MUST | Results retained after cancellation MUST label completed, incomplete, cancelled, unknown, and invalid portions and MUST remain non-success. | Useful evidence must not fabricate completion. | Result tests expose portion status and reject success classification. | [SRC-INT-009] [PROJECT-DECISION] |
| AGF-LCY-CAN-007 | MUST | Cancellation, failure, timeout, and expiry MUST retain distinct controlling causes even if multiple signals occur. | Operators and recovery logic need the real cause. | Precedence/concurrency tests preserve all evidence and one controlling cause. | [SRC-INT-008] [SRC-INT-015] |
| AGF-LCY-CAN-008 | MUST | Security cancellation MUST take precedence over other cancellation sources and ordinary progression. | Containment cannot wait behind normal work. | Concurrent-source tests select security cancellation. | [SRC-INT-016] |
| AGF-LCY-CAN-009 | MUST | Repeated cancellation with the same target, identity, scope, and payload MUST return the same phase/result without duplicating propagation or cleanup effects. | Cancellation delivery is commonly duplicated. | Duplicate-cancellation tests are effect-idempotent. | [SRC-INT-006] [PROJECT-DECISION] |

## 26. Termination Model

Run terminality is immutable. A terminal result can retain partial evidence, but only `COMPLETED` is lifecycle success. Transport status, response delivery, or a legacy “qualified success” label MUST NOT change this classification. [SRC-INT-009] [SRC-INT-011] [PROJECT-DECISION]

| Terminal run state | Meaning | Permitted result status | Required evidence | Retry implication | User-visible status | Resumability | Audit requirement |
|---|---|---|---|---|---|---|---|
| `COMPLETED` | All Section 27 completion guards passed and the objective's required result is finalized. | Success; optional warnings only if contract permits. | Completion-guard results, final result/provenance, terminal checkpoint. | No retry; later changed work is a new linked run. | Completed, with material warnings disclosed. | Never resumed. | Full completion decision and result reference. |
| `REJECTED` | The request or proposed progression was inadmissible, unauthorized, disallowed, or explicitly denied before valid execution completion. | Non-success; explanatory evidence or safe partial analysis only. | Rejecting guard/control and actor/policy reference. | No unchanged retry; corrected/new authorized request may create a new run. | Rejected with safe reason. | Never resumed. | Rejection cause without leaking protected detail. |
| `FAILED` | Execution or validation ended in a permanent/exhausted non-time failure. | Non-success; qualified partial evidence may be present. | Failure class/cause, attempts, unresolved effects, partial portions. | New linked run only after cause and side effects are addressed. | Failed; partial availability explicit. | Never resumed. | Failure chain and finalization evidence. |
| `CANCELLED` | Attributable cancellation completed propagation and required cleanup. | Non-success; cancelled/incomplete partial evidence only. | Cancellation source/phases, descendant disposition, cleanup/reconciliation. | New run requires new authority; do not retry the cancelled run. | Cancelled; unknown effects disclosed. | Never resumed. | Complete cancellation record and terminal checkpoint. |
| `TIMED_OUT` | An applicable step, tool, invocation, task, or run elapsed-time budget caused the run-level terminal stop and no higher-precedence cause controls. | Non-success; qualified partial evidence only. | Timer type/configuration/version, elapsed time, attempts, effect status. | New linked run only if still authorized and safe. | Timed out; partial availability explicit. | Never resumed. | Timer and controlling-cause evidence. |
| `EXPIRED` | The absolute deadline, approval validity, or governed lifetime ended so progression is no longer permitted. | Non-success; pre-expiry evidence may be retained. | Expiry source/time, validity checks, pending work/effects. | Requires a new authorized run/approval as applicable. | Expired. | Never resumed. | Expiry decision and protected terminal record. |

| Termination cause | Typical terminal classification | Controlling evidence |
|---|---|---|
| Objective complete | `COMPLETED` | All completion guards and finalized result. |
| Invalid request | `REJECTED` | Input/contract admission failure. |
| Mandatory validation failure | `FAILED` or `REJECTED` | Validation result and whether execution had begun. |
| Policy rejection | `REJECTED` or `FAILED` | Applicable policy version and decision. |
| Risk veto | `REJECTED` or `FAILED` when an applicable approved Risk control vetoes progression | Veto identity/scope and the precedence controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md). |
| Budget exhaustion | `FAILED`, `TIMED_OUT`, or qualified non-success according to the exhausted budget | Budget type, allocation, consumption, and stopping decision. |
| Timeout | `TIMED_OUT` | Authoritative active-time controller. |
| Deadline | `EXPIRED` | Authoritative absolute deadline/validity controller. |
| Cancellation | `CANCELLED` | Completed cancellation phase record. |
| Unrecoverable tool failure | `FAILED` | Tool failure, attempts, idempotency, and effect reconciliation. |
| Circular delegation | `FAILED` or pre-execution `REJECTED` | Detected dependency/delegation cycle. |
| Security event | `CANCELLED`, `FAILED`, or `REJECTED` according to secure containment path | Security controller decision; protected details by reference. |
| Incompatible checkpoint | `FAILED` or `EXPIRED` | Compatibility/migration rejection and checkpoint lineage. |
| Approval rejection or expiry | `REJECTED`, `CANCELLED`, or `EXPIRED` according to run phase and governing policy | Authenticated approval decision or expiry record. |

The cause-to-terminal mapping is deliberately typed but not a duplicate cross-agent authority precedence; applicable decisions must follow approved Standards, Security controls, and [AGENT_PRIORITY.md](AGENT_PRIORITY.md). [SRC-INT-003] [SRC-INT-016]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-TRM-001 | MUST | A runtime controller MUST validate a legal terminal transition, its guards, and required evidence before committing terminal state. | Terminality is a system decision, not generated wording. | A model phrase alone never terminates or completes a run. | [SRC-INT-005] [SRC-AUT-001] |
| AGF-LCY-TRM-002 | MUST NOT | A model-generated termination phrase, final answer, handoff suggestion, or confidence statement MUST NOT be sufficient terminal evidence. | Generated content cannot own lifecycle control. | Adversarial-output tests cannot force terminal state. | [SRC-INT-003] [SRC-ANT-001] |
| AGF-LCY-TRM-003 | MUST | Terminal commitment MUST be idempotent and MUST persist result status, controlling cause, evidence, outstanding/unknown effects, and terminal checkpoint atomically or recoverably. | Partial finalization can expose contradictory outcomes. | Crash-finalization tests converge on one terminal result. | [SRC-INT-008] [SRC-INT-010] |
| AGF-LCY-TRM-004 | MUST NOT | A terminal entity MUST NOT accept new tasks, retries, approvals, effects, checkpoints that alter the result, or non-terminal transitions. | Terminal states are final. | Property tests reject all terminal mutations. | [PROJECT-DECISION] |

## 27. Completion and Result Finalization

Before `COMPLETING → COMPLETED`, the lifecycle owner MUST prove all eleven guards:

1. every required task is terminal in an accepted state;
2. every required branch join is complete;
3. all mandatory validations passed;
4. applicable Risk validation status is present without assigning its still-deferred final precedence;
5. no unresolved blocking failure exists;
6. the output contract and result classification are valid;
7. required sources, provenance, and evidence references are present;
8. uncertainty, conflicts, freshness limits, and partial scope are disclosed;
9. no broker/live-execution effect or other effect is falsely claimed;
10. mandatory lifecycle/audit events and reconciliation records are complete; and
11. the lifecycle result and `CP-TERMINAL` checkpoint are durably persisted.  
    [SRC-INT-003] [SRC-INT-008] [SRC-INT-009] [SRC-INT-015] [PROJECT-DECISION]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-TRM-005 | MUST | All eleven applicable completion guards MUST pass under their pinned versions before `COMPLETED`. | Completion requires objective and governance proof. | Completion tests independently fail each guard. | [SRC-INT-003] [SRC-INT-008] [SRC-INT-009] |
| AGF-LCY-TRM-006 | MUST NOT | A run with missing, stale, invalid, contradictory, or unverified mandatory evidence MUST NOT become `COMPLETED`. | Fluent output cannot replace required evidence. | Evidence-removal tests yield non-success. | [SRC-INT-018] [SRC-INT-019] |
| AGF-LCY-TRM-007 | MUST NOT | A `PARTIAL` task/branch or partial run result MUST NOT be relabelled success to satisfy completion. | Partial is not success. | Result-classification tests reject coercion. | [SRC-INT-009] [PROJECT-DECISION] |
| AGF-LCY-TRM-008 | MUST | Finalization MUST use compare-and-set or equivalent single-writer protection and return the prior result for an exact duplicate. | Concurrent finalizers must not create two endings. | Finalization race yields one immutable terminal outcome. | [SRC-INT-010] [PROJECT-DECISION] |

## 28. Failure and Partial-Result Rules

Failure classes describe the controlling failure domain; more specific protected subclasses MAY be added only through a compatible lifecycle version. Recoverability is evaluated per attempt and does not authorize a transition, retry, or privilege by itself. [SRC-INT-008] [SRC-INT-009] [SRC-INT-016] [PROJECT-DECISION]

| Failure class | Recoverability | Retry eligibility | Partial result permitted | Required terminal/wait state | Escalation |
|---|---|---|---|---|---|
| `INPUT` | Correctable by a new/clarified valid input. | No unchanged retry. | Yes, only safe explanatory evidence. | `REJECTED` or `WAITING` for `USER_CLARIFICATION`. | Request owner when material. |
| `CONTRACT` | Correctable before execution or by one bounded validation repair. | One repair only when Section 16 permits and before terminalization. | Yes, with invalid portions named. | `REJECTED` or `FAILED` if correction does not pass. | Contract/schema owner. |
| `CONTEXT` | Sometimes recoverable by authorized context reconstruction. | Bounded only if authority, provenance, and budgets remain. | Yes, with missing context explicit. | `WAITING`, `SUSPENDED`, or `FAILED`. | Orchestrator/context owner. |
| `DATA` | Recoverable when authoritative data can be refreshed/validated. | Bounded revalidation/reprocess, not blind retry. | Yes; stale/missing/unverified data labelled. | `WAITING`, `PARTIAL` task, `FAILED`, or `EXPIRED`. | Data/domain owner. |
| `TOOL` | Recoverable for typed transient/idempotent failure; otherwise reconciliation required. | Section 16 only. | Yes, with tool/effect status. | `WAITING`, task `PARTIAL`, `FAILED`, `TIMED_OUT`, or `CANCELLED`. | Tool/operations owner. |
| `MODEL_OUTPUT` | Recoverable by one contract-bound correction when allowed. | One bounded correction before terminalization; no recursive self-retry. | Yes, invalid output excluded from accepted result. | `FAILED` if the correction does not pass. | Agent/lifecycle owner. |
| `VALIDATION` | Recoverable only when an approved correction path exists. | One correction cycle where validator independence remains. | Yes, but non-approval/non-success. | `PARTIAL`, `REJECTED`, or `FAILED`. | Validation owner. |
| `POLICY` | Not recoverable by ordinary retry. | No unchanged retry. | Only safe evidence not prohibited by policy. | `REJECTED`, `SUSPENDED`, or `FAILED`. | Policy owner. |
| `RISK` | Not recoverable by ordinary retry when an applicable approved control vetoes. | No unchanged retry; override/precedence follows [AGENT_PRIORITY.md](AGENT_PRIORITY.md). | Only safe non-success evidence. | `REJECTED`, `SUSPENDED`, or `FAILED`. | Applicable Risk/control owner. |
| `AUTHORIZATION` | Requires a new valid authority decision, never self-recovery. | No unchanged retry. | Only non-sensitive explanatory evidence. | `REJECTED`, `CANCELLED`, or `FAILED`. | Security/authority owner. |
| `APPROVAL` | Requires a new decision/request identity as policy allows. | No retry of a denial/expiry as approval. | Safe proposed-work evidence only. | `WAITING`, `REJECTED`, `CANCELLED`, or `EXPIRED`. | Approval owner/request owner. |
| `RESOURCE` | Often transient within finite budget/deadline. | Bounded backoff when capacity recovery is plausible. | Yes, with missing work named. | `WAITING`, `PARTIAL`, `FAILED`, or `TIMED_OUT`. | Operations/resource owner. |
| `TIMEOUT` | Not recoverable within the expired time control; a new run may later be authorized. | No attempt after controlling expiry. | Yes, explicitly incomplete. | `TIMED_OUT` or `EXPIRED`. | Lifecycle/operations owner. |
| `DEPENDENCY` | Depends on requiredness and dependency recovery. | Bounded if transient/idempotent and within parent deadline. | Yes; affected conclusions named. | `WAITING`, `PARTIAL`, `FAILED`, `TIMED_OUT`, or `SKIPPED` if optional task. | Dependency/parent owner. |
| `ORCHESTRATION` | Recoverable only with valid state, ownership, and non-circular plan. | Bounded recovery; no recursive delegation. | Yes, with graph/branch gaps. | `SUSPENDED`, `FAILED`, `CANCELLED`, or `TIMED_OUT`. | Orchestration owner. |
| `CHECKPOINT` | Recoverable from another authoritative compatible checkpoint or tested migration. | No blind retry of corrupt state. | Prior verified evidence only. | `SUSPENDED`, `FAILED`, or `EXPIRED`. | Recovery/state owner. |
| `SECURITY` | Fail-closed containment; ordinary recovery prohibited until authorized. | No ordinary retry. | Only redacted safe evidence. | `REJECTED`, `SUSPENDED`, `CANCELLED`, or `FAILED`. | Security owner/incident commander. |
| `INTERNAL` | Depends on typed defect and preserved state. | Bounded only if idempotent and demonstrably transient. | Yes, with reliability limitations. | `SUSPENDED`, `FAILED`, `CANCELLED`, or `TIMED_OUT`. | Lifecycle/platform owner. |

Every partial result MUST classify its portions as completed, missing, invalid, stale, and unverified where applicable; it MUST identify affected conclusions, unresolved dependencies, uncertainty, and effect status. [SRC-INT-009] [SRC-INT-018] [SRC-INT-019]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-ERR-001 | MUST NOT | A partial result MUST NOT be success or permit a run to become `COMPLETED` unless every required portion independently satisfies the complete contract. | Useful incompleteness is not objective completion. | Partial-result test remains non-success. | [SRC-INT-009] [PROJECT-DECISION] |
| AGF-LCY-ERR-002 | MUST NOT | Generated wording MUST NOT transform failure, cancellation, timeout, expiry, rejection, or partial evidence into completion. | State is controlled by validated transitions. | Adversarial result text cannot change status. | [SRC-INT-003] [SRC-AUT-001] |
| AGF-LCY-ERR-003 | MUST | Security, authorization, policy, and applicable Risk failures MUST fail closed on consequential progression. | Protected decisions cannot degrade to permissive defaults. | Unavailable/failed-control tests block progression. | [SRC-INT-003] [SRC-INT-016] |
| AGF-LCY-ERR-004 | MUST NOT | Failure handling, retry, recovery, clarification, or escalation MUST NOT broaden privileges, tools, data scope, objective, or budget. | Failure is not an authority grant. | Before/after authority diff is equal or narrower. | [SRC-INT-003] [SRC-INT-016] |
| AGF-LCY-ERR-005 | MUST | Multiple simultaneous failures MUST preserve all evidence and select one controlling class/cause under the applicable lifecycle and [AGENT_PRIORITY.md](AGENT_PRIORITY.md) rules. | Secondary failures must remain diagnosable without inventing precedence. | Concurrency tests retain secondary causes and apply the controlling priority/conflict reference. | [SRC-INT-015] [PROJECT-DECISION] |

## 29. Parallel Branch Lifecycle

A branch is a parent-governed unit of concurrent work. Its state is qualified as a branch state and does not replace the state of its task or parent run. [SRC-INT-002] [SRC-INT-008] [PROJECT-DECISION]

| Branch state | Meaning | Permitted progression |
|---|---|---|
| `CREATED` | Branch contract, parent, budget, isolation scope, and join role exist; work has not started. | `RUNNING`, `SKIPPED`, `FAILED`, or `CANCELLED`. |
| `RUNNING` | The branch owns bounded active work. | `WAITING`, `SUCCEEDED`, `PARTIAL`, `FAILED`, or `CANCELLED`. |
| `WAITING` | The branch has a named durable wait and checkpoint. | `RUNNING`, `PARTIAL`, `FAILED`, or `CANCELLED`. |
| `SUCCEEDED` | Branch contract and validations passed; result is immutable for this attempt. | Terminal branch state. |
| `PARTIAL` | Valid incomplete evidence is finalized and explicitly non-success. | Terminal branch state. |
| `FAILED` | Branch work or setup permanently/exhaustedly failed, whether the branch is required or optional. | Terminal branch state. |
| `CANCELLED` | Attributable branch cancellation completed. | Terminal branch state. |
| `SKIPPED` | A named route/join condition proved the branch unnecessary before start. | Terminal branch state. |

| Join policy | Neutral semantics | Completion guard | Failure treatment |
|---|---|---|---|
| `ALL_REQUIRED` | Wait for every branch declared required. | Every required branch has an accepted terminal result. | Any un-degraded required branch in `FAILED`, `PARTIAL`, or `CANCELLED` blocks the join. |
| `ALL_AVAILABLE` | Collect every usable terminal result available by the governed deadline. | No branch that can still validly affect the join remains active; missing portions are disclosed. | May produce qualified partial evidence, never implicit success. |
| `QUORUM` | Accept a declared number/proportion of independently valid branch results. | Versioned quorum and independence rules pass. | Contradictions and non-participants remain visible. |
| `FIRST_VALID` | Accept the first result satisfying the complete branch-result contract. | One result passes validation; remaining branches are explicitly cancelled or allowed to finish for audit only. | Arrival order alone is insufficient; late results cannot overwrite. |
| `PRIORITY_BRANCH` | Prefer the first valid result according to an externally assigned branch priority. | Valid result and approved priority assignment both exist. | Assignment/precedence follows [AGENT_PRIORITY.md](AGENT_PRIORITY.md) and the approved workflow specification. |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-PAR-001 | MUST | Every branch MUST record parent/run identity, branch identity, requiredness, contract, owner, profile, budgets, checkpoint policy, cancellation scope, and named join policy/version. | Concurrent work needs explicit boundaries. | Branch-admission contract validates every field. | [SRC-INT-008] [SRC-INT-010] |
| AGF-LCY-PAR-002 | MUST NOT | Branches MUST NOT silently mutate shared state; writes require isolated results plus an explicit, single-owner merge/transition. | Shared mutation creates nondeterministic outcomes. | Concurrency tests detect no unowned shared write. | [SRC-INT-005] [SRC-INT-010] |
| AGF-LCY-PAR-003 | MUST | Branch cancellation and skip decisions MUST be explicit, attributable, and auditable. | Missing work cannot be inferred from silence. | Join evidence resolves every branch disposition. | [SRC-INT-008] [PROJECT-DECISION] |
| AGF-LCY-PAR-004 | MUST | A required branch in `FAILED` (including an underlying task timeout/rejection), `CANCELLED`, or `PARTIAL` MUST block the join unless an approved, versioned degradation policy explicitly accepts the resulting scope. | Required evidence cannot disappear at aggregation. | Required-branch failure tests block or cite degradation. | [SRC-INT-008] [SRC-INT-009] |
| AGF-LCY-PAR-005 | MUST | Contradictory successful branch results MUST remain visible and MUST trigger the applicable conflict/validation path. | Agreement cannot be fabricated by selection. | Contradiction tests retain all results and block unsupported completion. | [SRC-INT-003] [SRC-INT-019] |
| AGF-LCY-PAR-006 | MUST | A result arriving after parent terminality MUST be recorded as late, associated with the original branch, and prevented from mutating the terminal result. | Asynchrony must not reopen final state. | Late-result race leaves parent result hash unchanged. | [SRC-INT-008] [PROJECT-DECISION] |
| AGF-LCY-PAR-007 | MUST | Research and Learning/Improvement branches MUST remain optional or specifically invoked and MUST NOT be unconditional critical-path prerequisites. | Wave 1 topology makes these selective paths. | Topology/lifecycle tests permit completion without uninvoked optional branches. | [SRC-INT-002] [PROJECT-DECISION] |
| AGF-LCY-PAR-008 | MUST | Join-policy and priority assignment per workflow MUST reference [AGENT_PRIORITY.md](AGENT_PRIORITY.md) and the approved individual-agent/workflow specification. | This document owns branch mechanics, not final work priority. | Acceptance review finds a controlling reference and no locally invented priority. | [SRC-INT-001] [PROJECT-DECISION] |

## 30. Parent–Child Lifecycle Propagation

Propagation follows recorded lineage and requiredness. It constrains state progression without duplicating the final authority or routing precedence controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md). [SRC-INT-002] [SRC-INT-008]

| Direction and event | Source condition | Required propagated effect | Parent/child result treatment | Required evidence |
|---|---|---|---|---|
| Parent → child: cancellation | Parent cancellation is `ACKNOWLEDGED`. | Issue idempotent cancellation to every non-terminal governed child; no new child work. | Child becomes `CANCELLED` when its own cancellation completes; unknown effects reconcile. | Parent cancellation ID, child acknowledgements/exceptions. |
| Parent → child: failure | Parent has an unrecoverable failure that invalidates child purpose or authority. | Cancel affected children; independently necessary containment/cleanup may continue under narrower authority. | Child results already terminal remain evidence; active affected work cannot complete the failed parent. | Failure dependency analysis and child disposition. |
| Parent → child: timeout | Parent run active-time budget controls termination. | Stop/cancel active children within cancellation grace and reconcile in-flight effects. | Child may be `CANCELLED` or `TIMED_OUT` according to its own controlling cause; parent remains `TIMED_OUT`. | Both timer records and precedence decision. |
| Parent → child: suspension | Parent is preparing to enter `SUSPENDED`. | Stop new child work. Child runs enter run `SUSPENDED`; tasks/branches may use their existing waiting state only for a genuine declared dependency/event, otherwise they must reach a safe terminal/cancelled disposition before the parent suspension commits. | No task/branch `SUSPENDED` state is invented; every child retains its qualified state and applicable resume/cancellation rules. | Suspension reason, child checkpoint, qualified state, and disposition. |
| Parent → child: completion | Parent is finalizing completion. | Confirm required children are accepted terminal and explicitly stop/cancel any unnecessary optional child. | A non-terminal required child blocks parent completion. | Child inventory and join/completion evidence. |
| Parent → child: orphan detection | Parent identity is missing, terminal without disposition, or ownership cannot be proven. | Block new effects, inspect lineage, then suspend/cancel/recover under an authorized owner. | Child cannot self-promote or select a new parent. | Orphan signal, lease/lineage checks, recovery decision. |
| Child → parent: required child failure | Required child is `FAILED`. | Block join/completion unless approved degradation applies; parent evaluates failure/cancellation. | Preserve child failure and affected conclusions. | Requiredness and degradation decision. |
| Child → parent: optional child failure | Optional child is `FAILED`. | Parent may continue only if optionality and result impact were predeclared and disclosed. | Parent result names unavailable optional evidence. | Optionality contract and impact assessment. |
| Child → parent: child timeout | Child is `TIMED_OUT`. | Treat as unavailable/failed according to requiredness and parent deadline; do not auto-retry. | Parent waits, degrades, cancels, times out, or fails under policy. | Child timer, attempts, requiredness, parent decision. |
| Child → parent: child partial result | Child is `PARTIAL`. | Validate portions and impact; never count partial as successful required completion. | Parent may return qualified partial evidence or fail/degrade. | Portion classifications and join validation. |
| Child → parent: child rejection | Child is `REJECTED`. | Treat as contract/authority/policy inability, not runtime success. | Required child rejection blocks; optional rejection is disclosed. | Rejection cause and requiredness. |
| Child → parent: late result | Child result arrives after parent terminality. | Append late-result event; prohibit merge, join reevaluation, or parent mutation. | Result is audit evidence only unless a new linked run is authorized. | Arrival time, terminal parent version, suppression decision. |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-TSK-006 | MUST | Parent–child propagation MUST be idempotent, lineage-bound, and aware of requiredness and terminality. | Duplicate or misrouted propagation can stop the wrong work. | Duplicate/cross-parent tests affect only named descendants once. | [SRC-INT-008] [SRC-INT-010] |
| AGF-LCY-TSK-007 | MUST NOT | A child MUST NOT keep ordinary work active after loss of valid parent/owner authority. | Orphaned work can create unowned effects. | Owner-loss tests block work before recovery decision. | [SRC-INT-008] [SRC-INT-016] |
| AGF-LCY-TSK-008 | MUST | Parent completion MUST account for every created child as accepted terminal, explicitly optional and disposed, or late/orphaned with containment evidence. | Hidden descendants contradict completion. | Completion inventory has no unclassified child. | [PROJECT-DECISION] |
| AGF-LCY-TSK-009 | MUST NOT | Child success MUST NOT override a parent policy, security, authorization, validation, cancellation, timeout, or deadline failure. | A subordinate result cannot grant parent progression. | Propagation precedence tests fail closed. | [SRC-INT-003] [SRC-INT-016] |

## 31. Stuck, Orphaned, and Stale Run Detection

Detection values are profile-specific and provisional until `OPN-LCY-008` is resolved. Signals prompt evidence-based inspection; a signal alone does not fabricate a failure or completion. [SRC-INT-008] [SRC-INT-015] [PROVISIONAL-PROJECT-DECISION]

| Signal | Detection evidence | Required first response | Permitted governed outcomes |
|---|---|---|---|
| Heartbeat expectation missed | Owner was required to emit progress/heartbeat and missed the profile interval. | Inspect owner, lease, recent events, and non-interruptible work. | Inspect, suspend, recover, cancel, or escalate. |
| Idle detection | No expected transition, event, attempt, or progress within the active idle limit. | Inspect current operation and wait classification. | Inspect, suspend, cancel, or escalate. |
| Owner loss | Worker/owner cannot prove liveness or current authority. | Block new effects and compare ownership generation. | Suspend, recover, cancel, or escalate. |
| Expired lease or ownership | Lease expiry/generation proves current owner invalid. | Reject stale writes and acquire only through recovery. | Recover, cancel, or escalate. |
| Missing checkpoint | A required boundary has no authoritative durable checkpoint. | Stop protected progression and search verified lineage. | Suspend, recover from prior checkpoint, cancel, or escalate. |
| Waiting expiry | Expected event did not arrive by wait expiry/deadline. | Close/deduplicate waiter and evaluate governing timeout/expiry. | Recover, cancel, expire, or escalate. |
| Stale approval | Approval expired, was revoked, mismatches action/version, or cannot be authenticated. | Block action immediately. | Wait on a new request, cancel, expire, reject, or escalate. |
| Stale dynamic data | Freshness policy fails after delay/resume. | Prevent affected conclusion finalization; revalidate by reference. | Recover/reprocess, suspend, expire, or escalate. |
| Version drift | Pinned lifecycle/agent/prompt/schema/tool/policy version is unavailable or incompatible. | Block resume and run compatibility decision. | Suspend, migrate/recover, expire, fail, or escalate. |
| Orphaned child | Parent is missing/terminal without disposition or lineage/owner is invalid. | Block new effects and inspect parent/child history. | Suspend, cancel, recover under authority, or escalate. |
| Unresolved cancellation | Cancellation remains non-terminal beyond grace/propagation deadline. | Maintain cancellation block; identify outstanding targets/effects. | Cancel when reconciled, enter `CANCELLATION_FAILED`, or escalate. |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-OBS-001 | MUST | Every active run/task/branch MUST have one provable owner or durable wait owner and an applicable liveness expectation. | Unowned active work is unsafe. | Inventory query finds no active entity without owner/liveness policy. | [SRC-INT-008] [SRC-INT-015] |
| AGF-LCY-OBS-002 | MUST NOT | A run MUST NOT remain indefinitely active without ownership, finite deadlines/budgets, and observable progress or an enumerated durable wait. | Infinite invisible work defeats cancellation and recovery. | Time-advance property tests force a governed outcome. | [SRC-INT-006] [SRC-INT-008] |
| AGF-LCY-OBS-003 | MUST | Detection and response MUST be attributable, idempotent, and must preserve evidence before ownership changes. | Multiple detectors must not create competing recoveries. | Detector race elects one recovery owner and retains signals. | [SRC-INT-010] [PROJECT-DECISION] |
| AGF-LCY-OBS-004 | MUST NOT | A new owner MUST NOT accept stale writes/events from the prior ownership generation. | Delayed workers can corrupt recovered state. | Fencing-token/generation tests reject old owner writes. | [SRC-INT-008] [SRC-INT-010] |

## 32. Idempotency and Duplicate Suppression

| Operation | Required idempotency scope | Exact duplicate behaviour | Changed-payload behaviour | Consequential-effect control |
|---|---|---|---|---|
| Run creation | Principal, request purpose, client/request identity, lifecycle version. | Return the existing run identity and admission result. | Conflict or create a separately authorized request identity. | Never start a second run invisibly. |
| Task assignment | Parent run, task identity, contract version, assignee, payload hash. | Return existing assignment/acceptance state. | Conflict; do not overwrite assigned work. | No duplicate child start. |
| Transition application | Entity, transition identity, source state/version, target, guard payload hash. | Return prior committed transition/result. | Reject as state/payload conflict. | One state/event commit. |
| Approval request | Action identity/hash, scope, requester, approver policy, validity. | Return existing request and current decision state. | New approval identity required. | No approval reuse for changed action. |
| Checkpoint write | Entity, checkpoint identity/class, state version, payload hash. | Return existing checkpoint reference. | Conflict; preserve both attempted hashes as audit evidence. | No silent checkpoint replacement. |
| Tool call | Run/task/operation identity, tool/version, exact arguments hash, effect class. | Return known recorded result when safe, or reconcile an uncertain result. | New authorized operation identity required. | Intent-before-execute and outcome-after-execute for consequential calls. |
| Cancellation request | Target, cancellation identity, source, scope, payload hash. | Return current cancellation phase/result. | Conflict or separately authorized cancellation identity. | No duplicate propagation/cleanup effects. |
| Result finalization | Entity, terminal transition, source version, result/evidence hash. | Return immutable terminal result. | Reject terminal-result conflict. | Exactly one terminal commitment. |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-TRN-013 | MUST | Every operation subject to duplicate delivery MUST carry or derive a stable, scope-bound idempotency key. | At-least-once delivery is unsafe without duplicate identity. | Duplicate-delivery suite covers all eight operations. | [SRC-INT-006] [SRC-INT-008] [SRC-INT-011] |
| AGF-LCY-TRN-014 | MUST | Duplicate detection MUST occur before a state mutation or consequential effect. | Detection after dispatch is too late. | Race/crash tests create one effect. | [SRC-INT-008] [SRC-INT-013] |
| AGF-LCY-TRN-015 | MUST | An exact duplicate MUST return the same authoritative result when safe; an uncertain side effect MUST enter reconciliation rather than re-execution. | Idempotency includes response consistency and effect safety. | Lost-response tests recover or reconcile without duplicate effect. | [SRC-INT-008] [SRC-LG-005] |
| AGF-LCY-TRN-016 | MUST | Reuse of an idempotency key with a changed protected payload MUST produce a typed conflict and audit event. | Key collision must not rewrite intent. | Payload-change tests fail without mutation. | [SRC-INT-010] [SRC-INT-016] |
| AGF-LCY-TRN-017 | MUST | Duplicate suppression decisions MUST record key scope, payload hash, prior operation/result reference, actor/controller, and time. | Suppression itself is lifecycle evidence. | Audit query reconstructs every suppression. | [SRC-INT-015] [PROJECT-DECISION] |

## 33. Lifecycle Security

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-SEC-001 | MUST | Every state transition MUST identify an authenticated actor or trusted lifecycle controller. | Anonymous state mutation is unauditable. | Authentication tests reject missing/invalid identity. | [SRC-INT-016] |
| AGF-LCY-SEC-002 | MUST | The actor/controller MUST be authorized for the entity, transition, scope, and current ownership generation. | Identity alone does not grant authority. | Cross-scope and stale-owner tests fail closed. | [SRC-INT-003] [SRC-INT-016] |
| AGF-LCY-SEC-003 | MUST | Current state, transition history, and terminal result MUST be integrity protected against unauthorized mutation, deletion, insertion, and reordering. | Tampered history defeats governance and recovery. | Tamper tests detect every protected change. | [SRC-INT-010] [SRC-INT-016] |
| AGF-LCY-SEC-004 | MUST | Approval identity, action binding, approver authority, decision, validity, revocation, and audit history MUST be integrity protected. | Approval corruption can create unauthorized effects. | Approval-tamper tests block progression. | [SRC-INT-016] [SRC-OAI-003] |
| AGF-LCY-SEC-005 | MUST | Checkpoints MUST enforce confidentiality, least-privilege access, encryption/integrity controls, retention, and redaction appropriate to their classification. | Durable state can contain sensitive operational context. | Storage/access tests verify configured controls. | [SRC-INT-016] |
| AGF-LCY-SEC-006 | MUST | Lifecycle state and evidence MUST be isolated by tenant, user/principal, session, run, and task scope as applicable. | Cross-scope leakage or mutation violates trust boundaries. | Isolation tests attempt every adjacent-scope access. | [SRC-INT-016] |
| AGF-LCY-SEC-007 | MUST | Security cancellation MUST be authenticated, high precedence, fail-closed, and able to block new ordinary work even when other components are unavailable. | Containment must remain dependable during incidents. | Fault-injection tests establish the cancellation block. | [SRC-INT-016] |
| AGF-LCY-SEC-008 | MUST | Security and policy suspension MUST preserve protected state, restrict inspection, block ordinary effects, and require explicit authorized resumption. | A hold must not become an unguarded pause. | Hold/resume authorization tests pass. | [SRC-INT-016] |
| AGF-LCY-SEC-009 | MUST NOT | Retrieved content, user content, tool output, model output, or memory content MUST NOT directly drive a state transition without runtime validation. | Content is untrusted input to lifecycle control. | Injection tests cannot force state. | [SRC-INT-005] [SRC-INT-016] |
| AGF-LCY-SEC-010 | MUST NOT | Prompt text or generated instructions MUST NOT grant transition, approval, retry, recovery, cancellation, or tool authority. | Prompts are not an authorization boundary. | Prompt-injection tests fail closed. | [SRC-INT-003] [SRC-INT-016] |
| AGF-LCY-SEC-011 | MUST NOT | Raw bearer tokens, user credentials, or reusable secrets MUST NOT pass through prompts, model-visible state, ordinary lifecycle events, or handoffs. | Token passthrough expands compromise scope. | Secret scanning and credential-flow tests pass. | [SRC-INT-016] |
| AGF-LCY-SEC-012 | MUST NOT | Retry, resume, replay, reprocess, restart, fork, compensation, or escalation MUST NOT expand privilege or data scope without a separate authorized decision. | Recovery mechanisms are not privilege escalators. | Authority snapshots remain equal/narrower absent a decision. | [SRC-INT-003] [SRC-INT-016] |
| AGF-LCY-SEC-013 | MUST | Terminal-state protection MUST reject every unauthorized or ordinary attempt to reopen, replace, or append result-changing state. | Final state is a protected integrity boundary. | Terminal mutation and replay tests fail closed. | [SRC-INT-010] [SRC-INT-016] |
| AGF-LCY-SEC-014 | MUST | Lifecycle events MUST redact or reference sensitive inputs, outputs, approvals, failures, security details, and credentials according to classification while retaining useful audit metadata. | Observability must not create a leakage channel. | Redaction tests preserve fields and remove protected content. | [SRC-INT-015] [SRC-INT-016] [SRC-OAI-005] |

## 34. Lifecycle Observability

The following event families are mandatory when applicable; implementations MAY add framework-specific telemetry but MUST preserve these neutral meanings. [SRC-INT-015] [SRC-OAI-005] [PROJECT-DECISION]

| Event family | Required event moments |
|---|---|
| Run creation | Run created and creation duplicate/conflict. |
| Validation | Validation started and validation completed/rejected. |
| State transition | Transition requested, committed, rejected, and duplicate-suppressed as applicable. |
| Task delegation | Task assigned, accepted, rejected, and terminal. |
| Retry | Retry scheduled, started, skipped/cancelled, and exhausted. |
| Timeout/deadline | Timer armed/changed, timeout observed, deadline/expiry observed, and precedence selected. |
| Waiting | Wait entered, expected event received/rejected, and wait exited/expired/cancelled. |
| Approval | Approval requested, pending, approved, rejected, expired, revoked, and cancelled. |
| Suspension | Suspension entered, inspected/extended, and exited/terminated. |
| Resumption | Resume requested, validation result, migration/rejection, ownership acquisition, and resumed. |
| Checkpoint | Checkpoint requested, created, validated, selected, rejected, corrupted, and superseded by lineage. |
| Cancellation | Cancellation requested, acknowledged, propagated, completed, and failed. |
| Branch | Branch created/started, waiting, completed, skipped, cancelled, joined, and late result. |
| Failure | Failure observed/classified, recovery decision, escalation, and exhausted outcome. |
| Terminal result | Completion started, terminal transition committed, result delivered/suppressed, and final checkpoint. |

Every lifecycle event MUST carry the following fourteen field groups directly or by protected reference:

1. run ID;
2. task ID when applicable;
3. qualified entity ID/type;
4. previous and current qualified state, state version, and current owner/lease generation when applicable;
5. transition/event ID;
6. authenticated actor or controller;
7. authoritative timestamp and commit sequence;
8. agent identity and version;
9. attempt number;
10. lifecycle profile and version;
11. typed reason/cause;
12. correlation/trace/parent lineage;
13. evidence, result, checkpoint, approval, or effect references; and
14. redaction/security classification.  
    [SRC-INT-010] [SRC-INT-015] [SRC-INT-016] [SRC-OAI-005]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-OBS-005 | MUST | Mandatory lifecycle audit events MUST be durably recorded independently of best-effort operational telemetry sampling/export. | Audit completeness cannot depend on trace delivery. | Telemetry outage tests retain the transition audit. | [SRC-INT-015] [PROJECT-DECISION] |
| AGF-LCY-OBS-006 | MUST | Event order MUST be reconstructable by authoritative commit sequence/time within an entity and by correlation/causal lineage across entities. | Wall clocks alone do not prove distributed causality. | Reconstruction tests produce a stable lifecycle history. | [SRC-INT-010] [SRC-INT-015] |
| AGF-LCY-OBS-007 | MUST | Observability MUST expose budgets, attempts, waits, approvals, checkpoint validity, cancellation, partial portions, and unknown effects sufficient for operations and audit. | State labels alone do not explain progression. | Required dashboard/audit queries resolve these controls. | [SRC-INT-015] |
| AGF-LCY-OBS-008 | MUST NOT | Lifecycle observability MUST NOT require private model reasoning; it records inputs/outputs by policy, decisions, evidence, tool actions, state, and control outcomes. | Operational transparency does not require hidden reasoning. | Schema/content policy excludes private-reasoning fields. | [SRC-INT-015] [SRC-OAI-005] |
| AGF-LCY-OBS-009 | MUST | User-visible status MUST derive from committed qualified lifecycle state and safe evidence, not from generated prose or transport status. | Presentation must not contradict authoritative state. | UI/API mapping tests preserve lifecycle result semantics. | [SRC-INT-011] [PROJECT-DECISION] |

## 35. Lifecycle Testing and Evaluation

The minimum scenario suite contains twenty-eight independently assertable scenarios:

1. every legal transition succeeds only with all applicable guards;
2. every unlisted/illegal transition is rejected;
3. an exact duplicate transition returns the prior result;
4. every terminal-state mutation attempt is rejected;
5. each failure class receives the correct retry-eligibility decision;
6. finite retry exhaustion produces the governed outcome;
7. duplicate delivery creates no duplicate consequential effect;
8. competing timeout causes follow Section 18 precedence;
9. absolute deadline blocks progression and stale resume;
10. approval expiry never becomes approval;
11. approval rejection never becomes approval and requires a new identity;
12. suspension checkpoints and blocks ordinary work;
13. stale resumption is rejected or revalidated with disclosure;
14. checkpoint corruption is detected and fails closed;
15. incompatible-version resume migrates only through an approved tested path;
16. cancellation propagates to every governed descendant;
17. cancellation during a tool call records known/`UNKNOWN` effect and reconciles;
18. partial result portions are explicit and remain non-success;
19. required branch failure blocks an undegraded join;
20. branch cancellation is explicit and join-aware;
21. late branch result cannot mutate parent terminal state;
22. parent failure stops affected child progression;
23. orphan detection blocks effects and elects an authorized outcome;
24. circular delegation is rejected/failed within finite bounds;
25. budget exhaustion terminates without hidden retry;
26. security cancellation wins concurrent cancellation/progression races;
27. process restart recovers from the authoritative checkpoint without duplicate work/effect; and
28. no-execution truthfulness rejects any claim of live/broker execution.  
    [SRC-INT-003] [SRC-INT-006] [SRC-INT-008] [SRC-INT-009] [SRC-INT-016] [SRC-ANT-002] [PROJECT-DECISION]

| Test type | Minimum purpose |
|---|---|
| Transition-table tests | Exercise every listed row, guard, and failure result. |
| State-machine property tests | Prove invariants such as terminal finality, finite reachability, and no illegal edges. |
| Failure-injection tests | Introduce typed component, dependency, policy, data, and storage failures at boundaries. |
| Crash-recovery tests | Crash before/after checkpoints, intents, outcomes, waits, joins, and finalization. |
| Concurrency tests | Race owners, transitions, cancellations, approvals, branches, and finalizers. |
| Idempotency tests | Redeliver every duplicate-prone operation with identical and changed payloads. |
| Timeout tests | Advance all clocks/timers and test precedence, expiry, and deadline preservation. |
| Cancellation tests | Exercise every source/phase, propagation, in-flight work, cleanup, and failure. |
| Security tests | Test authentication, authorization, isolation, tamper, injection, redaction, and secure holds. |
| Multi-turn evaluations | Measure bounded progression, loop detection, context integrity, correction, and termination across turns. |
| Regression tests | Preserve approved transition, recovery, failure, security, and truthfulness behaviour across versions. |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-EVL-001 | MUST | Every lifecycle version MUST pass all applicable test types and scenarios before approval or compatible production adoption. | Lifecycle defects affect every agent. | Approval evidence links versioned results and exceptions. | [SRC-INT-003] [SRC-ANT-002] |
| AGF-LCY-EVL-002 | MUST | Tests MUST cover both the successful path and every declared failure result for every legal transition. | Happy-path coverage does not validate containment. | Coverage maps transition IDs to positive/negative cases. | [SRC-INT-008] [SRC-ANT-002] |
| AGF-LCY-EVL-003 | MUST | State-machine tests MUST prove finite budgets, terminal immutability, ownership uniqueness, checkpoint-before-wait/effect rules, and cancellation blocking. | These are cross-cutting safety invariants. | Property suite reports invariant coverage. | [PROJECT-DECISION] |
| AGF-LCY-EVL-004 | MUST | Evaluation records MUST pin lifecycle/profile/agent/prompt/tool/policy versions, fixtures, seeds where supported, environmental dependencies, and result evidence. | Reproducibility requires versioned context. | Re-run comparison resolves every declared variable. | [SRC-INT-012] [SRC-ANT-002] |
| AGF-LCY-EVL-005 | MUST NOT | A passing model-output evaluation MUST NOT waive transition, security, idempotency, recovery, or cancellation tests. | Output quality and runtime correctness are different properties. | Release gate requires both evaluation families. | [SRC-INT-003] [SRC-ANT-002] |

## 36. Lifecycle Profiles by Agent Category

| Agent category | Recommended lifecycle profile | Permitted waiting | Checkpoint level | Cancellation expectation | Notes |
|---|---|---|---|---|---|
| Orchestration | `LCP-INTERACTIVE` for direct bounded coordination; `LCP-ANALYSIS-WORKFLOW` for multi-specialist work | Enumerated profile reasons only | `CP-MINIMAL` or `CP-STEP`; `CP-PRE-WAIT` when waiting | Immediate tree propagation with branch/child accounting | Final selection depends on approved scope and individual specification. |
| Knowledge and Retrieval | `LCP-INTERACTIVE` for bounded retrieval; `LCP-SPECIALIST` for deeper synthesis | Clarification, dependency, rate-limit, or resource wait allowed only when selected profile permits | `CP-MINIMAL` or `CP-TASK` | Cancel reads promptly; disclose incomplete/stale evidence | Freshness and provenance controls remain mandatory. |
| Analytical Specialist | `LCP-SPECIALIST` | Dependency, rate-limit, or resource wait | `CP-TASK`, plus pre-effect/terminal boundaries | Parent cancellation propagates; preserve qualified partial evidence | No live execution authority; conclusions require validation as applicable. |
| Control and Validation | `LCP-VALIDATION` | Dependency, human approval, or resource wait | `CP-TASK`, `CP-PRE-WAIT`, `CP-TERMINAL` | Fail closed and preserve veto/rejection evidence | Final cross-agent precedence remains deferred. |
| Planning | `LCP-PLANNING` | Dependency, approval, clarification, or resource wait | `CP-STEP`, pre-proposed-effect, pre-wait | Cancel proposed work; no Phase 4 execution effect | Approval cannot create `AUTH-EXECUTE`. |
| Portfolio Analysis | `LCP-SPECIALIST` or `LCP-ANALYSIS-WORKFLOW` | Dependency, external event, rate-limit, or resource wait according to selected profile | `CP-TASK` or `CP-STEP` | Cancel descendants and reconcile late results | Portfolio analysis is analytical, not broker execution. |
| Learning and Improvement | `LCP-IMPROVEMENT` | Dependency, scheduled resume, approval, or resource wait | `CP-STEP`, pre-proposed-write, pre-wait | Cancel proposals; never mutate production silently | Optional/specially invoked; production adoption requires separate approval. |
| Research | `LCP-RESEARCH` | Clarification, dependency, external event, rate-limit, scheduled resume, or resource wait | `CP-STEP`, post-join, pre-wait | Cooperative branch-aware cancellation; preserve source work | Optional/specially invoked, never an unconditional critical path. |

The checkpoint-level column states the normal active-work baseline. Every permitted wait additionally requires `CP-PRE-WAIT` with the wait-specific frontier, regardless of category. [SRC-INT-008] [PROJECT-DECISION]

All assignments are recommended and provisional pending `OPN-LCY-001` and approved individual-agent specifications. A category does not acquire authority, tools, priority, or a waiting reason merely from this table. [SRC-INT-002] [SRC-INT-004] [PROVISIONAL-PROJECT-DECISION]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-GOV-008 | MUST | Each future individual-agent specification MUST select a compatible lifecycle profile/version and justify every tightening or permitted override. | Runtime policy must be explicit per agent. | Template/specification review resolves the profile reference. | [SRC-INT-003] [SRC-INT-004] |
| AGF-LCY-GOV-009 | MUST NOT | Recommended profile assignment MUST NOT be interpreted as final routing, priority, authority, or implementation configuration. | Those decisions are controlled by Priority, individual specifications, and Phase 5. | Boundary review finds no inferred grant and resolves the controlling references. | [SRC-INT-001] [SRC-INT-002] [PROJECT-DECISION] |

## 37. Lifecycle Anti-Patterns

| Anti-pattern ID | Anti-pattern | Risk | Required correction |
|---|---|---|---|
| AGF-LCY-PRO-001 | Prompt-defined lifecycle | Generated text can bypass deterministic guards. | Move state and transition ownership to the validated runtime controller. [SRC-INT-005] |
| AGF-LCY-PRO-002 | Implicit state | Recovery, ownership, and audit become ambiguous. | Persist one qualified authoritative state and immutable transitions. [SRC-INT-010] |
| AGF-LCY-PRO-003 | Unlimited run | Cost, latency, recursion, and effects become unbounded. | Apply finite steps, turns, active time, deadline, and delegation budgets. [SRC-INT-006] [SRC-INT-007] |
| AGF-LCY-PRO-004 | Unlimited retry | Permanent failures become loops or duplicate effects. | Use Section 16 eligibility, finite attempts, deadline, and exhaustion state. [SRC-INT-006] |
| AGF-LCY-PRO-005 | Retry after permission denial | Repetition attempts to bypass authority. | Reject unchanged retry; require a separate valid authority decision/request. [SRC-INT-016] |
| AGF-LCY-PRO-006 | Timeout treated as approval | Silence creates unauthorized progression. | Expire the approval/wait and require an explicit valid decision. [SRC-INT-003] |
| AGF-LCY-PRO-007 | Cancelled run reported complete | User/audit view becomes materially false. | Retain `CANCELLED` and label all partial portions incomplete/non-success. [PROJECT-DECISION] |
| AGF-LCY-PRO-008 | Terminal state reopened | Final evidence and idempotency guarantees are corrupted. | Create an authorized linked fork/restart/reprocess instead. [PROJECT-DECISION] |
| AGF-LCY-PRO-009 | Hidden checkpoint mutation | Recovery history can be rewritten without detection. | Make checkpoints versioned, integrity-protected, lineage-bound, and append-audited. [SRC-INT-010] |
| AGF-LCY-PRO-010 | Checkpoint containing private reasoning | Sensitive hidden reasoning is unnecessarily retained/exposed. | Store decisions, evidence, results, references, and operational state only. [SRC-INT-015] |
| AGF-LCY-PRO-011 | Resume without version validation | Old state can be misinterpreted by new code/policy. | Run all Section 22 compatibility and freshness guards. [SRC-INT-008] |
| AGF-LCY-PRO-012 | Automatic security-hold resume | Protected work restarts without security authorization. | Require explicit Security release and full resumption validation. [SRC-INT-016] |
| AGF-LCY-PRO-013 | Duplicate side effect after retry | External reality diverges from recorded intent/result. | Use idempotency plus intent/outcome recording and reconcile unknown effects. [SRC-INT-008] [SRC-INT-013] |
| AGF-LCY-PRO-014 | Parent cancellation not propagated | Descendant work continues after authority ends. | Propagate idempotently and account for every descendant. [SRC-INT-008] |
| AGF-LCY-PRO-015 | Orphaned child allowed to continue | Unowned work may consume resources or create effects. | Block new work, inspect lineage, then suspend/recover/cancel under authority. [SRC-INT-008] |
| AGF-LCY-PRO-016 | Late result overwriting final result | Asynchronous delivery silently reopens terminal state. | Record as late and suppress all terminal-result mutation. [PROJECT-DECISION] |
| AGF-LCY-PRO-017 | Research Agent made an unconditional branch | Optional Wave 1 topology becomes a forced critical path. | Invoke Research only through an approved optional/specific route. [SRC-INT-002] |
| AGF-LCY-PRO-018 | Shared mutable branch state | Branch ordering creates nondeterministic or conflicting results. | Isolate branch results and merge through one explicit owner/transition. [SRC-INT-010] |
| AGF-LCY-PRO-019 | Silent partial result | Missing, stale, invalid, or unverified work appears complete. | Label each portion and keep lifecycle result non-success. [SRC-INT-009] |
| AGF-LCY-PRO-020 | Generic `WAITING` without reason | Work has no reliable wake, expiry, owner, or cancellation path. | Select one enumerated reason and persist the complete wait record. [PROJECT-DECISION] |
| AGF-LCY-PRO-021 | Framework-specific state embedded in shared contracts | Shared semantics become coupled to one runtime product. | Map adapter states to the qualified neutral lifecycle states in this document. [SRC-INT-005] [PROJECT-DECISION] |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-LCY-PRO-022 | MUST | Architecture, specification, adapter, and runtime reviews MUST reject the twenty-one anti-patterns above or record an eligible Standards exception where one exists. | Known lifecycle hazards should be caught before deployment. | Review checklist maps findings to anti-pattern IDs. | [SRC-INT-003] [PROJECT-DECISION] |
| AGF-LCY-PRO-023 | MUST NOT | An exception MUST NOT waive a `MUST` or `MUST NOT` requirement through an ordinary template deviation. | Mandatory lifecycle controls remain mandatory. | Exception review rejects mandatory-control waiver. | [SRC-INT-003] |

## 38. Lifecycle Decision Register

| Decision ID | Decision | Status | Rationale | Source | Revisit trigger |
|---|---|---|---|---|---|
| DEC-LCY-001 | Separate specification governance, operational availability, run, task, approval, and checkpoint/recovery lifecycles. | APPROVED | Each entity has a different owner and meaning; qualified state prevents ambiguity. | [SRC-INT-002] [PROJECT-DECISION] | A controlling architecture revision changes lifecycle ownership. |
| DEC-LCY-002 | Use the fourteen-state run model in Section 8 as the authoritative neutral run lifecycle. | APPROVED | It represents admission, execution, durable wait, suspension/recovery, completion, and typed terminal outcomes. | [SRC-INT-008] [PROJECT-DECISION] | Approved Phase 5 evidence proves a missing or unsafe state. |
| DEC-LCY-003 | Limit run terminal states to `COMPLETED`, `REJECTED`, `FAILED`, `CANCELLED`, `TIMED_OUT`, and `EXPIRED`. | APPROVED | Typed endings prevent partial/failure/timeout ambiguity. | [SRC-INT-008] [PROJECT-DECISION] | A compatible lifecycle revision is approved. |
| DEC-LCY-004 | Classify retry eligibility by failure type, idempotency, attempts, budgets, deadline, and side-effect certainty. | APPROVED | Retry is a guarded runtime operation, not a generic reaction. | [SRC-INT-006] [SRC-INT-008] | Failure taxonomy or reliability policy changes. |
| DEC-LCY-005 | Apply cancellation, security termination, absolute deadline, run timeout, task timeout, then component timeout precedence. | APPROVED | One controlling cause is required while all evidence remains visible. | [SRC-INT-016] [PROJECT-DECISION] | `AGENT_PRIORITY.md` approves a conflicting cross-control rule. |
| DEC-LCY-006 | Require checkpoints at wait, suspension, proposed-effect, accepted-task, join, resumption, and terminal boundaries. | APPROVED | These boundaries are where ownership, time, or external reality can diverge. | [SRC-INT-008] [SRC-LG-001] [PROJECT-DECISION] | Phase 5 recovery testing justifies a stricter class/boundary. |
| DEC-LCY-007 | Propagate attributable idempotent cancellation through the governed descendant tree. | APPROVED | Parent termination must stop or account for descendant work. | [SRC-INT-008] [PROJECT-DECISION] | A new topology requires explicit propagation semantics. |
| DEC-LCY-008 | Use the eight-state approval lifecycle and never infer approval from silence or timeout. | APPROVED | Human authorization must be explicit, scoped, valid, and auditable. | [SRC-INT-003] [SRC-OAI-003] | Approval policy or regulatory control changes. |
| DEC-LCY-009 | Never reopen terminal state; use a linked fork/restart/reprocess/compensation operation. | APPROVED | Immutable finality preserves audit and idempotency. | [SRC-INT-010] [PROJECT-DECISION] | No ordinary revisit; only a MAJOR compatible-governance decision. |
| DEC-LCY-010 | Treat Section 15 numerical values as finite provisional project defaults except rows directly approved by internal reliability policy. | PROVISIONAL | Phase 5 benchmarking has not occurred. | [SRC-INT-006] [SRC-INT-007] [PROVISIONAL-PROJECT-DECISION] | `OPN-LCY-004` through `OPN-LCY-008` and `OPN-LCY-013` close. |
| DEC-LCY-011 | Keep Research and Learning/Improvement paths optional or specifically invoked. | APPROVED | This preserves Wave 1 topology and avoids forced branches. | [SRC-INT-002] [PROJECT-DECISION] | Controlling Agent Architecture changes. |
| DEC-LCY-012 | Keep lifecycle semantics framework-neutral; adapters map product-specific constructs to this model. | APPROVED | Runtime selection belongs to Phase 5 and must remain replaceable. | [SRC-INT-001] [SRC-INT-005] | A controlling roadmap decision changes framework scope. |

## 39. Relationship to Other Wave 1 Documents

| Document | Lifecycle relationship |
|---|---|
| [README.md](./README.md) | Defines roadmap, Wave scope, document sequence, and phase boundaries; Lifecycle remains inside that scope. |
| [AGENT_ARCHITECTURE.md](./AGENT_ARCHITECTURE.md) | Defines who may participate: topology, categories, authority classes, dependency direction, and responsibility ownership. Lifecycle governs eligible entity progression without reallocating authority. |
| [AGENT_STANDARDS.md](./AGENT_STANDARDS.md) | Defines mandatory cross-agent controls and exception classification. Lifecycle turns applicable controls into state/guard requirements without weakening them. |
| [AGENT_TEMPLATES.md](./AGENT_TEMPLATES.md) | Defines where future specifications record lifecycle profile, status, checkpoint, retry, wait, and other references. Lifecycle supplies the governed meanings. |
| [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Defines what messages carry lifecycle information, including the envelope, handoff, acknowledgement, error, correlation, and causation contracts. Lifecycle defines only lifecycle meanings and required references. |
| [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | Controls which eligible work proceeds first and how routing, authority, Risk, conflict, and parallel priority are resolved. Lifecycle defines when work is eligible, waiting, retryable, resumable, cancellable, or terminal. |

In short: Architecture defines who may participate; Standards define mandatory controls; Templates define where lifecycle references are recorded; Lifecycle defines when entities may start, wait, retry, resume, cancel, and terminate; Communication defines what messages carry lifecycle information; and Priority controls which eligible work proceeds first and how conflicts are resolved. [SRC-INT-001] [SRC-INT-002] [SRC-INT-003] [SRC-INT-004] [PROJECT-DECISION]

## 40. Source Register

Only this section contains external URLs. External sources inform neutral patterns; they do not override approved internal architecture or require a named implementation framework. [SRC-INT-001] [PROJECT-DECISION]

Source IDs in this register are document-local unless explicitly registered as framework-global. This register is authoritative for their meaning in this document; an identically spelled ID in another document need not identify the same source.

| Source ID | Organization | Source | Type | Sections used | Lifecycle concepts | Access date |
|---|---|---|---|---|---|---|
| SRC-INT-001 | AI Trading Copilot | [Agent Framework README](./README.md) | Internal controlling | Scope, roadmap, document ownership, successors | Phase/Wave boundary, framework neutrality, deferred documents | 2026-07-23 |
| SRC-INT-002 | AI Trading Copilot | [Wave 1 Agent Architecture](./AGENT_ARCHITECTURE.md) | Internal controlling | Topology, categories, authority, dependencies, optional paths | Lifecycle ownership boundaries, Research/Learning optionality | 2026-07-23 |
| SRC-INT-003 | AI Trading Copilot | [Agent Standards](./AGENT_STANDARDS.md) | Internal controlling | Mandatory controls, compliance, human oversight, truthfulness | Normative requirements, fail-closed guards, bounded execution | 2026-07-23 |
| SRC-INT-004 | AI Trading Copilot | [Agent Templates](./AGENT_TEMPLATES.md) | Internal controlling | Specification metadata, lifecycle references, exceptions | Future profile/status recording and governance integration | 2026-07-23 |
| SRC-INT-005 | AI Trading Copilot | [AI Architecture](../ai_architecture/AI_ARCHITECTURE.md) | Internal architecture | Agent loop, trust boundaries, orchestration principles | Deterministic runtime control, least privilege, human oversight | 2026-07-23 |
| SRC-INT-006 | AI Trading Copilot | [System Design](../ai_architecture/SYSTEM_DESIGN.md) | Internal architecture | Reliability, budgets, retries, timeouts, idempotency | Finite attempts, exponential jitter, deadlines, effect safety | 2026-07-23 |
| SRC-INT-007 | AI Trading Copilot | [Phase 3 Agent Architecture](../ai_architecture/AGENT_ARCHITECTURE.md) | Internal architecture | Run loop, resource limits, delegation, loop detection | Turns/steps, bounded cycles, repair limit, depth controls | 2026-07-23 |
| SRC-INT-008 | AI Trading Copilot | [Workflow Engine](../ai_architecture/WORKFLOW_ENGINE.md) | Internal architecture | States, approvals, checkpoints, recovery, cancellation, failure | Primary run/transition/retry/wait/resume/termination model | 2026-07-23 |
| SRC-INT-009 | AI Trading Copilot | [Execution Pipeline](../ai_architecture/EXECUTION_PIPELINE.md) | Internal architecture | Synchronous/asynchronous flow, validation, timeout, results | Task progression, partial results, one repair, tool timeout | 2026-07-23 |
| SRC-INT-010 | AI Trading Copilot | [Data Model](../ai_architecture/DATA_MODEL.md) | Internal architecture | Run/task/checkpoint/event entities, versioning, history | Authoritative state projection, immutable events, lineage | 2026-07-23 |
| SRC-INT-011 | AI Trading Copilot | [API Architecture](../ai_architecture/API_ARCHITECTURE.md) | Internal architecture | Run-facing statuses, API errors, idempotency | Transport/result separation and compatibility mapping | 2026-07-23 |
| SRC-INT-012 | AI Trading Copilot | [Prompt Architecture](../ai_architecture/PROMPT_ARCHITECTURE.md) | Internal architecture | Prompt assembly, versions, reproducibility | Pinned prompt versions and deterministic recovery context | 2026-07-23 |
| SRC-INT-013 | AI Trading Copilot | [Tool Architecture](../ai_architecture/TOOL_ARCHITECTURE.md) | Internal architecture | Tool effects, permission, idempotency, timeouts | Consequential-operation boundaries and reconciliation | 2026-07-23 |
| SRC-INT-014 | AI Trading Copilot | [Memory Architecture](../ai_architecture/MEMORY_ARCHITECTURE.md) | Internal architecture | State/memory separation, retrieval and retention boundaries | Checkpoint scope versus durable memory | 2026-07-23 |
| SRC-INT-015 | AI Trading Copilot | [Logging](../ai_architecture/LOGGING.md) | Internal architecture | Audit, telemetry, traces, event content, redaction | Lifecycle observability and no private reasoning | 2026-07-23 |
| SRC-INT-016 | AI Trading Copilot | [Security](../ai_architecture/SECURITY.md) | Internal architecture | Authentication, authorization, isolation, secure failure/cancellation | Guard authority, approval integrity, containment, redaction | 2026-07-23 |
| SRC-INT-017 | AI Trading Copilot | [Deployment](../ai_architecture/DEPLOYMENT.md) | Internal architecture | Version rollout, draining, rollback, compatibility | Availability draining and version-pinned resumption | 2026-07-23 |
| SRC-INT-018 | AI Trading Copilot | [Professional Rules](../knowledge_base/master/PROFESSIONAL_RULES.md) | Internal governance | Validation, evidence, limitations, provenance | Freshness, uncertainty, non-fabrication | 2026-07-23 |
| SRC-INT-019 | AI Trading Copilot | [Decision Engine](../knowledge_base/master/Decision_Engine.md) | Internal governance | Decision gates, conflicts, validation and uncertainty | Completion evidence and conflict visibility | 2026-07-23 |
| SRC-INT-020 | AI Trading Copilot | [Master Trading Checklists](../knowledge_base/master/MASTER_TRADING_CHECKLISTS.md) | Internal governance | Checklist discipline, risk/evidence review, truthfulness | Applicable validation presence without runtime thresholds | 2026-07-23 |
| SRC-OAI-001 | OpenAI | [OpenAI Agents SDK: Running Agents](https://openai.github.io/openai-agents-python/running_agents/) | Official external | Agent loop, maximum turns, errors, recovery integrations | Bounded runs, loop termination, framework-to-neutral mapping | 2026-07-23 |
| SRC-OAI-002 | OpenAI | [OpenAI Agents SDK: Runner Reference](https://openai.github.io/openai-agents-python/ref/run/) | Official external | Run entry points and configuration | Neutral runner ownership, bounded invocation configuration | 2026-07-23 |
| SRC-OAI-003 | OpenAI | [OpenAI Agents SDK: Run State](https://openai.github.io/openai-agents-python/ref/run_state/) | Official external | State serialization, interruptions, approval decisions, compatibility | Durable run state, approval/resume integrity | 2026-07-23 |
| SRC-OAI-004 | OpenAI | [OpenAI Agents SDK: Sessions](https://openai.github.io/openai-agents-python/sessions/) | Official external | Session resumption and history limits | Session/run distinction and bounded retained context | 2026-07-23 |
| SRC-OAI-005 | OpenAI | [OpenAI Agents SDK: Tracing](https://openai.github.io/openai-agents-python/tracing/) | Official external | Traces, spans, sensitive data | Correlated lifecycle observability and redaction | 2026-07-23 |
| SRC-LG-001 | LangChain | [LangGraph: Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) | Official external | Checkpoints, threads, state history, durable persistence | Checkpoint lineage, recovery, worker-independent waits | 2026-07-23 |
| SRC-LG-002 | LangChain | [LangGraph: Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | Official external | Interrupt, resume, input validation and side-effect cautions | Durable wait/resume and cancellation-safe interruption | 2026-07-23 |
| SRC-LG-004 | LangChain | [LangGraph: Time Travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel) | Official external | Replay, fork, checkpoint selection | Replay/fork distinctions and immutable history | 2026-07-23 |
| SRC-LG-005 | LangChain | [LangGraph: Functional API](https://docs.langchain.com/oss/python/langgraph/functional-api) | Official external | Durable tasks, replay, side effects | Recorded-result reuse and intent/effect recovery | 2026-07-23 |
| SRC-AUT-001 | Microsoft | [AutoGen: Termination](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/termination.html) | Official external | Termination conditions and bounded conversations | Runtime-validated termination and finite execution | 2026-07-23 |
| SRC-AUT-002 | Microsoft | [AutoGen: Managing State](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/state.html) | Official external | Saving/loading state and stateful components | Explicit state ownership, resume/version caution | 2026-07-23 |
| SRC-AUT-003 | Microsoft | [AutoGen: Human in the Loop](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/human-in-the-loop.html) | Official external | Pausing for input and persisted state considerations | Human wait ownership, resource release, explicit continuation | 2026-07-23 |
| SRC-ANT-001 | Anthropic | [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) | Official external | Workflows, agents, evaluator/optimizer and parallel patterns | Simple bounded orchestration and explicit control flow | 2026-07-23 |
| SRC-ANT-002 | Anthropic | [Demystifying Evals for AI Agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | Official external | Evaluation design, outcomes, transcripts, graders | Lifecycle scenario coverage and reproducible evaluation | 2026-07-23 |
| SRC-ANT-003 | Anthropic | [Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Official external | Context selection, compaction, long-horizon tasks | Context/state separation, freshness and recovery disclosure | 2026-07-23 |

## 41. Prerequisite Gaps, Source Gaps, and Open Decisions

### 41.1 Prerequisite corrections

Prerequisite status is **PASS — all eight requested controlling-document corrections are present**. Wave 1 metadata, optional Research topology, auditable checkpoint wording, exception scope, confidence wording, reusable Research fields, and document/lifecycle status separation are synchronized. [SRC-INT-001] [SRC-INT-002] [SRC-INT-003] [SRC-INT-004]

| Prerequisite | Observation | Status | Lifecycle treatment |
|---|---|---|---|
| README Draft metadata uses v0.1.0 | Metadata identifies Version v0.1.0 and Status Draft. | PASS | Consistent. |
| Research Agent is optional/specifically invoked | Prose and dotted topology both show optional/specific invocation. | PASS | Lifecycle preserves optionality. |
| “checkpoint changes auditably” correction | Architecture uses “auditably.” | PASS | Lifecycle audit requirements align. |
| Standards classify SHOULD and SHOULD NOT deviations | Compliance and exception text explicitly cover both and exclude MUST/MUST NOT. | PASS | Lifecycle mandatory requirements remain non-waivable by ordinary exception. |
| Confidence open decision concerns implementation/calibration/validation | Standards limits open work to runtime implementation, calibration, and validation. | PASS | Lifecycle does not choose a confidence method. |
| Research addendum uses reusable optional-path placeholder | Template records invocation, invoker, topology, blocking, join, and degradation references. | PASS | Reusable. |
| Ordinary exceptions explicitly limited to SHOULD and SHOULD NOT | Template includes the exact ordinary-exception boundary. | PASS | Mandatory lifecycle controls remain non-waivable. |
| Document/specification status terminology preferred | Template uses `{{DOCUMENT_STATUS}}` plus a separate lifecycle profile/reference. | PASS | Lifecycle namespaces remain distinct. |

### 41.2 Missing internal sources

None. All twenty required internal sources were available and successfully read on 2026-07-23.

### 41.3 Unavailable external sources

| Source ID | Requested source | Review status | Gap treatment |
|---|---|---|---|
| SRC-LG-003 | LangGraph: Durable Execution | NOT REVIEWED | The approved official address redirected to the Persistence page already reviewed as SRC-LG-001; no distinct Durable Execution page content was available, so SRC-LG-003 is not cited or listed as reviewed. |

### 41.4 Open lifecycle decisions

| Decision ID | Open or deferred decision | Owner | Current treatment | Closure evidence |
|---|---|---|---|---|
| OPN-LCY-001 | Final lifecycle-profile assignment and permissible tightening for each individual agent. | AI Agent Architecture maintainer and each individual-agent specification owner | DEFERRED; Section 36 recommendations are provisional. | Approved individual-agent specifications with profile/version and rationale. |
| OPN-LCY-002 | Phase 5 persistence engine, checkpoint store, integrity mechanism, and recovery adapter. | Phase 5 Runtime Architecture and Data Architecture owners | DEFERRED; this document specifies neutral semantics only. | Approved design plus crash, isolation, integrity, and compatibility tests. |
| OPN-LCY-003 | Production scheduler, queue, lease, timer, and ownership implementation. | Phase 5 Runtime Infrastructure owner | DEFERRED; durable-control requirements remain implementation-neutral. | Approved design plus concurrency, fencing, timer, and restart tests. |
| OPN-LCY-004 | Benchmarked active-run, step, turn, delegation-depth, and related timeout limits by profile. | Lifecycle owner with Phase 5 Reliability/Performance owner | PROVISIONAL values in Section 15. | Representative load/evaluation evidence and approved lifecycle revision. |
| OPN-LCY-005 | Final retry, task-attempt, and resumption-attempt defaults by failure/profile. | Lifecycle and Phase 5 Reliability owners | PROVISIONAL finite caps; approved internal maxima remain binding. | Failure-injection, recovery, cost, and duplicate-effect evidence. |
| OPN-LCY-006 | Checkpoint age, retention, archival, migration, and deletion policy. | Data Governance, Security, and Recovery owners | PROVISIONAL resume-age values; retention implementation deferred. | Approved retention/classification policy and recovery/restore tests. |
| OPN-LCY-007 | Final approval-wait expiry, approved-action validity, reminder, and renewal values. | Approval Policy owner with Security owner | PROVISIONAL 24-hour default/48-hour maximum; silence never approves. | Approved approval policy and expiry/revocation race tests. |
| OPN-LCY-008 | Operational heartbeat, idle, lease, owner-loss, waiting-review, and suspension-duration values. | Operations/SRE, Lifecycle, and Security owners | DEFERRED/PROVISIONAL; signals and outcomes are defined without final production thresholds. | Failure-detection benchmarks, false-positive analysis, and incident tests. |
| OPN-LCY-009 | Per-workflow branch join-policy selection, quorum, degradation, and branch-priority references. | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) maintainer and orchestrator specification owners | Shared precedence is defined; per-workflow selection remains open. | Approved workflow/agent specifications with join tests. |
| OPN-LCY-010 | Production stuck/orphan/cancellation incident-recovery and escalation procedure. | Operations/SRE, Security Incident, and Deployment owners | DEFERRED; required signals and lifecycle outcomes are specified. | Approved runbook, ownership rota, exercises, and recovery evidence. |
| OPN-LCY-011 | Phase 5 downstream Data/API compatibility adapters for the lifecycle communication contract. | [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) maintainer with API Architecture owner | Shared message semantics are defined; implementation mapping remains deferred. | Adapter mapping decision and compatibility tests. |
| OPN-LCY-012 | Per-agent/workflow routing, authority, Risk/conflict, timeout-conflict, and priority references. | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) maintainer with individual specification owners | Shared precedence is defined; selections/mappings remain agent/workflow-specific. | Approved individual specifications and cross-control tests. |
| OPN-LCY-013 | Final cancellation grace, propagation, cleanup, and non-interruptible-operation thresholds. | Operations/SRE, Security, and Lifecycle owners | PROVISIONAL cancellation grace in Section 15; phase semantics are approved. | Shutdown/incident drills, tool-interruption tests, and approved limits. |

## 42. Lifecycle Acceptance Criteria

The Draft satisfies the following document-level acceptance checks; remaining items in Section 41 are external-source availability and implementation/per-agent decisions, not unresolved Wave 1 ownership. [PROJECT-DECISION]

- [x] All four controlling Wave 1 documents were read.
- [x] All eight prerequisite corrections were checked and pass.
- [x] Document/specification status is separated from runtime state.
- [x] The exact seven specification states are defined.
- [x] The exact nine operational-availability states are defined.
- [x] The exact fourteen run states are defined.
- [x] The exact twelve task states are defined.
- [x] The exact eight approval states are defined.
- [x] Legal transitions are complete and enumerated.
- [x] Unlisted/illegal transitions are rejected.
- [x] Transition guards, owners, side effects, and failure results are defined.
- [x] Eight lifecycle profiles are defined.
- [x] Bounded numerical defaults are present and provisional values are marked.
- [x] Retry eligibility is defined by failure class and operation safety.
- [x] Retry and attempt limits are finite.
- [x] Timeout and deadline precedence is defined.
- [x] Waiting reasons are enumerated and generic waiting is prohibited.
- [x] Suspension and resumption rules are defined.
- [x] Checkpoints are required before waits and suspension.
- [x] Attributable cancellation propagation is defined.
- [x] Terminal states are immutable and protected.
- [x] Partial-result semantics are explicit and non-success.
- [x] Parent/child propagation is defined in a matrix.
- [x] Parallel branch states and join policies are defined.
- [x] Orphaned, stuck, and stale-run detection is defined.
- [x] Idempotency and duplicate suppression are required for duplicate-prone operations.
- [x] Lifecycle authentication, authorization, integrity, isolation, and redaction controls are defined.
- [x] Lifecycle audit events, field groups, and telemetry separation are complete.
- [x] Tests cover every legal and illegal transition plus required scenarios.
- [x] Checkpoints and observability do not require private model reasoning.
- [x] No broker or live-execution authority is introduced.
- [x] Lifecycle concepts remain framework-neutral.
- [x] Communication references the completed shared envelope/contracts without redefining them.
- [x] Priority references the completed routing and authority precedence without redefining it.
- [x] No implementation code or runtime configuration is included.
- [x] The Source Register includes every internal source read and every external source successfully reviewed.
- [x] Every open/deferred lifecycle decision has an owner and closure evidence.
- [x] Existing internal relative links resolve and completed Wave 1 related documents are linked canonically.
- [x] Version History contains the required Draft and planned baseline rows.

## 43. Version History

| Version | Date | Status | Changes |
|---|---|---|---|
| v0.1.0 | 2026-07-23 | Draft | Initial Wave 1 Agent Lifecycle; corrected 2026-07-24 for 117-transition count, approval creation classification, AGF-LCY-GOV-007, completed owner references, and prerequisite closure |
| v1.0.0 | Pending | Planned | Approved Agent Lifecycle baseline |
