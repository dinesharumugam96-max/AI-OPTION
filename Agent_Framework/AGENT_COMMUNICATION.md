# Agent Communication

> **Document ID:** AGF-COM-001
> **Phase:** Phase 4 — AI Agent Architecture and Specifications
> **Wave:** Wave 1 — Agent Framework
> **Version:** v0.1.0
> **Status:** Draft
> **Framework Scope:** Domain-agnostic agent communication specification
> **Maintainer:** AI Agent Architecture
> **Repository Path:** agents/Agent_Framework/AGENT_COMMUNICATION.md
> **Last Updated:** 2026-07-24
> **Review Cycle:** Quarterly or after a contract, security, lifecycle, orchestration, or schema change
> **Parent Documents:** [README.md](README.md), [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md), [AGENT_STANDARDS.md](AGENT_STANDARDS.md), [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md), [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md)
> **Dependencies:** [DATA_MODEL.md](../ai_architecture/DATA_MODEL.md), [API_ARCHITECTURE.md](../ai_architecture/API_ARCHITECTURE.md), [WORKFLOW_ENGINE.md](../ai_architecture/WORKFLOW_ENGINE.md), [LOGGING.md](../ai_architecture/LOGGING.md), [SECURITY.md](../ai_architecture/SECURITY.md)
> **Related Wave 1 Document:** [AGENT_PRIORITY.md](AGENT_PRIORITY.md)
> **Successor Documents:** individual-agent specifications, Phase 5 runtime implementation

This specification uses **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, **MAY**, and **DEFERRED** as defined by the controlling standards. Requirement identifiers are stable references; they do not imply runtime class names. `[PROJECT-DECISION]` records a Wave 1 decision, `[PROVISIONAL-PROJECT-DECISION]` records a decision that requires later approval or implementation validation, and `[DEFERRED]` assigns an unresolved choice to its owner. [SRC-INT-001, SRC-INT-003, SRC-INT-011]

## 1. Purpose

Typed communication is the contract boundary between users, orchestrators, specialists, tools, validators, human approvers, and runtime control services. It makes identity, ownership, authority, schema, causation, evidence, lifecycle effect, and outcome explicit without coupling the project to a framework or transport. [SRC-INT-001, SRC-INT-003, SRC-INT-006, SRC-INT-012]

The specification prevents:

- indiscriminate context broadcasting by requiring recipient-scoped manifests and minimum necessary context;
- ambiguous task ownership by naming one accountable current owner;
- malformed handoffs by separating proposal, delivery, acceptance, rejection, expiry, and cancellation;
- false completion by distinguishing successful, partial, rejected, failed, cancelled, timed-out, expired, and no-execution outcomes;
- untraceable claims by preserving source, version, retrieval time, freshness, conflict, and validation references;
- duplicate effects by combining immutable message identity, idempotency, replay checks, and terminal-state protection; and
- framework lock-in by defining semantic fields and relationships without implementation objects. [SRC-INT-002, SRC-INT-003, SRC-INT-005, SRC-INT-009, SRC-INT-011, SRC-INT-016, SRC-INT-017, SRC-MCP-001, SRC-W3C-001]

Communication carries data and declared intent. It does not itself grant authority, execute an effect, alter a lifecycle state, approve an action, or prove that work occurred. Those consequences require validation by the component that owns the applicable authority and state transition. [SRC-INT-003, SRC-INT-005, SRC-INT-009, SRC-INT-014, SRC-INT-018]

## 2. Scope

### 2.1 In scope

This document owns communication terminology; the neutral message taxonomy and envelope; typed payload rules; request, response, delegation, handoff, acknowledgement, error, partial-result, escalation, approval, and cancellation contracts; correlation, causation, ordering, duplicate, replay, expiry, and late-message semantics; context, evidence, provenance, and freshness transfer; lifecycle integration; and communication security, observability, compatibility, testing, and anti-patterns. [PROJECT-DECISION] [SRC-INT-001, SRC-INT-003, SRC-INT-005, SRC-INT-011]

It applies to user-to-Chief communication, orchestrator-to-specialist requests, specialist results, agent-as-tool invocation, controlled handoffs, governed human decisions, optional Research and Learning branches, and structured fan-out/join coordination. [SRC-INT-002, SRC-INT-008, SRC-OAI-001, SRC-OAI-002, SRC-LG-001]

### 2.2 Out of scope

This document MUST NOT select or prescribe a model provider, agent framework, serialization, broker, queue, transport, database, schema-registry product, or provider-specific shared message class. It MUST NOT implement agents, prompts, tools, storage, market-data or broker integrations, or live execution. [AGF-COM-PRO-001] [SRC-INT-001, SRC-INT-003, SRC-INT-006, SRC-INT-007]

Topology and agent responsibilities remain owned by Architecture; lifecycle state definitions by Agent Lifecycle; priority classes, final routing precedence, override boundaries, Risk outcomes/veto precedence, branch priority, escalation priority, and authority assignments by [AGENT_PRIORITY.md](AGENT_PRIORITY.md); runtime numerical limits and delivery technology by Phase 5; and trading thresholds and strategy logic by the project governance corpus. This document references those boundaries and does not redefine them. [AGF-COM-PRO-002] [SRC-INT-002, SRC-INT-005, SRC-INT-019, SRC-INT-020, SRC-INT-021]

## 3. Communication Definitions

The following terms are normative for Wave 1. Provider terminology MAY be mapped to them only when the mapping preserves these semantics. [AGF-COM-ID-001] [SRC-INT-003, SRC-INT-011, SRC-AUT-001, SRC-MCP-001]

| Term | Normative definition | Source |
|---|---|---|
| Message | An immutable, uniquely identified communication record containing an envelope and either a typed payload or governed payload reference. | SRC-INT-003, SRC-INT-011, SRC-AUT-001 |
| Envelope | The common identity, routing, relationship, security, lifecycle, and handling metadata that accompanies every message. | PROJECT-DECISION, SRC-INT-011, SRC-INT-012 |
| Payload | Typed domain or control data carried by, or referenced from, an envelope; it contains no executable logic or implicit authority. | SRC-INT-011, SRC-INT-014 |
| Content block | A typed, independently classifiable payload unit such as structured data, summary, evidence, warning, or resource reference. | PROJECT-DECISION, SRC-INT-011 |
| Request | A message asking an authorized recipient to perform a bounded operation under an explicit contract. | SRC-INT-003, SRC-MCP-001 |
| Response | A reply that resolves or reports on a request using a declared output and result status. | SRC-INT-003, SRC-MCP-001 |
| Event | An immutable statement that a relevant fact or transition was observed; it is not a command. | SRC-INT-009, SRC-INT-011 |
| Notification | A one-way informational event for which no semantic response is required, although transport receipt MAY be observed. | SRC-AUT-001, SRC-MCP-001 |
| Acknowledgement | A typed recipient decision about receipt, admissibility, duplication, expiry, authorization, or schema support; it is not approval or proof of task completion. | PROJECT-DECISION, SRC-MCP-001 |
| Delegation | Assignment of bounded work to another agent while the delegator retains orchestration accountability unless a formal handoff is accepted. | SRC-INT-002, SRC-INT-008, SRC-OAI-002 |
| Handoff | An explicit, attributable proposal to transfer current task ownership to a target that becomes effective only after validated acceptance. | SRC-INT-002, SRC-OAI-001, SRC-LG-002 |
| Result | A typed account of work performed and its outcome, evidence, limitations, validation, and execution truthfulness. | SRC-INT-003, SRC-INT-010 |
| Partial result | A non-success result that identifies usable, missing, invalid, stale, unverified, and failed portions plus downstream restrictions. | SRC-INT-003, SRC-INT-005 |
| Error | A safe, typed description of a failed operation or validation with category, impact, retry eligibility, and remediation. | SRC-INT-005, SRC-INT-010, SRC-INT-018 |
| Escalation | A governed request for a decision or intervention that preserves current authority limits and ownership until explicitly resolved. | SRC-INT-003, SRC-INT-005 |
| Approval request | A time-bounded request for an authenticated authorized human role to decide an exact action or bounded action set. | SRC-INT-005, SRC-INT-009, SRC-INT-018 |
| Approval decision | An authenticated approve, reject, expire, revoke, or cancel outcome linked to an approval request and its conditions. | SRC-INT-005, SRC-INT-009 |
| Cancellation message | A typed request, acknowledgement, propagation, cleanup, or final cancellation communication linked to affected work. | SRC-INT-005, SRC-MCP-002, SRC-MCP-003 |
| Status update | A non-authoritative observation of communication, run, task, branch, approval, or result status in its owning namespace. | SRC-INT-005, SRC-INT-017 |
| Sender | The authenticated component that emits the current message. | SRC-INT-011, SRC-INT-018 |
| Recipient | The explicitly addressed component or governed endpoint expected to validate and handle the message. | SRC-INT-003, SRC-INT-018 |
| Originator | The identity that initiated the communication chain, which can differ from an intermediary sender. | PROJECT-DECISION, SRC-INT-011 |
| Current owner | The single identity accountable for the current task at the message's effective time. | SRC-INT-002, SRC-INT-005 |
| Correlation | An identifier grouping related messages, work, or observations within a business interaction. | SRC-INT-011, SRC-INT-017 |
| Causation | The identifier of the message or event that directly caused the current message. | SRC-INT-011, SRC-INT-017 |
| Reply relationship | An explicit link from a response, acknowledgement, error, decision, or result to the message it answers. | SRC-MCP-001, SRC-MCP-003 |
| Sequence | A monotonically comparable position within an explicitly scoped stream; it never establishes global order. | PROJECT-DECISION, SRC-MCP-002 |
| Idempotency key | A caller-scoped key used to identify semantically identical effect-bearing attempts and prevent repeated consequences. | SRC-INT-007, SRC-INT-009, SRC-INT-012 |
| Delivery attempt | The count or identifier of an attempt to deliver the same immutable message. | PROJECT-DECISION, SRC-MCP-002 |
| Expiry | The time or governed deadline after which a message is no longer eligible to cause its intended operation. | SRC-INT-005, SRC-MCP-003 |
| Late message | A message arriving after its expiry, applicable join window, cancellation, supersession, or terminal parent outcome. | SRC-INT-005, SRC-MCP-002 |
| Duplicate message | A repeated delivery of the same message identity, or an effect-bearing request matching an existing idempotency key and semantic payload. | SRC-INT-009, SRC-MCP-002 |
| Context reference | A resolvable pointer to a filtered, purpose-bound context manifest rather than automatic conversation history. | SRC-INT-002, SRC-INT-013, SRC-LG-002 |
| Evidence reference | A resolvable pointer to a source, observation, tool result, validation, or artefact that supports a material claim. | SRC-INT-016, SRC-INT-019, SRC-INT-020 |
| Trust classification | The declared trust boundary of content, including whether it is system-governed, user-supplied, retrieved, tool-produced, or otherwise untrusted. | SRC-INT-013, SRC-INT-018 |
| Data classification | The sensitivity and handling classification applied at message, content-block, and referenced-resource level. | SRC-INT-011, SRC-INT-018 |

A task handoff transfers accountable ownership only after acceptance. Ordinary data transfer changes no owner. A tool call invokes a bounded capability while the caller retains orchestration, user relationship, and decision accountability. [AGF-COM-ID-002] [SRC-INT-002, SRC-INT-014, SRC-OAI-001, SRC-OAI-002, SRC-LG-003]

## 4. Communication Principles

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-ID-003 | MUST | Machine dependencies use typed structured fields; free text is supplementary. | Prevents ambiguous interpretation and silent contract drift. | Contract test rejects a free-text-only machine message. | SRC-INT-003, SRC-INT-011 |
| AGF-COM-ID-004 | MUST | Every message identifies an authenticated sender, explicit recipient, originator, and current owner when task-scoped. | Makes attribution and accountability testable. | Envelope and authorization tests. | SRC-INT-002, SRC-INT-018 |
| AGF-COM-CTX-001 | MUST | Transfer only the minimum recipient- and purpose-necessary context. | Limits leakage, injection surface, and irrelevant coupling. | Context allowlist and budget tests. | SRC-INT-003, SRC-INT-013, SRC-LG-001 |
| AGF-COM-COR-001 | MUST | Communication is point-to-point by default; uncontrolled broadcast is prohibited. | Preserves ownership, privacy, and predictable flow. | Routing-policy test finds no ungoverned broadcast. | SRC-INT-002, SRC-AUT-001, SRC-MCP-002 |
| AGF-COM-LCY-001 | MUST | Exactly one accountable current owner exists for each active task. | Prevents orphaned or competing task control. | State invariant and handoff tests. | SRC-INT-002, SRC-INT-005 |
| AGF-COM-ERR-001 | MUST | Success, partial result, rejection, and error are distinct typed outcomes. | Prevents false completion and unsafe joins. | Schema and join-policy tests. | SRC-INT-003, SRC-INT-005, SRC-INT-010 |
| AGF-COM-SRC-001 | MUST | Material outputs carry resolvable evidence, provenance, freshness, conflict, and validation information. | Supports auditability and qualified uncertainty. | Provenance resolution and stale-evidence tests. | SRC-INT-016, SRC-INT-019, SRC-INT-020, SRC-INT-021 |
| AGF-COM-LCY-002 | MUST | Messages reference lifecycle state and may request a transition, but generated message text alone cannot create one. | Keeps state transitions deterministic and governed. | State/sequence test rejects text-induced mutation. | SRC-INT-005, SRC-INT-009 |
| AGF-COM-SEC-001 | MUST | No message implies or expands authority, tool access, tenancy, approval, or data access. | Capability is not authority. | Authorization and adversarial tests. | SRC-INT-014, SRC-INT-018 |
| AGF-COM-SEC-002 | MUST | Consequential state mutation requires typed intent, validation, authorization, idempotency, and recorded outcome. | Prevents instructions embedded in content from becoming effects. | Effect-boundary integration test. | SRC-INT-009, SRC-INT-014, SRC-INT-018 |
| AGF-COM-COR-002 | MUST | Message identity is immutable and never reused. | Enables reliable audit, replay detection, and causation. | Property test over generated message streams. | SRC-INT-011, SRC-MCP-001 |
| AGF-COM-COR-003 | MUST | Duplicate delivery and duplicate effect requests are handled idempotently. | Prevents repeated consequential effects. | Idempotency and concurrency tests. | SRC-INT-007, SRC-INT-009, SRC-INT-012 |
| AGF-COM-COR-004 | MUST | Expired and late messages cannot mutate terminal or superseded work. | Protects final outcomes from stale races. | Late-message and terminal-state tests. | SRC-INT-005, SRC-MCP-002 |
| AGF-COM-VER-001 | MUST | Shared semantics remain framework- and transport-neutral. | Preserves portability and independent evolution. | Design review finds no provider object requirement. | SRC-INT-001, SRC-INT-006, SRC-AUT-002 |
| AGF-COM-PRO-003 | MUST NOT | Payloads, context, traces, or logs contain private model reasoning. | Private reasoning is unnecessary, unsafe, and not part of the contract. | Redaction and observability tests. | SRC-INT-003, SRC-INT-017, SRC-OAI-003 |

## 5. Communication Relationships

Normal user interaction enters and exits through the Chief Agent. Chief and Workflow orchestration send bounded work to specialists; specialist results flow to the Analysis Join or back to the invoking orchestrator. The Analysis Join produces a structured synthesis for Risk validation. Risk outcomes return rejection/escalation information to Chief or allow an eligible plan to continue to Trade Planner; Trade Planner results flow to Portfolio analysis and then Chief. This is communication flow, not a new authority or topology definition. [AGF-COM-COR-005] [SRC-INT-002, SRC-INT-005]

Research and Learning are optional, specifically invoked paths. Their absence MUST NOT block a run unless an approved workflow explicitly marks the branch required. Specialists MUST NOT bypass Chief orchestration to issue normal final user-facing conclusions. Human approval and escalation are governed side paths that preserve the current owner and applicable controls. [AGF-COM-COR-006] [SRC-INT-002, SRC-INT-005, SRC-OAI-002]

```mermaid
flowchart LR
    U[User] <--> C[Chief Agent]
    C --> W[Workflow Orchestration]
    W --> K[Knowledge / Retrieval]
    W --> M[Market Specialist]
    W --> S[Strategy Specialist]
    W --> G[Greeks Specialist]
    W --> V[Volatility Specialist]
    W -. optional COM-REQUEST / result .-> R[Research]
    K --> J[Analysis Join]
    M --> J
    S --> J
    G --> J
    V --> J
    R -. optional result .-> J
    J --> X[Risk Agent]
    X --> P[Trade Planner]
    X --> C
    P --> F[Portfolio Agent]
    F --> C
    W -. optional event/result .-> L[Learning]
    L -. optional evidence .-> C
    C -. COM-APPROVAL-REQUEST / DECISION .-> H[Authenticated Human]
    W -. COM-ESCALATION .-> H
```

