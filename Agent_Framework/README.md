# AI Agent Framework

> **Document ID:** AGF-README-001  
> **Phase:** Phase 4 — AI Agent Architecture and Specifications  
> **Wave:** Wave 1 — Agent Framework  
> **Version:** v0.1.0  
> **Status:** Draft  
> **Framework Scope:** Domain-agnostic  
> **Maintainer:** AI Agent Architecture  
> **Repository Path:** agents/Agent_Framework/README.md  
> **Last Updated:** 2026-07-24  
> **Review Cycle:** Quarterly or after a major architecture change

## 1. Purpose

The Agent Framework defines the shared contracts that must exist before specialist agents are specified. It translates the system-level decisions made during Phase 3 into consistent agent responsibilities, boundaries, interfaces, lifecycle rules, communication patterns, authority controls, and validation expectations. Future agent specifications must conform to this framework rather than establish incompatible local conventions. [SRC-INT-001] [SRC-INT-003]

The framework prevents duplicated responsibilities, inconsistent schemas, conflicting authority, uncontrolled tool access, incompatible agent outputs, undocumented handoffs, framework lock-in, and monolithic prompts. A specialist-agent model keeps mandates, context, tools, validation, and ownership focused; orchestration can then compose those components through explicit, observable contracts. [SRC-INT-001] [SRC-INT-003] [SRC-INT-007] [SRC-INT-008]

Wave 1 is a specification and governance activity. It does not implement agents or define detailed trading behaviour.

## 2. Position in the Project Roadmap

| Phase | Status |
|---|---|
| Knowledge Acquisition | Complete |
| Knowledge Engineering | Complete |
| AI Architecture | Complete |
| AI Agent Architecture and Specifications | In progress |
| AI Runtime Infrastructure | Pending |
| AI Agent Implementation | Pending |
| Trading Copilot Integration | Pending |
| Automation and Live Integration | Future |

This README belongs to Phase 4, Wave 1 — Agent Framework. It is the entry point for the common rules that must be approved before individual-agent specifications begin. All seven Wave 1 documents are content-complete as Drafts. Cross-document consistency correction and freeze-readiness review are in progress; the set is not yet frozen or approved as v1.0.0.

## 3. Framework Scope

### 3.1 In Scope

- Common agent definitions.
- Agent responsibilities and boundaries.
- Agent lifecycle conventions.
- Communication conventions.
- Authority and priority rules.
- Reusable specification templates.
- Validation and escalation expectations.
- Framework-wide safety principles.
- Source and traceability requirements.

### 3.2 Out of Scope

- Python implementation.
- Runtime infrastructure.
- Vendor-specific integration.
- Broker Application Programming Interface (API) integration.
- Live-market execution.
- Order placement.
- Trading recommendations.
- Strategy logic.
- Agent-specific prompts.
- Deployment configuration.

## 4. Workflows Versus Agents

A **workflow** is a predefined sequence where control flow is determined by explicit rules, states, conditions, or transitions. An **agent** is a bounded autonomous component that determines how to complete an assigned objective while respecting its mandate, permissions, tools, validation rules, and escalation boundaries. This distinction concerns control-flow ownership; both forms remain constrained by deterministic infrastructure, policy, budgets, and audit requirements. [SRC-INT-001] [SRC-INT-003] [SRC-ANT-001]

| Dimension | Workflow | Agent |
|---|---|---|
| Control flow | Predefined by rules, states, conditions, and transitions | Dynamically selected within a bounded mandate |
| Predictability | High; paths and transitions are enumerated | Lower; paths vary with context and observations |
| Autonomy | Minimal or none | Bounded discretion over method and tool selection |
| Suitable use cases | Repeatable, well-defined, decomposable tasks | Open-ended tasks whose necessary steps cannot be known in advance |
| Observability | Direct path and state-transition tracing | Requires traces of decisions, tool use, state, budgets, and termination |
| Risk | Lower and easier to bound | Higher because errors may compound across decisions |
| Testing | Transition, branch, contract, and deterministic replay tests | Scenario, contract, guardrail, tool-use, budget, and adversarial tests |
| Fallback behaviour | Follow an explicit error transition or stop state | Degrade to a workflow, return a qualified partial result, or escalate |

