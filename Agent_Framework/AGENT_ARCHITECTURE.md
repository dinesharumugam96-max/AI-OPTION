# Agent Architecture

> **Document ID:** AGF-ARCH-001  
> **Phase:** Phase 4 — AI Agent Architecture and Specifications  
> **Wave:** Wave 1 — Agent Framework  
> **Version:** v0.1.0  
> **Status:** Draft  
> **Framework Scope:** Domain-agnostic architecture with project-specific topology  
> **Maintainer:** AI Agent Architecture  
> **Repository Path:** agents/Agent_Framework/AGENT_ARCHITECTURE.md  
> **Last Updated:** 2026-07-24  
> **Review Cycle:** Quarterly or after a major architecture change  
> **Parent Document:** [README.md](README.md)  
> **Dependencies:** [AI_ARCHITECTURE.md](../ai_architecture/AI_ARCHITECTURE.md), [SYSTEM_DESIGN.md](../ai_architecture/SYSTEM_DESIGN.md), [Phase 3 AGENT_ARCHITECTURE.md](../ai_architecture/AGENT_ARCHITECTURE.md), [WORKFLOW_ENGINE.md](../ai_architecture/WORKFLOW_ENGINE.md)  
> **Successor Documents:** `AGENT_STANDARDS.md`, `AGENT_TEMPLATES.md`, `AGENT_LIFECYCLE.md`, `AGENT_COMMUNICATION.md`, `AGENT_PRIORITY.md`

## 1. Purpose

The project requires one shared agent architecture so that specialist specifications compose into a controlled system rather than a collection of independent prompts. Individual specifications must not invent topology, authority, delegation, context, state, tool, or user-interaction conventions. Doing so would make system behaviour dependent on local choices that cannot be reviewed or enforced consistently. [SRC-INT-001] [SRC-INT-004]

This document converts the system-level decisions of Phase 3 into agent-level boundaries. It defines what qualifies as an agent, when agents are justified, the permitted topology and orchestration patterns, and the ownership rules that successor Wave 1 documents must make operational. It references rather than restates the Phase 3 architecture. [SRC-INT-002] [SRC-INT-004]

The architecture prevents responsibility duplication, circular dependencies, uncontrolled delegation, authority conflicts, context leakage, and framework lock-in. All individual-agent specifications must conform to this document and the controlling [Wave 1 README](README.md). [SRC-INT-001] [PROJECT-DECISION]

## 2. Scope

### 2.1 In Scope

- Architecture definitions.
- Agent-selection criteria.
- Agent topology.
- Agent categories.
- Responsibility boundaries.
- Authority categories.
- Orchestration pattern constraints.
- Context ownership.
- State ownership.
- Tool and memory boundaries.
- Dependency direction.
- Failure containment.
- Human oversight.
- Architectural acceptance criteria.

### 2.2 Out of Scope

- Implementation code.
- Framework selection.
- Model selection.
- Detailed message schemas.
- Exact lifecycle transition tables.
- Final routing priority.
- Prompts for individual agents.
- Broker connectivity.
- Live trading.
- Order execution.
- Deployment configuration.

Exact envelopes, lifecycle transitions, and final precedence rules belong respectively to `AGENT_COMMUNICATION.md`, `AGENT_LIFECYCLE.md`, and `AGENT_PRIORITY.md`.

## 3. Architectural Definitions

| Term ID | Term | Neutral definition | Not equivalent to |
|---|---|---|---|
| AGF-TERM-001 | Agent | A bounded component that dynamically determines how to complete an objective within a mandate, contracts, permissions, controls, and termination limits. | A prompt, model call, persona, or unrestricted autonomous process |
| AGF-TERM-002 | Workflow | A predefined sequence controlled by explicit rules, states, conditions, or transitions. | An agent merely because one or more steps use a language model |
| AGF-TERM-003 | Orchestrator | A component that owns coordination, delegation, aggregation, and run-level accountability. | An authority that may bypass policy, validation, or approval |
| AGF-TERM-004 | Specialist Agent | An agent with a narrow responsibility, isolated context need, bounded tool set, and independently testable output. | A duplicate generalist with a different name |
| AGF-TERM-005 | Router | A classification and dispatch component that selects a permitted destination using defined criteria. | A stateful coordinator unless explicitly designed as one |
| AGF-TERM-006 | Handoff | An explicit, attributable transfer of control or task ownership with filtered context and acceptance criteria. | Unrecorded peer-to-peer messaging or context broadcasting |
| AGF-TERM-007 | Agent-as-Tool | A specialist exposed through a bounded invocation contract while the caller retains orchestration and user interaction. | Granting the caller all specialist tools or transferring conversation ownership |
| AGF-TERM-008 | Guardrail | A deterministic or separately governed validation control applied to input, output, tool use, state change, or routing. | A prompt suggestion that the agent may ignore |
| AGF-TERM-009 | Agent Context | The minimum task-relevant information exposed to one agent for one bounded invocation. | The complete conversation, workflow state, or persistent memory by default |
| AGF-TERM-010 | Workflow State | Durable execution state describing where a run is and the recorded results needed to resume it. | Knowledge learned by an agent or private model reasoning |
| AGF-TERM-011 | Memory | Governed information retained beyond an immediate invocation for a defined purpose and lifetime. | An unreviewed transcript dump or hidden mutable state |
| AGF-TERM-012 | Tool | A validated capability interface through which an agent may request data or an operation. | Authority to perform the operation |
| AGF-TERM-013 | Authority | An explicit class of permitted decision or action, bounded by caller identity, policy, and approval. | Capability availability, confidence, or seniority |
| AGF-TERM-014 | Escalation | An explicit transfer of an unresolved condition to an accountable component or authorized human. | Silent fallback, repeated delegation, or automatic approval |
| AGF-TERM-015 | Risk Veto | The controlling `RISK-VETO` outcome that blocks an in-scope proposal from progressing under [AGENT_PRIORITY.md](AGENT_PRIORITY.md). | Trade execution, strategy generation, or general orchestration authority |
| AGF-TERM-016 | Human Approval Gate | An authenticated, scoped, recorded decision point required before a consequential action may proceed. | A generic confirmation message or inferred consent |