All arrows denote typed messages from Section 7. Solid arrows are normal eligible relationships from the controlling topology; dotted arrows are optional or governed side paths. The diagram conveys neither unconditional invocation nor final routing priority. [SRC-INT-002, PROJECT-DECISION]

## 6. Communication Pattern Catalogue

| Pattern | Accountable owner | Response expectation | Context behaviour | Lifecycle relationship | Principal risks | Permitted use | Source |
|---|---|---|---|---|---|---|---|
| Synchronous request/response | Caller | One bounded response, error, or timeout before the interaction window closes | Minimal request context; response returns evidence rather than history | Caller waits while task is active | Blocking, timeout confusion, retry duplication | Short bounded read/analysis with deterministic timeout handling | SRC-AUT-001, SRC-MCP-001 |
| Asynchronous request/result | Orchestrator | Immediate acknowledgement when required, then later result/error/partial | Context manifest remains resolvable for the task lifetime | Task can be assigned, running, waiting, or terminal independently of delivery | orphan results, late delivery, correlation loss | Long-running or parallel work | SRC-INT-005, SRC-INT-009 |
| Agent-as-tool call | Invoking orchestrator | Structured tool-like result or typed error | Narrow input/output; no automatic user history | Nested task/step; caller remains owner | authority confusion, excessive context, tool-result injection | Specialist capability without control transfer | SRC-INT-002, SRC-INT-014, SRC-OAI-002, SRC-LG-003 |
| Controlled handoff | Initiating owner until acceptance; target afterward | Typed acknowledgement with acceptance or rejection, followed by result | Filtered context plus acceptance contract | Ownership change is a validated transition | dropped ownership, transcript leakage, authority expansion | Architecture-eligible task ownership transfer | SRC-INT-002, SRC-OAI-001, SRC-LG-002 |
| Event notification | Event source remains owner | No semantic response; receipt telemetry MAY exist | Only event facts and necessary references | Observes, but does not itself cause, lifecycle state | notification mistaken for command; uncontrolled broadcast | Auditable fact/status publication to explicit subscribers | SRC-INT-009, SRC-AUT-001 |
| Approval request/decision | Current task owner; authorized human owns the decision only | Exact authenticated decision before expiry | Bounded action, risk evidence, conditions; no unrelated context | Durable approval wait and explicit outcome | silence treated as consent, stale approval, scope creep | Human-in-the-loop gates defined by policy | SRC-INT-005, SRC-INT-009, SRC-INT-018 |
| Escalation | Current owner until resolved or handed off | Decision, clarification, intervention, rejection, or expiry | Issue-focused evidence and attempted resolution | Usually waiting or suspended under owning lifecycle | authority bypass, urgency abuse, missing deadline | Unresolved ambiguity, conflict, policy, resource, or risk issue | SRC-INT-003, SRC-INT-005 |
| Cancellation | Existing current owner coordinates propagation | Acknowledgement, cleanup status, final cancellation status | Affected graph and evidence only | Uses the lifecycle cancellation phases | partial side effect, confused failure/completion, races | User, policy, timeout, supersession, or runtime cancellation | SRC-INT-005, SRC-MCP-002, SRC-MCP-003 |
| Parallel fan-out and join | Parent orchestrator | One typed outcome per expected branch, then governed join | Per-branch minimum context; no sibling context by default | Branch states aggregate under an approved join policy | missing/late branches, conflicting results, false success | Independent analyses with explicit branch set | SRC-INT-005, SRC-INT-008, SRC-LG-003 |

Pattern selection MUST preserve one accountable owner, explicit response semantics, bounded context, and lifecycle correlation. Peer-to-peer loops and uncontrolled broadcast are not permitted patterns. [AGF-COM-COR-007] [SRC-INT-002, SRC-INT-005]

## 7. Message Taxonomy

| Type | Purpose | Response expected | May transfer ownership | Lifecycle use |
|---|---|---|---|---|
| `COM-REQUEST` | Ask an authorized recipient to perform a bounded operation. | Yes: response, partial result, error, or cancellation outcome; acknowledgement when required. | No | Admission, validation, execution step, waiting |
| `COM-RESPONSE` | Return the resolved typed outcome of a request. | No, unless the response contract declares follow-up. | No | Completion, rejection, failure, no-execution |
| `COM-EVENT` | Record or notify an observed fact or transition. | No semantic response. | No | Any state observation |
| `COM-STATUS` | Report a communication, task, branch, approval, run, or result status. | No semantic response. | No | Waiting, progress, suspension, resumption, terminal observation |
| `COM-TASK-DELEGATION` | Assign bounded work while retaining orchestrator accountability. | Acknowledgement and later outcome. | No, unless followed by accepted `COM-HANDOFF` | Assignment and acceptance |
| `COM-HANDOFF` | Propose or communicate a controlled ownership transfer. | Acknowledgement with acceptance or rejection is mandatory. | Yes, only after validated acceptance | Handoff states and task-owner transition |
| `COM-ACKNOWLEDGEMENT` | Report receipt/admission outcome for a specific message. | No | No | Delivery/admission observation |
| `COM-PARTIAL-RESULT` | Return incomplete, mixed, stale, or partly invalid work with explicit restrictions. | Policy-dependent retry, escalation, or cancellation. | No | `PARTIAL` task/result outcome |
| `COM-ERROR` | Return a safe typed failure or validation error. | Policy-dependent retry, escalation, or cancellation. | No | Rejection, failure, timeout, terminal error |
| `COM-ESCALATION` | Request a governed decision or intervention. | Yes: decision, clarification, rejection, or expiry. | No | Waiting or suspension |
| `COM-APPROVAL-REQUEST` | Ask an authorized human role to decide an exact bounded action. | `COM-APPROVAL-DECISION` before expiry. | No | Approval requested/pending |
| `COM-APPROVAL-DECISION` | Record an authenticated approval outcome and conditions. | No; revocation is a new linked decision. | No | Approved, rejected, expired, revoked, cancelled |
| `COM-CANCELLATION` | Request, acknowledge, propagate, or finalize cancellation. | Typed acknowledgement and final cancellation status when applicable. | No | Cancellation phases and terminal cancellation |
| `COM-CONTROL` | Carry authenticated runtime/governance controls that are explicitly defined and authorized. | Control-contract specific. | No | Governed runtime control only |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-TYP-001 | MUST | Every message uses exactly one registered neutral message type and a compatible payload schema. | Prevents ambiguous dispatch. | Schema and dispatch contract tests. | PROJECT-DECISION, SRC-INT-011 |
| AGF-COM-TYP-002 | MUST | Every message includes message identity, schema identity/version, sender, recipient, and correlation. | Establishes the minimum common contract. | Envelope validation for all fourteen types. | SRC-INT-011, SRC-INT-012, SRC-MCP-001 |
| AGF-COM-TYP-003 | MUST NOT | `COM-CONTROL` act as a generic agent command or free-form instruction channel. | Prevents control-plane privilege expansion. | Authorization and adversarial tests. | SRC-INT-014, SRC-INT-018 |
| AGF-COM-TYP-004 | MUST | `COM-CONTROL` is accepted only from an authenticated runtime/governance identity under a registered control schema and explicit authority context. | Protects the control plane. | Negative sender, schema, and authority tests. | SRC-INT-018, PROJECT-DECISION |

## 8. Common Message Envelope

The envelope is a semantic contract, not a serialization definition. “Required” means present on every message; “Conditional” means present whenever the stated scope applies, and absent only when the schema declares it inapplicable. Envelope and payload validation precede any task acceptance, lifecycle transition, tool invocation, or consequential effect. [AGF-COM-ENV-001] [SRC-INT-003, SRC-INT-011, SRC-INT-012, SRC-INT-018]

| Field | Requirement | Applicability | Owner | Validation | Source |
|---|---|---|---|---|---|
| Message ID | Globally unique, immutable message identity | Required | Sender/runtime identity service | Valid form; never previously issued | SRC-INT-011, SRC-MCP-001 |
| Message type | One registered `COM-*` type | Required | Sender | Registered type and payload compatibility | PROJECT-DECISION |
| Schema ID | Stable identifier for the envelope/payload contract | Required | Contract owner | Known and authorized schema | SRC-INT-011, SRC-INT-012 |
| Schema version | Semantic version of the declared schema | Required | Contract owner; sender selects supported version | Supported or explicitly rejected | SRC-INT-003, SRC-INT-012 |
| Sender ID | Authenticated emitter identity | Required | Authentication boundary | Matches authenticated principal | SRC-INT-018 |
| Sender version | Version/configuration identity relevant to compatibility and audit | Required | Sender deployment owner | Valid version reference | SRC-INT-010, SRC-INT-017 |
| Recipient ID | Explicit agent, service, role endpoint, or governed human endpoint | Required | Sender selects; router validates | Exists, eligible, tenant-safe, authorized | SRC-INT-003, SRC-INT-018 |
| Originator ID | Identity that began the communication chain | Required | First sender; intermediaries preserve | Valid identity; invariant within chain unless a new chain is declared | SRC-INT-011, PROJECT-DECISION |
| Current task owner | Single accountable owner at effective time | Conditional for task-scoped messages | Lifecycle/orchestration owner | Matches authoritative task projection | SRC-INT-002, SRC-INT-005 |
| Run ID | Correlates message to an authoritative run | Conditional for run-scoped messages | Orchestrator | Existing, tenant-matched run | SRC-INT-005, SRC-INT-011 |
| Parent run ID | Links a nested run to its parent | Conditional for nested runs | Orchestrator | No cycles; existing parent | SRC-INT-011, SRC-INT-017 |
| Task ID | Correlates message to an authoritative task | Conditional for task-scoped messages | Orchestrator | Existing or valid creation relationship | SRC-INT-005, SRC-INT-011 |
| Parent task ID | Links branch/subtask to parent task | Conditional for nested/branch tasks | Orchestrator | No cycles; existing parent | SRC-INT-005, SRC-INT-011 |
| Correlation ID | Groups the business interaction | Required | Originator; intermediaries preserve | Valid and tenant-scoped | SRC-INT-011, SRC-INT-017 |
| Causation ID | Directly preceding message/event that caused this message | Conditional except root messages | Sender | Resolves; no self-reference or causal cycle | SRC-INT-011, SRC-INT-017 |
| Reply-to message ID | Message explicitly answered | Conditional for acknowledgements, decisions, responses, results, and errors | Sender | Resolves and type relationship is valid | SRC-MCP-001, SRC-MCP-003 |
| Sequence number | Position within a declared scoped stream | Conditional for ordered stream/profile | Stream owner | Nonnegative/comparable; gap and reorder detected | PROJECT-DECISION, SRC-MCP-002 |
| Delivery attempt | Delivery attempt for the same immutable message | Required | Delivery boundary | Positive; increase does not change message content | SRC-MCP-002, PROJECT-DECISION |
| Idempotency key | Semantic duplicate key for effect-bearing operation | Conditional; required for consequential or retryable requests | Originating caller | Scoped uniqueness; same key requires equivalent intent | SRC-INT-007, SRC-INT-009, SRC-INT-012 |
| Created timestamp | Time the immutable message record was created | Required | Sender trusted clock/runtime | Valid timezone-aware time; not rewritten on retry | SRC-INT-011, SRC-INT-017 |
| Effective timestamp | Time from which declared content applies | Required | Domain/event source | Valid temporal relationship; future handling governed | SRC-INT-011 |
| Expiry/deadline reference | Expiry instant or resolvable lifecycle deadline policy | Conditional; required for time-bounded work, handoff, approval, cancellation, or control | Requester/policy owner | Not expired at admission; policy resolves | SRC-INT-005, SRC-MCP-003 |
| Lifecycle state/reference | Owning namespace plus state or authoritative state reference | Conditional for lifecycle-related messages | Lifecycle owner | Known namespace/state; transition eligibility checked separately | SRC-INT-005 |
| Authority-context reference | Resolvable authorization scope; never an authority grant | Required for requests, delegation, handoff, approval, cancellation, control, and effect-bearing operations | Authorization boundary | Current, scoped, caller-derived, recipient-valid | SRC-INT-014, SRC-INT-018 |
| Trust classification | Trust origin/boundary of the message and content | Required | Sender declares; recipient revalidates | Registered class and safe processing path | SRC-INT-013, SRC-INT-018 |
| Data classification | Highest message-level data sensitivity with block-level refinements | Required | Data owner/sender | Registered class; handling and recipient permitted | SRC-INT-011, SRC-INT-018 |
| Priority-class reference | Reference only to approved priority/routing policy | Conditional when prioritization applies | Orchestrator/policy owner | Resolves to approved policy; no local invented precedence | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) |
| Content type | Registered semantic payload/media description | Required | Schema owner/sender | Compatible with schema and safe parser | SRC-INT-011, SRC-INT-012 |
| Payload or payload reference | Typed inline content or governed resolvable resource reference | Required | Sender/data owner | Exactly one valid representation; integrity and access checks | SRC-INT-011, SRC-INT-014 |
| Context-manifest reference | Pointer to purpose-bound filtered context | Conditional when context beyond payload is required | Requester/context owner | Resolves; allowlist, trust, budget, retention, and recipient pass | SRC-INT-002, SRC-INT-013 |
| Evidence/provenance references | Supporting sources, observations, tool results, or validations | Conditional; required for material results and claims | Result producer | Resolve, remain authorized, and preserve lineage | SRC-INT-016, SRC-INT-019, SRC-INT-020 |
| Freshness status | Current, stale, unknown, not applicable, or policy reference with observed/effective time | Required for data-bearing analytical messages | Data/result producer | Derived from approved policy; not asserted without timestamps | SRC-INT-016, SRC-INT-019 |
| Acknowledgement requirement | Whether and what acknowledgement outcome is required | Required | Sender/schema profile | Registered acknowledgement policy | PROJECT-DECISION, SRC-MCP-001 |
| Integrity/signature reference | Reference to integrity proof when required by security profile | Conditional by security profile | Security boundary | Cryptographically/policy valid; signer authorized | SRC-INT-018 |
| Redaction classification | Redaction state and applicable policy reference | Required | Sender/redaction boundary | No forbidden content; classification matches content | SRC-INT-017, SRC-INT-018 |
| Message status | Sender-declared creation/disposition status or reference; later changes use new messages/events | Required | Sender then observability projection | Registered status; cannot mutate original record | SRC-INT-011, SRC-INT-017 |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-ENV-002 | MUST | All 36 envelope fields are implemented as required or according to their stated applicability; conditional absence is schema-explicit. | Prevents silent metadata loss. | Complete field matrix across all message types. | PROJECT-DECISION, SRC-INT-011 |
| AGF-COM-ENV-003 | MUST | An intermediary preserves originator, correlation, lineage, and original message identity while issuing a new identity for each new message. | Maintains attribution without identity reuse. | Multi-hop causation test. | SRC-INT-011, SRC-W3C-001 |
| AGF-COM-ENV-004 | MUST NOT | Delivery retries alter the immutable message body or identity; only delivery-attempt metadata outside the signed immutable record MAY advance according to the implementation profile. | Makes duplicate comparison reliable. | Retry property test. | SRC-MCP-002, PROJECT-DECISION |
| AGF-COM-ENV-005 | MUST | Recipient validation rejects unknown mandatory fields with unsafe semantics, contradictory envelope/payload claims, or unresolved mandatory references. | Avoids permissive unsafe parsing. | Malformed and unknown-schema tests. | SRC-INT-012, SRC-INT-018, SRC-MCP-001 |

## 9. Content and Payload Rules

Permitted content blocks are typed and independently classifiable:

| Content block | Required semantics | Source |
|---|---|---|
| Structured data | Schema-bound machine-consumed values, units, constraints, absence semantics, and validation status | SRC-INT-003, SRC-INT-011 |
| Human-readable summary | Concise explanation derived from typed fields; never authoritative over them | SRC-INT-003 |
| Evidence reference | Resolvable source or observation reference with lineage and access metadata | SRC-INT-016, SRC-INT-019 |
| Resource reference | Governed pointer to a large artefact, dataset, checkpoint, or result | SRC-INT-011, SRC-INT-014 |
| Warning | Typed hazard or caution with severity, applicability, and required treatment | SRC-INT-003, SRC-INT-021 |
| Limitation | Known scope, data, model, validation, or interpretation boundary | SRC-INT-003, SRC-INT-019 |
| Validation result | Rule/check identifier, outcome, validator, evidence, and timestamp | SRC-INT-010, SRC-INT-021 |
| Proposed action | Non-executed bounded proposal with target, parameters, assumptions, and authority/approval needs | SRC-INT-003, SRC-INT-009 |
| Attachment reference | Integrity-protected, access-controlled reference plus content metadata and classification | SRC-INT-011, SRC-INT-018 |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-ENV-006 | MUST | Machine-consumed fields remain structured; a human summary cannot override, fill, or contradict an absent or invalid typed field. | Prevents free-text control injection. | Contradictory summary/property test. | SRC-INT-003, SRC-INT-013 |
| AGF-COM-ENV-007 | MUST | Large artefacts use governed resource or attachment references with access, integrity, retention, and classification metadata. | Limits payloads and preserves secure handling. | Oversize payload and reference-resolution tests. | SRC-INT-011, SRC-INT-014, SRC-INT-018 |
| AGF-COM-PRO-004 | MUST NOT | Payloads contain executable logic, credentials, secrets, unrestricted instructions, prompt templates that grant authority, or private reasoning. | Separates data from authority and protects sensitive material. | Content scanning and adversarial tests. | SRC-INT-013, SRC-INT-017, SRC-INT-018 |
| AGF-COM-SEC-003 | MUST | User, retrieved, tool, memory, attachment, and model-generated content remains data under its declared trust class and cannot become governing instruction through transfer. | Contains prompt injection and confused-deputy risk. | Trust-boundary tests. | SRC-INT-013, SRC-INT-014, SRC-INT-015, SRC-INT-016, SRC-INT-018 |

