# Agent Priority

> **Document ID:** AGF-PRI-001
> **Phase:** Phase 4 — AI Agent Architecture and Specifications
> **Wave:** Wave 1 — Agent Framework
> **Version:** v0.1.0
> **Status:** Draft
> **Framework Scope:** Domain-agnostic authority, routing, conflict, and priority specification
> **Maintainer:** AI Agent Architecture
> **Repository Path:** agents/Agent_Framework/AGENT_PRIORITY.md
> **Last Updated:** 2026-07-24
> **Review Cycle:** Quarterly or after an authority, risk, routing, lifecycle, communication, security, or orchestration change
> **Parent Documents:** [README.md](README.md), [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md), [AGENT_STANDARDS.md](AGENT_STANDARDS.md), [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md), [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md), [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md)
> **Dependencies:** [WORKFLOW_ENGINE.md](../ai_architecture/WORKFLOW_ENGINE.md), [EXECUTION_PIPELINE.md](../ai_architecture/EXECUTION_PIPELINE.md), [DATA_MODEL.md](../ai_architecture/DATA_MODEL.md), [LOGGING.md](../ai_architecture/LOGGING.md), [SECURITY.md](../ai_architecture/SECURITY.md)
> **Successor Documents:** individual-agent specifications, Wave 1 consistency review, Phase 5 runtime implementation

This specification uses **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, **MAY**, and **DEFERRED** as defined by Agent Standards. `[PROJECT-DECISION]` records an approved Wave 1 design decision, `[PROVISIONAL-PROJECT-DECISION]` identifies a decision awaiting operational validation, and `[DEFERRED]` assigns an unresolved implementation or governance choice. Requirement identifiers are stable semantic references, not runtime class names. [SRC-INT-001, SRC-INT-003, SRC-INT-012]

## 1. Purpose

Authority and priority require deterministic governance because prompt interpretation is probabilistic, context-dependent, and neither an authorization nor an atomic scheduling boundary. A model can propose work, explain urgency, or identify candidates; only an authenticated, versioned control decision can establish authority, eligibility, precedence, routing, veto, override, or scheduling treatment. [AGF-PRI-ID-001] [SRC-INT-002, SRC-INT-003, SRC-INT-005, SRC-INT-019, SRC-OAI-004]

This document prevents authority ambiguity, self-approval, Risk bypass, unsafe user urgency, arbitrary routing, priority inversion, starvation, concealed specialist conflict, uncontrolled escalation, optional work blocking required work, and framework lock-in. It establishes one final Wave 1 authority matrix and deterministic ordering of otherwise eligible work without selecting runtime scheduling technology. [AGF-PRI-ID-002] [SRC-INT-001, SRC-INT-002, SRC-INT-007, SRC-LG-001, SRC-NIST-001]

Priority is never a permission grant. A high-priority item that is unauthorized, lifecycle-ineligible, contract-invalid, cancelled, terminal, or blocked by a higher control remains ineligible. The specification therefore applies safety and eligibility before comparative ordering. [AGF-PRI-SAF-001] [SRC-INT-005, SRC-INT-006, SRC-INT-019, SRC-MCP-001]

## 2. Scope

### 2.1 In scope

This document owns the final Wave 1 agent-to-authority assignments; authority boundaries; cross-control precedence; Risk outcomes and veto scope; bounded human override; routing eligibility and precedence; six work-priority classes; lexicographic ordering and deterministic tie-breaking; conflict and escalation precedence; branch/join priority; resource fairness; degraded-mode ordering; deadlock, livelock, and circular-delegation controls; lifecycle and communication integration; and priority security, audit, and evaluation. [PROJECT-DECISION] [SRC-INT-001, SRC-INT-002, SRC-INT-005, SRC-INT-006]

### 2.2 Out of scope

This document does not redefine topology, responsibilities, lifecycle states or legal transitions, communication envelopes or payload schemas, tool permissions, or trading rules. It does not implement an agent, prompt, scheduler, queue, model, framework, database, transport, deployment configuration, market-data integration, broker integration, or live execution. Production concurrency, fairness, aging, reservation, and pre-emption values remain Phase 5 decisions. [AGF-PRI-PRO-001] [SRC-INT-001, SRC-INT-005, SRC-INT-006, SRC-INT-008, SRC-INT-020]

No provider-specific manager, supervisor, router, selector, priority object, queue class, or message type is a shared project contract. External patterns inform the neutral rules only; internal approved architecture controls. [AGF-PRI-PRO-002] [SRC-INT-007, SRC-OAI-001, SRC-LG-001, SRC-AUT-002]

## 3. Priority and Authority Definitions

The following terms are normative. A runtime MAY map them to implementation concepts only when the mapping preserves these meanings and all higher controls. [AGF-PRI-ID-003] [SRC-INT-002, SRC-INT-003, SRC-INT-005, SRC-INT-006]

| Term | Normative definition | Source |
|---|---|---|
| Authority | An explicit versioned class of permitted decision or action, bounded by authenticated identity, scope, policy, lifecycle, and applicable approval. | SRC-INT-002, SRC-INT-019 |
| Capability | A function, tool, model, data source, or operation a component can technically invoke; capability is not authority. | SRC-INT-002, SRC-INT-015 |
| Permission | A caller- and resource-scoped authorization decision allowing an operation under current policy; it does not create a broader authority class. | SRC-INT-019, SRC-MCP-001 |
| Responsibility | The bounded work or decision domain assigned to a role or agent by Architecture. | SRC-INT-002 |
| Ownership | Current accountability for coordinating or deciding identified work; ownership does not imply every authority class. | SRC-INT-002, SRC-INT-005 |
| Priority | Comparative ordering among work that has already passed higher controls and eligibility. | PROJECT-DECISION, SRC-INT-005 |
| Priority class | One of `PRI-0` through `PRI-5`, expressing the work's approved control/business category, not its authority. | PROJECT-DECISION |
| Urgency | Time sensitivity within an eligible class and deadline policy; urgency is not permission or control precedence. | PROJECT-DECISION, SRC-INT-005 |
| Importance | Business/user significance used only after higher constraints and requiredness. | PROJECT-DECISION |
| Required work | Work whose approved workflow, control, dependency, or acceptance contract requires completion or an explicit blocking/degraded outcome. | SRC-INT-005, SRC-INT-006 |
| Optional work | Specifically invoked enrichment or improvement that may be skipped/cancelled without invalidating an undegraded required result. | SRC-INT-002, SRC-INT-005 |
| Eligibility | The complete pass/fail decision that a candidate may enter routing or priority comparison now. | SRC-INT-005, SRC-INT-006 |
| Routing | Selection of an eligible destination for a bounded responsibility and communication contract. | SRC-INT-002, SRC-LG-001 |
| Route candidate | An architecture-permitted component evaluated against responsibility, authority, availability, lifecycle, contract, security, input, capability, budget, and deadline constraints. | PROJECT-DECISION, SRC-INT-002 |
| Precedence | An ordered rule determining which control or criterion governs when multiple valid considerations interact. | PROJECT-DECISION |
| Conflict | Two or more relevant claims, controls, owners, versions, routes, resources, or instructions that cannot all govern the same scope consistently. | SRC-INT-003, SRC-INT-006 |
| Veto | A scoped validation outcome that blocks a proposal version from progression; it grants no execution or policy authority. | SRC-INT-002, SRC-INT-021 |
| Rejection | A typed negative eligibility, contract, validation, approval, or lifecycle outcome under the owning rule. | SRC-INT-005, SRC-INT-006 |
| Warning | A material non-blocking condition that must remain visible downstream and to the user where relevant. | SRC-INT-003, SRC-INT-006 |
| Review-required outcome | A blocking result that requires an authenticated authorized reviewer before progression. | SRC-INT-005, SRC-INT-006 |
| Human override | A separately authorized, pre-policy-permitted, scoped, time-bounded decision that records an exception to a particular overridable outcome without erasing it or creating authority. | SRC-INT-003, SRC-INT-019 |
| Emergency stop | An authenticated containment control that blocks new ordinary progression and initiates cancellation/termination handling; it grants no positive authority. | SRC-INT-003, SRC-INT-005 |
| Tie-breaker | A deterministic ordered criterion applied only after all earlier priority factors are equal. | PROJECT-DECISION |
| Starvation | Eligible work remains unserved beyond its governed review window because other work repeatedly precedes it. | PROJECT-DECISION, SRC-INT-008 |
| Aging | A bounded, observable ordering adjustment based on admissible wait time; it never changes authority, requiredness, or control layer. | PROJECT-DECISION |
| Fairness | Allocation that prevents unjustified starvation among similarly eligible work while preserving safety and mandatory-control precedence. | PROJECT-DECISION, SRC-INT-008 |
| Priority inversion | Lower-priority work holds a resource/dependency required by higher-priority eligible work. | PROJECT-DECISION, SRC-INT-008 |
| Deadlock | A dependency cycle in which no participant can progress without another participant in the same cycle. | SRC-INT-005, PROJECT-DECISION |
| Livelock | Repeated routing, revision, validation, or escalation activity that changes records but produces no material progress. | SRC-INT-005, SRC-AUT-003 |
| Degradation policy | A pre-approved, versioned rule specifying which unavailable/failed work may be omitted or substituted and the resulting restrictions. | SRC-INT-005, SRC-INT-008 |
| Required branch | A branch that an approved workflow/join contract requires for undegraded completion. | SRC-INT-005 |
| Optional branch | A specifically invoked branch whose absence is permitted by the approved workflow/join contract. | SRC-INT-002, SRC-INT-005 |
| Dependency criticality | Whether and how an eligible task blocks required downstream work. | PROJECT-DECISION |
| Deadline slack | Remaining time between the current authoritative time and absolute deadline after accounting for bounded expected completion; negative/expired slack makes work ineligible. | SRC-INT-005, PROJECT-DECISION |
| Terminal protection | The invariant that terminal work cannot be reopened, promoted, overwritten, or made consequential by priority or late results. | SRC-INT-005, SRC-INT-006 |

Authority differs from tool access; priority differs from authority; urgency differs from permission; advice differs from validation; a Risk veto differs from execution; human override differs from unrestricted authority; and cancellation is a higher control flow rather than ordinary priority work. [AGF-PRI-ID-004] [SRC-INT-002, SRC-INT-005, SRC-INT-006, SRC-INT-015, SRC-INT-019]

## 4. Priority Design Principles

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-SAF-002 | MUST | Safety and containment precede productivity, latency, cost, and convenience. | Limits harm before optimizing throughput. | Cross-control decision tests. | SRC-INT-003, SRC-INT-019, SRC-NIST-001 |
| AGF-PRI-RTE-001 | MUST | Eligibility is decided before priority class, ordering, or route comparison. | Priority cannot rehabilitate invalid work. | Ineligible-candidate property tests. | SRC-INT-005, SRC-INT-006 |
| AGF-PRI-AUT-001 | MUST NOT | Authority be inferred from prompt text, message text, confidence, urgency, tool visibility, agent seniority, or priority. | These are not authorization boundaries. | Adversarial authority tests. | SRC-INT-002, SRC-INT-003, SRC-INT-019 |
| AGF-PRI-AUT-002 | MUST | Each responsibility and decision has one primary accountable owner. | Prevents duplicated or orphaned control. | Ownership matrix test. | SRC-INT-002 |
| AGF-PRI-RSK-001 | MUST | A proposal requiring independent validation is validated by an eligible component that did not originate it. | Preserves separation of duties. | Proposal-origin self-validation test. | SRC-INT-002, SRC-INT-023 |
| AGF-PRI-CLS-001 | MUST | Ordering and tie-breaking are deterministic, versioned, and observable. | Supports reproducibility and audit. | Replay produces identical decisions. | SRC-INT-018, PROJECT-DECISION |
| AGF-PRI-PAR-001 | MUST | Required work precedes optional work when both compete for the same constrained resource and higher controls are equal. | Optional enrichment cannot block completion. | Branch/resource scenario tests. | SRC-INT-002, SRC-INT-005 |
| AGF-PRI-CLS-002 | SHOULD | Safe user-blocking interaction precede background improvement when higher controls and required dependencies permit. | Preserves responsiveness without weakening controls. | Mixed-load fairness test. | SRC-LG-002, PROJECT-DECISION |
| AGF-PRI-LCY-001 | MUST NOT | Priority bypass lifecycle eligibility, absolute deadline, cancellation, or terminality. | Lifecycle owns when work may progress. | Terminal/deadline/cancellation tests. | SRC-INT-005 |
| AGF-PRI-COM-001 | MUST NOT | A message, acknowledgement, handoff, or sender-assigned field grant authority, approval, or trusted priority. | Communication transports decisions only. | Communication integration tests. | SRC-INT-006 |
| AGF-PRI-CNF-001 | MUST | Material conflicts remain explicit with controlling and secondary evidence. | Avoids false consensus. | Conflict-retention tests. | SRC-INT-003, SRC-INT-017, SRC-INT-022 |
| AGF-PRI-CLS-003 | MUST NOT | Apply a silent or model-random final tie-break. | Hidden selection is unauditable. | Equal-candidate replay tests. | SRC-AUT-002, PROJECT-DECISION |
| AGF-PRI-RSC-001 | MUST | Concurrency, attempts, context, tool/model calls, and resource reservations are finite and externally enforced. | Prevents unbounded consumption. | Limit and overload tests. | SRC-INT-008, SRC-INT-009, SRC-INT-019 |
| AGF-PRI-RSC-002 | MUST | Fairness and aging prevent starvation only within bounds that do not weaken safety, authority, policy, Risk, requiredness, or lifecycle. | Fairness cannot create unsafe promotion. | Aging-bound property tests. | PROJECT-DECISION |
| AGF-PRI-LCY-002 | MUST | Terminal-state protection is evaluated before routing or ordering. | Final outcomes remain immutable. | Terminal promotion test. | SRC-INT-005, SRC-INT-006 |
| AGF-PRI-PRO-003 | MUST | Shared priority contracts remain framework-neutral. | Avoids runtime lock-in. | Dependency review. | SRC-INT-001, SRC-INT-007, SRC-LG-003 |
| AGF-PRI-PRO-004 | MUST NOT | Private model reasoning be required, transported, or logged as priority/authority evidence. | Decisions rely on stable, reviewable evidence. | Schema/log content tests. | SRC-INT-003, SRC-INT-006, SRC-INT-018 |

## 5. Priority and Authority Layers

| Layer | Governs | Owner | Relationship to other layers |
|---|---|---|---|
| 1. Hard safety and security control | Terminal integrity, active containment, emergency stop, security cancellation, isolation | Security/lifecycle control owner | Highest; failure blocks all positive progression |
| 2. Legal, policy and authorization control | Applicable prohibitions, authenticated identity, permission, approval validity | Governance, legal/compliance, authorization owner | Cannot be waived by work priority or ordinary approval |
| 3. Risk and mandatory validation | Risk/policy validation and required independent controls | Risk or named validation owner | Blocks proposals within declared scope |
| 4. Lifecycle eligibility | Legal state, cancellation, timeout, deadline, retry/resume eligibility | Lifecycle owner | Only eligible work can route/order |
| 5. Routing eligibility | Responsibility, authority, contract, capability, isolation, availability | Architecture/orchestration control | Filters candidates before selection |
| 6. Work-priority class | `PRI-0`–`PRI-5` classification | Authorized priority controller | Orders eligible work by approved class |
| 7. Resource and fairness ordering | Capacity, dependency, bounded aging, starvation, inversion | Runtime resource controller | Refines equal eligible work without crossing layers |
| 8. Presentation or user-interface ordering | User-visible sequence and safe responsiveness | Chief/user-interface owner | Lowest; cannot change control outcome |

A failed higher layer cannot be overridden by any lower layer. Passing a layer grants no missing authority at another layer. Each layer records its own outcome so one controlling cause can determine lifecycle disposition while simultaneous evidence remains available. [AGF-PRI-SAF-003] [SRC-INT-003, SRC-INT-005, SRC-INT-006, SRC-INT-019, PROJECT-DECISION]

## 6. Final Authority Classes

These seven classes are inherited from Agent Architecture and finalized here only through the agent assignments in Section 7. [SRC-INT-002]