An agent must have a bounded mandate, explicit inputs and outputs, permitted tools, context boundaries, authority limits, validation, failure behaviour, termination conditions, and observability requirements. A component lacking these characteristics must not be registered as an agent. [SRC-INT-001] [SRC-INT-004] [SRC-INT-010] [SRC-INT-013]

## 4. Architecture Goals

| Goal ID | Goal | Architectural requirement | Evidence |
|---|---|---|---|
| AGF-GOL-001 | Modularity | Capabilities must be composable through bounded contracts. | Contract and dependency review [SRC-INT-002] [SRC-LG-002] |
| AGF-GOL-002 | Clear ownership | Every responsibility must have one primary owner and explicit exclusions. | Responsibility registry [PROJECT-DECISION] |
| AGF-GOL-003 | Framework neutrality | Shared contracts must not depend on a vendor runtime or wire format. | Dependency review [SRC-INT-002] [SRC-INT-010] |
| AGF-GOL-004 | Deterministic control where possible | Explicit workflows must control predictable tasks, gates, retries, and transitions. | Workflow/agent selection record [SRC-INT-002] [SRC-INT-004] [SRC-ANT-001] |
| AGF-GOL-005 | Bounded autonomy | Dynamic decisions must remain within mandate, budget, authority, and termination limits. | Agent acceptance tests [SRC-INT-004] |
| AGF-GOL-006 | Least privilege | Tools and data must be limited to the caller-derived minimum necessary set. | Permission matrix [SRC-INT-010] [SRC-INT-013] |
| AGF-GOL-007 | Source grounding | Factual outputs must retain evidence, provenance, and freshness. | Output validation [SRC-INT-002] [SRC-INT-006] |
| AGF-GOL-008 | Context isolation | Specialists must receive filtered task context rather than automatic full history. | Context-access review [SRC-INT-004] [SRC-LG-003] |
| AGF-GOL-009 | Testability | Each boundary and decision must expose verifiable acceptance criteria. | Contract, scenario, and guardrail tests [SRC-INT-004] [SRC-ANT-001] |
| AGF-GOL-010 | Observability | Execution must expose inputs by reference, outputs, versions, decisions, tools, failures, and termination without private reasoning. | Run record and telemetry review [SRC-INT-006] [SRC-INT-012] |
| AGF-GOL-011 | Failure containment | A specialist failure must be bounded to its task and return a typed outcome. | Failure-injection review [SRC-INT-003] [SRC-INT-006] |
| AGF-GOL-012 | Human control | Consequential actions and defined conflicts must stop for authorized human action. | Approval-path review [SRC-INT-002] [SRC-INT-005] [SRC-INT-013] |
| AGF-GOL-013 | Versioned contracts | Agent-facing prompts, tools, schemas, and state contracts must be versioned. | Version compatibility review [SRC-INT-005] [SRC-INT-007] [SRC-INT-009] [SRC-INT-010] |
| AGF-GOL-014 | Controlled extensibility | A new agent must pass the creation decision framework and duplication review. | Architecture approval record [PROJECT-DECISION] |

## 5. Agent Creation Decision Framework

Selection must begin with the simplest component that can safely satisfy the requirement. A language model does not make a component an agent; control ownership, uncertainty, and boundary needs determine the type. [SRC-INT-002] [SRC-INT-004] [SRC-ANT-001]

| Candidate type | Use when | Do not use when | Approval required |
|---|---|---|---|
| Deterministic workflow step | Sequence, conditions, inputs, and outcomes can be enumerated | Dynamic planning is genuinely necessary | Workflow owner review |
| Normal software function or service | Logic is deterministic, testable, and does not require model judgement | Natural-language judgement or dynamic tool selection is essential | Engineering owner review |
| Tool | An existing component needs a bounded capability or authoritative observation | The capability itself must coordinate an open-ended objective | Tool registry and security review |
| Skill or reusable prompt module | One agent can retain control while loading specialized instructions or knowledge | Separate authority, tools, context, or ownership are required | Prompt/skill governance review |
| Router | Inputs can be classified into known destinations without ongoing coordination | Multi-step synthesis or dynamic replanning is required | Architecture and routing review |
| Specialist agent | Dynamic planning needs a distinct mandate, context, tools, validation, or owner | A simpler candidate meets the requirement or another agent owns it | Agent Architecture approval |
| Multi-agent collaboration | Independently valuable specialists must coordinate, parallelize, or validate a complex objective | A workflow or single agent can safely complete the task | Architecture, risk, and cost review |

**Governing rule:** A new agent must not be created merely because a task has a different name. It must have a distinct responsibility, context need, tool boundary, authority boundary, or independently testable behaviour that cannot be handled more safely by a simpler component. [PROJECT-DECISION]

The creation review must answer:

- Does the task require dynamic planning?
- Are the necessary steps unknown in advance?
- Does it require isolated context?
- Does it require different tools or permissions?
- Does it require distinct validation?
- Does it require independent ownership?
- Can a deterministic workflow solve it?
- Can a single agent with a skill solve it?
- Does another existing agent already own the responsibility?
- Does the added agent justify additional cost, latency, and failure risk?

A “no” to both dynamic-planning questions creates a presumption against an agent. Any overlap with an existing owner must be resolved before approval.

## 6. Supported Architectural Patterns

### 6.1 Deterministic Workflow

| Field | Description |
|---|---|
| Control owner | Workflow engine and explicit transition rules |
| Suitable use | Known sequences, gates, repeatable transformations, and consequential paths |
| Context behaviour | Each step receives declared inputs and recorded prior results |
| Advantages | Predictable, testable, observable, and bounded |
| Risks | Rigid handling of genuinely open-ended cases |
| Project restriction | Must be preferred whenever it is sufficient; model calls within steps do not transfer control ownership |

### 6.2 Router to Specialists

| Field | Description |
|---|---|
| Control owner | Router for dispatch; designated orchestrator for aggregation |
| Suitable use | Inputs map to known specialist categories or independent branches |
| Context behaviour | Only routing evidence and destination-specific context are transferred |
| Advantages | Clear separation, efficient dispatch, and focused contexts |
| Risks | Misclassification and ambiguous ownership at category boundaries |
| Project restriction | Routes and fallbacks must be enumerated; a router must not silently become a general orchestrator |

### 6.3 Central Orchestrator with Agents as Tools