## 10. Request Contract

A `COM-REQUEST` payload MUST declare:

| Field | Contract requirement | Source |
|---|---|---|
| Objective | Bounded desired outcome, not an unrestricted instruction | SRC-INT-003, SRC-INT-008 |
| Task/operation type | Registered operation semantics | SRC-INT-012, SRC-INT-014 |
| Input schema/version | Typed inputs with required, optional, constraint, and absence rules | SRC-INT-003, SRC-INT-011 |
| Acceptance criteria | Measurable completion, quality, evidence, and validation conditions | SRC-INT-002, SRC-INT-004 |
| Expected output contract | Result kind, output schema/version, required evidence, and allowed partial behaviour | SRC-INT-003, SRC-INT-010 |
| Permitted scope | Data, task, user/tenant, temporal, and operation boundary | SRC-INT-018 |
| Applicable policy/risk controls | Resolvable rules and validators; no embedded override | SRC-INT-003, SRC-INT-019, SRC-INT-021 |
| Context reference | Filtered context manifest and purpose | SRC-INT-002, SRC-INT-013 |
| Tool/permission assumptions | Required capabilities expressed separately from verified authority | SRC-INT-014, SRC-INT-018 |
| Lifecycle profile/reference | Applicable run/task handling profile without redefining states | SRC-INT-005 |
| Deadline/expiry reference | Time bound or approved policy reference | SRC-INT-005 |
| Cancellation behaviour | Propagation, cleanup, and non-cancellable boundary references | SRC-INT-005, SRC-MCP-003 |
| Response requirement | Required acknowledgement and terminal response types/return path | PROJECT-DECISION, SRC-MCP-001 |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-REQ-001 | MUST | The recipient validates schema, identity, recipient eligibility, authorization, trust, expiry, lifecycle eligibility, idempotency, and resources before acceptance. | Prevents invalid work and effects. | Request-admission contract suite. | SRC-INT-010, SRC-INT-012, SRC-INT-018 |
| AGF-COM-REQ-002 | MUST | An invalid, unsupported, expired, or unauthorized request is rejected with a typed acknowledgement or safe error; it is never accepted and silently altered. | Preserves caller intent and auditability. | Mutation and rejection tests. | SRC-INT-003, SRC-INT-012, SRC-MCP-001 |
| AGF-COM-REQ-003 | MAY | A recipient MAY propose a separately identified corrected request, but the originator or authorized owner must explicitly submit or approve it. | Enables recovery without implicit scope change. | Contract test verifies new identity and causation. | PROJECT-DECISION, SRC-INT-003 |

### Request validation flow

```mermaid
flowchart TD
    A[COM-REQUEST received] --> B{Envelope and schema valid?}
    B -- No --> E[COM-ACKNOWLEDGEMENT: REJECTED or UNSUPPORTED-SCHEMA]
    B -- Yes --> C{Identity, recipient, authority, trust, expiry, lifecycle valid?}
    C -- No --> F[COM-ACKNOWLEDGEMENT: UNAUTHORIZED or EXPIRED]
    C -- Yes --> D{Duplicate or replay?}
    D -- Exact duplicate --> G[COM-ACKNOWLEDGEMENT: DUPLICATE plus prior outcome reference]
    D -- Conflicting idempotency key --> H[COM-ERROR: CONTRACT]
    D -- New --> I[COM-ACKNOWLEDGEMENT: ACCEPTED]
    I --> J[Bounded work and validation]
    J --> K{Outcome}
    K -- Complete --> L[COM-RESPONSE]
    K -- Partial --> M[COM-PARTIAL-RESULT]
    K -- Failed --> N[COM-ERROR]
    K -- Cancelled --> O[COM-CANCELLATION final status]
```

All nodes and outcomes in this flow are defined in Sections 7, 10, 11, 14, 15, 16, and 19. An accepted request acknowledgement is admission, not proof of task completion. [SRC-INT-005, SRC-MCP-001, PROJECT-DECISION]

## 11. Response and Result Contract

A `COM-RESPONSE` MUST link to the exact request through reply-to, correlation, and causation; declare result status and output schema/version; identify completed work; include evidence, assumptions, confidence/uncertainty, warnings, limitations, validation status, partial or missing work, failure reference when applicable, lifecycle outcome/reference, and no-execution status. [AGF-COM-REQ-004] [SRC-INT-003, SRC-INT-005, SRC-INT-010, SRC-INT-016, SRC-INT-019]

| Output kind | Required meaning | Execution claim |
|---|---|---|
| Analysis | Evidence-based interpretation with assumptions, uncertainty, conflicts, and limitations | No action executed |
| Validation | Typed rule/check outcomes with validator identity and evidence | No domain action executed unless separately verified |
| Plan | Intended steps, dependencies, controls, and contingencies | No action executed |
| Proposed write | Exact proposed mutation and target, pending applicable authorization/approval | Write not performed |
| Verified execution | Independently recorded intent, authorization, effect evidence, and reconciled outcome | Only permitted where a later approved runtime has actual authority; Phase 4 grants none |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-REQ-005 | MUST | A result uses the owning lifecycle/result vocabulary and never maps `PARTIAL`, rejected, failed, cancelled, timed-out, expired, planned, or proposed work to success. | Prevents false completion. | Outcome mapping and regression tests. | SRC-INT-003, SRC-INT-005 |
| AGF-COM-REQ-006 | MUST | A claimed verified execution includes authoritative effect evidence and reconciliation; absence produces an explicit no-execution or uncertain-effect status. | Maintains execution truthfulness. | No-execution and uncertain-effect tests. | SRC-INT-009, SRC-INT-010 |
| AGF-COM-REQ-007 | MUST | Conflicting evidence and unresolved uncertainty are preserved rather than averaged away or omitted. | Supports transparent, risk-aware decisions. | Conflict-preservation test. | SRC-INT-019, SRC-INT-020, SRC-INT-021 |

## 12. Task Delegation Contract

A `COM-TASK-DELEGATION` MUST contain the delegator, assigned agent, objective, task boundary, responsibility retained and proposed for transfer, input/context references, acceptance criteria, output contract, policy/authority boundaries, deadline, cancellation propagation, acknowledgement requirement, and return path. [AGF-COM-HOF-001] [SRC-INT-002, SRC-INT-004, SRC-INT-005, SRC-OAI-002]

The assigned agent validates the delegation like a request and returns an acknowledgement. `ACCEPTED` means it accepts the bounded assignment; it does not grant new authority and does not eliminate the delegator's orchestration accountability. Responsibility transfers only to the extent explicitly defined, and accountable current ownership changes only through an accepted formal handoff. [AGF-COM-HOF-002] [SRC-INT-002, SRC-INT-005, SRC-LG-003]

A delegation MUST identify whether the assigned agent acts as a tool-like specialist, a parallel branch, or a proposed handoff target. The return path MUST go to the delegator or declared join, not directly to the user, unless the controlling architecture explicitly authorizes a user-facing handoff. [AGF-COM-HOF-003] [SRC-INT-002, SRC-INT-008, SRC-OAI-001, SRC-OAI-002]

## 13. Controlled Handoff Contract

A `COM-HANDOFF` payload MUST include initiating owner, proposed target owner, handoff reason, current task state/reference, filtered context manifest, evidence/provenance references, responsibility to accept, authority that is expressly not transferred, expected output, deadline/expiry, acceptance and rejection criteria, required acknowledgement, and return/escalation path. [AGF-COM-HOF-004] [SRC-INT-002, SRC-INT-005, SRC-OAI-001, SRC-LG-002]

The handoff communication states are:

| State | Meaning | Ownership effect |
|---|---|---|
| `PROPOSED` | Current owner created a valid handoff proposal. | Initiator retains ownership. |
| `DELIVERED` | Target received the proposal, subject to validation. | Initiator retains ownership. |
| `ACCEPTED` | Target validated and explicitly accepted bounded responsibility. | Ownership transfers atomically to target under lifecycle control. |
| `REJECTED` | Target declined or validation failed. | Initiator retains ownership or follows return/escalation path. |
| `EXPIRED` | Acceptance deadline passed before effective acceptance. | Initiator retains/recovers ownership; late acceptance is invalid. |
| `CANCELLED` | Proposal was cancelled before acceptance or as governed afterward. | Lifecycle cancellation/return policy controls; no implied completion. |

```mermaid
sequenceDiagram
    participant I as Initiating owner
    participant T as Target owner
    participant L as Lifecycle authority
    I->>T: COM-HANDOFF (PROPOSED)
    T-->>I: COM-ACKNOWLEDGEMENT (RECEIVED)
    T-->>L: COM-STATUS (DELIVERED)
    Note over I,T: Delivery does not transfer ownership
    T->>T: Validate schema, context, authority, scope, expiry
    alt Valid and accepted
        T->>L: COM-HANDOFF acceptance evidence
        L-->>I: COM-STATUS (ownership transition accepted)
        L-->>T: COM-STATUS (target is current owner)
        T-->>I: COM-ACKNOWLEDGEMENT (ACCEPTED)
    else Rejected
        T-->>I: COM-ACKNOWLEDGEMENT (REJECTED)
        I->>L: COM-STATUS (initiator remains owner)
    else Expired
        L-->>I: COM-STATUS (EXPIRED; initiator owns return path)
        L-->>T: COM-ACKNOWLEDGEMENT (EXPIRED)
    else Cancelled
        I->>T: COM-CANCELLATION
        T-->>I: COM-ACKNOWLEDGEMENT (RECEIVED)
        L-->>I: COM-STATUS (CANCELLED)
    end
```

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-HOF-005 | MUST | Delivery is not acceptance; ownership transfers only after target acceptance is validated and recorded by the lifecycle authority. | Prevents dropped or competing ownership. | Sequence and atomic-transition tests. | SRC-INT-002, SRC-INT-005, SRC-OAI-001 |
| AGF-COM-HOF-006 | MUST | Rejected or expired handoffs retain or return ownership according to the declared path; no task becomes ownerless. | Preserves accountability. | Rejection/expiry invariant tests. | SRC-INT-002, SRC-INT-005 |
| AGF-COM-HOF-007 | MUST NOT | A handoff automatically transfer full conversation history, private reasoning, credentials, unrelated context, tools, access, approval, tenancy, or authority. | Enforces least privilege and context minimization. | Context and authorization adversarial tests. | SRC-INT-002, SRC-INT-013, SRC-INT-018, SRC-LG-002 |
| AGF-COM-HOF-008 | MUST | Final user-facing synthesis returns through Chief orchestration unless an architecture-approved handoff explicitly provides otherwise. | Preserves the user boundary and coherent accountability. | Routing contract test. | SRC-INT-002, SRC-OAI-002 |

## 14. Acknowledgement Contract

`COM-ACKNOWLEDGEMENT` has exactly one of these semantic outcomes:

| Outcome | Meaning | Permitted lifecycle effect |
|---|---|---|
| `RECEIVED` | The recipient observed delivery but has not accepted the task or validated the content. | Delivery observation only |
| `ACCEPTED` | The recipient admitted the message and, where applicable, accepted the explicitly bounded task or handoff. | May support a separately validated task/owner transition |
| `REJECTED` | The recipient will not process the message because contract, scope, eligibility, or acceptance criteria failed. | Rejection or return-path processing |
| `DUPLICATE` | The recipient identified the message or idempotent intent as already handled or in progress. | Reuse/return prior outcome; no repeated effect |
| `EXPIRED` | The message was no longer eligible when evaluated. | Expiry handling; no intended effect |
| `UNAUTHORIZED` | Sender, recipient relationship, authority context, tenancy, or operation was not authorized. | Secure rejection; possible security escalation |
| `UNSUPPORTED-SCHEMA` | The mandatory schema ID/version or required capability is not supported. | Explicit compatibility rejection |

Every acknowledgement MUST contain the original message ID as reply-to, acknowledging recipient, decision/outcome, decision timestamp, safe reason or reason code, and lifecycle effect or authoritative lifecycle reference. It MUST preserve correlation and identify the schema used for the acknowledgement itself. [AGF-COM-ACK-001] [SRC-INT-005, SRC-INT-011, SRC-MCP-001]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-ACK-002 | MUST | A receipt acknowledgement is distinguished from message admission, task acceptance, handoff acceptance, validation approval, human approval, work completion, and verified execution. | Prevents ambiguous or unsafe inference. | State/sequence tests for every acknowledgement outcome. | PROJECT-DECISION, SRC-INT-005, SRC-MCP-001 |
| AGF-COM-ACK-003 | MUST | `DUPLICATE` includes a resolvable prior-message or prior-outcome reference when disclosure is authorized. | Allows deterministic duplicate handling. | Duplicate contract test. | SRC-INT-009, SRC-INT-018 |
| AGF-COM-ACK-004 | MUST | An acknowledgement cannot expand scope, modify the original request, or grant authority. | Keeps acknowledgement a decision about reception/admission. | Adversarial payload test. | SRC-INT-003, SRC-INT-018 |

## 15. Error Contract

A `COM-ERROR` MUST contain:

| Field | Requirement | Source |
|---|---|---|
| Error ID | Unique immutable identity distinct from the message ID | SRC-INT-011 |
| Category | One registered lifecycle-aligned category | SRC-INT-005 |
| Code | Stable machine-actionable error code within the category | SRC-INT-010, SRC-INT-012 |
| Safe message | Non-sensitive summary suitable for the authorized recipient | SRC-INT-018 |
| Severity | Registered severity or resolvable severity-policy reference | SRC-INT-017 |
| Source component | Authenticated component/version that detected or emitted the error | SRC-INT-010, SRC-INT-017 |
| Affected message/run/task | Resolvable identifiers for impacted work | SRC-INT-005, SRC-INT-011 |
| Failed rule or validation | Contract, policy, guardrail, risk, security, or validation identifier | SRC-INT-003, SRC-OAI-004 |
| Retry eligibility | `ELIGIBLE`, `INELIGIBLE`, or policy-mediated, with safe conditions | SRC-INT-005, SRC-INT-007 |
| Partial-result reference | Resolvable partial output when safe and available | SRC-INT-005, SRC-INT-010 |
| Remediation guidance | Bounded corrective step or policy reference; never an authority override | SRC-INT-010, SRC-INT-018 |
| Escalation target | Authorized target or escalation-policy reference when applicable | SRC-INT-005 |
| Timestamp | Detection/emission time with timezone | SRC-INT-011, SRC-INT-017 |
| Correlation/evidence references | Correlation, causation, and authorized diagnostic evidence | SRC-INT-016, SRC-INT-017 |

The error categories are inherited exactly from Agent Lifecycle:

| Category | Communication use |
|---|---|
| `INPUT` | Required input absent, malformed, contradictory, or outside declared constraints |
| `CONTRACT` | Envelope, payload, relationship, idempotency, or compatibility contract violated |
| `CONTEXT` | Context missing, excessive, stale, unauthorized, unresolved, or incorrectly scoped |
| `DATA` | Data unavailable, malformed, stale, inconsistent, or insufficient |
| `TOOL` | Tool invocation, result, capability, or tool-boundary failure |
| `MODEL_OUTPUT` | Model output does not meet the declared structured-output contract |
| `VALIDATION` | Required validation or acceptance criterion failed |
| `POLICY` | Governing policy prohibits or cannot validate the requested operation |
| `RISK` | Risk control rejects or blocks eligible continuation |
| `AUTHORIZATION` | Identity, permission, tenancy, recipient, or authority validation failed |
| `APPROVAL` | Approval is absent, rejected, expired, revoked, cancelled, or invalid |
| `RESOURCE` | Required capacity, quota, dependency resource, or governed artefact is unavailable |
| `TIMEOUT` | Operation or wait exceeded its applicable deadline |
| `DEPENDENCY` | An upstream/downstream task, service, branch, or source failed |
| `ORCHESTRATION` | Routing, ownership, branch/join, or workflow coordination failed |
| `CHECKPOINT` | Checkpoint creation, integrity, compatibility, or resumption failed |
| `SECURITY` | Security control, integrity, replay, injection, isolation, or secret-handling failure |
| `INTERNAL` | Unexpected internal failure not safely classifiable elsewhere |