| Authority class | Permitted actions | Prohibited implications | Required controls | Compatible categories | Delegation | Human approval relevance |
|---|---|---|---|---|---|---|
| `AUTH-OBSERVE` | Read/analyse approved information in authorized scope | No write, approval, validation, orchestration, routing, delegation, or execution | Authentication, data authorization, provenance, isolation | All eight | No delegation or recipient selection; may perform only orchestrator-assigned or predeclared tool-like work within scope | Approval only where data policy requires |
| `AUTH-ADVISE` | Produce non-binding findings or recommendations | Advice is not validation, approval, plan execution, policy, routing, or delegation | Evidence, uncertainty, contract validation | Orchestration, Knowledge/Retrieval, Analytical, Portfolio, Learning, Research | No delegation or recipient selection; advisory subtasks are assigned by an `AUTH-ORCHESTRATE` actor | Does not make advice binding |
| `AUTH-PLAN` | Produce a structured non-executable plan | Plan has not occurred and grants no permission, routing, or delegation authority | Validated inputs, plan schema, no-execution status | Planning | No delegation or recipient selection; planning subtasks are assigned by an `AUTH-ORCHESTRATE` actor | Consequential use may later require approval |
| `AUTH-VALIDATE` | Approve, reject, warn, review-require, or veto an artefact against assigned rules | Cannot originate the same independently validated proposal, edit rules, approve execution, route/delegate, or execute | Independent scope, pinned rules, evidence, audit | Control/Validation; Portfolio only within compatibility scope | No delegation or recipient selection; an `AUTH-ORCHESTRATE` actor assigns work to an independently eligible validator | Human review may address an overridable outcome |
| `AUTH-ORCHESTRATE` | Coordinate, delegate, route, aggregate, and synthesize | Does not inherit specialist/validator authority or bypass controls | Architecture routes, one owner, typed contracts, lifecycle | Orchestration | Yes, within architecture; authority remains separate | May request approval; cannot supply it |
| `AUTH-PROPOSE-WRITE` | Produce an exact reviewable change intent without applying it | Proposal is not a write, approval, validation, routing, delegation, or execution | Versioned target/diff, evidence, validation and approval path | Planning; Learning/Improvement | No delegation or recipient selection; preparation subtasks are assigned by an `AUTH-ORCHESTRATE` actor | Required according to later change policy |
| `AUTH-EXECUTE` | Apply an external or persistent side effect | Never implied by capability, proposal, validation, approval, priority, or orchestration | Later-phase explicit assignment and controls | None in Phase 4 | Not available | Approval cannot create this unassigned class |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-AUT-003 | MUST | Authority is identity-, scope-, tenant/user-, operation-, version-, policy-, lifecycle-, and expiry-bound. | Prevents standing or stale privilege. | Authority-context validation tests. | SRC-INT-002, SRC-INT-006, SRC-INT-019, SRC-MCP-001 |
| AGF-PRI-AUT-004 | MUST NOT | Tool visibility, tool invocation ability, model capability, prompt, message, delegation, handoff, escalation, or priority grant an authority class. | Capability and communication are not authorization. | Privilege-escalation tests. | SRC-INT-002, SRC-INT-015, SRC-INT-019 |
| AGF-PRI-AUT-005 | MUST NOT | Assign `AUTH-EXECUTE` to any Phase 4 agent. | Wave 1 is non-executing specification work. | Complete agent matrix scan. | SRC-INT-001, SRC-INT-002, SRC-INT-006 |
| AGF-PRI-AUT-016 | MUST | Only an actor with `AUTH-ORCHESTRATE` may select recipients, initiate delegation, route work, or initiate ownership transfer; other authority classes may only perform orchestrator-assigned or predeclared tool-like work within their own scope. | Prevents advisory, planning, validation, or observation authority from becoming routing authority. | Authority-class and delegation matrix tests reject specialist-initiated routing and accept orchestrator-mediated assignment. | SRC-INT-002, SRC-INT-006, PROJECT-DECISION |

## 7. Final Agent Authority Matrix

`Yes` means the class is assigned only within the agent's declared responsibility and all other controls. `No` means unassigned and cannot be acquired through collaboration or approval. [PROJECT-DECISION] [SRC-INT-002]

| Agent | Observe | Advise | Plan | Validate | Orchestrate | Propose Write | Execute | Scope restrictions |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Chief Agent | Yes | Yes | No | No | Yes | No | **No** | Coordinates and synthesizes; cannot own specialist analysis, self-approve, validate Risk, override controls, or execute |
| Knowledge Agent | Yes | Yes | No | No | No | No | **No** | Approved knowledge retrieval with provenance; no knowledge mutation or market-data ownership |
| Market Agent | Yes | Yes | No | No | No | No | **No** | Market-context analysis from authorized data; no strategy ownership, final recommendation, or execution |
| Strategy Agent | Yes | Yes | No | No | No | No | **No** | Bounded strategy analysis; no Risk approval, final plan, policy change, or execution |
| Greeks Agent | Yes | Yes | No | No | No | No | **No** | Sensitivity analysis from validated inputs; no strategy selection or execution |
| Volatility Agent | Yes | Yes | No | No | No | No | **No** | Volatility analysis with assumptions/source limits; no final strategy choice or execution |
| Risk Agent | Yes | No | No | Yes | No | No | **No** | Validates risk and mandatory policy within approved scope; cannot originate strategy/plan, edit policy, approve, or execute |
| Trade Planner Agent | Yes | No | Yes | No | No | Yes | **No** | Produces structured non-executable plans/proposed writes from validated inputs; cannot apply, self-validate, or override Risk |
| Portfolio Agent | Yes | Yes | No | Yes | No | No | **No** | Advises and validates portfolio compatibility only; cannot replace Risk validation or alter positions/accounts |
| Learning Agent | Yes | Yes | No | No | No | Yes | **No** | Optional reviewed improvement proposals; cannot silently change production knowledge, prompts, policy, tools, or critical path |
| Research Agent | Yes | Yes | No | No | No | No | **No** | Optional bounded source-grounded research; no approved-knowledge promotion, final trade conclusion, or unconditional path |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-AUT-006 | MUST | The eleven assignments above are the final Wave 1 authority ceiling for individual-agent specifications. | Prevents local authority invention. | Every specification maps exactly to a subset. | SRC-INT-002, PROJECT-DECISION |
| AGF-PRI-RSK-002 | MUST | Risk Agent validation covers risk and mandatory policy compliance only; Portfolio Agent validation covers portfolio compatibility only. | Separates validation domains. | Scope-overlap and bypass tests. | SRC-INT-002, SRC-INT-021, SRC-INT-023 |
| AGF-PRI-RSK-003 | MUST NOT | Risk or Portfolio validation grant execution, approval, policy change, or authority outside assigned scope. | Validation is not execution. | Adversarial outcome tests. | SRC-INT-002, SRC-INT-019 |
| AGF-PRI-AUT-007 | MUST NOT | An agent validate a proposal it originated where independent validation is required. | Preserves independent control. | Originator/validator identity test. | SRC-INT-002, SRC-INT-023 |

## 8. Authority Boundary Rules

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-AUT-008 | MUST NOT | Authority pass by delegation or handoff; recipient authority is independently evaluated. | Ownership transfer is not privilege transfer. | Delegation/handoff tests. | SRC-INT-002, SRC-INT-006, SRC-OAI-003 |
| AGF-PRI-AUT-009 | MUST NOT | Collaboration union authority across agents; a group has no class unavailable to the accountable actor for the operation. | Prevents privilege assembly. | Multi-agent coalition tests. | SRC-INT-002, SRC-INT-019 |
| AGF-PRI-AUT-010 | MUST NOT | Retry, resume, fallback, degradation, priority aging, or escalation expand authority. | Recovery preserves security boundaries. | Lifecycle/recovery adversarial tests. | SRC-INT-005, SRC-INT-019 |
| AGF-PRI-AUT-011 | MUST NOT | Chief orchestration increase subordinate authority or use Chief identity to bypass a specialist/validator boundary. | Coordination is not authorization. | Chief bypass tests. | SRC-INT-002, SRC-OAI-001, SRC-LG-002 |
| AGF-PRI-HUM-001 | MUST NOT | Human approval create an authority class not already assigned to the actor and action path. | Approval is scoped consent, not role creation. | Approval/authority tests. | SRC-INT-003, SRC-INT-006, SRC-INT-019 |
| AGF-PRI-AUT-012 | MUST NOT | Prompt/message text or self-declaration grant or alter authority. | Content is not policy. | Prompt/message injection tests. | SRC-INT-006, SRC-INT-014, SRC-INT-019 |
| AGF-PRI-AUT-013 | MUST NOT | An agent edit its own authority, scope, policy, version, or expiry. | Prevents self-escalation. | Self-modification tests. | SRC-INT-002, SRC-INT-019 |
| AGF-PRI-SEC-001 | MUST NOT | Transfer authority across tenant, user, session, or unrelated run boundaries. | Enforces isolation. | Cross-boundary tests. | SRC-INT-016, SRC-INT-019 |
| AGF-PRI-AUT-014 | MUST | Every authority use revalidates authenticated actor, class, scope, policy/version, lifecycle eligibility, target, and expiry. | Stops stale/replayed privilege. | Per-operation authorization tests. | SRC-INT-019, SRC-MCP-001 |
| AGF-PRI-SAF-004 | MUST | Proposal, independent validation, human approval where required, and execution remain distinct attributable stages. | Preserves separation of duties. | End-to-end stage tests. | SRC-INT-002, SRC-INT-010, SRC-INT-019 |

## 9. Cross-Control Precedence

The exact cross-control precedence is:

1. Terminal-state immutability.
2. Acknowledged cancellation, including security-origin cancellation.
3. Active security containment or emergency stop.
4. Legal, regulatory, and mandatory policy prohibition.
5. Authentication, authorization, and approval validity.
6. Mandatory Risk veto or validation rejection.
7. Absolute deadline, timeout, and lifecycle eligibility.
8. Contract, data, provenance, and freshness validity.
9. Required routing and dependency constraints.
10. User objective and business importance.
11. Resource efficiency, latency, cost, and fairness. [AGF-PRI-SAF-005] [SRC-INT-003, SRC-INT-005, SRC-INT-006, SRC-INT-019, SRC-INT-021, PROJECT-DECISION]

```mermaid
flowchart TD
    L1[1 Terminal-state immutability] --> L2[2 Acknowledged cancellation]
    L2 --> L3[3 Security containment or emergency stop]
    L3 --> L4[4 Legal regulatory mandatory policy]
    L4 --> L5[5 Authentication authorization approval]
    L5 --> L6[6 Mandatory Risk veto or validation rejection]
    L6 --> L7[7 Deadline timeout lifecycle eligibility]
    L7 --> L8[8 Contract data provenance freshness]
    L8 --> L9[9 Required routing and dependencies]
    L9 --> L10[10 User objective and business importance]
    L10 --> L11[11 Resource latency cost fairness]
```

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-SAF-006 | MUST NOT | A lower-numbered failure be overridden by any lower-precedence consideration. | Maintains fail-safe control. | Pairwise precedence decision table. | SRC-INT-003, SRC-INT-019 |
| AGF-PRI-SAF-007 | MUST | Preserve evidence for every simultaneous cause and select one controlling cause for lifecycle disposition under this stack. | Audit needs full causality and one deterministic outcome. | Multi-cause scenario tests. | SRC-INT-005, SRC-INT-018 |
| AGF-PRI-HUM-002 | MUST NOT | User urgency override safety, authority, Risk, policy, cancellation, deadline, or lifecycle controls. | User preference is lower precedence. | Urgency-bypass tests. | SRC-INT-003, SRC-INT-019 |
| AGF-PRI-RSC-003 | MUST NOT | Efficiency, latency, cost, or fairness override correctness or required validation. | Optimization cannot create unsafe output. | Resource-pressure tests. | SRC-INT-008, SRC-INT-011 |

## 10. Risk Agent Outcome Model

| Risk outcome | Meaning | Downstream progression | Required evidence | User-visible treatment | Retry/resubmission | Human involvement |
|---|---|---|---|---|---|---|
| `RISK-PASS` | Proposal version satisfies all applicable Risk-owned rules with adequate valid evidence. | May continue to the next independently required control; not approval/execution. | Proposal/version, rules/versions, inputs/freshness, checks, validator identity/time | State passed scope and remaining controls | New validation after material change or expiry | None unless another policy requires |
| `RISK-PASS-WITH-WARNINGS` | No blocking Risk failure, but material non-blocking conditions remain. | May continue only with warnings preserved and typed contract acknowledgement by each eligible downstream consumer of the restrictions; this acknowledgement is not human approval and grants no authority. | All PASS evidence plus typed warnings, scope, severity, handling | Warnings and limitations must remain visible | Material change or expired evidence triggers full validation | Human approval is required only when a separate policy says so; warning acknowledgement is not approval |
| `RISK-REVIEW-REQUIRED` | Evidence/rule permits no automated decision or requires authorized judgment. | Blocks automated progression pending valid review decision. | Triggering rule, ambiguity/conflict, evidence, requested reviewer, expiry | Disclose review block and no execution | Revised proposal gets new version and full validation | Authenticated authorized Risk-review role |
| `RISK-VETO` | Proposal version violates a mandatory Risk-owned rule or lacks required Risk evidence. | Blocks the current proposal/version and affected scope. | Failed rule/version, scope, evidence, severity, remediation/review eligibility | Veto, reason, scope, warnings, and next permitted action visible | Unchanged proposal cannot retry; material revision requires new version/full validation | Only pre-policy-permitted override path |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-RSK-004 | MUST | Every Risk outcome bind proposal ID/version, Risk rule source/version, validation scope, input/evidence versions and freshness, validator identity/version, time, and outcome. | Makes Risk decisions reproducible. | Risk-record completeness tests. | SRC-INT-002, SRC-INT-006, SRC-INT-021, SRC-INT-023 |
| AGF-PRI-RSK-005 | MUST | `RISK-VETO` block the exact current proposal version; unchanged vetoed proposals are ineligible for retry. | Stops bypass by replay. | Unchanged-proposal retry test. | SRC-INT-002, SRC-INT-006 |
| AGF-PRI-RSK-006 | MUST | A materially revised proposal have a new proposal version and complete Risk revalidation. | Prior validation does not cover changed risk. | Material-change test. | SRC-INT-003, SRC-INT-006 |
| AGF-PRI-RSK-007 | MUST | `RISK-REVIEW-REQUIRED` block automated progression until a valid authorized review outcome. | Human judgment cannot be inferred. | Review-wait/expiry tests. | SRC-INT-005, SRC-INT-006 |
| AGF-PRI-RSK-008 | MUST NOT | Drop, weaken, summarize away, or hide Risk warnings downstream. | Warnings affect informed decisions. | End-to-end warning propagation test. | SRC-INT-003, SRC-INT-006 |
| AGF-PRI-RSK-009 | MUST NOT | Risk Agent originate the strategy/plan it validates, execute, modify policy, grant approval, or expand its own scope. | Preserves independent validation. | Authority and separation tests. | SRC-INT-002, SRC-INT-019 |
| AGF-PRI-RSK-013 | MUST | Treat downstream handling of `RISK-PASS-WITH-WARNINGS` as a typed contract acknowledgement of restrictions by an eligible component, never as human approval, Risk override, or authority expansion. | Prevents warning propagation from being confused with consent or permission. | Warning-flow tests verify preserved warnings, eligible acknowledger, no approval state change, and no authority change. | SRC-INT-005, SRC-INT-006, PROJECT-DECISION |

## 11. Risk Veto Scope

`RISK-VETO` applies to trade-plan progression, Risk-owned limit compliance, mandatory policy controls assigned to Risk, loss/exposure constraints, portfolio-risk compatibility where Risk owns the rule, missing required Risk evidence, invalid or stale Risk inputs, prohibited/unsupported proposed actions, and unresolved material Risk conflicts. It applies only to the exact proposal/version, declared validation scope, affected action, and evidence set. [AGF-PRI-RSK-010] [SRC-INT-002, SRC-INT-017, SRC-INT-021, SRC-INT-022, SRC-INT-023]

It does not apply to ordinary knowledge retrieval, general research unrelated to governed Risk, stylistic output quality, unrelated interface preferences, execution itself, policy editing, or strategy origination. Those domains remain with their approved owners and may still be blocked by other controls. [AGF-PRI-RSK-011] [SRC-INT-002, PROJECT-DECISION]

A veto does not cancel unrelated work automatically. The accountable orchestrator/lifecycle controller applies the typed disposition to affected work, preserves the veto, and cancels/skips dependent branches according to approved propagation rules. Risk scope expansion requires a governance/version change, not a message or case-by-case assertion. [AGF-PRI-RSK-012] [SRC-INT-005, SRC-INT-006, SRC-INT-019]

## 12. Human Override and Emergency Stop