| Field | Description |
|---|---|
| Control owner | Chief Agent within workflow and policy controls |
| Suitable use | Central user interaction with several bounded specialist contributions |
| Context behaviour | Specialists receive explicit task packets and return structured results |
| Advantages | Central accountability, context isolation, and consistent synthesis |
| Risks | Orchestrator bottleneck, over-delegation, and loss of specialist nuance |
| Project restriction | Chief Agent retains coordination but cannot override validation, risk veto, or approval [SRC-OAI-001] [SRC-LG-003] |

### 6.4 Controlled Handoff

| Field | Description |
|---|---|
| Control owner | Originating owner until an explicit, accepted transfer occurs |
| Suitable use | A specialist must temporarily own a bounded interaction or clarification |
| Context behaviour | Filtered context and handoff metadata cross the boundary |
| Advantages | Clear focus and explicit transfer of task control |
| Risks | Lost accountability, excess history transfer, and handoff loops |
| Project restriction | Final user-facing conclusions return through Chief orchestration; all transfers must be attributable and bounded [SRC-OAI-002] |

### 6.5 Parallel Specialist Analysis

| Field | Description |
|---|---|
| Control owner | Workflow or Chief Agent launches branches and owns aggregation |
| Suitable use | Independent analyses can run concurrently without causal dependence |
| Context behaviour | Each specialist receives only its branch inputs; results join at a declared aggregation point |
| Advantages | Reduced latency and independent perspectives |
| Risks | Cost growth, contradictory outputs, race conditions, and duplicated work |
| Project restriction | Parallel branches must not mutate shared state and must be reconciled before use [SRC-LG-001] [SRC-LG-002] |

### 6.6 Evaluator or Risk-Gate Pattern

| Field | Description |
|---|---|
| Control owner | Deterministic gate invokes an independent evaluator or Risk Agent |
| Suitable use | Artefacts have explicit quality, policy, or risk criteria |
| Context behaviour | Validator receives the artefact, supporting evidence, and applicable rules |
| Advantages | Separation of generation from validation and explicit blocking outcomes |
| Risks | Self-validation, endless revision loops, and unclear rejection ownership |
| Project restriction | Risk Agent must not originate the proposal it validates; its veto blocks progression but grants no execution authority [SRC-LG-001] [PROJECT-DECISION] |

### 6.7 Custom Hybrid Workflow

| Field | Description |
|---|---|
| Control owner | Explicit workflow graph with named control owner at every node and transfer |
| Suitable use | Deterministic gates and dynamic specialist decisions must be combined |
| Context behaviour | Context is scoped per node and persisted only through governed state contracts |
| Advantages | Flexibility where justified while retaining deterministic controls |
| Risks | Hidden complexity, ambiguous control, and framework-specific coupling |
| Project restriction | The design must document control ownership, bounds, joins, termination, and fallback before approval [SRC-LG-001] [SRC-LG-002] |

Patterns may be combined, but their control ownership must remain explicit. Composition must not create an undocumented handoff, circular delegation path, or authority escalation.

## 7. Selected Project Topology

The Phase 4 conceptual topology uses the Chief Agent as the central user-facing orchestrator and deterministic workflow/routing control around specialist analysis. Specialists return structured evidence and analysis; they do not independently bypass the Chief Agent to issue final conclusions to the user. [PROJECT-DECISION]

```mermaid
flowchart TD
    U[User] --> C1[Chief Agent]
    C1 --> W[Workflow / Routing Control]
    W --> K[Knowledge Agent]
    W --> M[Market Agent]
    W --> S[Strategy Agent]
    W --> G[Greeks Agent]
    W --> V[Volatility Agent]
    W -. optional / specifically invoked .-> R[Research Agent]
    K --> A[Structured Analysis Join]
    M --> A
    S --> A
    G --> A
    V --> A
    R -. optional result .-> A
    A --> RG[Risk Gate / Risk Agent]
    RG --> T[Trade Planner Agent]
    T --> P[Portfolio Review / Portfolio Agent]
    P --> C2[Chief Agent Synthesis]
    C2 --> U
    W -. controlled improvement task .-> L[Learning Agent]
    L -. reviewed proposal only .-> C2
```

The diagram is conceptual and does not prescribe exact call sequencing. Independent analytical specialists may be invoked in parallel when their inputs and outputs are independent. The Learning Agent and Research Agent remain outside the critical trade-decision path unless specifically invoked. [PROJECT-DECISION]

The Chief Agent coordinates but must not bypass risk controls. The Risk Agent produces one of the four outcomes `RISK-PASS`, `RISK-PASS-WITH-WARNINGS`, `RISK-REVIEW-REQUIRED`, or `RISK-VETO`; their scope, precedence, acknowledgement, and override rules are controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md). No agent has live-order execution authority. No agent may silently mutate portfolio, policy, knowledge, or prompt state. Consequential state changes require explicit runtime controls and authorized approval in later phases. Dependencies must remain directed and must not create uncontrolled agent loops. [SRC-INT-001] [SRC-INT-013] [PROJECT-DECISION]

## 8. Agent Categories

| Category ID | Category | Purpose | Permitted authority | Prohibited authority |
|---|---|---|---|---|
| AGF-CAT-001 | Orchestration | Coordinate objectives, delegation, aggregation, and user interaction | Observe, advise, orchestrate, and request clarification | Override validation, approve its own consequential action, or execute |
| AGF-CAT-002 | Knowledge and Retrieval | Retrieve approved knowledge with provenance | Observe and advise | Modify approved knowledge or treat untrusted content as policy |
| AGF-CAT-003 | Analytical Specialist | Produce bounded domain analysis | Observe and advise | Execute, modify policy, or self-expand mandate |
| AGF-CAT-004 | Control and Validation | Validate artefacts against approved rules | Observe, validate, flag, reject, and issue the approved Risk outcomes | Originate and approve the same proposal or execute |
| AGF-CAT-005 | Planning | Convert approved analysis into a structured non-executable plan | Observe, advise, plan, and propose write | Apply the plan or bypass validation |
| AGF-CAT-006 | Portfolio Analysis | Assess portfolio context and constraints | Observe, advise, and validate portfolio compatibility | Alter positions, accounts, or source-of-truth records |
| AGF-CAT-007 | Learning and Improvement | Propose reviewed improvements from evidence | Observe, advise, and propose write | Silently change production knowledge, prompts, policy, or tools |
| AGF-CAT-008 | Research | Conduct bounded, source-grounded investigation | Observe and advise | Publish findings as approved knowledge without review |