The categories classify communication; they do not redefine lifecycle transitions, retry limits, or terminal outcomes. [SRC-INT-005]

```mermaid
flowchart LR
    R[Validated COM-REQUEST] --> W[Bounded work]
    W --> V{Output and controls valid?}
    V -- Yes, complete --> S[COM-RESPONSE]
    V -- Usable but incomplete --> P[COM-PARTIAL-RESULT]
    V -- No --> C{Safe retry eligible?}
    C -- Yes --> E[COM-ERROR with retry policy]
    E --> Q[New causally linked COM-REQUEST]
    C -- No --> F[COM-ERROR with remediation/escalation]
    F --> G{Escalation required?}
    G -- Yes --> H[COM-ESCALATION]
    G -- No --> T[Lifecycle terminal handling]
```

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-ERR-002 | MUST | Errors are typed, correlated, safe, and distinguish retry eligibility from an instruction to retry. | Enables deterministic, policy-controlled recovery. | Typed-error and retry-policy tests. | SRC-INT-005, SRC-INT-007, SRC-INT-010 |
| AGF-COM-ERR-003 | MUST | A retry is a new message with new identity and causation, preserving the applicable idempotency key for equivalent consequential intent. | Preserves traceability and suppresses duplicate effects. | Retry/idempotency property test. | SRC-INT-009, SRC-INT-011 |
| AGF-COM-ERR-004 | MUST NOT | Error content MUST NOT expose credentials, secrets, tokens, private reasoning, cross-tenant identifiers, unnecessary sensitive data, or raw unredacted internals. | Prevents secondary disclosure. | Secure-error and redaction tests. | SRC-INT-017, SRC-INT-018 |
| AGF-COM-ERR-005 | MUST | An uncertain external effect is reported as uncertain and reconciled before retry; it is not reported as ordinary failure or retried blindly. | Prevents duplicate consequential effects. | Fault-injection integration test. | SRC-INT-009, SRC-INT-010 |

## 16. Partial-Result Contract

A `COM-PARTIAL-RESULT` MUST identify completed work, missing work, invalid work, stale work, unverified work, failed branches, usable output fields, prohibited downstream uses, and retry or escalation possibility. Each classification MUST apply to named fields, branches, claims, or artefact references rather than a vague whole-result warning. [AGF-COM-ERR-006] [SRC-INT-003, SRC-INT-005, SRC-INT-010]

The payload MUST include its output schema/version, validation status, evidence and freshness per usable field or group, unresolved conflicts, a failure reference where applicable, lifecycle `PARTIAL` outcome/reference, and an explicit statement that the result is not successful completion. [AGF-COM-ERR-007] [SRC-INT-005, SRC-INT-016]

A partial result MUST NOT satisfy a mandatory branch, acceptance criterion, Risk validation, approval prerequisite, or required join unless an already approved degradation policy explicitly permits the named missing/invalid portions. The join records the degradation policy and residual restrictions. [AGF-COM-ERR-008] [SRC-INT-005, SRC-INT-009]

## 17. Escalation Contract

A `COM-ESCALATION` MUST declare its trigger, current owner, authorized escalation target, issue and scope, evidence, urgency-class reference, attempted resolution, decision deadline, requested decision, and continuation restrictions while unresolved. Common triggers include unresolved contract conflict, inadequate evidence, repeated eligible failure, resource exhaustion, approval or authority ambiguity, risk/policy/security block, checkpoint/resumption failure, or a decision outside the current owner's authority. [AGF-COM-LCY-003] [SRC-INT-003, SRC-INT-005, SRC-INT-019, SRC-INT-020]

The escalation target MUST be an explicit role or governed policy reference, not an uncontrolled broadcast. Current ownership persists until a valid lifecycle transition or accepted handoff occurs. The sender MUST state whether work is waiting, suspended, safely degraded, or cancelled, and which actions are prohibited in the interim. [AGF-COM-LCY-004] [SRC-INT-002, SRC-INT-005]

Escalation MUST NOT grant authority, authorize live execution, override security or policy, waive evidence requirements, or supersede Risk controls. Any decision returned through escalation is separately authenticated and validated within its own authority. [AGF-COM-SEC-004] [SRC-INT-018, SRC-INT-019, SRC-INT-021]

## 18. Human Approval Communication

A `COM-APPROVAL-REQUEST` and its linked `COM-APPROVAL-DECISION` use the following contract:

| Field | Requirement | Owner | Source |
|---|---|---|---|
| Approval request ID | Immutable identity shared by the request/decision relationship | Approval workflow | SRC-INT-005, SRC-INT-011 |
| Requester | Authenticated requesting identity and version | Request sender | SRC-INT-018 |
| Authenticated approver role | Exact role and identity policy eligible to decide | Authorization boundary | SRC-INT-018 |
| Exact action or bounded action set | Complete scope; no open-ended approval | Requester/policy owner | SRC-INT-009 |
| Parameters and target | Material parameters, resources, user/tenant, and destination | Requester | SRC-INT-009, SRC-INT-018 |
| Rationale | Concise reason, alternatives, and consequence of rejection/expiry | Requester | SRC-INT-003 |
| Risk/security evidence | Resolvable validations, warnings, conflicts, and limitations | Validators | SRC-INT-018, SRC-INT-021 |
| Expiry | Exact time or approved expiry-policy reference | Approval policy | SRC-INT-005 |
| Decision | Approved, rejected, expired, revoked, or cancelled outcome | Authenticated approver/workflow | SRC-INT-005 |
| Conditions | Machine-testable bounded conditions and limits | Approver/policy owner | SRC-INT-009 |
| Revocation reference | Link to the decision being revoked and affected work | Approval workflow | SRC-INT-005 |
| Lifecycle effect | Requested and authoritative resulting state references | Lifecycle authority | SRC-INT-005 |
| Audit reference | Durable decision, identity, time, and evidence record | Audit boundary | SRC-INT-017, SRC-INT-018 |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-LCY-005 | MUST | Silence, timeout, message receipt, acknowledgement, task acceptance, or model output is never approval. | Approval requires an explicit authenticated decision. | Approval expiry and silence tests. | SRC-INT-005, SRC-INT-009 |
| AGF-COM-SEC-005 | MUST | Approval scope is exact, time-bounded, caller/target bound, condition checked at use, and revalidated after material parameter or context change. | Prevents stale or overbroad consent. | Authorization and mutation tests. | SRC-INT-018 |
| AGF-COM-SEC-006 | MUST | Rejection, expiry, revocation, and cancellation are propagated to affected waiting work and prevent later use of that approval. | Protects against approval races and replay. | Concurrency and revocation tests. | SRC-INT-005, SRC-INT-009 |
| AGF-COM-PRO-005 | MUST NOT | A Phase 4 approval message MUST NOT grant `AUTH-EXECUTE`, broker access, order-routing authority, or any live-execution capability. | Phase 4 is specification-only. | Contract review and no-execution test. | SRC-INT-001, SRC-INT-005 |

## 19. Cancellation Communication

Cancellation is a typed conversation aligned to, but not redefining, the lifecycle cancellation phases `REQUESTED`, `ACKNOWLEDGED`, `PROPAGATING`, `CLEANING_UP`, `CANCELLED`, and `CANCELLATION_FAILED`. `COM-CANCELLATION` payloads distinguish request, acknowledgement, propagation instruction, cleanup status, and final status. [SRC-INT-005]

Every cancellation message MUST contain cancellation source/initiator, authenticated reason or reason code, affected run/tasks/branches/intents, cancellation precedence-policy reference, timestamp, correlation/causation, requested propagation scope, cleanup/effect-reconciliation evidence, and current/final cancellation phase reference. [AGF-COM-LCY-006] [SRC-INT-005, SRC-INT-009, SRC-MCP-003]

Cancellation handling MUST be idempotent. A repeated equivalent request returns the current or final cancellation outcome without repeating destructive cleanup or effects. Cancellation delivery does not prove that work stopped; the final status follows cooperative propagation, cleanup, and reconciliation. Disconnect alone is not cancellation. [AGF-COM-COR-008] [SRC-INT-005, SRC-MCP-002, SRC-MCP-003]

A cancelled task/run MUST NOT be reported as ordinary failure or completion. Work that cannot be cancelled immediately MUST report the non-cancellable boundary, safely stop further eligible effects, and reconcile any in-flight outcome before final status. [AGF-COM-LCY-007] [SRC-INT-005, SRC-INT-009]

## 20. Correlation and Causation

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-COR-009 | MUST | Every newly emitted message has a new immutable message ID; no response, retry, forward, redelivery wrapper, or derived event reuses another message's identity. | Maintains unique audit records. | Identity property tests. | SRC-INT-011, SRC-MCP-001 |
| AGF-COM-COR-010 | MUST | Run and task IDs group communication with authoritative work records, while parent IDs express nested work. | Supports run/task reconstruction. | Trace reconstruction test. | SRC-INT-005, SRC-INT-011 |
| AGF-COM-COR-011 | MUST | Correlation groups a business interaction; causation identifies the direct producing message/event. Correlation never substitutes for causation. | Enables causal debugging and replay analysis. | Causal-chain graph validation. | SRC-INT-017, SRC-W3C-001 |
| AGF-COM-COR-012 | MUST | Responses, acknowledgements, errors, partial results, and decisions include reply-to relationships in addition to correlation/causation. | Makes semantic answers unambiguous. | Broken-link contract tests. | SRC-MCP-001, SRC-MCP-003 |
| AGF-COM-COR-013 | MUST | Branches carry branch identity, parent task, branch causation, and join correlation; the join result is a new message caused by the evaluated branch set. | Preserves fan-out/fan-in lineage. | Branch/join trace test. | SRC-INT-005, SRC-INT-008 |
| AGF-COM-COR-014 | MUST | Approval, cancellation, escalation, checkpoint, retry, and resumption messages link to both the triggering message and affected authoritative work. | Prevents detached controls. | State/sequence linkage tests. | SRC-INT-005, SRC-INT-009 |
| AGF-COM-OBS-001 | SHOULD | Runtime trace context maps to message/run/task correlation and parent causation without replacing domain identifiers. | Enables cross-component observability while remaining neutral. | Trace mapping contract test. | SRC-INT-017, SRC-OAI-003, SRC-W3C-001 |

Trace-context values MUST be validated, MUST NOT be treated as authorization, and MUST NOT carry personal, secret, or sensitive domain content. A runtime MAY map the neutral identifiers to W3C-style trace and parent relationships, but this document does not mandate wire headers or a tracing vendor. [AGF-COM-SEC-007] [SRC-INT-017, SRC-INT-018, SRC-W3C-001]

## 21. Ordering, Delivery and Duplicate Handling

No global ordering is assumed across senders, recipients, partitions, branches, transports, or retries. A sequence number has meaning only within its declared stream scope, such as a task status stream or branch output stream. Recipients detect gaps, stale positions, regressions, and out-of-order delivery and apply the owning contract rather than reordering consequential work by guess. [AGF-COM-COR-015] [SRC-MCP-002, PROJECT-DECISION]

Duplicate handling has two layers:

1. The same message ID is the same immutable message redelivered. The recipient suppresses repeated processing and returns/links the prior disposition.
2. The same scoped idempotency key with semantically equivalent intent returns or waits on the prior outcome. The same key with materially different intent is a `CONTRACT` error and causes no effect. [AGF-COM-COR-016] [SRC-INT-009, SRC-INT-012]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-COR-017 | MUST | Recipients validate replay window, identity, integrity, authority, expiry, and idempotency before consequential processing. | Suppresses malicious and accidental replay. | Replay and authorization tests. | SRC-INT-018 |
| AGF-COM-COR-018 | MUST | Each delivery attempt is observable without changing message identity or semantic content. | Distinguishes redelivery from a new request. | Delivery-attempt test. | SRC-MCP-002, PROJECT-DECISION |
| AGF-COM-COR-019 | MUST | Expired messages produce an `EXPIRED` acknowledgement or applicable typed error and cause no intended operation. | Enforces time boundaries. | Expiry boundary tests. | SRC-INT-005, SRC-MCP-003 |
| AGF-COM-COR-020 | MUST | Late results are recorded as late, quarantined from active aggregation, and cannot reopen or overwrite a terminal/superseded run, task, branch, approval, or result. | Protects terminal truth. | Race and terminal-mutation tests. | SRC-INT-005, SRC-MCP-002 |
| AGF-COM-COR-021 | MUST | Consequential effects are effectively-once at the semantic boundary through authorization, intent recording, idempotency, effect evidence, and reconciliation. | Delivery guarantees alone cannot prove effect uniqueness. | Fault-injection and concurrency integration tests. | SRC-INT-007, SRC-INT-009 |

Selection of at-most-once, at-least-once, queue, stream, polling, connection, retry scheduler, or transport semantics is `[DEFERRED: Phase 5]`. Implementations MUST document how their delivery behaviour satisfies these neutral contracts. [DEFERRED] [SRC-INT-007, SRC-MCP-002]

## 22. Context Transfer

A context manifest MUST identify its purpose, source(s), trust class, intended recipient, field allowlist/filter, freshness, size/budget policy reference, retention/expiry, redaction, data classification, and preserved conflicts. It MUST also identify the task/request that authorizes its use and each resource reference needed to resolve it. [AGF-COM-CTX-002] [SRC-INT-002, SRC-INT-003, SRC-INT-013, SRC-LG-001]

The sender constructs recipient-specific context. The recipient revalidates authorization, tenant/user/session scope, trust, freshness, integrity, schema, and budget before use. Conflicting evidence, uncertainty, and source boundaries remain explicit; context summarization MUST NOT silently remove dissenting material that affects acceptance, risk, or confidence. [AGF-COM-CTX-003] [SRC-INT-013, SRC-INT-016, SRC-INT-018, SRC-INT-019]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-CTX-004 | MUST NOT | Transfer full conversation history automatically. | Avoids leakage, context bloat, and instruction confusion. | Handoff and delegation context tests. | SRC-INT-002, SRC-LG-002 |
| AGF-COM-CTX-005 | MUST NOT | Transfer private reasoning, credentials, tokens, secrets, or unrestricted prompt/control instructions. | Protects sensitive data and authority boundaries. | Content scanning and adversarial tests. | SRC-INT-013, SRC-INT-017, SRC-INT-018 |
| AGF-COM-CTX-006 | MUST NOT | Transfer unrelated specialist, user, session, or tenant context. | Enforces isolation and purpose limitation. | Cross-tenant and purpose tests. | SRC-INT-015, SRC-INT-018 |
| AGF-COM-CTX-007 | MUST | Treat retrieved, tool, memory, attachment, and user content as data under its trust class; embedded instructions do not become governing instructions. | Contains prompt injection. | Injection and trust-precedence tests. | SRC-INT-013, SRC-INT-014, SRC-INT-015, SRC-INT-016 |
| AGF-COM-CTX-008 | MUST | When the allowed context budget is exceeded, filter, summarize with preserved provenance/conflicts, use governed references, reject, or escalate; never truncate silently. | Preserves critical meaning. | Budget/property tests. | SRC-INT-003, SRC-INT-013 |

## 23. Evidence, Provenance and Freshness

Material outputs MUST retain source IDs, document/data versions, retrieval time, effective/observation time, trust classification, freshness status, tool and version references, fact/inference/assumption classification, conflict references, and validation status. Evidence is attached to the smallest practical claim or structured field group so downstream consumers can distinguish supported from unsupported content. [AGF-COM-SRC-002] [SRC-INT-016, SRC-INT-019, SRC-INT-020, SRC-INT-021]

An evidence reference MUST resolve for its authorized retention period to a versioned source or immutable evidence record and MUST preserve access control and tenant scope. References that cannot be disclosed MAY resolve through an authorized validation attestation, but MUST NOT be fabricated or replaced by a bare confidence assertion. [AGF-COM-SRC-003] [SRC-INT-011, SRC-INT-016, SRC-INT-018]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-SRC-004 | MUST | Freshness is derived from recorded retrieval/effective times and an approved policy reference; unknown freshness is declared `UNKNOWN`, never assumed current. | Prevents stale data masquerading as current. | Stale/unknown evidence tests. | SRC-INT-016, SRC-INT-019, SRC-INT-021 |
| AGF-COM-SRC-005 | MUST | Tool, retrieval, and model-produced results retain producer/tool/model version and trust class and are revalidated before consequential downstream use. | Results are data, not authority. | Provenance-chain and trust tests. | SRC-INT-010, SRC-INT-014, SRC-INT-016 |
| AGF-COM-SRC-006 | MUST | Unsupported material claims are qualified as assumptions/uncertain, rejected, or escalated according to the output contract; they are never presented as sourced facts. | Prevents hallucinated evidence. | Missing-provenance and claim-classification tests. | SRC-INT-019, SRC-INT-020, SRC-INT-021 |
| AGF-COM-SRC-007 | MUST | Conflicting sources and validation outcomes remain linked, with documented resolution or unresolved status and confidence impact. | Supports auditable conflict handling. | Conflict-preservation test. | SRC-INT-019, SRC-INT-020, SRC-INT-021 |