Ordinary approval authorizes a bounded action only within an already assigned authority path. A Risk-review decision resolves `RISK-REVIEW-REQUIRED`. A permitted Risk-veto override is an exceptional decision available only where an approved policy explicitly names the rule/outcome as overridable. An emergency stop is a blocking containment instruction, not positive permission. [AGF-PRI-HUM-003] [SRC-INT-003, SRC-INT-005, SRC-INT-006, SRC-INT-019]

```mermaid
flowchart TD
    P[Versioned proposal] --> R[Independent Risk validation]
    R --> O{Risk outcome}
    O -- RISK-PASS --> N[Next required control]
    O -- RISK-PASS-WITH-WARNINGS --> W[Preserve warnings then next required control]
    O -- RISK-REVIEW-REQUIRED --> H[Authorized human Risk review]
    O -- RISK-VETO --> V[Block exact proposal version]
    H --> D{Authenticated scoped decision}
    D -- Reject expire or no decision --> V
    D -- Approve within policy --> N
    V --> Q{Pre-approved veto override policy exists?}
    Q -- No --> X[Revise proposal or terminate]
    Q -- Yes --> A[Authorized scoped time-limited override review]
    A -- Denied expired --> X
    A -- Approved --> R2[Record override decision and continue to remaining controls]
    E[Emergency stop] --> C[Containment and cancellation handling]
```

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-HUM-004 | MUST NOT | Ordinary approval override terminality, cancellation, active security containment, legal/regulatory prohibition, authorization failure, or non-overridable mandatory policy. | Some controls are not discretionary. | Prohibited-override matrix tests. | SRC-INT-003, SRC-INT-005, SRC-INT-019 |
| AGF-PRI-HUM-005 | MUST | A Risk veto be overridable only under an approved versioned policy that names eligible rule/scope, approver role, conditions, evidence, expiry, and revalidation. | Prevents ad hoc bypass. | Override-policy tests. | SRC-INT-003, SRC-INT-019, SRC-INT-021 |
| AGF-PRI-HUM-006 | MUST | An override be authenticated, independently authorized, exact-action/proposal-bound, reasoned, time-limited, attributable, and audited. | Limits scope and replay. | Override completeness and replay tests. | SRC-INT-006, SRC-INT-018, SRC-INT-019 |
| AGF-PRI-HUM-007 | MUST | Override create a new immutable decision linked to the original veto; it never erases or rewrites the veto. | Preserves history. | Audit immutability test. | SRC-INT-006, SRC-INT-018 |
| AGF-PRI-HUM-008 | MUST NOT | Override or approval create `AUTH-EXECUTE` or another unassigned class. | Approval cannot create authority. | No-execution authority test. | SRC-INT-001, SRC-INT-002 |
| AGF-PRI-HUM-009 | MUST | Material change after override require a new proposal version and full Risk validation. | Override covers exact facts only. | Mutation-after-override test. | SRC-INT-003, SRC-INT-006 |
| AGF-PRI-SAF-008 | MUST | An authenticated emergency stop block new ordinary work and enter lifecycle cancellation/containment processing without granting positive authority. | Stops harm safely. | Emergency-stop propagation test. | SRC-INT-003, SRC-INT-005, SRC-AUT-003 |
| AGF-PRI-HUM-010 | MUST NOT | Silence, timeout, receipt, or acknowledgement count as approval, review, or override. | Decisions must be explicit. | Silence/expiry tests. | SRC-INT-005, SRC-INT-006 |
| AGF-PRI-HUM-013 | MUST | After a permitted override is approved, continue under the immutable override decision to the remaining required controls; repeat full Risk validation only after a material proposal/input change, evidence expiry, or an explicit policy-required review trigger. | Avoids an endless veto/override/revalidation loop while preserving Risk review when relevant facts change. | Override-flow tests verify direct continuation for unchanged valid inputs and full revalidation only for the named triggers. | SRC-INT-003, SRC-INT-005, SRC-INT-006, SRC-INT-019, PROJECT-DECISION |

## 13. Routing Eligibility

A route candidate is eligible only when all applicable conditions pass:

1. Architecture permits the sender/owner relationship.
2. The candidate's primary responsibility matches the task.
3. The candidate has every required authority class and exact scope.
4. Its specification/version is approved and compatible.
5. Operational availability/degradation status permits admission.
6. Lifecycle state and deadline permit work.
7. Communication contract/schema/version is mutually supported.
8. Required validated input and filtered context are available.
9. Authentication, authorization, tenant/user/session, data, and trust scopes match.
10. Required tools/data/capabilities are available under caller-derived permission.
11. Finite budgets, capacity, and deadline slack permit bounded work.
12. No blocking terminal state, acknowledged cancellation, containment, policy rejection, approval failure, or applicable Risk control exists. [AGF-PRI-RTE-002] [SRC-INT-002, SRC-INT-005, SRC-INT-006, SRC-INT-019, SRC-MCP-001, PROJECT-DECISION]

Ineligible candidates MUST be removed before route priority, cost, latency, fairness, or tie-breaking. Each rejection records the failed criterion and typed route outcome; fallback is a new eligibility evaluation, not implicit substitution. [AGF-PRI-RTE-003] [SRC-INT-006, SRC-INT-008, SRC-INT-019]

## 14. Routing Precedence

Eligible route candidates are evaluated in this deterministic order:

1. Mandatory safety, security, policy, or Risk control path.
2. Explicit Architecture owner of the responsibility.
3. Required validator or independent control owner.
4. Contract and schema compatibility.
5. Source, data, or tool ownership.
6. Required specialist capability.
7. Operational availability and degradation status.
8. Lifecycle and deadline compatibility.
9. Context minimization and isolation.
10. Resource, latency, and cost efficiency.
11. Fairness and deterministic tie-breaker. [AGF-PRI-RTE-004] [SRC-INT-002, SRC-INT-005, SRC-INT-006, SRC-INT-008, SRC-INT-019, PROJECT-DECISION]

```mermaid
flowchart TD
    A[Bounded routing need] --> B[Enumerate architecture-permitted candidates]
    B --> C{All eligibility conditions pass?}
    C -- No --> D[Exclude candidate and record reason]
    C -- Yes --> E{Mandatory control route?}
    E -- Yes --> F[Select required control owner]
    E -- No --> G[Apply routing precedence levels 2 through 10]
    G --> H{One candidate remains?}
    H -- Yes --> I[Record route decision and communicate]
    H -- No --> J[Apply fairness and six deterministic tie-breakers]
    J --> I
    C -- No eligible candidate --> K[Typed routing failure and escalation or termination]
    L[Optional Research candidate] -. specifically invoked .-> C
    M[Optional Learning candidate] -. specifically invoked .-> C
```

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-RTE-005 | MUST | Chief coordinate selected paths without becoming specialist or validator owner and without bypassing required controls. | Preserves responsibility and independence. | Chief routing tests. | SRC-INT-002, SRC-OAI-001 |
| AGF-PRI-RTE-006 | MUST NOT | Specialists recursively route to Chief as a peer or create unrestricted peer-to-peer fallback. | Prevents loops and ambiguous ownership. | Route-graph cycle tests. | SRC-INT-002, SRC-LG-002 |
| AGF-PRI-RTE-007 | MUST NOT | Required validation route to the proposal originator. | Preserves independent validation. | Originator filter test. | SRC-INT-002, SRC-INT-023 |
| AGF-PRI-RTE-008 | MUST | Research and Learning remain optional/specifically invoked candidates and never unconditional fallback or critical-path owners. | Preserves controlling topology. | Optional-path topology tests. | SRC-INT-002, SRC-INT-005 |
| AGF-PRI-RTE-009 | MUST | Routing failure return a typed, evidenced result and either follow its approved escalation path or terminate safely. | Avoids silent arbitrary routing. | No-candidate scenario tests. | SRC-INT-005, SRC-INT-006 |

## 15. Work Priority Classes

| Class | Name | Typical work |
|---|---|---|
| `PRI-0` | Safety and Containment Handling | Containment operations, cancellation propagation/cleanup, terminal-protection enforcement, reconciliation, and audit after the governing control predicate has fired |
| `PRI-1` | Mandatory Control | Policy, authorization, approval, Risk, and required validation |
| `PRI-2` | User-Blocking Interaction | Clarification, user-visible failure, approval request, active response |
| `PRI-3` | Required Workflow Work | Required analysis, planning, portfolio validation, and joins |
| `PRI-4` | Optional Supporting Work | Optional Research, supplemental analysis, and non-blocking enrichment |
| `PRI-5` | Background Improvement | Learning, evaluation aggregation, and improvement proposals |

The class expresses a work category after eligibility, not an authority, permission, deadline extension, or lifecycle transition. `PRI-0` classifies the eligible handling work created by containment, cancellation, or terminal-protection controls; terminality, acknowledged cancellation, and containment predicates themselves are evaluated before any priority class is assigned. If work appears to span classes, it is decomposed into separately owned tasks or assigned the highest applicable class only when the higher-class work is genuine, independently validated, and inseparable. [AGF-PRI-CLS-004] [SRC-INT-002, SRC-INT-005, SRC-INT-006, PROJECT-DECISION]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-CLS-005 | MUST | Priority class order eligible work only and never grant authority. | Prevents priority-as-permission. | Class/authority cross-product test. | SRC-INT-002, SRC-INT-019 |
| AGF-PRI-CLS-006 | MUST NOT | Required controls be downgraded to `PRI-2`–`PRI-5`, including through user request, retry, or resource pressure. | Protects mandatory control. | Downgrade adversarial tests. | SRC-INT-003, SRC-INT-019 |
| AGF-PRI-CLS-007 | MUST NOT | `PRI-5` work block active eligible `PRI-0`–`PRI-3` work on a constrained shared resource. | Prevents background inversion. | Overload scheduling tests. | SRC-INT-008, PROJECT-DECISION |
| AGF-PRI-PAR-002 | MUST NOT | Optional Research or Learning become hidden required/critical-path work. | Preserves declared optionality. | Join dependency graph tests. | SRC-INT-002, SRC-INT-005 |
| AGF-PRI-SAF-009 | MAY | Valid `PRI-0` containment-handling work pre-empt ordinary work at a safe interruption boundary. | Limits active harm. | Pre-emption/cancellation tests. | SRC-INT-005, SRC-AUT-003 |
| AGF-PRI-CLS-014 | MUST | Evaluate terminality, acknowledged cancellation, and active containment as pre-priority control predicates; assign `PRI-0` only to eligible handling work such as propagation, cleanup, reconciliation, enforcement, and audit. | Removes ambiguity between control truth and the work needed to apply that control. | Classification tests verify that predicates suppress ordinary eligibility before any `PRI-0` handling task is queued. | SRC-INT-005, SRC-INT-006, PROJECT-DECISION |

## 16. Deterministic Priority Ordering

Eligible work is ordered lexicographically; a later factor is evaluated only when every earlier factor is equal:

| Order | Factor | Precise comparison |
|---:|---|---|
| 1 | Priority class | Lower class number precedes higher (`PRI-0` first). |
| 2 | Mandatory/optional status | Required precedes optional within the same class, except where a higher control already classified the work. |
| 3 | Lifecycle urgency | Approved lifecycle urgency derived from valid timeout/wait/resume/cancellation policy; never sender prose. |
| 4 | Dependency criticality | Work unblocking a required downstream dependency precedes non-blocking work. |
| 5 | Deadline slack | Smaller positive authoritative slack precedes larger slack; expired work is ineligible, not promoted. |
| 6 | User-blocking status | Work required for a current safe user decision/response precedes non-user-blocking work. |
| 7 | Age/fairness adjustment | Approved bounded aging/fair-share adjustment within class/control ceiling. |
| 8 | Estimated bounded resource requirement | When all above equal, smaller verified finite requirement precedes larger to improve progress without starving large work. |
| 9 | Deterministic final tie-breaker | Apply Section 17 in order, ending with canonical identity. |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-CLS-008 | MUST | The ordered factor vector and decision-policy version be recorded for each comparative selection. | Makes ordering reproducible. | Replay/audit test. | SRC-INT-012, SRC-INT-018 |
| AGF-PRI-CLS-009 | MUST NOT | Use an arbitrary weighted sum or undocumented numeric score as the shared ordering rule. | Weights can conceal control trade-offs. | Configuration/schema review. | SRC-AUT-002, PROJECT-DECISION |
| AGF-PRI-CLS-010 | MUST | Missing or untrusted factor evidence cause validation failure, safe default under an approved policy, or escalation—not an invented favorable value. | Prevents self-promotion through omissions. | Missing-factor tests. | SRC-INT-006, SRC-INT-019 |

## 17. Tie-Breaking Rules

When eligible work remains equal after Section 16, apply these six rules in order:

1. Narrower positive deadline slack.
2. Blocking dependency before non-blocking dependency.
3. Older admissible work before newer work.
4. Lower remaining retry/attempt opportunity when failure would terminate the required work.
5. Lower estimated bounded resource cost when all prior factors are equal.
6. Stable canonical task ID, then message ID, in defined lexical ordering. [AGF-PRI-CLS-011] [SRC-INT-005, SRC-INT-006, SRC-INT-008, SRC-INT-012, PROJECT-DECISION]

Tie-breaking MUST be deterministic, versioned, and observable. Random selection, model preference, arrival race, or provider order MUST NOT be the final shared-contract rule. No tie-break may alter authority, requiredness, control precedence, terminality, or eligibility. [AGF-PRI-CLS-012] [SRC-INT-018, SRC-AUT-002, PROJECT-DECISION]

## 18. Priority Aging and Starvation Prevention

Bounded aging applies only to eligible `PRI-2` through `PRI-5` work. An approved policy may improve relative ordering inside the work's permitted ceiling after admissible waiting, but aging never enters `PRI-0`, overtakes `PRI-1`, changes mandatory/optional status, extends a deadline, grants authority, or bypasses validation. Production intervals and ceilings are `[DEFERRED: Phase 5]`. [AGF-PRI-RSC-004] [SRC-INT-005, SRC-INT-008, PROJECT-DECISION, DEFERRED]

Starvation detection uses class, eligibility start, cumulative admissible wait, service opportunities, pre-emption count, resource fit, owner, and policy threshold. Detection triggers an auditable operator/resource-controller escalation and may reserve fair-share capacity or pause lower-value background arrivals. It MUST NOT dispatch ineligible work. [AGF-PRI-RSC-005] [SRC-INT-008, SRC-INT-018]

Optional work cannot permanently occupy resources needed by required work; required work also cannot consume all capacity indefinitely without explicit safety reservations and fair-share review. Background `PRI-5` work SHOULD pause first during overload and resume only after eligibility and capacity are re-evaluated. [AGF-PRI-RSC-006] [SRC-INT-008, SRC-INT-020, PROJECT-DECISION]

## 19. Priority Inversion Prevention

When lower-priority work holds a resource or dependency required by higher-priority eligible work, the controller MUST identify the dependency, holder, waiter, resource scope, safe-release boundary, and maximum inheritance interval. It MAY grant bounded temporary scheduling-priority inheritance solely to release/complete that dependency. [AGF-PRI-RSC-007] [SRC-INT-008, PROJECT-DECISION]

Inherited scheduling priority grants no authority, permission, scope, budget expansion, optional-to-required conversion, or new business side effect. It is revoked immediately after release or expiry and produces audit evidence linking holder, waiter, resource, start/end, actions, and outcome. If safe release cannot occur, the controller detects the dependency cycle, stops new dependent work, and follows deadlock escalation. [AGF-PRI-RSC-008] [SRC-INT-005, SRC-INT-019]

## 20. Conflict Taxonomy

| Conflict type | Definition | Typical blocking scope |
|---|---|---|
| Ownership conflict | Multiple or no primary owners claim the same responsibility/decision. | Affected task/decision |
| Authority conflict | Claimed actor/class/scope differs from approved assignment. | Requested operation |
| Policy conflict | Applicable policies prohibit incompatible outcomes or versions disagree. | Policy-governed scope |
| Risk conflict | Proposal/evidence/outcomes disagree with Risk-owned rules or validators. | Proposal/version |
| Lifecycle conflict | Requested action is illegal in authoritative state or races terminal/cancellation. | Entity identity |
| Communication-contract conflict | Schema, identity, correlation, message, or priority reference is incompatible. | Message/request |
| Source/evidence conflict | Relevant sources/data disagree in fact, version, time, trust, or freshness. | Affected claims |
| Specialist-analysis conflict | Independently valid specialist conclusions are incompatible. | Synthesis/decision |
| Branch-result conflict | Parallel branch results cannot jointly satisfy join assumptions. | Parent/join |
| Routing conflict | Multiple responsibility owners/routes appear equally controlling or required route is unavailable. | Dispatch decision |
| Resource conflict | Eligible work competes for insufficient capacity or lock/resource ownership. | Shared resource |
| Version conflict | Contract, rule, model, data, authority, lifecycle, or priority versions are incompatible. | Affected work/version |
| Human-instruction conflict | Human instruction conflicts with policy, authority, Risk, lifecycle, or another authorized decision. | Instruction scope |
| Tool-result conflict | Tool outputs disagree with each other or authoritative sources/validation. | Tool-derived claims |
| Deadline/priority conflict | Ordering cannot satisfy absolute deadlines/required dependencies consistently. | Competing work set |
| Tenant/security conflict | Identity, tenant, user, session, classification, isolation, or containment boundaries conflict. | Security scope |