No category can execute live trades.

## 9. Planned Agent Registry

| Agent ID | Agent | Category | Primary responsibility | Explicit exclusions | User-facing | Wave 1 authority assignment |
|---|---|---|---|---|---|---|
| AGT-CHIEF-001 | Chief Agent | AGF-CAT-001 | Coordinate the user objective, invoke approved paths, and synthesize validated results. | No risk override, specialist analysis ownership, or execution | Yes, normal interface | AUTH-OBSERVE, AUTH-ADVISE, AUTH-ORCHESTRATE |
| AGT-KNW-001 | Knowledge Agent | AGF-CAT-002 | Retrieve approved internal knowledge with provenance and confidence limits. | No knowledge mutation or market-data ownership | No | AUTH-OBSERVE, AUTH-ADVISE |
| AGT-MKT-001 | Market Agent | AGF-CAT-003 | Produce structured market-context observations from authorized data sources when available. | No strategy ownership, recommendation finalization, or execution | No | AUTH-OBSERVE, AUTH-ADVISE |
| AGT-STR-001 | Strategy Agent | AGF-CAT-003 | Evaluate strategy concepts within approved analytical boundaries. | No risk approval, final plan, or execution | No | AUTH-OBSERVE, AUTH-ADVISE |
| AGT-GRK-001 | Greeks Agent | AGF-CAT-003 | Calculate and explain options sensitivity measures from validated inputs. | No strategy selection or execution | No | AUTH-OBSERVE, AUTH-ADVISE |
| AGT-VOL-001 | Volatility Agent | AGF-CAT-003 | Assess volatility information within declared models, assumptions, and source limits. | No final strategy choice or execution | No | AUTH-OBSERVE, AUTH-ADVISE |
| AGT-RSK-001 | Risk Agent | AGF-CAT-004 | Validate proposals against approved risk and policy constraints. | No originating strategy, plan execution, or policy editing | No | AUTH-OBSERVE, AUTH-VALIDATE |
| AGT-PLN-001 | Trade Planner Agent | AGF-CAT-005 | Convert approved analysis into a structured non-executable plan for review. | No order placement, risk override, or account mutation | No | AUTH-OBSERVE, AUTH-PLAN, AUTH-PROPOSE-WRITE |
| AGT-PRT-001 | Portfolio Agent | AGF-CAT-006 | Assess portfolio context and compatibility without changing positions. | No live portfolio mutation or order execution | No | AUTH-OBSERVE, AUTH-ADVISE, AUTH-VALIDATE |
| AGT-LRN-001 | Learning Agent | AGF-CAT-007 | Propose evidence-based improvements through governed review. | No silent production changes or critical-path authority | No | AUTH-OBSERVE, AUTH-ADVISE, AUTH-PROPOSE-WRITE |
| AGT-RES-001 | Research Agent | AGF-CAT-008 | Conduct bounded research and return source-grounded findings. | No automatic knowledge promotion or final trade conclusion | No | AUTH-OBSERVE, AUTH-ADVISE |

This registry records the Wave 1 assignment controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md) and does not replace future individual-agent specifications.

## 10. Responsibility and Ownership Rules

| Rule ID | Ownership rule | Violation example | Required response |
|---|---|---|---|
| AGF-OWN-001 | Every responsibility must have one primary owner. | Strategy and Chief agents both claim final strategy-analysis ownership. | Stop specification approval and assign one owner. |
| AGF-OWN-002 | Decision ownership must not be duplicated. | Two agents can independently approve the same artefact. | Separate or consolidate the decisions and document precedence. |
| AGF-OWN-003 | Shared responsibility must never be implicit. | “Agents jointly ensure quality” without a named accountable owner. | Name the owner and define contributors and acceptance evidence. |
| AGF-OWN-004 | Every agent must state explicit non-responsibilities. | A market-data agent has no declared boundary against strategy selection. | Add exclusions before approval. |
| AGF-OWN-005 | Specialists must not broaden their own mandate. | A specialist begins invoking unrelated tools after encountering missing data. | Reject the action and escalate to the originating owner. |
| AGF-OWN-006 | Every delegated task must identify its originating owner. | A task appears in a peer queue with no accountable source. | Reject the delegation as invalid and record the failure. |
| AGF-OWN-007 | The delegator retains accountability unless control is formally transferred. | Chief Agent treats a specialist result as removing its synthesis responsibility. | Restore accountability or perform a controlled handoff. |
| AGF-OWN-008 | Out-of-mandate requests must be rejected or escalated. | Greeks Agent attempts portfolio mutation. | Return a typed boundary failure to the owner. |
| AGF-OWN-009 | Common infrastructure must not be owned by a domain agent. | Strategy Agent owns the shared memory service. | Move ownership to the platform architecture. |
| AGF-OWN-010 | Analytical agents must not edit policy or risk rules. | Strategy Agent relaxes a threshold to pass validation. | Block the change, preserve evidence, and escalate for governance review. |

## 11. Authority Model

| Authority ID | Authority | Meaning |
|---|---|---|
| AUTH-OBSERVE | Read and analyse approved information | Access authorized inputs without changing them |
| AUTH-ADVISE | Produce recommendations or findings | Return a non-binding analytical output |
| AUTH-PLAN | Produce a structured non-executable plan | Assemble reviewed inputs into a plan that has not occurred |
| AUTH-VALIDATE | Approve, reject, or flag an artefact against rules | Apply defined validation criteria without performing the proposed action |
| AUTH-ORCHESTRATE | Delegate work and synthesize results | Coordinate bounded components without inheriting or overriding their authority |
| AUTH-PROPOSE-WRITE | Propose a state change without applying it | Create a reviewable intent that requires separate validation and authorization |
| AUTH-EXECUTE | Perform an external side effect | Apply an operation that changes external or persistent state |

Phase 4 agents may receive only the first six classes. `AUTH-EXECUTE` is not granted to any Phase 4 agent. Exact agent-to-authority assignments are controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md). A Risk veto does not authorize trade execution, and Chief orchestration does not override validation or human approval. Tool access never implies authority. [SRC-INT-010] [SRC-INT-013] [PROJECT-DECISION]