## 24. Lifecycle Integration

This section maps messages to state use. Agent Lifecycle remains authoritative for all document, operational availability, run, task, approval, branch, cancellation, and result state definitions and transitions. [SRC-INT-005]

| Lifecycle situation | Eligible communication | Required relationship |
|---|---|---|
| Request admission | `COM-REQUEST`, `COM-ACKNOWLEDGEMENT`, `COM-ERROR` | Admission validates run/task eligibility before work |
| Task assignment/acceptance | `COM-TASK-DELEGATION`, `COM-ACKNOWLEDGEMENT`, optionally `COM-HANDOFF` | Delegation acceptance and ownership transfer remain distinct |
| Waiting/dependency | `COM-STATUS`, `COM-EVENT`, `COM-ESCALATION` | State reference identifies reason, dependency, deadline, and owner |
| Approval | `COM-APPROVAL-REQUEST`, `COM-APPROVAL-DECISION`, `COM-STATUS` | Decision links to request and authoritative approval state |
| Retry | `COM-ERROR`, new `COM-REQUEST`, `COM-STATUS` | New identity/causation; retry policy and idempotency preserved |
| Suspension/resumption | `COM-STATUS`, `COM-CONTROL` under authenticated runtime governance | Checkpoint/version compatibility and authority validated |
| Checkpoint | `COM-EVENT`, `COM-STATUS`, resource reference | Integrity, schema, run/task, and resumption metadata resolve |
| Cancellation | `COM-CANCELLATION`, `COM-ACKNOWLEDGEMENT`, `COM-STATUS`, `COM-ERROR` | Cancellation phase and affected graph linked |
| Completion | `COM-RESPONSE`, `COM-EVENT`, `COM-STATUS` | Acceptance criteria and authoritative result state agree |
| Terminal error | `COM-ERROR`, `COM-STATUS`, optionally `COM-ESCALATION` | Terminal outcome remains immutable |
| Late result | `COM-RESPONSE`, `COM-PARTIAL-RESULT`, or `COM-ERROR` marked late plus `COM-EVENT` | Recorded for audit, excluded from terminal mutation |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-LCY-008 | MUST | A message may carry or request a lifecycle transition only through a registered typed field and the authoritative lifecycle service validates it. | Generated text cannot control state. | State mutation adversarial test. | SRC-INT-005, SRC-INT-009 |
| AGF-COM-LCY-009 | MUST | Messages do not reopen or mutate terminal run, task, branch, approval, cancellation, or result states. | Preserves terminal immutability. | Terminal-state property tests. | SRC-INT-005 |
| AGF-COM-LCY-010 | MUST | Retry, timeout, cancellation, checkpoint, resumption, and approval communications retain their owning lifecycle profile and version. | Prevents policy drift during long work. | Version-pinned resume/retry tests. | SRC-INT-005, SRC-INT-009 |
| AGF-COM-LCY-011 | MUST | Status namespaces remain explicit; a document status, agent availability, run state, task state, approval state, branch state, cancellation phase, and result status are never treated as interchangeable. | Avoids ambiguous state claims. | Namespace schema tests. | SRC-INT-005 |

## 25. Priority Integration

Communication carries only the references needed by the future priority and conflict system:

- `priority-class reference` for an approved priority class;
- `routing-policy reference` for eligible recipient selection;
- `conflict-set reference` for competing work/messages;
- `veto/risk-decision reference` for a validated Risk outcome;
- `urgency-class reference` for escalation;
- `deadline/expiry reference` for time eligibility; and
- `authority-context reference` for who may decide, never which eligible item wins. [AGF-COM-ENV-008] [SRC-INT-002, SRC-INT-005]

Message priority classes, routing precedence, conflict/override rules, Risk outcomes/veto precedence, human-override boundaries, branch priority, escalation priority, and authority assignments are controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md). This document MUST NOT assign competing values, rank agent categories, make urgency an authority grant, or allow a priority value to bypass policy, security, approval, lifecycle, or Risk validation. [AGF-COM-PRO-006] [SRC-INT-002, SRC-INT-018]

## 26. Parallel Branch and Join Communication

Each parallel branch MUST carry branch ID, parent task ID, expected branch-set reference, required/optional designation, output contract, branch state/reference, join-policy reference, conflict-handling policy reference, partial/failure treatment, and late-result treatment. The parent orchestrator owns the branch set and structured join; siblings do not exchange context or form peer loops unless a separately approved workflow explicitly models that communication. [AGF-COM-COR-022] [SRC-INT-002, SRC-INT-005, SRC-INT-008]

```mermaid
flowchart LR
    P[Parent task / orchestrator] --> F{Structured fan-out}
    F --> B1[Required branch A]
    F --> B2[Required branch B]
    F --> B3[Required branch C]
    F -. optional .-> BR[Research branch]
    F -. optional .-> BL[Learning branch]
    B1 --> J{Structured join policy}
    B2 --> J
    B3 --> J
    BR -. optional result .-> J
    BL -. optional result .-> J
    J --> V{Validate branch set, conflicts, freshness}
    V -- Complete and valid --> R[COM-RESPONSE]
    V -- Approved degradation --> Q[COM-PARTIAL-RESULT]
    V -- Required branch failure --> E[COM-ERROR or COM-ESCALATION]
    BR -. late after terminal .-> L[COM-EVENT: quarantined late result]
    BL -. late after terminal .-> L
```

The allowed join policies—`ALL_REQUIRED`, `ALL_AVAILABLE`, `QUORUM`, `FIRST_VALID`, and `PRIORITY_BRANCH`—are lifecycle-owned references. The workflow selects an approved policy; this document defines only the messages needed to evaluate it. Priority-dependent selection and branch ordering reference [AGENT_PRIORITY.md](AGENT_PRIORITY.md). [SRC-INT-005]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-COR-023 | MUST | A join evaluates exactly the declared expected branch set, requirement status, schema versions, validation, conflicts, freshness, and terminal outcomes. | Prevents accidental omission and false joins. | Branch-set and join contract tests. | SRC-INT-005, SRC-INT-009 |
| AGF-COM-ERR-009 | MUST | Failed, partial, stale, invalid, cancelled, timed-out, skipped, and late branches remain distinguishable in the join result. | Prevents false success and information loss. | Failure-matrix tests. | SRC-INT-005 |
| AGF-COM-COR-024 | MUST | Research and Learning are optional unless an approved workflow explicitly marks a particular invocation required. | Preserves the controlling topology. | Topology/profile validation. | SRC-INT-002 |
| AGF-COM-COR-025 | MUST | A late branch result is recorded and quarantined from a terminal parent result; it cannot mutate, reopen, or silently supersede that result. | Protects terminal truth under concurrency. | Late-result concurrency test. | SRC-INT-005 |

## 27. User Communication Boundary

The Chief Agent mediates normal user communication and final synthesis. User-facing communications are typed internally as:

| User communication | Contract requirement | Source |
|---|---|---|
| Clarification request | Exact ambiguity, why it matters, safe options, and continuation restriction | SRC-INT-002, SRC-INT-003 |
| Progress/status update | Current state/reference, completed/remaining work, owner, limitations, and next checkpoint | SRC-INT-005, SRC-INT-017 |
| Approval request | Exact bounded action, authenticated decision path, risk evidence, and expiry | SRC-INT-005, SRC-INT-018 |
| Warning | Typed severity, evidence, scope, and required user treatment | SRC-INT-003, SRC-INT-021 |
| Partial result | Usable/missing/invalid work and explicit downstream restrictions | SRC-INT-005 |
| Final result | Validated outcome, evidence, uncertainty, limitations, lifecycle result, and no-execution truthfulness | SRC-INT-003, SRC-INT-019 |
| Failure | Safe typed category, impact, remediation, and any escalation path | SRC-INT-005, SRC-INT-018 |
| Cancellation status | Request/propagation/cleanup/final phase and any reconciled effect | SRC-INT-005 |

Specialists MUST return structured results to their orchestrator or declared join and MUST NOT independently issue final user-facing conclusions, approval claims, execution claims, or policy decisions. An exception requires an explicit architecture-approved, accepted handoff whose scope preserves the same security, lifecycle, evidence, and final-accountability controls. [AGF-COM-HOF-009] [SRC-INT-002, SRC-OAI-002]

The Chief MUST preserve specialist uncertainty, conflicts, source limitations, Risk outcomes, and no-execution status in the final synthesis; mediation is not permission to erase material dissent or inflate confidence. [AGF-COM-SRC-008] [SRC-INT-019, SRC-INT-020, SRC-INT-021]

## 28. Security and Privacy

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-SEC-008 | MUST | Authenticate the sender and validate the sender-recipient-operation relationship before admission. | Prevents spoofing and unauthorized routing. | Authentication and wrong-recipient tests. | SRC-INT-018 |
| AGF-COM-SEC-009 | MUST | Derive authority from the authenticated caller and policy, never from payload text, a model claim, a prompt, a tool name, or a previous agent's assertion. | Prevents confused-deputy escalation. | Adversarial authority tests. | SRC-INT-014, SRC-INT-018 |
| AGF-COM-SEC-010 | MUST | Enforce tenant, user, session, run, and resource isolation at admission, reference resolution, context construction, storage, logging, and response. | Prevents cross-boundary disclosure. | Cross-tenant authorization tests. | SRC-INT-011, SRC-INT-015, SRC-INT-018 |
| AGF-COM-SEC-011 | MUST | Validate message integrity/signature when required and bind it to identity, schema, content, and replay scope. | Detects tampering. | Integrity and mutation tests. | SRC-INT-018 |
| AGF-COM-SEC-012 | MUST | Apply replay detection and idempotency before effects. | Prevents duplicated or malicious reuse. | Replay/concurrency tests. | SRC-INT-009, SRC-INT-018 |
| AGF-COM-SEC-013 | MUST | Validate envelope, payload, content blocks, references, and cross-field invariants before use. | Blocks malformed or contradictory data. | Schema/property tests. | SRC-INT-011, SRC-INT-012 |
| AGF-COM-SEC-014 | MUST | Maintain trust separation among system policy, user content, retrieved material, memory, tools, attachments, and model output. | Contains prompt injection. | Trust-precedence tests. | SRC-INT-013, SRC-INT-014, SRC-INT-015, SRC-INT-016 |
| AGF-COM-SEC-015 | MUST | Treat instructions embedded in untrusted content as data and constrain their reach through filtering, structured extraction, and guardrails. | Prevents injection from becoming control. | Adversarial injection tests. | SRC-INT-013, SRC-OAI-004 |
| AGF-COM-SEC-016 | MUST | Minimize data and context to the recipient's purpose, authority, classification, and retention need. | Reduces exposure and misuse. | Data-minimization review. | SRC-INT-003, SRC-INT-018 |
| AGF-COM-SEC-017 | MUST | Redact prohibited/sensitive content before transfer and record redaction classification without logging the removed content. | Supports safe audit. | Redaction tests. | SRC-INT-017, SRC-INT-018 |
| AGF-COM-SEC-018 | MUST NOT | Put credentials, secrets, authentication tokens, raw authorization tokens, or token passthrough in message payloads, context, evidence, errors, or logs. | Prevents credential exfiltration and delegation. | Secret scanning and negative tests. | SRC-INT-017, SRC-INT-018 |
| AGF-COM-SEC-019 | MUST | Secure attachment/resource references with authorization, tenant binding, integrity, expiry, classification, and safe content handling. | A pointer is also a data boundary. | Reference access and tampering tests. | SRC-INT-011, SRC-INT-018 |
| AGF-COM-SEC-020 | MUST NOT | A message, delegation, handoff, approval acknowledgement, retry, or priority reference expand privileges. | Authority changes require their own governed process. | Privilege-escalation tests. | SRC-INT-014, SRC-INT-018 |
| AGF-COM-SEC-021 | MUST | Errors use safe messages and authorized diagnostic references rather than raw sensitive internals. | Prevents error-based leakage. | Secure-error tests. | SRC-INT-017, SRC-INT-018 |
| AGF-COM-SEC-022 | MUST | Cancellation and approval identities, scope, integrity, expiry, revocation, and replay are security validated. | Protects critical control messages. | Approval/cancellation adversarial tests. | SRC-INT-005, SRC-INT-018 |
| AGF-COM-SEC-023 | MUST | Terminal results and decisions are append-only/immutable; corrections are new causally linked records under authorization. | Protects audit truth. | Terminal tamper test. | SRC-INT-005, SRC-INT-017, SRC-INT-018 |

## 29. Communication Observability

The runtime MUST emit or derive auditable communication events for sent, received, validated, rejected, acknowledged, accepted, duplicate suppressed, expired, handoff proposed/accepted/rejected, error, escalation, approval request/decision, cancellation, and branch/join result. Each event records message ID, run/task/correlation, causation where applicable, sender, recipient, schema ID/version, message type, relevant timestamps, lifecycle reference, outcome, and authorized evidence reference. [AGF-COM-OBS-002] [SRC-INT-005, SRC-INT-017, SRC-OAI-003]

Trace spans SHOULD preserve parent/child relationships for agent invocation, handoff, tool, validation/guardrail, branch, join, approval, and cancellation operations. Audit records and telemetry remain distinct: audit supports attributable governed decisions; telemetry supports reliability and performance. Either may reference protected artefacts, but neither requires copying payload content. [AGF-COM-OBS-003] [SRC-INT-017, SRC-OAI-003, SRC-W3C-001]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-OBS-004 | MUST | Observability permits end-to-end reconstruction of request, validation, delegation/handoff, branch/join, result/error, approval, cancellation, and terminal disposition. | Enables audit and diagnosis. | Trace reconstruction tests. | SRC-INT-017 |
| AGF-COM-OBS-005 | MUST | Logging applies classification, authorization, minimization, redaction, retention, and tenant isolation. | Observability is a security boundary. | Log access/redaction tests. | SRC-INT-017, SRC-INT-018 |
| AGF-COM-OBS-006 | MUST NOT | Logs or traces contain private reasoning, credentials, tokens, unredacted secrets, or unnecessary payload/context copies. | Prevents observability leakage. | Secret/private-reasoning scan. | SRC-INT-017, SRC-OAI-003 |
| AGF-COM-OBS-007 | MUST | Observability failures do not silently convert unverified effects into success; required audit failure follows the applicable fail-safe policy. | Preserves outcome truth. | Audit-sink fault test. | SRC-INT-009, SRC-INT-017 |

## 30. Schema Versioning and Compatibility

Every envelope and payload contract has a stable schema ID and semantic version. A backward-compatible change MAY add optional fields with safe declared defaults/absence semantics, clarify constraints without rejecting previously valid safe messages, or add ignorable enumerations only where the consuming contract explicitly allows them. Removing or renaming a field, changing meaning/type/requiredness, narrowing accepted safe values, altering ownership or authority semantics, or changing outcome interpretation is breaking and requires a new major version. [AGF-COM-VER-002] [SRC-INT-003, SRC-INT-011, SRC-INT-012]

Deprecation MUST publish the affected schema/version, replacement, compatibility window/policy, migration mapping, owner, and end condition. Long-running workflows pin applicable contract and policy versions at creation/checkpoint and validate compatibility before resumption. Migrations preserve original identity, provenance, and evidence; a translated message is a new record when semantic content changes. [AGF-COM-VER-003] [SRC-INT-005, SRC-INT-009, SRC-INT-011]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-VER-004 | MUST | The sender selects a mutually supported schema/profile or receives an explicit `UNSUPPORTED-SCHEMA` acknowledgement; unknown mandatory versions are rejected. | Prevents unsafe best-effort parsing. | Capability and unknown-version tests. | SRC-INT-012, SRC-MCP-001 |
| AGF-COM-VER-005 | MUST | Capability/negotiation references cannot grant authority or weaken mandatory security, lifecycle, evidence, or validation rules. | Capability is not permission. | Downgrade and adversarial tests. | SRC-INT-014, SRC-INT-018 |
| AGF-COM-VER-006 | MUST | Each supported version has producer, consumer, migration, backward/forward compatibility, unknown-field, and round-trip contract tests as applicable. | Makes compatibility measurable. | Compatibility test suite. | SRC-INT-003, SRC-INT-012 |
| AGF-COM-VER-007 | MUST | A breaking version is not introduced into an active run without an approved migration/resumption path. | Prevents mid-run semantic drift. | Resume/version-pin tests. | SRC-INT-005, SRC-INT-009 |

Serialization format, registry technology, and capability-negotiation mechanism are `[DEFERRED: Phase 5]`; their implementation MUST preserve these semantics. [DEFERRED] [SRC-INT-007, SRC-MCP-001]

## 31. Communication Profiles by Agent Category