Workflows must be preferred when deterministic execution is sufficient. Agents should be introduced only where dynamic decisions are necessary and their added cost, latency, and failure surface are justified. Deterministic controls must surround non-deterministic model behaviour. [SRC-INT-001] [SRC-INT-003] [SRC-ANT-001]

The project plans specialist agents instead of one monolithic prompt because distinct responsibilities need focused context, least-privilege tool sets, independent validation, clear ownership, and composable outputs. A monolithic prompt would combine unrelated authority and concerns, enlarge context, obscure failure ownership, and make versioning and testing harder. Specialist agents must still be introduced only when a workflow or simpler component is insufficient. [SRC-INT-003] [SRC-INT-007] [SRC-INT-008] [SRC-ANT-001]

## 5. Core Framework Principles

The **Basis** column distinguishes external guidance, internal architecture decisions, and project governance decisions. External guidance informs the framework but does not override approved internal architecture.

| Principle ID | Principle | Requirement | Basis and traceability |
|---|---|---|---|
| AGF-PRN-001 | Simplicity before autonomy | The design must use the simplest sufficient pattern and add agent autonomy only for necessary dynamic decisions. | External guidance and internal architecture decision [SRC-ANT-001] [SRC-INT-001] [SRC-INT-003] |
| AGF-PRN-002 | One clear responsibility per agent | Every agent must have one primary mandate, named non-responsibilities, and an accountable owner. | Project governance decision [PROJECT-DECISION] |
| AGF-PRN-003 | Structured inputs and outputs | Agent boundaries must use validated, documented contracts rather than implicit prose conventions. | Internal architecture decision [SRC-INT-006] [SRC-INT-007] [SRC-INT-008] |
| AGF-PRN-004 | Least-privilege tool access | Each agent must receive only the tools and caller-derived permissions required for its mandate. | Internal architecture decision [SRC-INT-001] [SRC-INT-008] [SRC-INT-010] |
| AGF-PRN-005 | Explicit authority boundaries | Every specification must state allowed decisions, prohibited actions, approval gates, and escalation limits. | Internal architecture and project governance decision [SRC-INT-003] [SRC-INT-010] [PROJECT-DECISION] |
| AGF-PRN-006 | Human control over consequential actions | Irreversible, externally visible, or otherwise consequential actions must require an authorized human approval gate. | Internal architecture decision; supported by external guidance [SRC-INT-001] [SRC-INT-004] [SRC-INT-010] [SRC-LG-001] |
| AGF-PRN-007 | Source-grounded outputs | Factual outputs must prefer approved knowledge sources, retrieval, and tool observations over unsupported model recall and must preserve provenance. | Internal architecture decision [SRC-INT-001] [SRC-INT-005] [SRC-INT-007] |
| AGF-PRN-008 | Observable execution | Runs must expose correlation, state transitions, tool outcomes, versions, resource use, and termination reasons without relying on hidden reasoning. | Internal architecture decision; supported by external guidance [SRC-INT-001] [SRC-INT-005] [SRC-INT-011] [SRC-LG-001] |
| AGF-PRN-009 | Explicit failure and escalation behaviour | Every agent must define typed failures, retry eligibility, bounded fallback, partial-result handling, and human escalation. | Internal architecture decision [SRC-INT-002] [SRC-INT-003] [SRC-INT-004] [SRC-INT-005] |
| AGF-PRN-010 | Framework neutrality | Contracts must depend on project abstractions, not a mandatory model provider, orchestration framework, or vendor wire format. | Internal architecture and project governance decision [SRC-INT-001] [SRC-INT-008] [PROJECT-DECISION] |
| AGF-PRN-011 | Testability | Each mandate, contract, permission, transition, guardrail, and fallback must have verifiable acceptance criteria. | Internal architecture decision; supported by external guidance [SRC-INT-001] [SRC-INT-003] [SRC-INT-007] [SRC-ANT-001] |
| AGF-PRN-012 | Versioned contracts | Prompt, tool, message, state, and output contracts must be versioned and changed through compatible evolution rules. | Internal architecture decision [SRC-INT-004] [SRC-INT-006] [SRC-INT-007] [SRC-INT-008] |
| AGF-PRN-013 | Separation of stable knowledge and dynamic data | Stable, approved knowledge must remain distinct from session state, memory, retrieved content, and live observations. | Internal architecture decision [SRC-INT-006] [SRC-INT-007] [SRC-INT-009] |
| AGF-PRN-014 | No hidden state mutation | State changes and side-effect intents must be explicit, validated, attributable, and recorded; model output alone must not mutate state. | Internal architecture decision [SRC-INT-004] [SRC-INT-006] [SRC-INT-010] |
| AGF-PRN-015 | Risk controls override analytical preferences | Safety, authorization, risk vetoes, budgets, and approval rules must take precedence over analytical confidence or preferred outcomes. | Project governance decision grounded in internal controls [SRC-INT-001] [SRC-INT-003] [SRC-INT-010] [PROJECT-DECISION] |