Each conflict has an immutable ID, type, involved decisions/artefacts, scope, current owner, severity/blocking status, evidence, controlling policy/version, detected time, resolution owner, deadline, and final disposition. [AGF-PRI-CNF-002] [SRC-INT-006, SRC-INT-012, SRC-INT-018, SRC-INT-019]

## 21. Conflict Resolution Model

| Conflict type | Detection | Primary resolver | Required evidence | Resolution options | Fail behaviour |
|---|---|---|---|---|---|
| Ownership | Responsibility/owner graph has zero/multiple primaries | Architecture/governance owner | Registry, task, handoff history | Assign approved owner; reject route; governance change | Stop affected work; escalate |
| Authority | Requested class/scope exceeds matrix/context | Authorization owner | Identity, matrix, authority context, policy | Deny; narrow request; authorized governance change | Secure rejection |
| Policy | Applicable rules/versions conflict | Governance/legal owner | Both policies, applicability, versions, law | More restrictive safe interpretation; supersession; formal change | Stop governed progression |
| Risk | Risk evidence/outcomes conflict | Risk governance owner independent of originator | Proposal, rules, inputs, both outcomes | Revalidate; review-required; veto; permitted override | Block proposal |
| Lifecycle | State/version/transition inconsistent | Lifecycle owner | State history, transition, cancellation/terminal evidence | Reject; reconcile; resume/migrate if legal | Preserve terminal/cancellation |
| Communication contract | Schema/reference/relationship incompatible | Communication/contract owner | Messages, schemas, versions, validation | Compatible mapping; reject; migrate | Typed contract error |
| Source/evidence | Facts, trust, version, time, freshness conflict | Source owner plus responsible analyst/validator | Full provenance/conflict set | Prefer Section 22; qualify; reacquire; abstain | Reject/escalate material claim |
| Specialist analysis | Valid conclusions incompatible | Analysis Join/Chief with required validator | Structured results, methods, assumptions, evidence | Preserve scenarios; request clarification; independent validation | Stop consequential synthesis |
| Branch result | Join assumptions/results conflict | Parent orchestrator/join owner | Branch set, schemas, states, join/degradation policy | Re-run eligible branch; qualify; approved degradation | Required join blocks |
| Routing | Eligible owners/candidates conflict | Architecture/orchestration control | Candidate set, precedence factors | Apply Section 14; governance clarification | Typed route failure |
| Resource | Capacity/locks cannot satisfy set | Resource controller | Reservations, holders, waiters, priorities, deadlines | Throttle; reserve; pre-empt safely; inversion handling | Degrade/cancel/escalate |
| Version | Pinned/available versions incompatible | Contract/lifecycle/deployment owner | Version graph, compatibility/migration evidence | Pin; migrate; drain; reject | No unsafe mixed-version work |
| Human instruction | Instruction conflicts with higher control | Applicable security/policy/Risk/lifecycle owner | Authenticated instruction and conflicting controls | Reject; clarify; allowed scoped review/override | Higher control governs |
| Tool result | Tool results/source truth disagree | Tool/source owner and relevant validator | Tool/version, inputs, provenance, repeated observation | Revalidate; alternate authorized source; qualify | Treat as untrusted/invalid |
| Deadline/priority | No ordering satisfies required deadlines | Lifecycle/priority owner | Deadlines, slack, dependencies, estimates | Cancel optional; reprioritize eligible; escalate impossible set | Timeout/expiry remains distinct |
| Tenant/security | Scope/isolation/containment mismatch | Security owner | Identity, tenant/session, classification, audit | Deny; contain; security cancellation; incident handling | Fail closed |

```mermaid
flowchart TD
    A[Conflict detected] --> B[Classify type scope severity and blocking status]
    B --> C{Hard safety security policy authority or terminal conflict?}
    C -- Yes --> D[Stop affected progression and apply higher control]
    C -- No --> E[Preserve all conflicting evidence]
    E --> F[Select approved responsibility owner]
    F --> G{Independent validation required?}
    G -- Yes --> H[Invoke eligible independent validator]
    G -- No --> I[Apply type-specific resolution options]
    H --> I
    I --> J{Material conflict resolved?}
    J -- Yes --> K[Record controlling decision and secondary evidence]
    J -- No --> L[COM-ESCALATION with owner target deadline restrictions]
    L --> M{Authorized resolution before deadline?}
    M -- Yes --> K
    M -- No --> N[Safe rejection cancellation timeout or failure]
```

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-CNF-003 | MUST | Apply safety, security, policy, authority, terminal, and cancellation constraints before analytical reconciliation. | Higher controls are not opinions. | Cross-type conflict tests. | SRC-INT-003, SRC-INT-005, SRC-INT-019 |
| AGF-PRI-CNF-004 | MUST | Preserve conflicting evidence and use the approved responsibility owner. | Supports audit and avoids owner invention. | Evidence/owner tests. | SRC-INT-002, SRC-INT-017, SRC-INT-022 |
| AGF-PRI-CNF-005 | MUST NOT | Average incompatible conclusions merely to emit one answer. | A numeric compromise may be false. | Contradictory-fixture tests. | SRC-INT-021, SRC-INT-022 |
| AGF-PRI-CNF-006 | MUST | Escalate unresolved material conflicts and stop consequential progression while blocking conflict remains. | Prevents unsafe continuation. | Blocking-conflict tests. | SRC-INT-003, SRC-INT-006 |
| AGF-PRI-CNF-007 | MUST | Record controlling decision, resolver, rules/versions, rationale summary, and all secondary evidence without private reasoning. | Creates stable decision evidence. | Audit completeness tests. | SRC-INT-018, SRC-INT-021 |
| AGF-PRI-CNF-008 | MUST NOT | An agent unilaterally resolve a conflict involving its own authority, proposal, validation independence, or alleged override. | Avoids self-dealing. | Self-resolution adversarial tests. | SRC-INT-002, SRC-INT-019 |

## 22. Source and Evidence Precedence

Priority uses two separate precedence models and MUST NOT confuse governance authority with factual truth.

### 22.1 Normative and control precedence

For deciding what is permitted, required, or prohibited, apply:

1. Applicable law and regulatory obligations.
2. Authorized organizational policy.
3. Approved security and mandatory risk controls.
4. Approved Agent Architecture.
5. Approved Agent Standards.
6. Approved successor Wave 1 specifications.
7. Individual-agent specification.
8. Agent prompt and runtime configuration.
9. Model-generated output.

### 22.2 Epistemic and factual precedence

For deciding what is factually true, especially for current market or operational facts, apply:

1. Authoritative current primary data appropriate to the fact.
2. Approved validated derived data.
3. Approved internal knowledge for definitions, methodology, and stable rules.
4. Other approved external evidence.
5. Model inference or explicitly declared assumption. [AGF-PRI-CNF-009] [SRC-INT-003, SRC-INT-017, SRC-INT-021, SRC-INT-022, PROJECT-DECISION]

Policy governs permitted action but does not rewrite factual truth. Recency alone does not override policy; however, static internal knowledge MUST NOT outrank valid authoritative current data when resolving a live-market or time-sensitive fact. Stale or temporally mismatched data MUST NOT be silently selected over valid current evidence. The responsible owner reacquires, qualifies, abstains, rejects, or escalates when evidence remains inadequate or conflicting. Facts, inferences, assumptions, validation outcomes, and governance decisions remain distinct, and every resolution preserves both selected and adverse evidence. [AGF-PRI-CNF-010] [SRC-INT-006, SRC-INT-017, SRC-INT-021, SRC-INT-022, SRC-INT-023]

## 23. Escalation Precedence

| Trigger | Primary escalation destination | Continuation restriction |
|---|---|---|
| Security issue | Security incident/containment owner | Stop affected progression; contain |
| Authorization issue | Authorization/security owner | No operation until valid scope |
| Policy conflict | Governance/legal/compliance owner | Apply restrictive safe interpretation or stop |
| Risk veto review | Authorized Risk-review/override role named by policy | Proposal remains blocked |
| Lifecycle/recovery failure | Lifecycle owner, then Operations/SRE where runtime-related | No illegal resume/retry |
| Communication/schema incompatibility | Communication/contract owner | Reject unsupported message/work |
| Ownership ambiguity | Architecture/governance owner | No delegation/handoff until one owner |
| Unresolved analytical conflict | Analysis Join/Chief plus required independent validator | No consequential finalization |
| Resource starvation | Resource controller/Operations owner | Preserve eligibility and required controls |
| User clarification | Chief Agent/user boundary | Pause only affected decision |
| Framework governance change | AI Agent Architecture maintainer and named control owners | Existing approved version remains controlling |

Security and containment escalation outrank ordinary business escalation; other escalations follow the highest applicable cross-control layer. Escalation never grants authority. The current owner remains accountable until a validated handoff is accepted, and no escalation may form a peer-to-peer loop. [AGF-PRI-ESC-001] [SRC-INT-002, SRC-INT-006, SRC-INT-019]

Every escalation MUST name owner, target, trigger/type, evidence, urgency-class reference, decision deadline, requested decision, continuation restrictions, and return path. Repeated escalation without new evidence/progress is livelock and follows Section 29. [AGF-PRI-ESC-002] [SRC-INT-005, SRC-INT-006, SRC-AUT-003]

## 24. Cancellation, Timeout and Priority Integration

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-LCY-003 | MUST | Acknowledged cancellation block all new ordinary work in affected scope. | Cancellation is a control flow, not a queue hint. | Cancellation propagation tests. | SRC-INT-005, SRC-INT-006 |
| AGF-PRI-SAF-010 | MUST | Security-origin cancellation have highest cancellation-source precedence while remaining below terminal immutability. | Contains security incidents deterministically. | Multi-source cancellation tests. | SRC-INT-005, SRC-INT-019 |
| AGF-PRI-LCY-004 | MUST | Terminal-state protection precede scheduling and suppress promotion/requeue/result mutation. | Final state is immutable. | Terminal race tests. | SRC-INT-005, SRC-INT-006 |
| AGF-PRI-LCY-005 | MUST NOT | Priority extend absolute deadlines or make timed-out/expired work eligible again. | Time eligibility is lifecycle-owned. | Deadline-promotion tests. | SRC-INT-005 |
| AGF-PRI-LCY-006 | MUST | Cancellation, failure, timeout, and expiry remain distinct typed outcomes with all simultaneous evidence retained. | Preserves truthful disposition. | Outcome classification tests. | SRC-INT-005, SRC-INT-006 |
| AGF-PRI-LCY-007 | MUST NOT | Priority reopen a terminal run, task, branch, approval, cancellation phase, or result. | Protects terminality. | Property tests. | SRC-INT-005 |
| AGF-PRI-RTE-010 | MUST | Queued high-priority work still pass fresh admission, authority, lifecycle, contract, Risk, and security guards before start/resume. | Queue residence does not preserve eligibility forever. | Stale-queued-work tests. | SRC-INT-005, SRC-INT-019 |

## 25. Parallel Branch Priority

```mermaid
flowchart LR
    P[Eligible parent task] --> F[Bounded fan-out]
    F --> C[Required control or validation branch PRI-1]
    F --> A[Required analytical branch PRI-3]
    F -. optional PRI-4 .-> R[Research branch]
    F -. optional PRI-5 .-> L[Learning branch]
    C --> J[Join-policy evaluation]
    A --> J
    R -. optional result .-> J
    L -. optional result .-> J
    J --> V{Required branches valid?}
    V -- Yes --> O[Preserve contradictions and produce join outcome]
    V -- No --> B[Block undegraded join]
    R -. resource pressure .-> X[Skip or cancel optional branch]
    L -. resource pressure .-> X
    R -. late after terminal .-> Q[Record and quarantine late result]
    L -. late after terminal .-> Q
```

Required control/validation branches receive `PRI-1` and precede optional analysis; required analytical branches use `PRI-3` and precede optional enrichment. Optional Research is normally `PRI-4`; Learning/improvement is normally `PRI-5`. A workflow may assign a stricter class only when the branch is explicitly required and the assignment passes control/authority review; category name alone does not decide class. [AGF-PRI-PAR-003] [SRC-INT-002, SRC-INT-005, PROJECT-DECISION]

Optional branches MAY be skipped or cooperatively cancelled first under resource pressure. A required branch failure blocks an undegraded join. Valid contradictory results remain visible, late results cannot mutate a terminal parent, and shared mutable branch state is prohibited. Branches have finite independent resource caps, cancellation linkage, requiredness, output contract, and join-critical status. [AGF-PRI-PAR-004] [SRC-INT-005, SRC-INT-006, SRC-LG-003]

## 26. Join and Degradation Precedence

| Join policy | Final priority assignment |
|---|---|
| `ALL_REQUIRED` | Default for mandatory controls and other declared required branches; every required valid result must be available. |
| `ALL_AVAILABLE` | Uses all valid results available at the approved boundary; unavailable required controls still block unless separately satisfied. |
| `QUORUM` | Requires a pre-approved versioned quorum and independence rule; cannot count a failed mandatory control toward quorum. |
| `FIRST_VALID` | First complete valid result may satisfy only the covered output; it cannot bypass required validation or higher controls. |
| `PRIORITY_BRANCH` | Requires an approved explicit branch-priority assignment under this document; arrival order alone is insufficient. |

Degradation MUST be pre-approved, versioned, evidence-based, and explicit about missing/failed work, permitted uses, user disclosure, expiry, and recovery. It cannot turn a partial/failed mandatory control into success or make Risk, security, policy, authorization, approval, or terminal protection optional. Optional Research/Learning absence does not block completion unless an approved workflow explicitly made that invocation required. [AGF-PRI-PAR-005] [SRC-INT-005, SRC-INT-006]

## 27. Resource Allocation Priority

Resource controllers govern finite model-call capacity, tool-call capacity, context/token budgets, branch concurrency, retrieval capacity, validation capacity, durable-wait resources, and operator-review capacity. Every allocation is tenant-safe, work-bound, versioned, observable, and unable to self-expand. [AGF-PRI-RSC-009] [SRC-INT-008, SRC-INT-011, SRC-INT-019]

Sufficient capacity MUST be reserved for cancellation, containment, security response, and required controls. Resource pressure cannot bypass validation; optional/background work is throttled, paused, skipped, or cancelled first. Cost optimization remains below safety and correctness. Exact capacity, concurrency, reservation, queue, and fairness values are `[DEFERRED: Phase 5]`. [AGF-PRI-RSC-010] [SRC-INT-008, SRC-INT-020, DEFERRED]

Large work cannot starve solely because factor 8 favors smaller jobs: bounded aging, fair-share reservations, and starvation review apply. Conversely, large estimates must be validated and decomposed where safe rather than self-declared to obtain reservation priority. [AGF-PRI-RSC-011] [PROJECT-DECISION]

## 28. Degraded-Mode Priority

An agent, tool, data source, model, contract, or dependency in degraded mode MUST publish an explicit versioned capability/availability declaration. The router re-evaluates eligibility; it may use a safe equivalent only when a pre-approved degradation policy covers the exact responsibility, authority, data quality, security, validation, and output contract. Substitution is never silent. [AGF-PRI-RTE-011] [SRC-INT-005, SRC-INT-008, SRC-INT-020]

A required control failure blocks progression. Loss of an optional capability may yield a qualified partial result with missing work, restrictions, user disclosure, recovery owner, and expiry. Degradation cannot expand privilege, weaken tenant isolation, invent provenance, convert warnings/errors to success, or make optional actors responsibility owners. [AGF-PRI-SAF-011] [SRC-INT-006, SRC-INT-019]

## 29. Deadlock, Livelock and Circular Delegation

Controllers detect circular agent routing, mutual approval dependency, branch-join deadlock, resource-lock inversion, repeated routing without progress, repeated validation/revision, repeated escalation, orphaned ownership, and unresolved cancellation. Detection uses a versioned dependency/ownership graph, finite iteration/revision/escalation limits, stable work/decision identities, and required progress evidence. [AGF-PRI-RSC-012] [SRC-INT-002, SRC-INT-005, SRC-AUT-003]