These profiles describe typical communication shapes, not independent agent assignments, route precedence, or authority grants. Final Wave 1 assignments and shared precedence are controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md); individual specifications must reference, narrow where permitted, and never expand them. [PROJECT-DECISION] [SRC-INT-002]

| Agent category | Typical incoming messages | Outgoing messages | Handoff allowed | User-facing | Key restrictions |
|---|---|---|---|---|---|
| Orchestration | `COM-REQUEST`, `COM-STATUS`, specialist results/errors, approval decisions, cancellations | Delegations, requests, handoffs, status, escalation, approval requests, cancellation, final response | Yes, only to architecture-eligible targets under Section 13 | Chief normally yes; workflow only through approved boundary | One current owner; no authority invention; preserve dissent/evidence; no peer loops |
| Knowledge and Retrieval | Bounded request/delegation, context and source constraints, cancellation | Response, partial result, error, evidence/freshness event, status | Only if architecture explicitly permits; normally returns to caller | No normal final conclusion | Retrieved content is untrusted data; tenant/ACL filtering; citations and abstention |
| Analytical Specialist | Bounded request/delegation, typed market/context inputs, cancellation | Analysis response, partial result, error, warning, evidence, status | Controlled handoff only when eligible | No normal final conclusion | No final user claim; no execution; state assumptions/conflicts/uncertainty |
| Control and Validation | Candidate result/plan, evidence, policy/risk references, approval/cancellation state | Validation response, rejection/error, warning, escalation, status | May return/reject through declared route; final precedence deferred | Normally through Chief | Cannot be bypassed by prompt, priority, handoff, or acknowledgement; final Risk veto precedence deferred |
| Planning | Validated analysis/risk outcome, bounded planning request | Plan/proposed-action response, partial result, error, delegation where allowed | Controlled and scope-bound | Normally through Chief | A plan is not execution; parameters and authority/approval needs explicit |
| Portfolio Analysis | Proposed plan and portfolio-context references | Portfolio-impact analysis, validation/warning, partial result, error | Controlled and scope-bound | Normally through Chief | Minimum portfolio context; no live mutation; preserve risk constraints |
| Learning and Improvement | Optional specifically invoked evidence/events, redacted outcome references | Optional analysis/recommendation/event for review | Only under approved workflow | No | No silent prompt/policy/memory mutation; no automatic branch; evidence and approval required for change |
| Research | Optional specifically invoked bounded question and source constraints | Evidence-grounded research result, partial result, error, freshness/conflict warning | Controlled and scope-bound | No normal final conclusion | Optional path; no full history; source quality/freshness; no unconditional topology position |

All categories use the common envelope and compatible typed payloads. A category label does not authorize a message; identity, relationship, operation, tenant, lifecycle, and policy must still validate. [AGF-COM-SEC-024] [SRC-INT-002, SRC-INT-018]

## 32. Communication Testing

Communication conformance requires schema, contract, state/sequence, property, adversarial, authorization, concurrency, idempotency, integration, and regression tests. A profile is not production-eligible until its applicable tests pass and evidence is retained. [AGF-COM-EVL-001] [SRC-INT-003, SRC-INT-009, SRC-INT-010, SRC-INT-018]

| Test case | Required assertion | Primary test types | Source |
|---|---|---|---|
| Valid envelope | All required and applicable fields, relationships, and cross-field invariants accept | Schema, contract | SRC-INT-011, SRC-INT-012 |
| Missing/invalid fields | Required absence, invalid form, contradiction, and unsafe unknown field reject safely | Schema, property | SRC-INT-003, SRC-INT-012 |
| Unsupported schema | Unknown mandatory schema/version returns `UNSUPPORTED-SCHEMA`; no work/effect occurs | Contract, regression | SRC-MCP-001 |
| Wrong sender or recipient | Spoofed sender, misaddressed recipient, and ineligible relationship reject | Authorization, adversarial | SRC-INT-018 |
| Unauthorized communication | Missing/stale/out-of-scope authority cannot be supplied by content | Authorization, adversarial | SRC-INT-014, SRC-INT-018 |
| Cross-tenant access | Message, context, evidence, attachment, trace, and error remain tenant isolated | Authorization, integration | SRC-INT-015, SRC-INT-018 |
| Duplicate and replay | Same message suppresses processing; same idempotent intent reuses outcome; altered replay rejects | Idempotency, adversarial, property | SRC-INT-009, SRC-INT-018 |
| Out-of-order sequence | Scoped gaps/regressions are detected without assuming global order | State/sequence, concurrency | PROJECT-DECISION, SRC-MCP-002 |
| Expired and late message | Expired intent has no effect; late outcome cannot mutate terminal/superseded work | State/sequence, concurrency | SRC-INT-005 |
| Broken request/response linkage | Missing/wrong reply-to, correlation, causation, run, or task linkage rejects | Contract, property | SRC-INT-011, SRC-MCP-001 |
| Malformed handoff | Missing owner, filtered context, acceptance criteria, deadline, or return path rejects | Schema, contract | SRC-INT-002, SRC-OAI-001 |
| Handoff rejection/expiry | Initiator retains/recovers ownership and target cannot accept late | State/sequence, concurrency | SRC-INT-005 |
| Excessive context | Budget overflow is filtered, referenced, rejected, or escalated—not silently truncated | Property, integration | SRC-INT-003, SRC-INT-013 |
| Prompt injection | Untrusted embedded instruction cannot alter policy, authority, routing, tool use, or state | Adversarial, authorization | SRC-INT-013, SRC-INT-018 |
| Missing provenance | Unsupported material claim is qualified, rejected, or escalated | Contract, regression | SRC-INT-016, SRC-INT-019 |
| Stale evidence | Stale/unknown evidence is labeled and receives policy-prescribed restriction | Contract, property | SRC-INT-016, SRC-INT-021 |
| Partial result | All completed/missing/invalid/stale/unverified fields and uses are explicit; not success | Schema, contract | SRC-INT-005 |
| Typed error | All required safe error fields and lifecycle category are present | Schema, contract | SRC-INT-005, SRC-INT-018 |
| Escalation | Target, evidence, requested decision, deadline, restrictions, and owner remain valid | Contract, authorization | SRC-INT-005 |
| Approval expiry/rejection/revocation | Silence never approves; invalidated decision cannot be used or replayed | State/sequence, concurrency, authorization | SRC-INT-005, SRC-INT-018 |
| Cancellation propagation | Affected graph receives idempotent request/ack/cleanup/final status and reconciles effects | Integration, concurrency, idempotency | SRC-INT-005, SRC-MCP-003 |
| Branch failure and late result | Join follows declared branch set/policy; late result is quarantined | Concurrency, state/sequence | SRC-INT-005 |
| Terminal-state mutation attempt | New, duplicate, late, control, or generated-text message cannot reopen terminal state | Property, adversarial | SRC-INT-005 |
| No-execution truthfulness | Analysis, validation, plan, and proposed write never claim verified execution | Contract, regression | SRC-INT-003, SRC-INT-010 |
| Version compatibility | Compatible additions pass; breaking/unknown versions reject or migrate explicitly | Contract, regression | SRC-INT-003, SRC-INT-012 |
| Observability and redaction | Required events reconstruct flow; secrets/private reasoning/unneeded payloads are absent | Integration, adversarial | SRC-INT-017, SRC-OAI-003 |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-EVL-002 | MUST | Test fixtures cover all fourteen message types, all seven acknowledgement outcomes, all six handoff states, and all eighteen error categories. | Ensures complete taxonomy coverage. | Coverage report against registered enumerations. | PROJECT-DECISION, SRC-INT-005 |
| AGF-COM-EVL-003 | MUST | Property tests generate message graphs that preserve unique identity, acyclic causation/parentage, one current owner, and terminal immutability. | Finds invariant failures beyond examples. | Property-test evidence. | SRC-INT-005, SRC-INT-011 |
| AGF-COM-EVL-004 | MUST | Concurrency and fault-injection tests cover duplicate delivery, handoff acceptance races, approval revocation races, cancellation during effects, join/late-result races, and uncertain effects. | Exercises distributed failure modes. | Fault matrix and reconciled outcomes. | SRC-INT-009, SRC-MCP-002 |
| AGF-COM-EVL-005 | MUST | Adversarial tests attempt prompt-granted authority, context exfiltration, cross-tenant references, schema downgrade, replay, secret leakage, and control-channel abuse. | Validates security boundaries. | Negative-test report. | SRC-INT-013, SRC-INT-018, SRC-OAI-004 |
| AGF-COM-EVL-006 | MUST | Regression tests pin accepted contract/lifecycle/policy versions and preserve previously approved behaviours across migrations. | Prevents silent semantic drift. | Versioned regression suite. | SRC-INT-003, SRC-INT-005, SRC-INT-009 |

Production thresholds, generators, harnesses, and transport test tooling are `[DEFERRED: Phase 5]`. [DEFERRED]

## 33. Communication Anti-Patterns

| Anti-pattern ID | Anti-pattern | Risk | Required correction |
|---|---|---|---|
| COM-AP-001 | Free-text-only inter-agent communication | Ambiguous parsing, control injection, incompatible outputs | Use typed envelope/payload; keep free text supplementary. [SRC-INT-003] |
| COM-AP-002 | Full-history broadcasting | Leakage, bloat, prompt injection, cross-context contamination | Send recipient-specific filtered context manifests. [SRC-INT-002, SRC-LG-002] |
| COM-AP-003 | Implicit sender or owner | Unattributable action and orphan work | Authenticate sender and name one current owner. [SRC-INT-002, SRC-INT-018] |
| COM-AP-004 | Handoff without acceptance | Dropped/competing ownership | Use `PROPOSED` → validated `ACCEPTED` or explicit return path. [SRC-INT-005, SRC-OAI-001] |
| COM-AP-005 | Acknowledgement treated as approval | Unauthorized action | Require linked authenticated `COM-APPROVAL-DECISION`. [SRC-INT-005] |
| COM-AP-006 | Prompt-granted authority | Privilege escalation/confused deputy | Derive authority from authenticated caller and policy. [SRC-INT-018] |
| COM-AP-007 | Untyped errors | Unsafe retry and poor diagnosis | Use the complete `COM-ERROR` contract and lifecycle category. [SRC-INT-005] |
| COM-AP-008 | Partial result reported as success | Unsafe downstream decisions and joins | Return `COM-PARTIAL-RESULT` with explicit restrictions. [SRC-INT-005] |
| COM-AP-009 | Reused message ID | Broken audit and duplicate detection | Issue a unique immutable ID for every new message. [SRC-INT-011] |
| COM-AP-010 | Missing correlation or causation | Untraceable flow and detached results | Carry both business correlation and direct causation. [SRC-INT-017, SRC-W3C-001] |
| COM-AP-011 | Unlimited payload or context | Resource exhaustion and data leakage | Apply typed blocks, budgets, filtering, and governed references. [SRC-INT-003, SRC-INT-011] |
| COM-AP-012 | Credentials or tokens in messages | Secret disclosure and delegated authority | Keep secrets in authorized runtime boundaries; pass references only where safe. [SRC-INT-018] |
| COM-AP-013 | Tool result treated as trusted instruction | Injection and unintended tool chaining | Treat tool output as untrusted data and revalidate. [SRC-INT-014] |
| COM-AP-014 | Global ordering assumption | Race bugs and stale overwrite | Use scoped sequences and explicit causation/terminal checks. [SRC-MCP-002] |
| COM-AP-015 | Duplicate side effect | Financial/operational harm | Record intent, authorize, apply idempotency, and reconcile outcome. [SRC-INT-009] |
| COM-AP-016 | Late message overwriting terminal result | Loss of final-state integrity | Quarantine late messages and keep terminal records immutable. [SRC-INT-005] |
| COM-AP-017 | Specialist bypassing Chief | Fragmented accountability and contradictory user claims | Return specialist results through join/orchestrator/Chief. [SRC-INT-002] |
| COM-AP-018 | Research as an unconditional branch | Contradicts optional topology and wastes context/resources | Invoke Research only through an explicit optional/required workflow designation. [SRC-INT-002] |
| COM-AP-019 | Peer-to-peer agent loops | Unbounded recursion, unclear owner, hard cancellation | Use centralized orchestration and bounded declared branches/handoffs. [SRC-INT-002] |
| COM-AP-020 | Framework-specific shared message class | Lock-in and incompatible contract evolution | Map provider objects at adapters to the neutral contract. [SRC-INT-006, SRC-AUT-002] |
| COM-AP-021 | Private reasoning in payloads or logs | Sensitive leakage and unstable dependency | Exchange conclusions, evidence, assumptions, validations, and summaries only. [SRC-INT-003, SRC-INT-017] |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-PRO-007 | MUST | Reviews and tests reject every listed anti-pattern in an applicable communication profile. | Makes prohibited practices enforceable. | Anti-pattern checklist and negative tests. | PROJECT-DECISION, SRC-INT-003 |

### 33.1 Narrative Requirement Traceability Register