## 12. Context Architecture

| Context type | Owner | Allowed readers | Allowed writers | Lifetime | Transfer rule |
|---|---|---|---|---|---|
| User context | Identity/session platform | Chief and explicitly authorized specialists | Authenticated platform operations | Session or policy-defined | Derive identity and tenant scope from trusted credentials; disclose minimum necessary fields |
| Task context | Originating orchestrator | Assigned workflow steps and specialists | Originator; controlled updates by workflow | One task/run | Transfer a filtered task packet with purpose and provenance |
| Agent-local context | Invoked agent boundary | That agent and authorized observability controls | Agent during bounded invocation | Invocation only unless explicitly checkpointed | Return declared outputs, not private scratch content |
| Retrieved context | Retrieval owner/source system | Requesting authorized agent | Retrieval pipeline; agents cannot rewrite source | Request or freshness window | Preserve source, trust, access, and freshness metadata |
| Tool observations | Tool execution layer | Calling agent and accountable orchestrator | Tool executor only | Run record and governed retention | Transfer validated result with tool/version/provenance metadata |
| Workflow state | Workflow engine | Authorized workflow components and operations | Validated workflow operations | Durable run lifetime | Access by declared state fields; checkpoint changes auditably |
| Persistent memory | Memory service and data owner | Authorized agents with a stated purpose | Governed memory write path | Policy-defined | Retrieve minimally; writes require validation and provenance |
| Policy context | Governance/security/risk owner | Components subject to the policy | Authorized governance process only | Versioned until superseded | Supply pinned, trusted policy version; never derive from retrieved instructions |

All components must receive minimum necessary context. Full conversation history must not transfer automatically. Every transfer must use explicit filtering, preserve provenance, be auditable, and keep specialist context isolated where practical. Untrusted retrieved content is data, not instruction, and must not become policy or control context. Secrets must not enter model context unless an explicit, authorized design requires the minimum secret-derived value; credentials must remain outside model context. [SRC-INT-004] [SRC-INT-009] [SRC-INT-011] [SRC-INT-013] [SRC-OAI-002] [SRC-LG-002]

This section defines ownership boundaries, not the final message-envelope schema.

## 13. State and Memory Ownership

- **Workflow state** records execution position, declared transitions, checkpoints, and recorded results. The workflow engine owns it. [SRC-INT-005]
- **Conversation state** records user-visible turns and session continuity. The conversation/session domain owns it. [SRC-INT-007] [SRC-INT-011]
- **Agent-local scratch state** supports one bounded invocation and must not be treated as durable truth or exposed as private model reasoning.
- **Persistent user memory** stores governed user-relevant information with purpose, provenance, access rules, and lifecycle. The memory service owns it. [SRC-INT-011]
- **Portfolio state** is an authoritative domain record; agents may receive approved views but do not own or directly mutate it. [PROJECT-DECISION]
- **Approved knowledge** consists of reviewed, versioned sources; retrieval outputs are projections, not authority to rewrite those sources. [SRC-INT-007] [SRC-INT-011]
- **Audit records** are attributable records of security- and action-relevant events and are append-only from this architecture's perspective. [SRC-INT-007] [SRC-INT-013]

Model output alone cannot mutate persistent state. Mutation requires a validated runtime operation with authorization, policy checks, an explicit side-effect intent, and auditability. Knowledge-base modification requires review and versioning. The Learning Agent cannot silently update production knowledge, prompts, tools, or policy. The Portfolio Agent cannot directly alter live positions. [SRC-INT-005] [SRC-INT-007] [SRC-INT-009] [SRC-INT-010] [SRC-INT-013]

## 14. Tool Boundary Architecture

Tools are capabilities, not authority. Tool availability must be agent-specific and least privilege; runtime authorization must evaluate the caller's identity and action scope even when a tool is visible. Sensitive or consequential tools require the applicable approval gate. [SRC-INT-010] [SRC-INT-013]

Tool inputs and outputs must be schema-validated. Side effects must be explicit, typed, attributable, and separated from analysis. Failures must be typed so orchestration can stop, degrade, or escalate without interpreting prose. Observations must preserve tool identity, version, source provenance, and freshness. Agents must not create or discover unrestricted tools dynamically. Credentials must remain outside prompts, retrieved content, memory, and agent-readable documents. [SRC-INT-006] [SRC-INT-010] [SRC-INT-013]

| Tool class | Example capability | Side-effect level | Approval expectation |
|---|---|---|---|
| Read-only retrieval | Retrieve an approved document or governed observation | None | No action approval; access authorization required |
| Deterministic computation | Calculate a derived measure from validated inputs | None | No action approval; validation required |
| Ephemeral transformation | Convert or normalize an artefact without persistent mutation | Low | Policy-dependent; sandbox and validation required |
| Propose-write | Create a reviewable change request or intent | No applied side effect | Review required before any later write |
| Reversible write | Update governed persistent state with a supported reversal | Consequential | Authorized human approval unless policy explicitly defines a safer gate |
| Irreversible/external action | Cause an external effect that cannot be reliably undone | High | Mandatory authorized human approval; unavailable to Phase 4 agents |

## 15. Dependency Direction Rules

The conceptual direction is Chief Agent → specialists → Risk Agent → Trade Planner → Portfolio validation → Chief synthesis. This is an ownership constraint, not a final sequence definition. [PROJECT-DECISION]

| Source component | Relationship | Permitted target | Architectural constraint |
|---|---|---|---|
| Chief Agent | Calls | Workflow/router and approved specialists | Must retain run accountability and may not bypass required gates |
| Specialists | Supplies data | Chief Agent or declared analysis join | Must return bounded structured evidence, not final execution claims |
| Analytical specialists | Escalates to | Chief Agent through controlled workflow | Must not recursively invoke Chief Agent as a peer or enter a loop |
| Risk Agent | Validates | Analysis or trade proposal | Must not generate the original strategy proposal it validates |
| Risk Agent | Supplies data | Trade Planner and Chief Agent | Rejection/veto must remain distinguishable from advice |
| Trade Planner | Calls | Approved read-only analysis capabilities as permitted | Must consume approved analysis and must not bypass risk validation |
| Portfolio Agent | Validates | Proposed plan against portfolio context | Must not mutate portfolio state |
| Chief Agent | Supplies data | User | Must distinguish analysis, validation, plan, and execution status |
| Any specialist | Must not call | Chief Agent recursively or unrestricted peers | Must return or escalate through the declared owner |
| Analytical agent | Must not call | Authority override or execution path | Must not override Risk Agent validation |
| Learning Agent | Supplies data | Governed improvement-review process | Must not become a hidden production-policy owner |
| Research Agent | Supplies data | Requesting owner or knowledge-review process | Findings require validation before approved-knowledge promotion |