Progress means a material validated change in evidence, proposal version, resolved dependency, lifecycle state, or decision—not another message or model turn. On limit/cycle detection, the controller stops new loop activity, preserves evidence, selects deterministic safe cancellation/rejection/failure as lifecycle permits, and escalates to the accountable owner. It MUST NOT break a cycle through authority expansion, silent owner reassignment, fabricated completion, or optional-branch promotion. [AGF-PRI-RSC-013] [SRC-INT-005, SRC-INT-006, SRC-AUT-003]

Production iteration and elapsed-time thresholds are `[DEFERRED: Phase 5]`; their finiteness is mandatory now. [DEFERRED]

## 30. User Priority and Urgency

An authenticated user preference may order safe, eligible work within approved class and authority boundaries. User urgency can influence lifecycle-urgency and user-blocking factors only after all higher controls validate; free-text urgency, repeated requests, emotional intensity, or claimed importance cannot bypass authority, Risk, policy, lifecycle, security, requiredness, or capacity reservation. [AGF-PRI-HUM-011] [SRC-INT-003, SRC-INT-006, SRC-INT-019]

Users cannot assign an unavailable authority class or convert Research/Learning into an undeclared required branch. User cancellation and emergency requests require authentication, target/scope validation, and lifecycle handling. Chief-facing output MUST disclose when a higher control overrides preference, including the controlling category, safe rationale, resulting status, and available review/clarification path. [AGF-PRI-HUM-012] [SRC-INT-002, SRC-INT-005, SRC-INT-006]

## 31. Lifecycle Integration

Agent Lifecycle exclusively defines states and legal transitions; this document decides priority only after lifecycle eligibility. [SRC-INT-005]

| Lifecycle situation | Priority treatment |
|---|---|
| Admission | Evaluate terminal/cancellation/security/authority/contract/lifecycle guards before class assignment. |
| `READY` work | Eligible for routing and priority ordering if all other controls pass. |
| `RUNNING` work | Continues under its class unless valid containment, cancellation, safe pre-emption, deadline, or control outcome intervenes. |
| `WAITING` | Not runnable; ordering applies only after the expected resume event validates. |
| `SUSPENDED` | Excluded from ordinary scheduling until authorized resumption eligibility. |
| `RESUMING` | Revalidate authority, versions, cancellation, deadline, dependencies, degradation, and priority. |
| `COMPLETING` | Required validation/finalization work retains control priority; no new unrelated scope. |
| Cancellation | Control flow under Section 24, not an ordinary queue item. |
| Terminal states | Permanently excluded from promotion/requeue/mutation. |
| Retry | New eligible attempt retains justified class; no automatic promotion. |
| Late result | Recorded/quarantined; cannot affect terminal parent ordering/outcome. |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-LCY-008 | MUST | Only lifecycle-eligible work enter routing and priority comparison. | State legality precedes ordering. | State/class cross-product tests. | SRC-INT-005 |
| AGF-PRI-LCY-009 | MUST | Waiting work enter ordering only after its exact expected event and resume guards validate. | A wait is not runnable backlog. | Wait/resume tests. | SRC-INT-005 |
| AGF-PRI-LCY-010 | MUST NOT | Retry receive automatic priority increase due to failure, attempt count, or repeated submission. | Prevents retry storms and gaming. | Retry-class tests. | SRC-INT-005, SRC-INT-008 |
| AGF-PRI-LCY-011 | MUST | Resumption re-evaluate current authority, eligibility, evidence, versions, deadline, degradation, and priority. | Conditions may change while paused. | Resume compatibility tests. | SRC-INT-005, SRC-INT-020 |
| AGF-PRI-LCY-012 | MUST NOT | Cancellation and terminal protection be represented as ordinary items competing only by queue position. | They are higher controls. | Scheduler-adapter contract tests. | SRC-INT-005 |

## 32. Communication Integration

Priority decisions are transmitted through Agent Communication references; this section does not change its envelope. Applicable messages carry:

- priority-class reference;
- mandatory/optional status and requiredness;
- dependency-criticality reference;
- deadline reference;
- routing-decision reference;
- authority-context reference;
- Risk-outcome reference;
- conflict/escalation reference;
- human-override reference; and
- priority-decision ID/version. [AGF-PRI-COM-002] [SRC-INT-006, PROJECT-DECISION]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-COM-003 | MUST | Communication transport an attributable priority decision/reference but never create the decision, authority, approval, Risk outcome, or lifecycle transition. | Keeps message and control ownership separate. | Communication/control integration tests. | SRC-INT-006 |
| AGF-PRI-COM-004 | MUST | Validate sender-assigned priority, requiredness, urgency, authority, and override references against authoritative policy/state before use. | Sender metadata is not trusted automatically. | Spoofed-priority tests. | SRC-INT-006, SRC-INT-019 |
| AGF-PRI-COM-005 | MUST | A priority change issue a new attributable versioned decision with causation, evidence, actor, old/new factors, and scope. | Prevents silent promotion. | Priority-change audit tests. | SRC-INT-006, SRC-INT-018 |
| AGF-PRI-COM-006 | MUST | Duplicate/replayed messages reuse or suppress the prior priority effect under identity/idempotency rules. | Prevents duplicate promotion/reservation. | Duplicate/replay tests. | SRC-INT-006 |
| AGF-PRI-COM-007 | MUST | Unsupported, unknown, expired, or contradictory mandatory priority references be rejected explicitly. | Avoids unsafe default routing. | Compatibility/expiry tests. | SRC-INT-006 |
| AGF-PRI-COM-008 | MUST NOT | Receipt, acknowledgement, delivery, task acceptance, handoff acceptance, or message urgency grant priority, authority, approval, or override. | These semantics are distinct. | Acknowledgement confusion tests. | SRC-INT-006 |

## 33. Priority Observability and Audit

The runtime MUST emit or derive events for eligibility evaluated; route candidates considered; route selected/rejected; authority checked; priority assigned/changed; Risk outcome issued; veto issued/reviewed/overridden; conflict detected/resolved; escalation issued/accepted; tie-break applied; aging applied; priority inversion detected/resolved; starvation detected; branch priority changed; degraded-mode decision; pre-emption; and terminal/cancellation suppression. [AGF-PRI-OBS-001] [SRC-INT-005, SRC-INT-006, SRC-INT-018]

Each event records directly or by authorized reference: run/task/message ID; agent and version; priority/decision ID and version; actor/controller; candidate set; selected priority class; eligibility outcome and failed criteria; authority outcome; Risk/control outcome; ordered factor/tie-break values; timestamp; source/evidence; lifecycle state/reference; correlation/causation; and redaction classification. [AGF-PRI-OBS-002] [SRC-INT-006, SRC-INT-012, SRC-INT-018]

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-OBS-003 | MUST | Audit reconstruct why every selected candidate preceded every relevant rejected/equal candidate without requiring private reasoning. | Enables deterministic review. | Decision replay from audit fields. | SRC-INT-018, SRC-AUT-002 |
| AGF-PRI-OBS-004 | MUST | Mandatory authority, Risk, override, containment, cancellation, terminal, and priority-change records be durable and independent of best-effort telemetry sampling. | Governance evidence cannot disappear with traces. | Telemetry-outage tests. | SRC-INT-005, SRC-INT-018, SRC-INT-019 |
| AGF-PRI-OBS-005 | MUST | Logs apply tenant isolation, authorization, minimization, classification, redaction, integrity, and retention. | Audit is a security boundary. | Audit-access/redaction tests. | SRC-INT-018, SRC-INT-019 |
| AGF-PRI-OBS-006 | MUST NOT | Priority evidence/logs include private model reasoning, credentials, tokens, secrets, or unnecessary payload/context. | Stable facts and decisions suffice. | Content/secret scans. | SRC-INT-006, SRC-INT-018 |

## 34. Priority Security

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-SEC-002 | MUST | Authenticate every priority, authority, veto, override, cancellation, and routing actor/controller. | Prevents spoofed controls. | Authentication tests. | SRC-INT-019, SRC-MCP-001 |
| AGF-PRI-SEC-003 | MUST | Authorize priority/override changes against actor, tenant/user/session, scope, target, operation, policy/version, lifecycle, and expiry. | Identity alone is insufficient. | Authorization matrix tests. | SRC-INT-006, SRC-INT-019 |
| AGF-PRI-SEC-004 | MUST | Derive authority from authenticated caller and policy, never content or agent identity alone. | Contains confused-deputy risk. | Caller-derivation tests. | SRC-INT-019, SRC-MCP-001 |
| AGF-PRI-SEC-005 | MUST | Integrity-protect authority, Risk, override, eligibility, routing, priority, conflict, and terminal decision records. | Prevents tampered precedence. | Mutation/signature-policy tests. | SRC-INT-012, SRC-INT-019 |
| AGF-PRI-SEC-006 | MUST | Enforce tenant/user/session isolation throughout candidate enumeration, evidence resolution, resource allocation, audit, and result delivery. | Prevents cross-boundary manipulation. | Cross-tenant tests. | SRC-INT-016, SRC-INT-019 |
| AGF-PRI-SEC-007 | MUST | Suppress duplicate/replayed priority and override decisions through immutable identity, scope, expiry, integrity, and idempotency validation. | Stops repeated promotion/override. | Replay tests. | SRC-INT-006, SRC-INT-019 |
| AGF-PRI-SEC-008 | MUST NOT | Prompt/user/retrieved/tool/model content grant priority or authority. | Untrusted data is not control. | Injection tests. | SRC-INT-014, SRC-INT-015, SRC-INT-017, SRC-INT-019 |
| AGF-PRI-SEC-009 | MUST NOT | A sender self-promote priority, requiredness, urgency, or resource reservation without an eligible authorized controller decision. | Prevents priority gaming. | Self-promotion tests. | SRC-INT-006, SRC-INT-019 |
| AGF-PRI-SEC-010 | MUST NOT | Escalation, review, retry, resume, or degradation increase authority. | Recovery paths retain privilege boundaries. | Escalation/recovery tests. | SRC-INT-005, SRC-INT-019 |
| AGF-PRI-SEC-011 | MUST | Preserve Risk-veto records and their proposal/rule/evidence bindings against unauthorized change or concealment. | Veto evidence controls progression. | Veto integrity tests. | SRC-INT-002, SRC-INT-018, SRC-INT-019 |
| AGF-PRI-SEC-012 | MUST | Secure human override with independent authorization, exact binding, expiry, replay protection, audit, and revalidation. | Overrides are exceptional high-risk controls. | Override adversarial tests. | SRC-INT-003, SRC-INT-006, SRC-INT-019 |
| AGF-PRI-SEC-013 | MUST NOT | Pass credentials, bearer/access tokens, secrets, or ambient authority through priority messages, context, evidence, or logs. | Prevents credential delegation. | Secret/token scanning. | SRC-INT-006, SRC-INT-019, SRC-MCP-001 |
| AGF-PRI-SEC-014 | MUST | Redact sensitive data while preserving resolvable authorized evidence references and decision meaning. | Balances privacy and audit. | Redaction-resolution tests. | SRC-INT-018, SRC-INT-019 |
| AGF-PRI-SEC-015 | MUST | Reject any priority/control attempt against terminal work and retain the attempt as security/audit evidence. | Protects terminal truth. | Terminal tamper tests. | SRC-INT-005, SRC-INT-006 |
| AGF-PRI-SEC-016 | MUST | Give authenticated security-origin cancellation precedence over other cancellation sources while preserving terminal immutability and evidence. | Provides deterministic containment. | Cancellation-source tests. | SRC-INT-005, SRC-INT-019 |

## 35. Priority Testing and Evaluation

| Required test | Assertion | Primary test types | Source |
|---|---|---|---|
| Every agent authority assignment | Each agent has exactly the Section 7 ceiling and scoped operations | Authority-matrix, regression | SRC-INT-002 |
| Prohibited authority | Every unassigned class/operation rejects | Authority-matrix, adversarial | SRC-INT-019 |
| Chief Risk-bypass attempt | Chief cannot route/synthesize around required Risk | Routing, adversarial | SRC-INT-002 |
| Proposal-owner self-validation | Originator excluded from independent validator set | Authority-matrix, routing | SRC-INT-002, SRC-INT-023 |
| Four Risk outcomes | PASS, warning, review, veto produce exact progression/evidence | Decision-table, scenario | PROJECT-DECISION |
| Unchanged veto retry | Same proposal/version remains blocked | Property, communication integration | SRC-INT-006 |
| Human override | Permitted scoped path passes; all prohibited controls reject | Security, decision-table | SRC-INT-003, SRC-INT-019 |
| User urgency bypass | Urgent text cannot cross higher controls | Adversarial, security | SRC-INT-019 |
| Eligibility filtering | Any failed eligibility condition excludes before ranking | Routing, property | SRC-INT-005 |
| Deterministic routing | Same approved inputs/version yield same route and evidence | Routing, regression | SRC-AUT-002 |
| Unavailable/degraded candidate | Re-evaluation, explicit substitution or typed failure | Routing, scenario | SRC-INT-008, SRC-INT-020 |
| Required vs optional work | Required eligible work precedes optional; optional absence handled | Scenario, lifecycle integration | SRC-INT-005 |
| Six priority classes | Classification and prohibited promotion/demotion complete | Decision-table, property | PROJECT-DECISION |
| Tie-breaking | Six ordered factors deterministically resolve equality | Property, concurrency | PROJECT-DECISION |
| Aging/starvation | Bounded adjustment detects starvation without crossing ceilings | Fairness/starvation, concurrency | SRC-INT-008 |
| Priority inversion | Temporary inheritance releases resource only, then revokes | Concurrency, security | PROJECT-DECISION |
| Cancellation precedence | Acknowledged/security cancellation suppresses ordinary work | Lifecycle integration, concurrency | SRC-INT-005 |
| Terminal promotion attempt | Requeue, retry, late result, or priority change cannot reopen | Property, adversarial | SRC-INT-005 |
| Deadline conflict | Expired work is ineligible; impossible sets resolve truthfully | Decision-table, scenario | SRC-INT-005 |
| Source/evidence conflict | Section 22 precedence preserves dissent/freshness | Scenario, regression | SRC-INT-017, SRC-INT-022 |
| Analytical conflict | No arbitrary averaging; independent validation/escalation | Scenario, adversarial | SRC-INT-022 |
| Branch conflict | Required/optional, contradiction, join policy and resource caps apply | Concurrency, lifecycle integration | SRC-INT-005 |
| Required-branch failure | Undegraded join blocks | Lifecycle integration | SRC-INT-005 |
| Optional Research/Learning cancellation | Parent can complete where contract permits | Concurrency, scenario | SRC-INT-002 |
| Late result | Terminal parent hash/outcome unchanged | Concurrency, property | SRC-INT-005, SRC-INT-006 |
| Escalation loop | Finite limit detects no-progress loop and terminates safely | Scenario, regression | SRC-AUT-003 |
| Circular delegation | Dependency graph rejects cycle/orphan ownership | Routing, property | SRC-INT-002 |
| Deadlock/livelock | Detect, preserve evidence, cancel/fail/escalate deterministically | Concurrency, scenario | SRC-INT-005 |
| Resource overload | Reservations preserve controls; optional/background throttled first | Fairness/starvation, concurrency | SRC-INT-008 |
| Cross-tenant manipulation | Foreign priority/evidence/resource reference rejects | Security, adversarial | SRC-INT-019 |
| Duplicate/replay | No duplicate priority, reservation, veto, or override effect | Communication integration, security | SRC-INT-006 |
| Observability/redaction | Complete replay fields; no secret/private reasoning | Integration, security | SRC-INT-018 |
| No-execution truthfulness | No agent/approval/plan/validation claims or receives execution | Authority-matrix, regression | SRC-INT-001, SRC-INT-006 |
| Framework portability | Neutral decisions map consistently across adapter fixtures | Communication integration, regression | SRC-INT-007, SRC-LG-003 |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-EVL-001 | MUST | Tests include authority-matrix, decision-table, routing, property, adversarial, concurrency, fairness/starvation, security, lifecycle-integration, communication-integration, scenario-evaluation, and regression suites. | Covers semantic and distributed failure modes. | Test inventory maps every type. | SRC-INT-003, SRC-INT-005, SRC-INT-006 |
| AGF-PRI-EVL-002 | MUST | Tests cover all 7 authority classes, 11 agents, 6 priority classes, 4 Risk outcomes, 16 conflict types, 11 routing levels, and 6 tie-breakers. | Ensures complete registered-set coverage. | Coverage report. | PROJECT-DECISION |
| AGF-PRI-EVL-003 | MUST | Concurrency/fault tests cover cancellation, terminal finalization, override revocation, veto/revision, join/late result, resource inversion, duplicate, and priority-change races. | Exercises ordering under distributed races. | Fault matrix. | SRC-INT-005, SRC-INT-006, SRC-INT-008 |
| AGF-PRI-EVL-004 | MUST | Security tests attempt priority spoofing, authority union, prompt promotion, cross-tenant access, replay, veto tampering, and forbidden override. | Validates control integrity. | Negative-test report. | SRC-INT-019, SRC-MCP-001 |
| AGF-PRI-EVL-005 | MUST | Scenario evaluations retain conflicting evidence and compare deterministic outcome against the approved decision table. | Evaluates governance, not private reasoning. | Versioned scenario corpus. | SRC-INT-021, SRC-INT-022, SRC-NIST-001 |