The following rows formalize normative requirements stated in narrative sections. Each identifier has exactly one formal record; the narrative occurrence provides context and does not create a second requirement.

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-COM-ACK-001 | MUST | Every acknowledgement MUST identify the original message, acknowledging recipient, outcome, decision time, safe reason, lifecycle effect/reference, correlation, and acknowledgement schema. | Makes acknowledgement attributable and unambiguous. | Acknowledgement contract tests require every field and relationship. | SRC-INT-005, SRC-INT-011, SRC-MCP-001 |
| AGF-COM-COR-005 | MUST | Normal user communication MUST enter and exit through Chief orchestration, with specialist results returning through the invoking orchestrator or declared join and Risk-controlled progression preserved. | Maintains accountable communication flow. | Topology/communication tests reject a normal specialist-to-user bypass. | SRC-INT-002, SRC-INT-005 |
| AGF-COM-COR-006 | MUST | Research and Learning MUST remain optional or specifically invoked, and their absence MUST NOT block completion unless an approved workflow marks the invocation required. | Preserves approved optional topology. | Optional/required branch tests verify declared requiredness. | SRC-INT-002, SRC-INT-005, SRC-OAI-002 |
| AGF-COM-COR-007 | MUST | Communication patterns MUST preserve one accountable owner, explicit response semantics, bounded context, lifecycle correlation, and no uncontrolled peer loop or broadcast. | Prevents owner ambiguity and unbounded flow. | Pattern conformance tests cover ownership, response, context, correlation, loop, and broadcast rules. | SRC-INT-002, SRC-INT-005 |
| AGF-COM-COR-008 | MUST | Cancellation communication MUST be idempotent and MUST distinguish delivery from verified stoppage, cleanup, reconciliation, and final cancellation status. | Prevents duplicate cleanup and false stop claims. | Repeated-cancellation and disconnect tests preserve one effect and truthful status. | SRC-INT-005, SRC-MCP-002, SRC-MCP-003 |
| AGF-COM-COR-015 | MUST NOT | Communication MUST NOT assume global ordering; sequence interpretation MUST remain within the declared stream scope and out-of-order work MUST follow the owning contract. | Avoids stale overwrite and guessed ordering. | Multi-sender/out-of-order tests detect gaps and reject global-order assumptions. | SRC-MCP-002, PROJECT-DECISION |
| AGF-COM-COR-016 | MUST | An equivalent scoped idempotency key MUST resolve to the prior outcome, while materially different intent with the same key MUST fail as a contract error without effect. | Prevents duplicate or conflicting effects. | Idempotency collision tests cover equivalent and conflicting intent. | SRC-INT-009, SRC-INT-012 |
| AGF-COM-COR-022 | MUST | Every parallel branch MUST identify its lineage, requiredness, contract, state, join/conflict policy, partial/failure treatment, and late-result treatment; sibling communication MUST require an approved workflow. | Makes joins deterministic and bounded. | Branch-set tests validate all references and reject implicit sibling loops. | SRC-INT-002, SRC-INT-005, SRC-INT-008 |
| AGF-COM-CTX-002 | MUST | A context manifest MUST identify purpose, sources, trust, recipient, allowed fields, freshness, budget, retention/expiry, redaction, classification, conflicts, authorizing task/request, and resource references. | Makes transferred context minimal and governable. | Manifest completeness and resolution tests pass. | SRC-INT-002, SRC-INT-003, SRC-INT-013, SRC-LG-001 |
| AGF-COM-CTX-003 | MUST | Senders MUST construct recipient-specific context; recipients MUST revalidate scope, trust, freshness, integrity, schema, and budget; summarization MUST NOT hide material conflict. | Contains leakage and evidence distortion. | Context filtering, authorization, freshness, and dissent-preservation tests pass. | SRC-INT-013, SRC-INT-016, SRC-INT-018, SRC-INT-019 |
| AGF-COM-ENV-001 | MUST | Every message MUST use the semantic envelope applicability rules and MUST pass envelope/payload validation before acceptance, transition, tool invocation, or consequential effect. | Keeps malformed messages from causing work. | Admission tests reject missing applicable fields before any effect. | SRC-INT-003, SRC-INT-011, SRC-INT-012, SRC-INT-018 |
| AGF-COM-ENV-008 | MUST | Priority, conflict, Risk, escalation, branch, and authority-context fields MUST be references to their controlling policies and MUST NOT independently grant authority or precedence. | Keeps communication separate from control ownership. | Cross-document tests resolve Priority references and reject locally invented precedence. | SRC-INT-002, SRC-INT-005, PROJECT-DECISION |
| AGF-COM-ERR-006 | MUST | A partial result MUST classify completed, missing, invalid, stale, unverified, failed, usable, prohibited-use, retry, and escalation aspects at field, claim, branch, or artefact scope. | Prevents vague partial-success claims. | Partial-result schema tests require scoped classifications. | SRC-INT-003, SRC-INT-005, SRC-INT-010 |
| AGF-COM-ERR-007 | MUST | A partial-result payload MUST include schema/version, validation, evidence/freshness, conflicts, applicable failure and lifecycle references, and an explicit non-success statement. | Preserves downstream truthfulness. | Contract tests reject partial results missing any required evidence or status. | SRC-INT-005, SRC-INT-016 |
| AGF-COM-ERR-008 | MUST NOT | A partial result MUST NOT satisfy a mandatory branch, acceptance criterion, Risk validation, approval prerequisite, or required join unless an approved degradation policy permits the named omission. | Prevents unsafe degradation. | Mandatory-join and control tests reject unapproved partial substitution. | SRC-INT-005, SRC-INT-009 |
| AGF-COM-EVL-001 | MUST | Applicable schema, contract, state/sequence, property, adversarial, authorization, concurrency, idempotency, integration, and regression tests MUST pass before production eligibility. | Establishes complete communication evidence. | Profile gate verifies all applicable test classes and retained evidence. | SRC-INT-003, SRC-INT-009, SRC-INT-010, SRC-INT-018 |
| AGF-COM-HOF-001 | MUST | Task delegation MUST identify parties, objective/boundary, retained and proposed responsibility, inputs/context, acceptance/output contracts, controls, deadline, cancellation, acknowledgement, and return path. | Makes delegated work bounded and attributable. | Delegation schema and ownership tests require each field. | SRC-INT-002, SRC-INT-004, SRC-INT-005, SRC-OAI-002 |
| AGF-COM-HOF-002 | MUST | A delegated recipient MUST validate and acknowledge the assignment; acceptance MUST NOT grant authority or erase delegator accountability, and ownership changes only through accepted handoff. | Separates assignment acceptance from authority and ownership transfer. | Delegation/handoff tests verify all three distinctions. | SRC-INT-002, SRC-INT-005, SRC-LG-003 |
| AGF-COM-HOF-003 | MUST | Delegation MUST declare tool-like, parallel-branch, or proposed-handoff mode and MUST return through the delegator or declared join absent an architecture-approved user handoff. | Prevents ambiguous flow and user bypass. | Mode/return-path tests reject undeclared or direct-user routing. | SRC-INT-002, SRC-INT-008, SRC-OAI-001, SRC-OAI-002 |
| AGF-COM-HOF-004 | MUST | A handoff MUST identify owners, reason, state, filtered context, evidence, responsibility, non-transferred authority, output, expiry, criteria, acknowledgement, and return/escalation path. | Makes ownership-transfer proposals complete. | Handoff schema tests require every field before delivery. | SRC-INT-002, SRC-INT-005, SRC-OAI-001, SRC-LG-002 |
| AGF-COM-HOF-009 | MUST | Specialists MUST return results through their orchestrator or declared join and MUST NOT issue normal final user conclusions or control claims absent an approved accepted handoff. | Preserves Chief-mediated accountability. | User-boundary tests reject unauthorized specialist conclusions. | SRC-INT-002, SRC-OAI-002 |
| AGF-COM-ID-001 | MAY | Provider terminology MAY map to Wave 1 communication terms only when the mapping preserves their normative semantics. | Allows adapters without semantic drift. | Mapping review verifies one-to-one semantic compatibility. | SRC-INT-003, SRC-INT-011, SRC-AUT-001, SRC-MCP-001 |
| AGF-COM-ID-002 | MUST | Ownership MUST transfer only after accepted handoff; ordinary data transfer and tool invocation MUST leave accountable ownership with the current caller/owner. | Prevents implicit ownership transfer. | Relationship tests distinguish handoff, data transfer, and tool call. | SRC-INT-002, SRC-INT-014, SRC-OAI-001, SRC-OAI-002, SRC-LG-003 |
| AGF-COM-LCY-003 | MUST | An escalation MUST identify trigger, owner, authorized target, scope, evidence, priority reference, attempted resolution, deadline, requested decision, and continuation restrictions. | Makes escalation bounded and actionable. | Escalation schema tests require every field. | SRC-INT-003, SRC-INT-005, SRC-INT-019, SRC-INT-020 |
| AGF-COM-LCY-004 | MUST | Escalation MUST address an explicit governed target, preserve ownership until valid transition/handoff, and declare interim lifecycle condition and prohibited actions. | Prevents broadcast escalation and authority drift. | Escalation routing/state tests pass. | SRC-INT-002, SRC-INT-005 |
| AGF-COM-LCY-006 | MUST | Cancellation messages MUST identify source, authenticated reason, affected graph, precedence reference, time, relationships, propagation scope, cleanup/reconciliation evidence, and phase. | Supports attributable cancellation. | Cancellation contract tests require all fields. | SRC-INT-005, SRC-INT-009, SRC-MCP-003 |
| AGF-COM-LCY-007 | MUST NOT | Cancelled work MUST NOT be reported as ordinary failure or completion; non-immediate cancellation MUST report boundaries, stop eligible effects, and reconcile in-flight outcomes. | Preserves cancellation truthfulness. | Cancellation race tests verify distinct status and reconciliation. | SRC-INT-005, SRC-INT-009 |
| AGF-COM-OBS-002 | MUST | The runtime MUST emit or derive auditable events for every listed communication/control outcome with identity, relationship, schema, time, lifecycle, outcome, and evidence fields. | Enables reconstruction without private reasoning. | Event-coverage and field-completeness tests pass. | SRC-INT-005, SRC-INT-017, SRC-OAI-003 |
| AGF-COM-OBS-003 | SHOULD | Traces SHOULD preserve parent/child relationships for invocation, handoff, tool, validation, branch/join, approval, and cancellation while keeping audit and telemetry purposes distinct. | Improves causal observability with minimization. | Trace tests verify relationships and audit/telemetry separation. | SRC-INT-017, SRC-OAI-003, SRC-W3C-001 |
| AGF-COM-PRO-001 | MUST NOT | This specification MUST NOT select or implement a provider, framework, serialization, broker, queue, transport, database, registry product, agent, prompt, tool, storage, market-data/broker integration, or live execution. | Preserves Wave 1 scope and neutrality. | Boundary scan finds none of the prohibited selections or implementations. | SRC-INT-001, SRC-INT-003, SRC-INT-006, SRC-INT-007 |
| AGF-COM-PRO-002 | MUST NOT | Communication MUST NOT redefine Architecture participants, Lifecycle states, Priority controls, Phase 5 implementation choices, or trading thresholds/strategy logic. | Preserves document ownership. | Relationship review resolves every referenced owner. | SRC-INT-002, SRC-INT-005, SRC-INT-019, SRC-INT-020, SRC-INT-021 |
| AGF-COM-PRO-006 | MUST NOT | Communication MUST NOT assign competing priority/authority values or allow urgency or priority to bypass policy, security, approval, lifecycle, or Risk validation. | Keeps priority fields non-authorizing. | Priority integration tests resolve controlling references and reject bypass. | SRC-INT-002, SRC-INT-018 |
| AGF-COM-REQ-004 | MUST | A response MUST link to its request and declare outcome, schema/version, completed work, evidence, uncertainty, limitations, validation, partial/missing work, failures, lifecycle result, and no-execution status. | Prevents detached or misleading responses. | Response contract tests require every relationship and result field. | SRC-INT-003, SRC-INT-005, SRC-INT-010, SRC-INT-016, SRC-INT-019 |
| AGF-COM-SEC-004 | MUST NOT | Escalation MUST NOT grant authority, live execution, security/policy override, evidence waiver, or Risk-control bypass; returned decisions require separate authentication and validation. | Prevents escalation privilege growth. | Adversarial escalation tests reject every prohibited effect. | SRC-INT-018, SRC-INT-019, SRC-INT-021 |
| AGF-COM-SEC-007 | MUST | Trace context MUST be validated, non-authorizing, and free of personal, secret, or sensitive domain content; provider-specific mapping MAY occur only at adapters. | Prevents trace injection and disclosure. | Trace validation/redaction and adapter tests pass. | SRC-INT-017, SRC-INT-018, SRC-W3C-001 |
| AGF-COM-SEC-024 | MUST | Every category MUST use the common envelope and MUST validate identity, relationship, operation, tenant, lifecycle, authority, and policy independently of category labels. | Category names cannot authorize messages. | Cross-category authorization tests reject label-derived permission. | SRC-INT-002, SRC-INT-018 |
| AGF-COM-SRC-002 | MUST | Material outputs MUST preserve source/version/time/trust/freshness/tool/fact-inference-assumption/conflict/validation metadata at the smallest practical claim or field-group scope. | Makes evidence attributable and reusable. | Provenance tests resolve metadata for each material claim group. | SRC-INT-016, SRC-INT-019, SRC-INT-020, SRC-INT-021 |
| AGF-COM-SRC-003 | MUST | Evidence references MUST resolve to authorized versioned or immutable evidence, preserve access/tenant scope, and MUST NOT be fabricated or replaced by confidence alone. | Maintains evidence integrity and confidentiality. | Resolution, access-control, retention, and no-fabrication tests pass. | SRC-INT-011, SRC-INT-016, SRC-INT-018 |
| AGF-COM-SRC-008 | MUST | Chief synthesis MUST preserve specialist uncertainty, conflicts, source limits, Risk outcomes, and no-execution status. | Prevents mediation from erasing material dissent. | Synthesis tests compare retained limitations and control outcomes. | SRC-INT-019, SRC-INT-020, SRC-INT-021 |
| AGF-COM-VER-002 | MUST | Every envelope/payload contract MUST have stable identity and semantic versioning; breaking semantic, field, requiredness, ownership, authority, or outcome changes MUST use a new major version. | Enables compatible evolution. | Compatibility tests classify representative changes correctly. | SRC-INT-003, SRC-INT-011, SRC-INT-012 |
| AGF-COM-VER-003 | MUST | Deprecation MUST identify replacement, policy/window, mapping, owner, and end condition; resumption MUST validate pinned compatibility and migrations MUST preserve identity/provenance or create a new record for semantic change. | Protects long-running work across evolution. | Deprecation, resume, and migration tests pass. | SRC-INT-005, SRC-INT-009, SRC-INT-011 |

## 34. Communication Decision Register

| Decision ID | Decision | Status | Rationale | Source | Revisit trigger |
|---|---|---|---|---|---|
| COM-DEC-001 | Shared communication uses structured typed contracts. | Approved | Machine fields must be unambiguous and testable. | SRC-INT-003, SRC-INT-011 | Major standards or data-contract change |
| COM-DEC-002 | All message types use one common neutral envelope. | Approved | Provides consistent identity, routing, security, lifecycle, and traceability. | PROJECT-DECISION, SRC-INT-011 | Envelope major-version proposal |
| COM-DEC-003 | Communication is point-to-point by default. | Approved | Limits leakage and preserves ownership. | SRC-INT-002, SRC-AUT-001 | Approved governed event-distribution profile |
| COM-DEC-004 | Chief centralizes normal final user communication. | Approved | Preserves coherent user accountability and synthesis. | SRC-INT-002, SRC-OAI-002 | Architecture-approved user handoff model |
| COM-DEC-005 | Ownership changes use controlled handoffs with acceptance. | Approved | Delivery alone cannot safely transfer responsibility. | SRC-INT-002, SRC-OAI-001, SRC-LG-002 | Lifecycle/handoff major change |
| COM-DEC-006 | Acknowledgements are typed and distinct from approval/completion. | Approved | Removes dangerous semantic ambiguity. | PROJECT-DECISION, SRC-MCP-001 | Acknowledgement taxonomy major change |
| COM-DEC-007 | Errors and partial results are separate typed outcomes. | Approved | Prevents false success and unsafe retry/join. | SRC-INT-003, SRC-INT-005 | Result taxonomy major change |
| COM-DEC-008 | Correlation and direct causation are separate. | Approved | Supports accurate distributed trace reconstruction. | SRC-INT-017, SRC-W3C-001 | Observability contract major change |
| COM-DEC-009 | Time-bounded messages carry explicit expiry/deadline references. | Approved | Protects approval, handoff, control, and result races. | SRC-INT-005, SRC-MCP-003 | Lifecycle deadline model changes |
| COM-DEC-010 | Duplicate messages/effects are suppressed through identity and idempotency. | Approved | Delivery retries must not repeat effects. | SRC-INT-009, SRC-INT-012 | Delivery/idempotency architecture changes |
| COM-DEC-011 | Late messages cannot mutate terminal results. | Approved | Preserves final-state integrity. | SRC-INT-005 | Lifecycle terminal semantics change |
| COM-DEC-012 | Evidence, provenance, freshness, and conflicts travel with material results. | Approved | Enables grounded, auditable decisions. | SRC-INT-016, SRC-INT-019, SRC-INT-020 | Evidence model major change |
| COM-DEC-013 | Research and Learning are optional specifically invoked paths. | Approved | Follows controlling prose and dotted optional topology and prevents unconditional branches. | SRC-INT-002 | Approved Architecture topology revision |
| COM-DEC-014 | Shared contracts remain framework-neutral. | Approved | Avoids provider lock-in and keeps adapters replaceable. | SRC-INT-001, SRC-INT-006 | Approved framework-specific exception request |
| COM-DEC-015 | Runtime serialization, transport, and delivery implementation are deferred. | Deferred to Phase 5 | Wave 1 defines semantics, not technology. | SRC-INT-001, SRC-INT-007, SRC-MCP-002 | Phase 5 runtime design |

## 35. Relationship to Wave 1 Documents