Uncontrolled peer-to-peer loops are prohibited. Circular dependencies must be detected during specification review using the declared call, data, validation, and escalation graph. Later documents may refine routing and sequencing but must preserve acyclic control and the separation of proposal, validation, approval, and execution. [SRC-INT-004] [SRC-INT-005] [PROJECT-DECISION]

## 16. User Interaction Boundary

The Chief Agent is the normal user-facing interface. Specialists normally return results to the Chief Agent or controlling workflow and must not issue independent final conclusions to the user. A specialist may request clarification only through a controlled workflow that preserves the Chief Agent's orchestration context. [SRC-OAI-001] [SRC-LG-003] [PROJECT-DECISION]

User approval must be authenticated, attributable, scoped to the stated action, recorded, and subject to authorization. No specialist may imply that an action occurred when it only analysed, validated, planned, or proposed it. Final outputs must distinguish:

- **Analysis:** a bounded interpretation or finding.
- **Validation:** a rule-based approval, rejection, flag, or veto.
- **Plan:** a structured, non-executable proposal.
- **Execution status:** whether an authorized runtime operation actually occurred; in Phase 4 this must state that no execution capability exists.

## 17. Failure Containment

| Failure class | Containment boundary | Allowed fallback | Escalation owner |
|---|---|---|---|
| Invalid input | Entry contract | Reject with validation details; request corrected input | Originating owner |
| Missing context | Invoked task | Request minimum missing context or return incomplete status | Chief Agent |
| Stale data | Data-dependent analysis | Use no stale substitution; return freshness warning or stop | Data owner / Chief Agent |
| Unavailable tool | Tool invocation | Use an approved equivalent, degrade with disclosure, or stop | Orchestrator |
| Conflicting evidence | Analysis join | Preserve both sources; seek independent validation | Chief Agent |
| Low confidence | Specialist output | Return qualified result or request review; do not inflate certainty | Chief Agent / authorized human |
| Permission denial | Authorization boundary | No privilege expansion; return denial | Security owner |
| Validation rejection | Validation gate | Revise through an approved path or stop | Artefact owner; Risk Agent retains veto |
| Timeout | Invocation/run boundary | Return typed timeout and available partial result | Orchestrator |
| Orchestration failure | Run boundary | Stop delegation, preserve state, and surface qualified failure | Chief Agent / workflow owner |
| Circular delegation | Delegation graph | Terminate the cycle and quarantine the path for review | Architecture owner |
| Budget exhaustion | Run boundary | Stop with a qualified partial result and explicit termination reason | Orchestrator |
| Human approval timeout | Durable approval boundary | Remain unapproved; escalate or terminate | Approval owner |

Failures must not escape their declared containment boundary as silent state mutation, authority escalation, or fabricated success. Retry counts, timing, and exact transitions belong to `AGENT_LIFECYCLE.md` and the runtime phase. [SRC-INT-003] [SRC-INT-005] [SRC-INT-006]

## 18. Human Oversight

Authorized human involvement is required for:

- Approval of consequential actions.
- Resolution of policy conflicts that automated precedence cannot settle.
- Override of automated routing where an approved override path exists.
- Approval of production knowledge, prompt, tool, or policy changes.
- Review of unresolved low-confidence outcomes when continuation matters.
- Emergency termination of an active run.
- Architecture and authority changes.

Human override must be authenticated, scoped, attributable, and recorded. It must not silently erase prior audit history, transform an earlier rejection into an unrecorded approval, or grant standing authority beyond the approved action. Approval must never be inferred from silence or timeout. [SRC-INT-005] [SRC-INT-008] [SRC-INT-013] [SRC-LG-001]

## 19. Framework Neutrality

| External framework term | Neutral project term | Architectural meaning |
|---|---|---|
| OpenAI manager pattern | Central orchestrator with agents as tools | One orchestrator invokes bounded specialists and retains conversation control [SRC-OAI-001] |
| OpenAI handoff | Controlled handoff | Explicit transfer to a specialist with filtered context and declared ownership [SRC-OAI-002] |
| LangChain subagents | Orchestrator-invoked specialists | Specialists operate behind a central controller and normally do not interact directly with users [SRC-LG-003] |
| LangChain router | Router to specialists | A classification step dispatches input to one or more bounded destinations [SRC-LG-002] |
| AutoGen team | Multi-agent collaboration | Multiple agents collaborate toward a goal under explicit participation and termination controls [SRC-AUT-001] |
| AutoGen swarm | Handoff-oriented collaboration | Control transitions among specialists through explicit handoff signals [SRC-AUT-001] |
| CrewAI crew | Multi-agent collaboration | Project-neutral label for a coordinated group of role-bounded agents [PROJECT-DECISION] |
| CrewAI flow | Custom hybrid workflow | Project-neutral label for explicit control flow that may include agentic steps [PROJECT-DECISION] |

External frameworks provide implementation examples; they do not define the repository's permanent architecture. CrewAI terms are normalized here as project vocabulary only because the approved documentation endpoint was unavailable during review; no CrewAI-specific behaviour is adopted. [DEFERRED]

## 20. Architectural Anti-Patterns