## 6. Wave 1 Deliverables

The seven framework documents form one contract set: this README provides orientation; architecture defines topology and boundaries; standards state mandatory design rules; templates make those rules repeatable; lifecycle defines states and transitions; communication defines envelopes and handoffs; and priority resolves routing, authority, vetoes, and conflicts.

| File | Purpose | Status |
|---|---|---|
| [README.md](README.md) | Framework entry point and navigation | Draft — content complete; consistency/freeze corrections pending |
| [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | Agent topology, boundaries and organisation | Draft — content complete; consistency/freeze corrections pending |
| [AGENT_STANDARDS.md](AGENT_STANDARDS.md) | Mandatory shared design standards | Draft — content complete; consistency/freeze corrections pending |
| [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md) | Reusable agent specification template | Draft — content complete; consistency/freeze corrections pending |
| [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Agent states and transitions | Draft — content complete; consistency/freeze corrections pending |
| [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Message, handoff and error conventions | Draft — content complete; consistency/freeze corrections pending |
| [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | Authority, routing and conflict precedence | Draft — content complete; consistency/freeze corrections pending |

## 7. Folder Structure

```text
agents/
└── Agent_Framework/
    ├── README.md
    ├── AGENT_ARCHITECTURE.md
    ├── AGENT_STANDARDS.md
    ├── AGENT_TEMPLATES.md
    ├── AGENT_LIFECYCLE.md
    ├── AGENT_COMMUNICATION.md
    ├── AGENT_PRIORITY.md
    └── sources/
        ├── SOURCE_REGISTER.md
        ├── Internal/
        ├── OpenAI/
        ├── Anthropic/
        ├── LangGraph/
        ├── AutoGen/
        └── MCP/
```

`Agent_Framework` contains shared specifications. The planned `sources` area contains summarized evidence and traceability records; its listing here does not assert that it already exists. Individual agent folders will be added outside `Agent_Framework`. Runtime and implementation code belong to later phases.

## 8. Relationship to Phase 3 Architecture

Phase 3 defines system-level architecture. Wave 1 converts those decisions into enforceable agent-level contracts without reproducing the detailed source documents.

| Phase 3 architecture document | Wave 1 use |
|---|---|
| [AI_ARCHITECTURE.md](../ai_architecture/AI_ARCHITECTURE.md) | Parent principles, layers, model neutrality, workflows-first posture, grounding, least privilege, and human control |
| [SYSTEM_DESIGN.md](../ai_architecture/SYSTEM_DESIGN.md) | Reliability, scalability, failure containment, availability, and non-functional constraints |
| [AGENT_ARCHITECTURE.md](../ai_architecture/AGENT_ARCHITECTURE.md) | Existing system-level workflow/agent distinction, composition patterns, loop boundaries, context, and guardrails |
| [WORKFLOW_ENGINE.md](../ai_architecture/WORKFLOW_ENGINE.md) | Durable state, run lifecycle, checkpoint/resume, approval waits, retries, compensation, and versioning |
| [EXECUTION_PIPELINE.md](../ai_architecture/EXECUTION_PIPELINE.md) | Sync/async boundaries, validation stages, budgets, run records, and typed error propagation |
| [DATA_MODEL.md](../ai_architecture/DATA_MODEL.md) | Entity ownership, identifiers, immutable records, validation, schema evolution, and interchange contracts |
| [PROMPT_ARCHITECTURE.md](../ai_architecture/PROMPT_ARCHITECTURE.md) | Deterministic prompt assembly, prompt ownership, trust separation, testing, and version governance |
| [TOOL_ARCHITECTURE.md](../ai_architecture/TOOL_ARCHITECTURE.md) | Provider-neutral tool contracts, side-effect classes, authorization, validation, agent-specific subsets, and lifecycle |
| [MEMORY_ARCHITECTURE.md](../ai_architecture/MEMORY_ARCHITECTURE.md) | Memory taxonomy, state boundaries, read/write rules, provenance, lifecycle, and safety constraints |
| [LOGGING.md](../ai_architecture/LOGGING.md) | Trace, metric, and log conventions; correlation; content policy; and observable execution |
| [SECURITY.md](../ai_architecture/SECURITY.md) | Caller-derived authority, trust boundaries, prompt-injection containment, approval authorization, audit, and sandbox controls |

## 9. Planned Agent Families

The following is a navigation preview, not a specification. Authority levels are anticipated categories that must be confirmed in `AGENT_PRIORITY.md`; none grants live-execution or order-placement authority.

| Planned name | One-sentence responsibility | Anticipated authority level | Wave 1 dependency |
|---|---|---|---|
| Chief Agent | Coordinates objectives, routes work, and synthesizes specialist outputs without bypassing specialist or risk controls. | `AUTH-OBSERVE`, `AUTH-ADVISE`, `AUTH-ORCHESTRATE`; no Risk-veto override | Topology, communication, lifecycle, and priority contracts |
| Knowledge Agent | Retrieves and presents approved internal knowledge with provenance and confidence limits. | `AUTH-OBSERVE`, `AUTH-ADVISE` | Source, input/output, and validation standards |
| Market Agent | Produces structured market-context observations from authorized data sources when those integrations exist. | `AUTH-OBSERVE`, `AUTH-ADVISE` | Tool, freshness, provenance, and communication contracts |
| Strategy Agent | Evaluates strategy concepts within approved analytical boundaries without issuing orders. | `AUTH-OBSERVE`, `AUTH-ADVISE` | Responsibility, evidence, and escalation boundaries |
| Greeks Agent | Calculates and explains options sensitivity measures from validated inputs. | `AUTH-OBSERVE`, `AUTH-ADVISE` | Schema, validation, and error contracts |
| Volatility Agent | Assesses volatility data and models within declared assumptions and source limits. | `AUTH-OBSERVE`, `AUTH-ADVISE` | Schema, provenance, and uncertainty standards |
| Risk Agent | Evaluates policy and risk constraints and exercises the approved Risk outcome model. | `AUTH-OBSERVE`, `AUTH-VALIDATE` | Priority, authority, escalation, and communication contracts |
| Trade Planner Agent | Converts approved analytical inputs into a non-executable structured plan for review. | `AUTH-OBSERVE`, `AUTH-PLAN`, `AUTH-PROPOSE-WRITE` | Handoff, authority, validation, and Risk contracts |
| Portfolio Agent | Assesses portfolio context and constraints without mutating positions or accounts. | `AUTH-OBSERVE`, `AUTH-ADVISE`, `AUTH-VALIDATE` | Data, memory, permission, and output contracts |
| Learning Agent | Proposes evidence-based improvements for review without silently changing production knowledge, prompts, or policy. | `AUTH-OBSERVE`, `AUTH-ADVISE`, `AUTH-PROPOSE-WRITE` | Lifecycle, versioning, source, and governance contracts |
| Research Agent | Conducts bounded research and returns source-grounded findings for downstream review. | `AUTH-OBSERVE`, `AUTH-ADVISE` | Tool, source, provenance, and handoff contracts |

## 10. Development Sequence

1. Complete — collect and verify Wave 1 sources.
2. Complete — draft README.md.
3. Complete — draft AGENT_ARCHITECTURE.md.
4. Complete — draft AGENT_STANDARDS.md.
5. Complete — draft AGENT_TEMPLATES.md.
6. Complete — draft AGENT_LIFECYCLE.md.
7. Complete — draft AGENT_COMMUNICATION.md.
8. Complete — draft AGENT_PRIORITY.md.
9. In progress — perform cross-document consistency and freeze-readiness review.
10. Pending — independently review, validate, and freeze Agent Framework v1.0.0.
11. Pending — begin individual-agent specifications.

Wave 1 content is complete as a v0.1.0 Draft set but is not frozen. No individual-agent design should begin until the shared contracts pass independent review, repository validation, and freeze approval.

## 11. Source Hierarchy

Source precedence is split because governance authority and factual truth answer different questions. The final detailed conflict rules are controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md).

### 11.1 Normative and control precedence

1. Applicable law and regulatory obligations.
2. Authorized organizational policy.
3. Approved security and mandatory risk controls.
4. Approved Agent Architecture.
5. Approved Agent Standards.
6. Approved successor Wave 1 specifications.
7. Individual-agent specification.
8. Agent prompt and runtime configuration.
9. Model-generated output.

### 11.2 Epistemic and factual precedence

1. Authoritative current primary data appropriate to the fact.
2. Approved validated derived data.
3. Approved internal knowledge for definitions, methodology, and stable rules.
4. Other approved external evidence.
5. Model inference or explicitly declared assumption.

Policy governs what may be done; it does not redefine observed factual truth. Current authoritative market data must not be overridden by stale static internal knowledge. Static internal knowledge remains authoritative for approved methodology, terminology, governance, and interpretation. Recency alone does not override mandatory policy. Facts, inferences, assumptions, and governance decisions remain distinct, and conflicts remain visible and attributable.

## 12. Source Register

Internal source IDs below identify the inspected Phase 3 documents. External sources record the official page title, organization, URL, and access date and are used only for general framework principles.

**Framework source-ID convention:** Source IDs are document-local unless a source is explicitly registered as a framework-global source. The Source Register within each document is authoritative for the meaning of that document's local source IDs. Therefore, `SRC-INT-001` in one framework document does not necessarily identify the same source as `SRC-INT-001` in another.

| Source ID | Organization | Source | Type | Applied to |
|---|---|---|---|---|
| SRC-INT-001 | Internal | [AI_ARCHITECTURE.md](../ai_architecture/AI_ARCHITECTURE.md) | Approved architecture | Entire framework |
| SRC-INT-002 | Internal | [SYSTEM_DESIGN.md](../ai_architecture/SYSTEM_DESIGN.md) | Approved architecture | Scope, reliability, and system relationship |
| SRC-INT-003 | Internal | [AGENT_ARCHITECTURE.md](../ai_architecture/AGENT_ARCHITECTURE.md) | Approved architecture | Agent model, orchestration, context, and guardrails |
| SRC-INT-004 | Internal | [WORKFLOW_ENGINE.md](../ai_architecture/WORKFLOW_ENGINE.md) | Approved architecture | Durable lifecycle, state, retries, approval waits, and versioning |
| SRC-INT-005 | Internal | [EXECUTION_PIPELINE.md](../ai_architecture/EXECUTION_PIPELINE.md) | Approved architecture | Validation, budgets, run records, and error propagation |
| SRC-INT-006 | Internal | [DATA_MODEL.md](../ai_architecture/DATA_MODEL.md) | Approved architecture | Entities, immutable state records, schemas, and contracts |
| SRC-INT-007 | Internal | [PROMPT_ARCHITECTURE.md](../ai_architecture/PROMPT_ARCHITECTURE.md) | Approved architecture | Prompt separation, assembly, trust, testing, and versioning |
| SRC-INT-008 | Internal | [TOOL_ARCHITECTURE.md](../ai_architecture/TOOL_ARCHITECTURE.md) | Approved architecture | Tool contracts, permissions, validation, and lifecycle |
| SRC-INT-009 | Internal | [MEMORY_ARCHITECTURE.md](../ai_architecture/MEMORY_ARCHITECTURE.md) | Approved architecture | Memory boundaries, provenance, lifecycle, and safety |
| SRC-INT-010 | Internal | [SECURITY.md](../ai_architecture/SECURITY.md) | Approved architecture | Authority, least privilege, approvals, trust, and audit |
| SRC-INT-011 | Internal | [LOGGING.md](../ai_architecture/LOGGING.md) | Approved architecture | Observability, correlation, and telemetry contracts |
| SRC-LG-001 | LangChain | [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) | Official documentation; accessed 2026-07-22 | Stateful orchestration, durable execution, observability, and human oversight |
| SRC-ANT-001 | Anthropic | [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | Official engineering article; accessed 2026-07-22 | Workflows, agents, simplicity, transparency, modular patterns, and testing |

LangGraph is an evidence source, not a mandatory implementation framework. References to its capabilities do not select it as the runtime. [SRC-INT-001] [SRC-LG-001]

## 13. Navigation Guide

Developers and AI coding agents must use the folder in this order:

1. Start with `README.md` for scope, principles, source hierarchy, and readiness criteria.
2. Review `AGENT_ARCHITECTURE.md` for topology, responsibility boundaries, and organisation.
3. Apply `AGENT_STANDARDS.md` to every agent.
4. Copy the approved specification structure from `AGENT_TEMPLATES.md`; do not create a local alternative.
5. Follow `AGENT_LIFECYCLE.md` and `AGENT_COMMUNICATION.md` for states, transitions, messages, handoffs, and errors.
6. Apply `AGENT_PRIORITY.md` for routing, authority, risk vetoes, and conflict precedence.
7. Validate the proposed agent against all seven framework files and record exceptions for review.

All seven Wave 1 files now exist as content-complete Drafts. Their subjects are owned by the linked documents; Draft status is not permission for an individual specification to redefine a shared convention.

## 14. Wave 1 Completion Criteria

| Complete | Minimum condition | Evidence required |
|---|---|---|
| ☒ | 7/7 framework documents content-complete as Drafts | Files at all planned paths |
| ☒ | All major principles source-mapped | Source IDs or explicit project-decision labels |
| ☒ | No unresolved terminology conflicts | Consistency review record |
| ☒ | No duplicated responsibility definitions | Responsibility matrix review |
| ☒ | Shared inputs and outputs identified | Draft Standards, Templates, Lifecycle, and Communication contract tables |
| ☒ | Lifecycle states standardized | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) Draft |
| ☒ | Communication envelopes standardized | [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) Draft |
| ☒ | Authority hierarchy defined | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) Draft |
| ☒ | Risk outcomes and veto scope explicitly defined | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) Draft |
| ☒ | Live execution prohibited | Scope and authority validation |
| ☒ | Framework neutrality confirmed | Vendor/framework dependency review |
| ☒ | Cross-links validated | Link validation result |
| ☒ | Version history completed | Version entries in all seven documents |

## 15. Known Constraints

- External framework terminology may change.
- Framework-specific implementation choices are deferred.
- Final schemas will be implemented during the runtime phase.
- Live data and broker integration are outside Wave 1.
- Individual agent requirements may reveal future framework changes.
- Changes after v1.0 must follow version governance.

## 16. Source Gaps and Open Decisions

### Missing internal files

None identified. All eleven required or conditional Phase 3 sources were available and inspected.

### Resolved Wave 1 ownership

- Lifecycle states, legal transitions, retries, waits, cancellation, terminality, and recovery are defined by [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md).
- Message types, the common envelope, handoffs, acknowledgements, errors, correlation, and causation are defined by [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md).
- Final authority assignments, Risk outcomes and veto scope, human-override limits, routing precedence, priority classes, and conflict precedence are controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md).

### Remaining open decisions

- Per-agent lifecycle-profile, communication-contract, authority-reference, and operational calibration decisions belong to future individual-agent specifications.
- Runtime serialization, queue/transport, scheduler, persistence, deployment-adapter, production-limit, and enforcement choices remain Phase 5 decisions.
- Per-action production approval-expiry values and operational escalation chains remain subject to Lifecycle profiles and Phase 5 validation.
- Cross-provider fallback policy, production-scale vector-store choice, and selected Model Context Protocol version remain deferred Phase 3/Phase 5 decisions; Wave 1 does not assume outcomes.

### Unavailable source sections

None identified.

### Assumptions requiring confirmation

- Section 9 summarizes authority assignments controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md); it does not independently grant authority.
- Specialist-agent folder names, detailed mandates, and per-agent contract selections will be decided after Wave 1 freeze approval.
- Runtime mechanisms and production numerical values require Phase 5 validation.

## 17. Version History

| Version | Date | Status | Changes |
|---|---|---|---|
| v0.1.0 | 2026-07-22 | Draft | Initial Wave 1 README; corrected 2026-07-24 for content-complete Draft status, split source precedence, source-ID convention, and successor ownership |
| v1.0.0 | Pending | Planned | Approved Agent Framework overview |