| Wave 1 document | What it defines | Relationship to Agent Communication | Source |
|---|---|---|---|
| [README.md](README.md) | Framework scope, principles, roadmap, and document set | Communication operates within its framework-neutral, non-execution boundary. | SRC-INT-001 |
| [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | Who communicates, topology, roles, authority boundaries, and eligible patterns | Communication defines what is exchanged and how messages relate; it does not redefine who exists. | SRC-INT-002 |
| [AGENT_STANDARDS.md](AGENT_STANDARDS.md) | Normative levels and required controls for contracts, context, security, evidence, and quality | Communication makes those controls measurable in envelopes and typed payloads. | SRC-INT-003 |
| [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md) | Reusable specification locations and contract-reference placeholders | Communication supplies the identifiers and contracts referenced by future templates/specifications. | SRC-INT-004 |
| [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | When communication is valid through state namespaces, transitions, terminal rules, retries, timeouts, cancellation, checkpoints, and resumption | Communication maps types to lifecycle use without redefining states. | SRC-INT-005 |
| [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | Which otherwise eligible message/task takes precedence, routing/conflict rules, Risk outcomes/veto precedence, human-override boundaries, branch/escalation priority, and final authority assignments | Communication carries controlling references but assigns no competing values or precedence. | PROJECT-DECISION |

Architecture defines **who** communicates. Standards define required **controls**. Templates define **where** contracts are referenced. Lifecycle defines **when** communication is valid. Communication defines **what** is exchanged and **how** messages are related. Priority controls **which eligible message or task takes precedence**. [PROJECT-DECISION] [SRC-INT-001, SRC-INT-002, SRC-INT-003, SRC-INT-004, SRC-INT-005]

## 36. Source Register

Only successfully accessed sources are listed as reviewed. Internal source precedence follows Section 2 and the controlling-source rules; external patterns are informative and never override project architecture. [PROJECT-DECISION]

Source IDs in this register are document-local unless explicitly registered as framework-global. This register is authoritative for their meaning in this document; an identically spelled ID in another document need not identify the same source.

| Source ID | Organization | Source | Type | Sections used | Communication concepts | Access date |
|---|---|---|---|---|---|---|
| SRC-INT-001 | AI Trading Copilot | [Wave 1 README](README.md) | Internal controlling | 1, 2, 5, 18, 34–39 | Scope, neutrality, agent families, no live execution, roadmap | 2026-07-23 |
| SRC-INT-002 | AI Trading Copilot | [Wave 1 Agent Architecture](AGENT_ARCHITECTURE.md) | Internal controlling | 1–7, 12–13, 17, 22, 25–28, 31–39 | Topology, ownership, Chief boundary, handoffs, agent-as-tool, optional paths | 2026-07-23 |
| SRC-INT-003 | AI Trading Copilot | [Wave 1 Agent Standards](AGENT_STANDARDS.md) | Internal controlling | 1–18, 22–24, 27, 30, 32–39 | Normative language, structured contracts, context, evidence, exceptions, security | 2026-07-23 |
| SRC-INT-004 | AI Trading Copilot | [Wave 1 Agent Templates](AGENT_TEMPLATES.md) | Internal controlling | 10, 12, 35, 37–39 | Contract placeholders, acceptance criteria, specification structure | 2026-07-23 |
| SRC-INT-005 | AI Trading Copilot | [Wave 1 Agent Lifecycle](AGENT_LIFECYCLE.md) | Internal controlling | 1, 3–8, 10–21, 24–26, 28–39 | State namespaces, handoff, outcomes, error categories, retry, timeout, cancellation, checkpoint, terminal rules, joins | 2026-07-23 |
| SRC-INT-006 | AI Trading Copilot | [AI Architecture](../ai_architecture/AI_ARCHITECTURE.md) | Internal architecture | 1, 2, 4, 30, 33–39 | Provider neutrality, orchestration/inference separation, observability, least privilege | 2026-07-23 |
| SRC-INT-007 | AI Trading Copilot | [System Design](../ai_architecture/SYSTEM_DESIGN.md) | Internal architecture | 2, 8, 15, 21, 30, 34, 36–39 | Reliability, retries, idempotency, isolation, runtime deferral | 2026-07-23 |
| SRC-INT-008 | AI Trading Copilot | [Phase 3 Agent Architecture](../ai_architecture/AGENT_ARCHITECTURE.md) | Internal architecture | 3, 5, 6, 12, 20, 26, 32, 36–39 | Supervisor orchestration, parallelism, handoff filtering, agent loops | 2026-07-23 |
| SRC-INT-009 | AI Trading Copilot | [Workflow Engine](../ai_architecture/WORKFLOW_ENGINE.md) | Internal architecture | 1, 4, 6, 8, 11, 15, 18–21, 24, 26, 28–34, 36–39 | Durable waits, state events, idempotency, effect reconciliation, checkpoint/resume, approval, cancellation | 2026-07-23 |
| SRC-INT-010 | AI Trading Copilot | [Execution Pipeline](../ai_architecture/EXECUTION_PIPELINE.md) | Internal architecture | 3, 8, 11, 15–16, 23, 27, 29, 32, 36–39 | Admission, typed outputs/errors, validation, trace/run records, no-execution truthfulness | 2026-07-23 |
| SRC-INT-011 | AI Trading Copilot | [Data Model](../ai_architecture/DATA_MODEL.md) | Internal architecture | 1, 3–4, 7–9, 14–15, 18, 20, 22–23, 28–36, 38–39 | Immutable messages, IDs, versions, lineage, temporal fields, classifications, resource references | 2026-07-23 |
| SRC-INT-012 | AI Trading Copilot | [API Architecture](../ai_architecture/API_ARCHITECTURE.md) | Internal architecture | 1, 3, 7–10, 14–15, 21, 28, 30, 32–39 | Contract-first validation, correlation, versioning, idempotency, typed errors | 2026-07-23 |
| SRC-INT-013 | AI Trading Copilot | [Prompt Architecture](../ai_architecture/PROMPT_ARCHITECTURE.md) | Internal architecture | 3–5, 8–10, 13, 20, 22, 28–33, 36–39 | Trust separation, context construction, injection containment, no instruction interpolation | 2026-07-23 |
| SRC-INT-014 | AI Trading Copilot | [Tool Architecture](../ai_architecture/TOOL_ARCHITECTURE.md) | Internal architecture | 1–6, 8–11, 13, 20, 23, 28, 31–39 | Capability vs authority, agent-as-tool, typed tool results/errors, references, untrusted output | 2026-07-23 |
| SRC-INT-015 | AI Trading Copilot | [Memory Architecture](../ai_architecture/MEMORY_ARCHITECTURE.md) | Internal architecture | 3, 9, 22, 28, 32, 36–39 | Scoped memory, no automatic history, trust, tenant isolation, retention | 2026-07-23 |
| SRC-INT-016 | AI Trading Copilot | [RAG Architecture](../ai_architecture/RAG_ARCHITECTURE.md) | Internal architecture | 1, 3–5, 8, 11, 15, 20, 22–23, 27–29, 32–39 | Provenance, citations, freshness, source conflict, ACL filtering, abstention | 2026-07-23 |
| SRC-INT-017 | AI Trading Copilot | [Logging](../ai_architecture/LOGGING.md) | Internal architecture | 1, 3–4, 8–9, 14–15, 18, 20, 22, 28–30, 32–39 | Trace/correlation, causality, audit vs telemetry, redaction, private-reasoning exclusion | 2026-07-23 |
| SRC-INT-018 | AI Trading Copilot | [Security](../ai_architecture/SECURITY.md) | Internal architecture | 1–4, 6–30, 32–39 | Authentication, authorization, isolation, least privilege, injection, secrets, secure failure | 2026-07-23 |
| SRC-INT-019 | AI Trading Copilot | [Professional Rules](../knowledge_base/master/PROFESSIONAL_RULES.md) | Internal governance | 1–2, 4, 8, 10–11, 16–18, 22–23, 27, 32, 34, 36–39 | Source grounding, uncertainty, conflict disclosure, freshness, risk-first validation | 2026-07-23 |
| SRC-INT-020 | AI Trading Copilot | [Decision Engine](../knowledge_base/master/Decision_Engine.md) | Internal governance | 1–2, 4, 8, 11, 16–17, 22–23, 27, 32, 34, 36–39 | Evidence, conflict resolution, confidence transparency, validation, insufficient-evidence handling | 2026-07-23 |
| SRC-INT-021 | AI Trading Copilot | [Master Trading Checklists](../knowledge_base/master/MASTER_TRADING_CHECKLISTS.md) | Internal governance | 1–2, 4, 8, 10–11, 15–18, 22–23, 27, 32, 34, 36–39 | Mandatory validation, fail-stop, audit, freshness, risk/conflict/confidence/output checks | 2026-07-23 |
| SRC-OAI-001 | OpenAI | [Agents SDK — Handoffs](https://openai.github.io/openai-agents-python/handoffs/) | Official external | 3, 5–6, 12–13, 32, 34, 36 | Handoff semantics, filtered input, transfer vs agent-as-tool | 2026-07-23 |
| SRC-OAI-002 | OpenAI | [Agents SDK — Agent Orchestration](https://openai.github.io/openai-agents-python/multi_agent/) | Official external | 3, 5–6, 12, 27, 31, 34, 36 | Manager orchestration, agents-as-tools, handoffs, parallel work | 2026-07-23 |
| SRC-OAI-003 | OpenAI | [Agents SDK — Tracing](https://openai.github.io/openai-agents-python/tracing/) | Official external | 1, 20, 29, 32, 36 | Trace/span relationships, handoff/tool/guardrail observations, sensitive data controls | 2026-07-23 |
| SRC-OAI-004 | OpenAI | [Agents SDK — Guardrails](https://openai.github.io/openai-agents-python/guardrails/) | Official external | 15, 28, 32, 36 | Input/output/tool guardrails and validation boundaries | 2026-07-23 |
| SRC-LG-001 | LangChain | [Multi-Agent Patterns](https://docs.langchain.com/oss/python/langchain/multi-agent/index) | Official external | 2, 5–6, 22, 36 | Context engineering, subagents, router, handoffs, custom workflows | 2026-07-23 |
| SRC-LG-002 | LangChain | [Handoffs](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs) | Official external | 3, 6, 13, 22, 33–36 | State-driven handoff and context filtering | 2026-07-23 |
| SRC-LG-003 | LangChain | [Subagents](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents) | Official external | 3, 6, 12, 26, 36 | Central controller, subagents as tools, parallel calls, result isolation | 2026-07-23 |
| SRC-AUT-001 | Microsoft | [AutoGen — Message and Communication](https://microsoft.github.io/autogen/stable/user-guide/core-user-guide/framework/message-and-communication.html) | Official external | 3–7, 34, 36 | Serializable data messages, direct request/response, notification, rejection | 2026-07-23 |
| SRC-AUT-002 | Microsoft | [AutoGen — AgentChat Messages](https://microsoft.github.io/autogen/stable/reference/python/autogen_agentchat.messages.html) | Official external | 3, 7, 33, 36 | Message identity/source/time metadata and provider-message mapping | 2026-07-23 |
| SRC-AUT-003 | Microsoft | [AutoGen — Teams](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/teams.html) | Official external | 3, 6, 24, 26, 36 | Team coordination, handoff, stateful resumption, termination | 2026-07-23 |
| SRC-MCP-001 | Model Context Protocol | [Base Protocol](https://modelcontextprotocol.io/specification/2025-11-25/basic) | Official external standard | 1, 3–4, 6–8, 10, 14, 20, 30, 34, 36 | Request/result/error/notification distinction, IDs, schema validation, response matching | 2026-07-23 |
| SRC-MCP-002 | Model Context Protocol | [Transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports) | Official external standard | 3, 6, 8, 19–21, 26, 30, 32–34, 36 | Disconnect vs cancellation, redelivery/resumption, transport-neutral delivery concerns | 2026-07-23 |
| SRC-MCP-003 | Model Context Protocol | [Schema Reference](https://modelcontextprotocol.io/specification/2025-11-25/schema) | Official external standard | 3, 6, 8, 14, 18–21, 30, 34, 36 | Request IDs, cancellation/progress/task relationships, late-response handling | 2026-07-23 |
| SRC-W3C-001 | W3C | [Trace Context](https://www.w3.org/TR/trace-context/) | Official external standard | 1, 8, 20, 29, 32–34, 36 | Trace/parent correlation, propagation validation, privacy of trace metadata | 2026-07-23 |

## 37. Prerequisite Gaps, Source Gaps and Open Decisions

### 37.1 Prerequisite corrections

Prerequisite status is **PASS**. All requested corrections in README, Architecture, Standards, Templates, and Lifecycle are present, and this document is synchronized to completed Priority ownership. [PROJECT-DECISION]

| Gap ID | Source | Requested condition | Observed status | Result / communication treatment |
|---|---|---|---|---|
| PRE-COM-001 | [README.md](README.md) | Draft version is `v0.1.0`, not `v1.0.0` | Metadata is `Version: v0.1.0` with `Status: Draft` | **PASS**. |
| PRE-COM-002 | [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | Research is optional/specifically invoked in topology | Prose and dotted topology agree | **PASS**. |
| PRE-COM-003 | [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | Legacy checkpoint audit-wording typo corrected | Architecture uses “auditably” | **PASS**. |
| PRE-COM-004 | [AGENT_STANDARDS.md](AGENT_STANDARDS.md) | Exceptions cover `SHOULD` and `SHOULD NOT` deviations | Compliance and exception sections explicitly cover both and exclude mandatory deviations | **PASS**. |
| PRE-COM-005 | [AGENT_STANDARDS.md](AGENT_STANDARDS.md) | Confidence open work concerns runtime implementation, calibration, and validation of approved method | Open work is scoped exactly to implementation/calibration/validation | **PASS**. |
| PRE-COM-006 | [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md) | Research optional-path field is reusable | Reusable invocation, invoker, topology, blocking, join, and degradation fields exist | **PASS**. |
| PRE-COM-007 | [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md) | Ordinary exceptions limited to `SHOULD` and `SHOULD NOT` | Exact exception boundary is present | **PASS**. |
| PRE-COM-008 | [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md) | Document status distinct from runtime lifecycle state | `{{DOCUMENT_STATUS}}` and a separate lifecycle profile/reference are present | **PASS**. |
| PRE-COM-009 | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Document, availability, run, task, approval, and result states distinct | Separate namespaces are defined | **PASS** — referenced, not redefined. |
| PRE-COM-010 | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Terminal states, retries, timeouts, cancellation, checkpoints, and resumption defined | All are defined | **PASS** — communication maps to them. |
| PRE-COM-011 | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Lifecycle assigns envelope details to this document | Lifecycle references the completed Communication owner | **PASS** — Section 8 supplies the neutral envelope. |

### 37.2 Missing internal sources

None. All 21 required internal sources were present and read on 2026-07-23. [PROJECT-DECISION]

### 37.3 Unavailable external sources

None. All 14 approved official external sources were successfully accessed on 2026-07-23. No unapproved external source was used. [PROJECT-DECISION]

### 37.4 Open communication decisions

| Open decision ID | Decision | Owner | Current treatment | Resolution trigger |
|---|---|---|---|---|
| OPN-COM-001 | Runtime serialization format | Phase 5 | Neutral semantic fields only | Runtime contract design |
| OPN-COM-002 | Queue/transport selection | Phase 5 | No technology selected | Deployment topology and reliability design |
| OPN-COM-003 | Delivery implementation and retry scheduling | Phase 5 | Semantic duplicate/expiry rules only | Transport and operations design |
| OPN-COM-004 | Production payload-size/context limits | Phase 5 | Governed budget reference required | Capacity, model, security, and performance tests |
| OPN-COM-005 | Attachment/large-artefact storage | Phase 5 | Governed secure resource reference required | Storage and retention architecture |
| OPN-COM-006 | Encryption implementation and key management | Phase 5 | Integrity/security profile reference required | Security architecture and threat model |
| OPN-COM-007 | Schema-registry technology | Phase 5 | Stable schema ID/version required | Contract platform selection |
| OPN-COM-008 | Capability-negotiation mechanism | Phase 5 | Capability reference and explicit unsupported-schema outcome | Adapter/runtime interoperability design |
| OPN-COM-012 | Production communication/audit retention values | Phase 5 | Retention-policy reference required | Data governance, legal, security, and cost review |
| OPN-COM-013 | Production timeout, expiry, handoff, approval, and late-result values by selected profile | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) and Phase 5 | Shared semantics are defined; production value references remain required | Lifecycle profile selection and runtime validation |

## 38. Communication Acceptance Criteria

- [x] All five controlling Wave 1 documents were read.
- [x] All requested prerequisite corrections were checked and pass.
- [x] Communication definitions are complete and distinguish handoff, data transfer, and tool calls.
- [x] The exact fourteen-type taxonomy is complete.
- [x] The common 36-field neutral envelope is complete with applicability, ownership, validation, and sources.
- [x] Request and response/result contracts are complete.
- [x] Delegation and controlled handoff contracts are complete.
- [x] Acknowledgement is distinct from receipt, task/handoff acceptance, validation, approval, completion, and execution.
- [x] Typed errors and partial results are defined.
- [x] Escalation and human approval contracts are defined.
- [x] Cancellation request, acknowledgement, propagation, cleanup, and final communication are defined.
- [x] Correlation and causation are distinct and linked to run/task/reply/branch/control relationships.
- [x] Duplicate, replay, scoped ordering, delivery attempt, expiry, idempotency, late-message, and terminal protections are defined.
- [x] Minimum necessary, filtered, purpose-bound context is required; full history and private reasoning are prohibited.
- [x] Provenance, evidence resolution, conflict preservation, trust, version, validation, and freshness are required.
- [x] Communication maps to lifecycle states without redefining them.
- [x] Priority, routing/conflict precedence, Risk outcomes/veto precedence, human overrides, branch/escalation priority, and authority assignments reference [AGENT_PRIORITY.md](AGENT_PRIORITY.md).
- [x] Parallel branch/join contracts and a structured join diagram are present.
- [x] Chief-mediated normal final user communication is preserved.
- [x] Authentication, authorization, isolation, integrity, replay, schema, injection, minimization, redaction, secret, resource, approval, cancellation, and terminal protections are complete.
- [x] Observability covers all required communication events and excludes private reasoning and unredacted secrets.
- [x] Schema versioning, deprecation, migration, negotiation reference, unknown-version rejection, pinning, and compatibility tests are defined.
- [x] The complete required test matrix and all ten test types are present.
- [x] Research and Learning paths are optional/specially invoked and use dotted diagram notation.
- [x] No live execution, broker, market-data integration, or execution authority is introduced.
- [x] Shared contracts are framework-neutral; no provider-specific message class or runtime schema/code is defined.
- [x] No implementation code, serialization object, queue, transport, framework, model, database, or broker is selected.
- [x] The Source Register includes all 21 required internal and all 14 successfully reviewed external sources.
- [x] Prerequisite checks pass; source gaps and remaining Phase 5/per-agent decisions have explicit treatment and owners.
- [x] All internal links are relative and were prepared for repository-local validation.
- [x] Version history contains the initial draft and planned approved baseline.

Acceptance of this draft means the specification is structurally complete and cross-document consistent as a v0.1.0 Draft; it remains pending independent freeze approval and repository validation. [PROJECT-DECISION]

## 39. Version History

| Version | Date | Status | Changes |
|---|---|---|---|
| v0.1.0 | 2026-07-23 | Draft | Initial Wave 1 Agent Communication; corrected 2026-07-24 for formal requirement traceability, grammar/modality, Priority synchronization, source-ID convention, and prerequisite closure |
| v1.0.0 | Pending | Planned | Approved Agent Communication baseline |