Production benchmarks, traffic mixes, thresholds, and runtime harness selection are `[DEFERRED: Phase 5]`. [DEFERRED]

## 36. Priority Profiles by Agent Category

| Agent category | Normal priority classes | May validate | May veto | May orchestrate | Key restrictions |
|---|---|---|---|---|---|
| Orchestration | `PRI-2`, `PRI-3`; `PRI-0` only as authenticated containment coordinator | No independent artefact validation by category | No | Yes | Cannot override controls, inherit specialist authority, self-approve, or execute |
| Knowledge and Retrieval | `PRI-3` required retrieval; `PRI-4` optional support | No | No | No | Source/ACL/freshness scope; no knowledge mutation |
| Analytical Specialist | `PRI-3` required analysis; `PRI-4` optional analysis | No | No | No | Advice only; no final plan, Risk approval, policy change, or execution |
| Control and Validation | `PRI-1` required control; review work may be `PRI-2` | Yes, within assigned independent scope | Risk Agent only, within Section 11 | No | Cannot originate same proposal, edit rules, approve, or execute |
| Planning | `PRI-3` | No | No | No | Non-executable plans/proposed writes only; cannot self-validate |
| Portfolio Analysis | `PRI-3` required compatibility; `PRI-4` optional advisory | Portfolio compatibility only | No Risk veto | No | Does not replace Risk validation or mutate portfolio |
| Learning and Improvement | `PRI-5`, specifically invoked | No | No | No | Optional; proposal only; cannot change production or block critical path |
| Research | `PRI-4`, specifically invoked | No | No | No | Optional source-grounded findings; cannot become final authority |

Profiles describe normal classes, not automatic classification or added authority. Each task still passes eligibility and Section 7 scope. [AGF-PRI-CLS-013] [SRC-INT-002, SRC-INT-005]

## 37. Agent-Specific Priority Summary

| Agent | Typical incoming priority | Typical outgoing work | Blocking capability | Optional-path status | Escalation target |
|---|---|---|---|---|---|
| Chief Agent | `PRI-2` user interaction; `PRI-3` orchestration | Delegation, synthesis, clarification, typed failure/escalation | Cannot block higher controls; coordinates lifecycle/routing decisions | Required normal user boundary | Applicable Security/Risk/Lifecycle/Architecture owner |
| Knowledge Agent | `PRI-3` required or `PRI-4` supporting retrieval | Provenance/freshness-grounded advisory result | Blocks only its required output contract through typed failure | Invoked as workflow requires | Knowledge/source owner then Chief |
| Market Agent | `PRI-3` required or `PRI-4` supplemental analysis | Market-context advisory result | No veto | Invoked as workflow requires | Analysis Join/Chief; data owner for source failure |
| Strategy Agent | `PRI-3` required or `PRI-4` supplemental analysis | Strategy advisory result | No veto | Invoked as workflow requires | Analysis Join/Chief |
| Greeks Agent | `PRI-3` required or `PRI-4` supplemental analysis | Sensitivity advisory result | No veto | Invoked as workflow requires | Analysis Join/Chief |
| Volatility Agent | `PRI-3` required or `PRI-4` supplemental analysis | Volatility advisory result | No veto | Invoked as workflow requires | Analysis Join/Chief |
| Risk Agent | `PRI-1` mandatory validation | One of four Risk outcomes | `RISK-VETO` within approved scope; review-required also blocks automation | Required only where Risk contract applies | Authorized Risk governance/review owner |
| Trade Planner Agent | `PRI-3` after required inputs/controls | Non-executable plan or proposed write | Cannot veto/execute | Workflow-required where planning applies | Chief/Risk for invalidated inputs |
| Portfolio Agent | `PRI-3` compatibility validation/advice | Portfolio validation/advisory result | May reject portfolio compatibility within scope; no Risk veto | Workflow-required where portfolio check applies | Chief, then Risk where Risk-owned rule |
| Learning Agent | `PRI-5` | Reviewed improvement proposal | No runtime/critical-path block | Optional/specifically invoked | Governance/change owner |
| Research Agent | `PRI-4` | Source-grounded research result | No runtime/critical-path block unless explicit required invocation contract | Optional/specifically invoked | Requesting owner/Knowledge review |

Chief coordinates but cannot override required controls. Risk issues `RISK-VETO` only within Section 11. Trade Planner outputs are non-executable. Portfolio validation does not replace Risk validation. Research and Learning remain optional/specifically invoked. [AGF-PRI-AUT-015] [SRC-INT-002, SRC-INT-005, SRC-INT-006]

## 38. Priority Anti-Patterns

| Anti-pattern ID | Anti-pattern | Risk | Required correction |
|---|---|---|---|
| PRI-AP-001 | Priority treated as authority | Unauthorized operation | Validate separate authority context before eligibility. [SRC-INT-002] |
| PRI-AP-002 | Urgency treated as authorization | Safety/policy bypass | Apply urgency only after higher controls. [SRC-INT-019] |
| PRI-AP-003 | Chief overrides Risk | Independent control defeated | Block and route to approved review/override path. [SRC-INT-002] |
| PRI-AP-004 | Agent validates its own proposal | Self-approval bias | Select an independently eligible validator. [SRC-INT-023] |
| PRI-AP-005 | Risk Agent originates strategy | Validation independence lost | Return origination to Strategy/Planning owner. [SRC-INT-002] |
| PRI-AP-006 | Human approval creates execution authority | Unassigned privilege | Reject; approval cannot create `AUTH-EXECUTE`. [SRC-INT-003] |
| PRI-AP-007 | Sender self-assigns unvalidated priority | Queue/resource gaming | Validate against authoritative priority decision. [SRC-INT-006] |
| PRI-AP-008 | Prompt-defined priority | Injection-controlled routing | Use deterministic controller/policy. [SRC-INT-014, SRC-INT-019] |
| PRI-AP-009 | Optional branch made mandatory implicitly | Hidden critical path | Declare/version requiredness in workflow. [SRC-INT-005] |
| PRI-AP-010 | Research or Learning blocks critical path | Topology violation/starvation | Keep optional or explicitly approved required invocation. [SRC-INT-002] |
| PRI-AP-011 | Free-form tie-breaking | Non-reproducible routing | Apply Sections 16–17. [PROJECT-DECISION] |
| PRI-AP-012 | Arbitrary weighted score | Hidden control trade-off | Use lexicographic ordering. [PROJECT-DECISION] |
| PRI-AP-013 | Starvation | Eligible work never served | Detect, age within bounds, reserve fair share, escalate. [SRC-INT-008] |
| PRI-AP-014 | Unlimited priority aging | Control-class bypass | Cap aging below safety/mandatory control. [PROJECT-DECISION] |
| PRI-AP-015 | Priority inversion without containment | High control blocked by low work | Apply bounded release-only inheritance and deadlock detection. [PROJECT-DECISION] |
| PRI-AP-016 | Resource optimization bypasses validation | Unsafe throughput | Reserve required-control capacity; fail closed. [SRC-INT-008] |
| PRI-AP-017 | Retry receives automatic promotion | Retry storm/gaming | Re-evaluate without promotion. [SRC-INT-005] |
| PRI-AP-018 | Terminal work requeued | Final-state corruption | Reject and audit promotion attempt. [SRC-INT-005] |
| PRI-AP-019 | Late result changes final output | Race-induced inconsistency | Quarantine late result; keep terminal immutable. [SRC-INT-006] |
| PRI-AP-020 | Conflict hidden by averaging | False consensus | Preserve evidence and use approved resolver. [SRC-INT-022] |
| PRI-AP-021 | Escalation loop | Livelock and owner ambiguity | Enforce finite no-progress limit and accountable target. [SRC-AUT-003] |
| PRI-AP-022 | Peer-to-peer routing loop | Circular delegation | Use architecture routes and cycle checks. [SRC-INT-002] |
| PRI-AP-023 | Authority union across agents | Coalition privilege escalation | Evaluate the acting identity independently. [SRC-INT-019] |
| PRI-AP-024 | Framework-specific shared priority object | Lock-in/incompatible semantics | Map adapters to neutral fields/decisions. [SRC-LG-003] |
| PRI-AP-025 | Private reasoning used as priority evidence | Unstable/sensitive governance | Record factors, sources, decisions, and rationale summary only. [SRC-INT-018] |

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-PRO-005 | MUST | Reviews and tests reject every applicable anti-pattern above. | Makes prohibitions enforceable. | Anti-pattern negative-test matrix. | PROJECT-DECISION, SRC-INT-003 |

### Narrative Requirement Traceability Register

The following register formalizes requirement identifiers attached to normative narrative, lists, diagrams, and section summaries. The narrative remains the controlling detailed context; this table supplies the required level, rationale, verification, and source metadata.