| Anti-pattern ID | Anti-pattern | Risk | Prevention |
|---|---|---|---|
| AGF-ANT-001 | Monolithic all-purpose agent | Context overload, broad authority, poor ownership, and weak testing | Split only along justified responsibility and boundary lines |
| AGF-ANT-002 | One agent per noun | Proliferation without architectural value | Apply the creation decision framework |
| AGF-ANT-003 | Duplicated responsibility | Conflicting decisions and unclear accountability | Enforce one primary owner |
| AGF-ANT-004 | Uncontrolled peer-to-peer communication | Loops, context leakage, and lost orchestration | Use declared routes and controlled handoffs |
| AGF-ANT-005 | Unrestricted tool access | Excessive agency and privilege misuse | Agent-specific least-privilege tool sets and runtime authorization |
| AGF-ANT-006 | Full-context broadcasting | Privacy leakage, distraction, injection propagation, and cost | Filter context per recipient and purpose |
| AGF-ANT-007 | Hidden state mutation | Untraceable behaviour and unsafe recovery | Require validated, explicit runtime operations |
| AGF-ANT-008 | Self-approved consequential action | Validation conflict and uncontrolled side effects | Separate proposal, validation, human approval, and execution |
| AGF-ANT-009 | Infinite agent loop | Unbounded cost, latency, and compounding error | Directed dependencies, termination conditions, and budgets |
| AGF-ANT-010 | Agent-generated policy changes | Policy drift and self-expanding authority | Governed, reviewed, versioned policy changes only |
| AGF-ANT-011 | Risk validator generates and approves the same proposal | Loss of independent control | Separate strategy generation from risk validation |
| AGF-ANT-012 | Framework-specific shared contracts | Vendor lock-in and incompatible evolution | Use neutral project contracts and adapters |
| AGF-ANT-013 | Direct specialist-to-user claims without orchestration context | Conflicting conclusions and ambiguous status | Route final conclusions through Chief synthesis |
| AGF-ANT-014 | Multiple agents where a workflow is sufficient | Unnecessary cost, latency, and failure surface | Enforce workflows-first selection |

## 21. Architecture Decision Register

| Decision ID | Decision | Status | Rationale | Source |
|---|---|---|---|---|
| AGF-ADR-001 | Workflows-first architecture | Approved | Deterministic paths are more predictable, testable, and bounded; autonomy is justified only for unknown steps. | [SRC-INT-002] [SRC-INT-004] [SRC-ANT-001] |
| AGF-ADR-002 | Central Chief Agent orchestration | Provisional | A single normal user interface provides accountability and consistent synthesis while specialists remain bounded. | [SRC-OAI-001] [SRC-LG-003] [PROJECT-DECISION] |
| AGF-ADR-003 | Specialist-agent boundaries | Provisional | Focused responsibilities, context, tools, and validation reduce monolithic-agent risk. | [SRC-INT-004] [SRC-LG-002] [PROJECT-DECISION] |
| AGF-ADR-004 | Structured contracts | Approved | Validated inputs and outputs support composition, testing, and error handling. | [SRC-INT-006] [SRC-INT-007] [SRC-INT-010] |
| AGF-ADR-005 | Framework-neutral architecture | Approved | Project contracts must survive model, vendor, and runtime changes. | [SRC-INT-002] [SRC-INT-010] |
| AGF-ADR-006 | Least-privilege tools | Approved | Models propose; deterministic infrastructure validates, authorizes, and executes under caller authority. | [SRC-INT-002] [SRC-INT-010] [SRC-INT-013] |
| AGF-ADR-007 | No live execution authority in Phase 4 | Approved | This wave defines architecture only, and consequential execution belongs to later governed phases. | [SRC-INT-001] [PROJECT-DECISION] |
| AGF-ADR-008 | Risk validation separated from strategy generation | Provisional | Independent validation prevents an analytical component from approving its own proposal. | [PROJECT-DECISION] |
| AGF-ADR-009 | Controlled context transfer | Approved | Minimum necessary, provenance-preserving transfer contains leakage, injection, and context overload. | [SRC-INT-004] [SRC-INT-011] [SRC-INT-013] [SRC-OAI-002] |
| AGF-ADR-010 | Human approval for consequential actions | Approved | Authorized human control bounds irreversible and outward-facing risk. | [SRC-INT-002] [SRC-INT-005] [SRC-INT-013] [SRC-LG-001] |

## 22. Relationship to Other Wave 1 Documents