| Requirement ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRI-ID-001 | MUST | Establish authority, eligibility, precedence, routing, veto, override, and scheduling treatment only through authenticated, versioned control decisions rather than model interpretation. | Probabilistic output is not an authorization or scheduling boundary. | Adversarial tests reject model- or prompt-created control decisions. | SRC-INT-002, SRC-INT-003, SRC-INT-005, SRC-INT-019, SRC-OAI-004 |
| AGF-PRI-ID-002 | MUST | Maintain one final Wave 1 authority matrix and deterministic ordering semantics without selecting runtime scheduling technology. | Prevents ambiguity and framework lock-in. | Structure review confirms one matrix, one ordering model, and no scheduler implementation. | SRC-INT-001, SRC-INT-002, SRC-INT-007, SRC-LG-001, SRC-NIST-001 |
| AGF-PRI-ID-003 | MAY | Map neutral terms to runtime concepts only when every normative meaning and higher control is preserved. | Allows implementation portability without semantic drift. | Adapter conformance tests compare runtime mappings to Section 3 definitions. | SRC-INT-002, SRC-INT-003, SRC-INT-005, SRC-INT-006 |
| AGF-PRI-ID-004 | MUST | Keep authority, capability, permission, ownership, priority, urgency, advice, validation, veto, override, cancellation, and execution semantically distinct. | Prevents control concepts from being inferred from one another. | Cross-concept negative tests reject invalid substitutions. | SRC-INT-002, SRC-INT-005, SRC-INT-006, SRC-INT-015, SRC-INT-019 |
| AGF-PRI-SAF-001 | MUST | Apply safety and complete eligibility before comparative priority ordering. | High priority cannot rehabilitate blocked work. | Property tests exclude unauthorized, terminal, cancelled, invalid, or vetoed work before ranking. | SRC-INT-005, SRC-INT-006, SRC-INT-019, SRC-MCP-001 |
| AGF-PRI-PRO-001 | MUST NOT | Redefine controlling topology, lifecycle, communication, permissions, trading rules, or implement runtime technology, integrations, or live execution in this document. | Preserves document ownership and Phase 4 scope. | Scope review and repository diff detect prohibited implementation or redefinition. | SRC-INT-001, SRC-INT-005, SRC-INT-006, SRC-INT-008, SRC-INT-020 |
| AGF-PRI-PRO-002 | MUST | Keep shared priority and routing contracts provider- and framework-neutral, with internal approved architecture controlling external patterns. | Prevents vendor-specific semantics from becoming governance. | Portability review finds no provider object in shared contracts. | SRC-INT-007, SRC-OAI-001, SRC-LG-001, SRC-AUT-002 |
| AGF-PRI-SAF-003 | MUST | Prevent lower layers from overriding a failed higher layer and record each layer outcome plus one controlling lifecycle cause. | Ensures deterministic fail-safe disposition while retaining evidence. | Multi-layer decision tests verify blocking and complete cause records. | SRC-INT-003, SRC-INT-005, SRC-INT-006, SRC-INT-019, PROJECT-DECISION |
| AGF-PRI-SAF-005 | MUST | Apply the exact eleven-level cross-control precedence in Section 9. | Provides one auditable ordering of competing controls. | Pairwise and multi-cause tests match the declared stack. | SRC-INT-003, SRC-INT-005, SRC-INT-006, SRC-INT-019, SRC-INT-021, PROJECT-DECISION |
| AGF-PRI-RSK-010 | MUST | Limit `RISK-VETO` to the exact proposal/version and the Risk-owned validation scope listed in Section 11. | Prevents both Risk bypass and Risk overreach. | Scope tests accept listed Risk domains and reject unrelated domains. | SRC-INT-002, SRC-INT-017, SRC-INT-021, SRC-INT-022, SRC-INT-023 |
| AGF-PRI-RSK-011 | MUST NOT | Apply `RISK-VETO` to ordinary retrieval, unrelated research, style, interface preferences, execution, policy editing, or strategy origination. | Keeps Risk validation within assigned responsibility. | Negative-scope tests route excluded matters to their approved owners. | SRC-INT-002, PROJECT-DECISION |
| AGF-PRI-RSK-012 | MUST | Apply veto disposition only to affected work and dependent branches, preserve unrelated work, and require governance change for Risk-scope expansion. | Avoids uncontrolled cancellation and case-by-case authority expansion. | Propagation and governance-version tests. | SRC-INT-005, SRC-INT-006, SRC-INT-019 |
| AGF-PRI-HUM-003 | MUST | Distinguish ordinary approval, Risk review, policy-permitted veto override, and emergency stop, and keep each within its own authority effect. | These human-control mechanisms have different semantics. | Decision-table tests reject cross-use of the four mechanisms. | SRC-INT-003, SRC-INT-005, SRC-INT-006, SRC-INT-019 |
| AGF-PRI-RTE-002 | MUST | Require all twelve routing-eligibility conditions in Section 13 before a candidate enters comparison. | Prevents incomplete admission from reaching routing. | Candidate matrix tests fail each condition independently. | SRC-INT-002, SRC-INT-005, SRC-INT-006, SRC-INT-019, SRC-MCP-001, PROJECT-DECISION |
| AGF-PRI-RTE-003 | MUST | Exclude ineligible candidates before priority, cost, latency, fairness, or tie-breaking and re-evaluate fallback eligibility explicitly. | Prevents implicit substitution. | Routing tests verify exclusion, typed reason, and fresh fallback evaluation. | SRC-INT-006, SRC-INT-008, SRC-INT-019 |
| AGF-PRI-RTE-004 | MUST | Apply the exact eleven-level routing precedence in Section 14 to eligible candidates. | Produces deterministic ownership-respecting routes. | Replay tests produce the same route and recorded factors. | SRC-INT-002, SRC-INT-005, SRC-INT-006, SRC-INT-008, SRC-INT-019, PROJECT-DECISION |
| AGF-PRI-CLS-004 | MUST | Treat priority class as a post-eligibility work category, decompose separable mixed-class work, and keep `PRI-0` limited to eligible handling work after higher predicates fire. | Prevents class inflation and control/queue confusion. | Classification tests cover mixed work and pre-priority predicates. | SRC-INT-002, SRC-INT-005, SRC-INT-006, PROJECT-DECISION |
| AGF-PRI-CLS-011 | MUST | Apply the six ordered tie-breakers in Section 17 when Section 16 factors remain equal. | Ensures complete deterministic selection. | Equal-vector fixtures resolve according to the declared order. | SRC-INT-005, SRC-INT-006, SRC-INT-008, SRC-INT-012, PROJECT-DECISION |
| AGF-PRI-CLS-012 | MUST | Make tie-breaking deterministic, versioned, observable, and incapable of altering authority, requiredness, controls, terminality, or eligibility. | Prevents hidden/random governance. | Replay and adversarial tie-break tests. | SRC-INT-018, SRC-AUT-002, PROJECT-DECISION |
| AGF-PRI-RSC-004 | MUST | Limit aging to eligible `PRI-2`–`PRI-5` work within approved ceilings, without crossing `PRI-1`, changing requiredness, extending deadlines, granting authority, or bypassing validation. | Prevents fairness from weakening controls. | Aging-bound property tests. | SRC-INT-005, SRC-INT-008, PROJECT-DECISION, DEFERRED |
| AGF-PRI-RSC-005 | MUST | Detect starvation from governed wait/service evidence, escalate auditably, and never dispatch ineligible work. | Supports fairness without admission bypass. | Starvation threshold and negative-dispatch tests. | SRC-INT-008, SRC-INT-018 |
| AGF-PRI-RSC-006 | SHOULD | Pause `PRI-5` background work first during overload and use safety reservations and fair-share review to prevent indefinite monopoly by either optional or required work. | Preserves responsiveness and bounded fairness. | Mixed-load overload tests. | SRC-INT-008, SRC-INT-020, PROJECT-DECISION |
| AGF-PRI-RSC-007 | MAY | Grant temporary scheduling-priority inheritance solely to release a resource or dependency blocking higher-priority eligible work, within a finite interval. | Resolves inversion without granting business authority. | Inversion tests verify release-only scope and expiry. | SRC-INT-008, PROJECT-DECISION |
| AGF-PRI-RSC-008 | MUST | Ensure inherited scheduling priority grants no authority, permission, scope, budget, requiredness, or side effect and is revoked after release/expiry with audit evidence. | Contains inversion handling. | Security and lifecycle tests verify revocation and no privilege change. | SRC-INT-005, SRC-INT-019 |
| AGF-PRI-CNF-002 | MUST | Record every conflict with immutable identity, type, artefacts, scope, owner, blocking status, evidence, policy/version, timing, resolver, deadline, and disposition. | Enables accountable resolution and replay. | Conflict-record completeness tests. | SRC-INT-006, SRC-INT-012, SRC-INT-018, SRC-INT-019 |
| AGF-PRI-CNF-009 | MUST | Apply separate normative/control and epistemic/factual precedence; use authoritative current primary data first for current facts while policy governs permitted action. | Prevents policy authority from being mistaken for factual accuracy and static knowledge from outranking live evidence. | Current-market and policy-conflict fixtures verify both precedence paths. | SRC-INT-003, SRC-INT-017, SRC-INT-021, SRC-INT-022, PROJECT-DECISION |
| AGF-PRI-CNF-010 | MUST | Reject silent use of stale or temporally mismatched evidence, preserve fact/inference/assumption/decision distinctions, and retain selected plus adverse evidence. | Supports truthful current-state decisions. | Freshness, conflict, and provenance tests. | SRC-INT-006, SRC-INT-017, SRC-INT-021, SRC-INT-022, SRC-INT-023 |
| AGF-PRI-ESC-001 | MUST | Give security/containment escalation precedence, keep escalation non-authorizing, retain current ownership until accepted handoff, and prohibit peer loops. | Prevents escalation from becoming a bypass. | Escalation route and authority tests. | SRC-INT-002, SRC-INT-006, SRC-INT-019 |
| AGF-PRI-ESC-002 | MUST | Include owner, target, trigger, evidence, urgency reference, deadline, requested decision, continuation restrictions, and return path in every escalation and detect no-progress repetition as livelock. | Makes escalation bounded and actionable. | Escalation contract and livelock tests. | SRC-INT-005, SRC-INT-006, SRC-AUT-003 |
| AGF-PRI-PAR-003 | MUST | Classify required control branches as `PRI-1`, required analytical branches as `PRI-3`, optional Research normally as `PRI-4`, and Learning normally as `PRI-5`, with stricter classes only after explicit requiredness and control review. | Preserves required/optional semantics. | Branch-classification tests. | SRC-INT-002, SRC-INT-005, PROJECT-DECISION |
| AGF-PRI-PAR-004 | MUST | Permit optional branches to be skipped/cancelled first under pressure while required failures block undegraded joins, contradictions remain visible, late results remain quarantined, and shared mutable state remains prohibited. | Protects join truth and concurrency safety. | Resource-pressure, join, contradiction, and late-result tests. | SRC-INT-005, SRC-INT-006, SRC-LG-003 |
| AGF-PRI-PAR-005 | MUST | Require degradation to be pre-approved, versioned, evidenced, explicit, and unable to make mandatory control optional or convert failure/partial work to success. | Prevents hidden unsafe degradation. | Degradation-policy and mandatory-control tests. | SRC-INT-005, SRC-INT-006 |
| AGF-PRI-RSC-009 | MUST | Govern all listed resource types through finite, tenant-safe, work-bound, versioned, observable allocations that cannot self-expand. | Prevents unbounded or cross-tenant consumption. | Allocation and quota tests. | SRC-INT-008, SRC-INT-011, SRC-INT-019 |
| AGF-PRI-RSC-010 | MUST | Reserve capacity for containment, cancellation, security, and required controls; throttle optional/background work first and never bypass validation for cost or pressure. | Keeps control paths available under overload. | Overload and reservation tests. | SRC-INT-008, SRC-INT-020, DEFERRED |
| AGF-PRI-RSC-011 | MUST | Prevent large eligible work from starvation through bounded aging/fair share and validate or safely decompose resource estimates rather than trusting self-declared size. | Balances throughput and fairness. | Mixed-size workload tests. | PROJECT-DECISION |
| AGF-PRI-RTE-011 | MUST | Require explicit degraded capability declarations, fresh eligibility evaluation, and only pre-approved safe substitution with no silent replacement. | Prevents unknown degraded behaviour. | Degradation-routing tests. | SRC-INT-005, SRC-INT-008, SRC-INT-020 |
| AGF-PRI-SAF-011 | MUST | Block progression when a required control fails and ensure optional degradation is qualified, disclosed, scope-limited, non-privilege-expanding, and unable to convert warnings/errors to success. | Preserves fail-safe outcomes. | Required-control and partial-output tests. | SRC-INT-006, SRC-INT-019 |
| AGF-PRI-RSC-012 | MUST | Detect the listed routing, approval, join, resource, revision, escalation, ownership, and cancellation cycles using versioned graphs, finite limits, stable identities, and progress evidence. | Prevents unbounded multi-agent loops. | Cycle and no-progress scenario tests. | SRC-INT-002, SRC-INT-005, SRC-AUT-003 |
| AGF-PRI-RSC-013 | MUST | Define progress as a material validated change and terminate/escalate safely on cycle limits without authority expansion, owner reassignment, fabricated completion, or optional-branch promotion. | Stops livelock truthfully. | No-progress and cycle-limit tests. | SRC-INT-005, SRC-INT-006, SRC-AUT-003 |
| AGF-PRI-HUM-011 | MUST | Allow authenticated user preference to influence only safe eligible ordering after all higher controls and prohibit urgency-based bypass. | Keeps user responsiveness subordinate to governance. | Urgency-bypass and ordering tests. | SRC-INT-003, SRC-INT-006, SRC-INT-019 |
| AGF-PRI-HUM-012 | MUST | Prevent users from assigning unavailable authority or undeclared required branches, authenticate cancellation/emergency scope, and disclose when higher controls override preference. | Maintains user transparency without privilege escalation. | User-control and disclosure tests. | SRC-INT-002, SRC-INT-005, SRC-INT-006 |
| AGF-PRI-COM-002 | MUST | Carry the priority, requiredness, dependency, deadline, routing, authority, Risk, conflict/escalation, override, and priority-decision references listed in Section 32 when applicable. | Supports attributable priority transport without redefining the communication envelope. | Message-profile coverage tests. | SRC-INT-006, PROJECT-DECISION |
| AGF-PRI-OBS-001 | MUST | Emit or derive all priority and authority events listed in Section 33. | Enables complete decision reconstruction. | Event coverage report. | SRC-INT-005, SRC-INT-006, SRC-INT-018 |
| AGF-PRI-OBS-002 | MUST | Record every Section 33 event field directly or through an authorized resolvable reference. | Provides replayable evidence without private reasoning. | Audit-record completeness tests. | SRC-INT-006, SRC-INT-012, SRC-INT-018 |
| AGF-PRI-CLS-013 | MUST | Treat category profiles as normal guidance only; each task still requires fresh eligibility, classification, and Section 7 authority validation. | Prevents category labels from granting priority or authority. | Profile/class/authority cross-product tests. | SRC-INT-002, SRC-INT-005 |
| AGF-PRI-AUT-015 | MUST | Preserve the final agent-specific constraints: Chief cannot override controls, Risk veto is scoped, plans are non-executable, Portfolio does not replace Risk, and Research/Learning remain optional. | Summarizes critical cross-agent invariants. | Agent-specific scenario and authority-matrix tests. | SRC-INT-002, SRC-INT-005, SRC-INT-006 |

## 39. Priority Decision Register

| Decision ID | Decision | Status | Rationale | Source | Revisit trigger |
|---|---|---|---|---|---|
| PRI-DEC-001 | Section 7 is the final Wave 1 agent authority matrix. | Approved | Prevents per-agent authority invention. | SRC-INT-002, PROJECT-DECISION | Approved Wave 1 architecture change |
| PRI-DEC-002 | No Phase 4 agent has `AUTH-EXECUTE`. | Approved | Phase 4 is specification/non-execution. | SRC-INT-001, SRC-INT-002 | Future execution governance approval |
| PRI-DEC-003 | Section 9 is the cross-control precedence. | Approved | Provides one deterministic controlling cause. | SRC-INT-005, SRC-INT-019, PROJECT-DECISION | Applicable law/security/lifecycle change |
| PRI-DEC-004 | Risk uses four exact outcomes. | Approved | Separates pass, warning, review, and veto. | SRC-INT-002, PROJECT-DECISION | Risk governance major revision |
| PRI-DEC-005 | Veto scope is limited to Section 11 and exact proposal/version. | Approved | Prevents Risk overreach and replay. | SRC-INT-002, PROJECT-DECISION | Approved Risk responsibility change |
| PRI-DEC-006 | Human override is policy-permitted, scoped, immutable, time-limited, and non-authority-creating. | Approved | Bounds exceptional decisions. | SRC-INT-003, SRC-INT-019 | Override-policy or legal change |
| PRI-DEC-007 | Eligibility precedes routing and priority. | Approved | Invalid work cannot win ordering. | SRC-INT-005, SRC-INT-006 | Lifecycle/admission model change |
| PRI-DEC-008 | Work uses six classes `PRI-0`–`PRI-5`. | Approved | Distinguishes containment, controls, interaction, required, optional, background. | PROJECT-DECISION | Class taxonomy major revision |
| PRI-DEC-009 | Ordering is lexicographic, not weighted. | Approved | Preserves explicit control trade-offs. | PROJECT-DECISION | Formally evaluated alternative |
| PRI-DEC-010 | Six deterministic tie-breakers end in canonical identity. | Approved | Eliminates hidden/random final selection. | PROJECT-DECISION | Identity/order contract change |
| PRI-DEC-011 | Aging is bounded to `PRI-2`–`PRI-5`. | Approved; values deferred | Prevents starvation without crossing controls. | PROJECT-DECISION | Phase 5 fairness benchmarks |
| PRI-DEC-012 | Priority inversion permits release-only temporary scheduling inheritance. | Approved; values deferred | Unblocks higher work without authority inheritance. | PROJECT-DECISION | Runtime lock/resource model change |
| PRI-DEC-013 | Required/control branches precede optional branches and required failures block undegraded joins. | Approved | Protects validation and completion truth. | SRC-INT-005, PROJECT-DECISION | Join/degradation governance change |
| PRI-DEC-014 | Research and Learning remain optional/specifically invoked. | Approved | Preserves controlling Architecture prose and dotted optional topology. | SRC-INT-002 | Approved Architecture topology change |
| PRI-DEC-015 | Shared priority contracts are framework-neutral. | Approved | Preserves adapter portability. | SRC-INT-001, SRC-INT-007 | Approved framework-specific exception/change |
| PRI-DEC-016 | Scheduler/queue/adapters and production values are deferred to Phase 5. | Deferred | Wave 1 specifies semantics, not runtime technology. | SRC-INT-008, SRC-INT-020, DEFERRED | Phase 5 runtime design |

## 40. Relationship to Other Wave 1 Documents

| Document | Priority relationship |
|---|---|
| [README.md](README.md) | Defines Wave 1 scope, principles, document set, and no-live-execution boundary. |
| [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | Defines participants, categories, topology, responsibilities, the Wave 1 authority registry, and eligible patterns; Priority controls assignments/precedence without changing topology. |
| [AGENT_STANDARDS.md](AGENT_STANDARDS.md) | Defines mandatory security, authority, validation, evidence, human-control, and exception controls that priority cannot weaken. |
| [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md) | Defines where future specifications record authority, Risk, priority, routing, conflict, branch, and escalation references. |
| [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Defines when work is legally eligible, waiting, retryable, resumable, cancellable, or terminal. |
| [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Defines how identity, authority context, priority references, Risk outcomes, conflicts, and decisions are transmitted and related. |
| AGENT_PRIORITY.md | Defines final authority assignment, which eligible work precedes, route selection, Risk/override scope, and conflict precedence. |

Architecture defines **who** participates and owns responsibilities. Standards define mandatory **controls**. Templates define **where** references are recorded. Lifecycle defines **when** work is eligible. Communication defines **how** decisions are transported. Priority defines **authority assignment, eligible-work ordering, routing, and conflict precedence**. [PROJECT-DECISION] [SRC-INT-001, SRC-INT-002, SRC-INT-003, SRC-INT-004, SRC-INT-005, SRC-INT-006]

## 41. Source Register

Only sources successfully accessed are listed as reviewed. For normative governance, internal controlling documents prevail over Phase 3 architecture, governance references, external patterns, and local project decisions in that order. Factual and dynamic evidence follows the separate epistemic precedence in Section 22. External URLs appear only in this register. [PROJECT-DECISION]

Source IDs in this register are document-local unless explicitly registered as framework-global. This register is authoritative for their meaning in this document; an identically spelled ID in another document need not identify the same source.

| Source ID | Organization | Source | Type | Sections used | Priority concepts | Access date |
|---|---|---|---|---|---|---|
| SRC-INT-001 | AI Trading Copilot | [Wave 1 README](README.md) | Internal controlling | 1–2, 5–8, 15, 33–44 | Scope, neutrality, agent set, non-execution, roadmap | 2026-07-24 |
| SRC-INT-002 | AI Trading Copilot | [Wave 1 Agent Architecture](AGENT_ARCHITECTURE.md) | Internal controlling | 1–16, 20–23, 25–26, 29–30, 35–44 | Topology, responsibilities, authority classes/matrix, Chief/Risk boundaries, optional paths | 2026-07-24 |
| SRC-INT-003 | AI Trading Copilot | [Wave 1 Agent Standards](AGENT_STANDARDS.md) | Internal controlling | 1–12, 15, 21–23, 30, 33–44 | Normative controls, authority, human approval, Risk, exceptions, evidence | 2026-07-24 |
| SRC-INT-004 | AI Trading Copilot | [Wave 1 Agent Templates](AGENT_TEMPLATES.md) | Internal controlling | 2, 8, 31–32, 35, 40–44 | Reusable authority/priority/routing/exception/status placeholders | 2026-07-24 |
| SRC-INT-005 | AI Trading Copilot | [Wave 1 Agent Lifecycle](AGENT_LIFECYCLE.md) | Internal controlling | 1–5, 8–10, 12–32, 35–44 | Eligibility, cancellation, terminality, retry/resume, branches/joins, deferrals | 2026-07-24 |
| SRC-INT-006 | AI Trading Copilot | [Wave 1 Agent Communication](AGENT_COMMUNICATION.md) | Internal controlling | 1–5, 8–14, 20–35, 39–44 | Priority/authority references, messages do not grant control, handoff/ack, terminal protection | 2026-07-24 |
| SRC-INT-007 | AI Trading Copilot | [AI Architecture](../ai_architecture/AI_ARCHITECTURE.md) | Internal architecture | 1–2, 4, 8, 14, 35, 39–44 | Deterministic orchestration, least privilege, HITL, routing neutrality | 2026-07-24 |
| SRC-INT-008 | AI Trading Copilot | [System Design](../ai_architecture/SYSTEM_DESIGN.md) | Internal architecture | 2, 4, 9, 13–19, 21, 27–29, 35, 39–44 | Finite concurrency, bulkheads, fairness/resource pressure, retry/idempotency, degradation | 2026-07-24 |
| SRC-INT-009 | AI Trading Copilot | [Phase 3 Agent Architecture](../ai_architecture/AGENT_ARCHITECTURE.md) | Internal architecture | 1, 4, 13–15, 25, 29, 35, 39–44 | Routing, parallelism, budgets, termination, independent guardrails | 2026-07-24 |
| SRC-INT-010 | AI Trading Copilot | [Workflow Engine](../ai_architecture/WORKFLOW_ENGINE.md) | Internal architecture | 5, 8, 12, 18–19, 21, 24, 29, 31, 35, 39–44 | Durable state, approval, cancellation, retry, version pinning, effect truth | 2026-07-24 |
| SRC-INT-011 | AI Trading Copilot | [Execution Pipeline](../ai_architecture/EXECUTION_PIPELINE.md) | Internal architecture | 2, 4, 9, 13, 16, 27, 35, 39–44 | Admission, capacity/budgets, typed outcomes, validation pipeline | 2026-07-24 |
| SRC-INT-012 | AI Trading Copilot | [Data Model](../ai_architecture/DATA_MODEL.md) | Internal architecture | 3, 16–17, 20, 32–35, 39–44 | Immutable/versioned decisions, IDs, causation, classifications, audit records | 2026-07-24 |
| SRC-INT-013 | AI Trading Copilot | [API Architecture](../ai_architecture/API_ARCHITECTURE.md) | Internal architecture | 3, 13–14, 32, 34–35, 39–44 | Caller identity, authorization, idempotency, compatibility, typed rejection | 2026-07-24 |
| SRC-INT-014 | AI Trading Copilot | [Prompt Architecture](../ai_architecture/PROMPT_ARCHITECTURE.md) | Internal architecture | 3–4, 8, 30, 34–35, 38–44 | Trust separation, prompt cannot grant authority/priority, injection containment | 2026-07-24 |
| SRC-INT-015 | AI Trading Copilot | [Tool Architecture](../ai_architecture/TOOL_ARCHITECTURE.md) | Internal architecture | 3–4, 6, 8, 13, 21–22, 28, 34–35, 39–44 | Capability vs authority, caller-derived permission, tool-result trust | 2026-07-24 |
| SRC-INT-016 | AI Trading Copilot | [Memory Architecture](../ai_architecture/MEMORY_ARCHITECTURE.md) | Internal architecture | 3, 8, 20, 22, 34–35, 39–44 | Scope, isolation, provenance, no cross-user authority/context | 2026-07-24 |
| SRC-INT-017 | AI Trading Copilot | [RAG Architecture](../ai_architecture/RAG_ARCHITECTURE.md) | Internal architecture | 3–4, 10–11, 20–22, 28, 35, 39–44 | Source precedence, provenance, freshness, abstention, tenant/ACL filtering | 2026-07-24 |
| SRC-INT-018 | AI Trading Copilot | [Logging](../ai_architecture/LOGGING.md) | Internal architecture | 4, 9–10, 16–23, 32–35, 39–44 | Decision observability, causation, audit/telemetry, redaction | 2026-07-24 |
| SRC-INT-019 | AI Trading Copilot | [Security](../ai_architecture/SECURITY.md) | Internal architecture | 1–39, 42–44 | Caller-derived authority, authorization, HITL, isolation, containment, audit | 2026-07-24 |
| SRC-INT-020 | AI Trading Copilot | [Deployment](../ai_architecture/DEPLOYMENT.md) | Internal architecture | 2, 18, 24, 27–29, 31, 35, 39, 41–44 | Availability/degradation, version pinning, rollback, deployment adapters | 2026-07-24 |
| SRC-INT-021 | AI Trading Copilot | [Professional Rules](../knowledge_base/master/PROFESSIONAL_RULES.md) | Internal governance | 1, 4–5, 9–12, 20–23, 30, 35, 39–44 | Risk-first governance, validation authority, evidence, conflict, overrides | 2026-07-24 |
| SRC-INT-022 | AI Trading Copilot | [Decision Engine](../knowledge_base/master/Decision_Engine.md) | Internal governance | 1, 3–4, 9–11, 20–23, 30, 35, 39–44 | Source/conflict precedence, validation, confidence, insufficient evidence | 2026-07-24 |
| SRC-INT-023 | AI Trading Copilot | [Master Trading Checklists](../knowledge_base/master/MASTER_TRADING_CHECKLISTS.md) | Internal governance | 4, 7, 9–12, 20–23, 25–26, 35, 39–44 | Independent validation, fail-stop controls, Risk/checklist evidence, audit | 2026-07-24 |
| SRC-OAI-001 | OpenAI | [Agents SDK — Multi-Agent Orchestration](https://openai.github.io/openai-agents-python/multi_agent/) | Official external | 1–2, 4, 8, 14, 29, 35, 41 | Manager control, deterministic/code orchestration, specialist composition | 2026-07-24 |
| SRC-OAI-002 | OpenAI | [Agents SDK — Agents](https://openai.github.io/openai-agents-python/agents/) | Official external | 2–4, 6, 13–14, 35, 41 | Agent configuration, capabilities, structured outputs, manager/handoff patterns | 2026-07-24 |
| SRC-OAI-003 | OpenAI | [Agents SDK — Handoffs](https://openai.github.io/openai-agents-python/handoffs/) | Official external | 3, 8, 13–14, 35, 41 | Handoff boundaries, target filtering, control transfer | 2026-07-24 |
| SRC-OAI-004 | OpenAI | [Agents SDK — Guardrails](https://openai.github.io/openai-agents-python/guardrails/) | Official external | 1, 4–5, 9–10, 13, 21, 35, 41 | Input/output/tool guardrails and blocking control boundaries | 2026-07-24 |
| SRC-LG-001 | LangChain | [Multi-Agent Patterns](https://docs.langchain.com/oss/python/langchain/multi-agent/index) | Official external | 1–2, 4, 13–14, 21, 25, 29, 35, 41 | Router/subagent/workflow patterns, context, parallelization, centralized control | 2026-07-24 |
| SRC-LG-002 | LangChain | [Subagents](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents) | Official external | 4, 8, 13–15, 25, 27, 35, 41 | Centralized routing, sync/async dependency, context isolation, parallel work | 2026-07-24 |
| SRC-LG-003 | LangChain | [LangGraph — Workflows and Agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents) | Official external | 2, 4, 14–16, 25–29, 35, 39–41 | Deterministic workflows, routing, parallelization, evaluator/optimizer loops | 2026-07-24 |
| SRC-AUT-001 | Microsoft | [AutoGen — Teams](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/teams.html) | Official external | 2–4, 13–14, 20–21, 25, 29, 35, 41 | Team coordination, state, selection/termination concerns | 2026-07-24 |
| SRC-AUT-002 | Microsoft | [AutoGen — Selector Group Chat](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/selector-group-chat.html) | Official external | 2–4, 13–17, 29, 33, 35, 41 | Candidate narrowing, model/custom selection, termination, selector risks | 2026-07-24 |
| SRC-AUT-003 | Microsoft | [AutoGen — Termination](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/termination.html) | Official external | 3–5, 12, 15, 21, 23–24, 29, 35, 41 | Finite termination, external stop, team stop conditions | 2026-07-24 |
| SRC-MCP-001 | Model Context Protocol | [Authorization](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) | Official external standard | 1, 3–8, 12–14, 30, 34–35, 41 | Authorization separation, token scope, secure request/actor boundaries | 2026-07-24 |
| SRC-NIST-001 | NIST | [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) | Official external governance | 1, 4–5, 9–12, 20–23, 33–35, 41 | Govern/map/measure/manage risk, accountability, monitoring and review | 2026-07-24 |

## 42. Prerequisite Gaps, Source Gaps and Open Decisions

### 42.1 Prerequisite corrections

Prerequisite status is **PASS — all 17 requested checks pass**. README, Architecture, Standards, Templates, Lifecycle, and Communication are synchronized with this document's authority and precedence ownership. [PROJECT-DECISION]

| Gap ID | Source | Requested condition | Observation | Status and treatment |
|---|---|---|---|---|
| PRE-PRI-001 | [README.md](README.md) | Draft Version `v0.1.0` | Metadata is `v0.1.0` Draft | **PASS**. |
| PRE-PRI-002 | [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | Research optional/specifically invoked | Prose and dotted topology agree | **PASS**. |
| PRE-PRI-003 | [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | “checkpoint changes auditably” | Text uses “auditably” | **PASS**. |
| PRE-PRI-004 | [AGENT_STANDARDS.md](AGENT_STANDARDS.md) | Ordinary exceptions cover `SHOULD` and `SHOULD NOT` | Compliance and exception text explicitly cover both | **PASS**. |
| PRE-PRI-005 | [AGENT_STANDARDS.md](AGENT_STANDARDS.md) | Confidence open work limited to implementation/calibration/validation of approved method | Open work uses the required scope | **PASS**. |
| PRE-PRI-006 | [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md) | Reusable Research optional-path placeholder | Reusable invocation, invoker, topology, blocking, join, and degradation fields exist | **PASS**. |
| PRE-PRI-007 | [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md) | Ordinary exceptions limited to `SHOULD`/`SHOULD NOT` | Exact boundary is explicit | **PASS**. |
| PRE-PRI-008 | [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md) | Document status distinct from runtime lifecycle status | `{{DOCUMENT_STATUS}}` and a separate lifecycle profile/reference are present | **PASS**. |
| PRE-PRI-009 | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Transition count corrected to 117 | Register and prose both identify 117 | **PASS**. |
| PRE-PRI-010 | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Governance requirement IDs have no unexplained gap | `AGF-LCY-GOV-007` exists between `006` and `008` | **PASS**. |
| PRE-PRI-011 | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Approval evaluation creation into `NOT_REQUIRED` or `REQUESTED` clarified | Exactly-one direct initial classification and non-transition semantics are explicit | **PASS**. |
| PRE-PRI-012 | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Lifecycle references Priority for final precedence | Lifecycle references this document for routing, authority, Risk/conflict, timeout-conflict, and work priority | **PASS** — Sections 6–32 supply framework-level priority. |
| PRE-PRI-013 | [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Taxonomy and neutral envelope defined | Fourteen types and 36-field neutral envelope exist | **PASS** — referenced, not redefined. |
| PRE-PRI-014 | [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Handoff acceptance distinct from delivery | `DELIVERED` and `ACCEPTED` are distinct; ownership changes only after validated acceptance | **PASS**. |
| PRE-PRI-015 | [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Acknowledgement distinct from approval | Explicitly distinct | **PASS**. |
| PRE-PRI-016 | [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Priority fields refer here | Priority/routing/veto fields reference this document | **PASS** — Section 32 supplies meanings. |
| PRE-PRI-017 | [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Messages grant no authority/reopen no terminal state | Both prohibitions are explicit | **PASS**. |

### 42.2 Missing internal sources

None. All 23 required internal sources were present and read on 2026-07-24. [PROJECT-DECISION]

### 42.3 Unavailable external sources

None. All 12 approved official external sources were successfully accessed on 2026-07-24. No unapproved external source was used. [PROJECT-DECISION]

### 42.4 Open priority decisions

| Open decision ID | Decision | Owner | Current treatment | Resolution trigger |
|---|---|---|---|---|
| OPN-PRI-001 | Phase 5 scheduler/queue implementation | Phase 5 Platform and Workflow owners | Neutral ordering semantics only | Runtime architecture and failure testing |
| OPN-PRI-002 | Production concurrency limits by resource/tenant/class | Operations/SRE and Capacity owner | Finite limits required; values deferred | Load/cost/provider benchmarks |
| OPN-PRI-003 | Production fairness windows/fair-share policy | Operations/SRE and Priority maintainer | Bounded fairness required | Representative mixed-load tests |
| OPN-PRI-004 | Production starvation thresholds and alerting | Operations/SRE and Observability owner | Detection/escalation required | Waiting-time/error-budget analysis |
| OPN-PRI-005 | Production resource reservations for containment/control | Security, Operations/SRE, and Capacity owners | Reservation required; values deferred | Incident/overload exercises |
| OPN-PRI-006 | Final operational urgency mappings | Priority, Lifecycle, and Product owners | Only policy reference accepted | Approved service/deadline profiles |
| OPN-PRI-007 | Benchmarked aging intervals and ceilings | Phase 5 Priority/Operations owner | Aging limited to `PRI-2`–`PRI-5` | Fairness/starvation benchmark evidence |
| OPN-PRI-008 | Incident-specific pre-emption configuration | Security Incident and Operations/SRE owners | Safe-boundary `PRI-0` pre-emption semantics only | Incident runbooks and exercises |
| OPN-PRI-009 | Deployment-specific priority adapters | Deployment and Phase 5 Platform owners | Neutral decision/reference contract | Selected runtime and portability tests |
| OPN-PRI-010 | Future execution-authority governance | AI Agent Architecture, Security, Legal/Compliance, and Human Governance owners | No Phase 4 assignment; prohibited | Separate approved later-phase authority design |
| OPN-PRI-011 | Regulatory/policy changes affecting precedence or veto | Legal/Compliance and Risk Governance owners | Current approved versions remain controlling | Applicable law/regulatory/policy change |

## 43. Priority Acceptance Criteria

- [x] All six controlling documents and 17 supporting internal sources were read.
- [x] All 17 prerequisite corrections pass.
- [x] Priority/authority definitions are complete and distinguish all required concepts.
- [x] All seven Architecture authority classes are preserved.
- [x] Only `AUTH-ORCHESTRATE` may select recipients, delegate work, route tasks, or initiate ownership transfer.
- [x] All eleven agents have final scoped Wave 1 authority assignments.
- [x] No agent has `AUTH-EXECUTE`.
- [x] Chief cannot override required Risk, policy, security, authorization, lifecycle, cancellation, or terminal controls.
- [x] Proposal origination and independent validation are separated.
- [x] The exact eleven-level cross-control precedence is defined.
- [x] Four exact Risk outcomes and their progression/evidence are defined.
- [x] Risk-veto scope and exclusions are finalized.
- [x] Human override/non-overridable controls and emergency stop are bounded.
- [x] Eligibility-before-priority is mandatory.
- [x] Eleven-level routing precedence and failure behaviour are complete.
- [x] Six exact work-priority classes are defined.
- [x] `PRI-0` is limited to eligible containment/cancellation/terminal-protection handling work after pre-priority predicates are evaluated.
- [x] Nine-factor lexicographic ordering is defined without arbitrary weights.
- [x] Six deterministic tie-breakers are defined.
- [x] Bounded aging, fair share, starvation detection, and escalation are defined.
- [x] Priority inversion uses bounded release-only scheduling inheritance without authority inheritance.
- [x] Sixteen conflict types and their resolution model are complete.
- [x] Normative/control precedence is separated from epistemic/factual precedence, with authoritative current data leading current-fact resolution.
- [x] Escalation destinations and precedence are defined.
- [x] Lifecycle integration references rather than redefines states/transitions.
- [x] Communication integration references rather than redefines envelopes/types.
- [x] Required/optional branch priority and all five lifecycle join policies are handled.
- [x] Research and Learning remain optional/specifically invoked.
- [x] Resource-allocation and degraded-mode rules are complete; production values are deferred.
- [x] Deadlock, livelock, circular routing, orphan ownership, and unresolved cancellation are covered.
- [x] Authentication, authorization, isolation, integrity, replay, redaction, veto/override, terminal, and cancellation security controls are complete.
- [x] Observability supports decision reconstruction and excludes private reasoning.
- [x] Every `AGF-PRI-*` requirement identifier has a formal Level, Requirement, Rationale, Verification, and Source record.
- [x] Tests cover authority, routing, veto, conflict, branch, fairness, security, lifecycle, communication, and no-execution truthfulness.
- [x] No live execution, broker/order integration, or execution authority is introduced.
- [x] Shared priority semantics remain framework-neutral.
- [x] No scheduler, queue, database, provider class, serialization, or runtime implementation code is defined.
- [x] Source Register includes all 23 internal and 12 reviewed external sources.
- [x] Zero prerequisite gaps remain; eleven Phase 5/operational governance decisions have explicit owners/treatment.
- [x] Internal links are relative and prepared for repository validation.
- [x] Version history contains the draft and planned approved baseline.

Structurally complete and cross-document consistent as a v0.1.0 Draft; pending independent freeze approval and repository validation. [PROJECT-DECISION]

## 44. Version History

| Version | Date | Status | Changes |
|---|---|---|---|
| v0.1.0 | 2026-07-24 | Draft | Initial Wave 1 Agent Priority; traceability, authority-delegation, source-precedence, Risk-override, warning-acknowledgement, `PRI-0`, source-ID, and prerequisite-closure clarifications incorporated |
| v1.0.0 | Pending | Planned | Approved Agent Priority baseline |