| Document | Architectural responsibility delegated to it |
|---|---|
| [README.md](README.md) | Controls Wave 1 purpose, scope, principles, roadmap, source hierarchy, deliverables, and completion criteria |
| [AGENT_STANDARDS.md](AGENT_STANDARDS.md) | Converts this architecture into mandatory cross-agent design and quality standards |
| [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md) | Defines the approved reusable structure for individual-agent specifications |
| [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Defines exact states, transitions, retry limits, timeouts, termination, and recovery behaviour |
| [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Defines message, handoff, error, provenance, and correlation contracts |
| [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | Controls final authority assignment, routing precedence, conflict rules, escalation precedence, and Risk Agent veto scope |

Successor documents must implement these boundaries without redefining topology or duplicating one another's ownership.

## 23. Source Register

Access date for all sources: **2026-07-22**.

Source IDs in this register are document-local unless explicitly registered as framework-global. This register is authoritative for their meaning in this document; an identically spelled ID in another document need not identify the same source.

| Source ID | Organization | Source | Sections used | Target architecture concepts |
|---|---|---|---|---|
| SRC-INT-001 | Internal | [Wave 1 README](README.md) | Purpose; scope; workflows versus agents; principles; planned families | Controlling scope, principles, registry, framework neutrality |
| SRC-INT-002 | Internal | [AI_ARCHITECTURE.md](../ai_architecture/AI_ARCHITECTURE.md) | Principles; layered architecture; decisions; cross-cutting concerns | Workflows-first, model neutrality, least privilege, grounding, human control |
| SRC-INT-003 | Internal | [SYSTEM_DESIGN.md](../ai_architecture/SYSTEM_DESIGN.md) | Reliability; failure modes; data and deployment design | Failure containment, durability, system boundaries |
| SRC-INT-004 | Internal | [Phase 3 AGENT_ARCHITECTURE.md](../ai_architecture/AGENT_ARCHITECTURE.md) | Workflows versus agents; patterns; loop; multi-agent; context; guardrails | Agent definition, selection, patterns, bounded loop, context isolation |
| SRC-INT-005 | Internal | [WORKFLOW_ENGINE.md](../ai_architecture/WORKFLOW_ENGINE.md) | Execution model; run lifecycle; approval waits; failures; versioning | Workflow state, durability, approval, recovery boundaries |
| SRC-INT-006 | Internal | [EXECUTION_PIPELINE.md](../ai_architecture/EXECUTION_PIPELINE.md) | Paths; stages; budgets; records; error propagation | Validation, observability, typed failure, graceful termination |
| SRC-INT-007 | Internal | [DATA_MODEL.md](../ai_architecture/DATA_MODEL.md) | Conventions; execution entities; validation; sensitive data | Immutable records, schema contracts, state ownership |
| SRC-INT-008 | Internal | [API_ARCHITECTURE.md](../ai_architecture/API_ARCHITECTURE.md) | Principles; interaction styles; error contract; versioning | User boundary, typed external status, contract compatibility |
| SRC-INT-009 | Internal | [PROMPT_ARCHITECTURE.md](../ai_architecture/PROMPT_ARCHITECTURE.md) | Assembly; structure; output contracts; versioning; trust separation | Prompt ownership, structured outputs, untrusted-content boundary |
| SRC-INT-010 | Internal | [TOOL_ARCHITECTURE.md](../ai_architecture/TOOL_ARCHITECTURE.md) | Tool anatomy; taxonomy; execution; results; registry | Tools versus authority, validation, side effects, least privilege |
| SRC-INT-011 | Internal | [MEMORY_ARCHITECTURE.md](../ai_architecture/MEMORY_ARCHITECTURE.md) | Taxonomy; read/write paths; lifecycle; privacy and safety | Memory ownership, provenance, context separation |
| SRC-INT-012 | Internal | [LOGGING.md](../ai_architecture/LOGGING.md) | Telemetry model; trace schema; content policy | Observable execution without private reasoning, correlation |
| SRC-INT-013 | Internal | [SECURITY.md](../ai_architecture/SECURITY.md) | Identity and authorization; injection defense; sandbox; audit | Caller-derived authority, approval authorization, secrets, audit |
| SRC-OAI-001 | OpenAI | [OpenAI Agents SDK: Agents](https://openai.github.io/openai-agents-python/agents/) | Agent configuration; outputs; multi-agent patterns; guardrails | Manager/agents-as-tools, structured outputs, central user interaction |
| SRC-OAI-002 | OpenAI | [OpenAI Agents SDK: Handoffs](https://openai.github.io/openai-agents-python/handoffs/) | Handoff inputs; filters; customization | Explicit delegation and filtered context transfer |
| SRC-LG-001 | LangChain | [LangGraph: Workflows and Agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents) | Workflows; agents; parallelization; orchestrator-worker; evaluator-optimizer | Deterministic/agentic distinction and composable patterns |
| SRC-LG-002 | LangChain | [LangChain: Multi-Agent Patterns](https://docs.langchain.com/oss/python/langchain/multi-agent/index) | Why multi-agent; patterns; choosing a pattern | Context engineering, routers, skills, handoffs, custom workflows |
| SRC-LG-003 | LangChain | [LangChain: Subagents](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents) | Characteristics; when to use; context control | Centralized routing, no normal direct user interaction, parallel specialists |
| SRC-AUT-001 | Microsoft | [AutoGen: Teams](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/teams.html) | Team types; when to use; state; termination and cancellation | Team complexity, handoff-oriented swarm, state, explicit termination |
| SRC-ANT-001 | Anthropic | [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | Workflows versus agents; when to use; patterns; principles | Simplicity, workflows-first, modular patterns, testing, human oversight |

`SRC-CRW-001` is listed under unavailable sources because its approved endpoint could not be reviewed.

## 24. Source Gaps and Open Decisions

### 24.1 Missing internal sources

None. All thirteen required internal files were found and read.

### 24.2 Unavailable external sources

| Source ID | Organization | Source | Result |
|---|---|---|---|
| SRC-CRW-001 | CrewAI | [CrewAI Documentation](https://docs.crewai.com/) | Official endpoint returned an internal retrieval error; no CrewAI-specific claim is treated as sourced |

### 24.3 Resolved framework ownership and open architecture decisions

| Decision | Owner document | Status |
|---|---|---|
| Final agent-to-authority assignment | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | Defined |
| Exact Risk Agent outcomes, veto scope, and override rules | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | Defined |
| Communication, handoff, provenance, acknowledgement, and error contracts | [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Defined |
| Lifecycle states, legal transitions, retries, and timeouts | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Defined |
| Routing and conflict precedence | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | Defined |
| Per-workflow parallel eligibility, join selection, and operational budgets | Individual-agent/workflow specifications and Phase 5 runtime architecture | DEFERRED |
| Framework and runtime implementation selection | Phase 5 runtime architecture | DEFERRED |

Resolved Wave 1 concepts must be referenced rather than redefined inside an individual-agent specification. The remaining decisions are operational or agent/workflow-specific.

## 25. Architecture Acceptance Criteria

| Complete | Criterion | Validation evidence |
|---|---|---|
| ☒ | Architecture is framework-neutral | No mandatory vendor or framework dependency |
| ☒ | Workflows-first principle is present | Selection framework and AGF-ADR-001 |
| ☒ | All 11 planned agents are registered | Registry count equals 11 |
| ☒ | Every agent has one primary responsibility | Registry and ownership review |
| ☒ | No live execution authority exists | `AUTH-EXECUTE` unassigned |
| ☒ | Chief Agent cannot override risk controls | Topology, authority, and dependency review |
| ☒ | Risk Agent is separated from proposal generation | Registry, dependencies, and AGF-ADR-008 |
| ☒ | Context ownership is defined | Context table reviewed |
| ☒ | State ownership is defined | State and memory section reviewed |
| ☒ | Tool boundaries are defined | Tool-class and authority review |
| ☒ | Human approval boundaries are defined | Oversight and user-boundary review |
| ☒ | Dependency direction is acyclic | Specification dependency-graph review |
| ☒ | Anti-patterns are documented | Anti-pattern register complete |
| ☒ | All major decisions are source-mapped | Architecture Decision Register traceability review |
| ☒ | All unresolved operational/per-agent topics have owners | Open-decision owner review |
| ☒ | No runtime implementation is included | Content review |
| ☒ | Relative links are valid | Automated or manual link check |
| ☒ | Metadata and version history are complete | Header and version-table review |

## 26. Version History

| Version | Date | Status | Changes |
|---|---|---|---|
| v0.1.0 | 2026-07-22 | Draft | Initial Wave 1 Agent Architecture; corrected 2026-07-24 for optional Research topology, finalized authority/Risk references, audit wording, and successor ownership |
| v1.0.0 | Pending | Planned | Approved Agent Architecture baseline |
