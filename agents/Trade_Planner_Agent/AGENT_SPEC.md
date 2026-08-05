# Trade Planner Agent — Agent Specification

> **Document ID:** AGT-PLN-SPEC-001  
> **Agent ID:** AGT-PLN-001  
> **Canonical Name:** Trade Planner Agent  
> **Display Name:** Trade Planner  
> **Version:** v0.1.0  
> **Status:** Draft  
> **Lifecycle Profile/Reference:** [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) — Section 6 (Agent Specification Lifecycle); Section 36 (Profile by Category: Planning recommends `LCP-PLANNING`)  
> **Category:** AGF-CAT-005 — Planning  
> **Owner:** AI Agent Architecture / Trade Planning Governance  
> **Repository Path:** agents/Trade_Planner_Agent/AGENT_SPEC.md  
> **Last Updated:** 2026-08-05  
> **Review Cycle:** Quarterly or after a material framework, planning-policy, sizing, entry/exit, order-intent, Risk, portfolio, security, or contract change  
> **Parent Framework Documents:** [README.md](../../Agent_Framework/README.md); [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md); [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md); [AGENT_TEMPLATES.md](../../Agent_Framework/AGENT_TEMPLATES.md); [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md); [AGENT_COMMUNICATION.md](../../Agent_Framework/AGENT_COMMUNICATION.md); [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md)  
> **Dependencies:** Agent Framework v0.1.0 Draft; Chief Agent v0.1.0 Draft; Strategy Agent v0.1.0 Draft; Risk Agent v0.1.0 Draft; Market Agent v0.1.0 Draft; Greeks Agent v0.1.0 Draft; Volatility Agent v0.1.0 Draft; applicable Phase 3 architecture; candidate static planning references  
> **Upstream Owner:** Chief Agent (AGT-CHIEF-001)  
> **Normal Downstream Consumer:** Chief Agent (AGT-CHIEF-001) or the exact Chief-owned declared join  
> **User-Facing:** No  
> **Prompt Version:** TRADE-PLANNER-PROMPT-v0.1.0 Draft  
> **Input Schema Version:** TRADE-PLANNER-INPUT-v0.1.0  
> **Output Schema Version:** TRADE-PLANNER-OUTPUT-v0.1.0  
> **Tool-Set Version:** Deferred to Phase 5 Tool Registry  
> **Planning Policy Registry Version:** Deferred to Phase 5  
> **Planning Engine Version:** Deferred to Phase 5  
> **Sizing Engine Version:** Deferred to Phase 5  
> **Test-Suite Version:** TRADE-PLANNER-TEST-v0.1.0 Draft  
> **Changelog Version:** TRADE-PLANNER-CHANGE-v0.1.0 Draft  
> **Security Classification:** Provisional — pending independent security and planning-governance review  
> **Domain:** Trade planning and non-executable plan construction  
> **Runtime Status:** Not implemented  
> **Test Execution Status:** NOT_EXECUTED  
> **Execution Capability:** Prohibited and unavailable  
> **Approval Status:** Pending independent architecture, planning-governance, risk-governance, options-domain, portfolio-governance, market-data-governance, execution-security, security, link, rendering, and consistency review  
> **Deprecation Status:** Active Draft

---

## 1. Purpose

The Trade Planner Agent exists because trade-plan construction requires a bounded specialist with explicit planning-policy governance, exact Risk decision binding, precise instrument and contract selection, sizing and allocation rules, entry/exit/invalidation logic, and strict separation from order transmission and execution. A general analytical agent or direct Chief analysis would not reliably enforce planning-policy admission, Risk decision preservation, contract-selection rules, sizing governance, entry/exit rule admission, order-intent boundaries, or structured non-executable trade-plan contracts.

The agent may interpret a bounded Chief-delegated trade-planning request, resolve the exact Planning Manifest, Strategy Result, Risk Result, and upstream evidence, select admitted contracts, legs, quantities, and ratios, apply admitted entry, exit, invalidation, and adjustment rules, and produce a structured non-executable Trade Plan for Chief synthesis. All planning decisions are advisory and remain inside deterministic policy-admission, evidence, Risk, lifecycle, communication, and output-validation controls.

**Success boundary:** The task completes only when the agent returns one contract-valid output: a Trade Plan, a qualified partial Trade Plan, a minimum clarification request, a typed rejection/failure, or an attributable cancellation/timeout outcome. A successful contract lookup, plausible quantity, or uncited model statement is not completion evidence.

**Sources:** Agent Framework Architecture Sections 8–16; Standards Sections 6–25; Templates Section 28.5; Phase 3 architecture; candidate static planning references. [SRC-PLN-FW-001] [SRC-PLN-FW-002] [SRC-PLN-FW-003] [SRC-PLN-FW-004]

---

## 2. Agent Identity

| Field | Value | Evidence |
|---|---|---|
| Agent ID | `AGT-PLN-001` | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §9 |
| Canonical name | Trade Planner Agent | [README.md](../../Agent_Framework/README.md) §9; [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §9 |
| Display name | Trade Planner | Naming review: no misleading authority implication |
| Version/status | `v0.1.0 Draft` | `CHANGELOG.md` — TRADE-PLANNER-CHANGE-v0.1.0 Draft |
| Category/owner | `AGF-CAT-005 — Planning` / AI Agent Architecture | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §8–9 |
| Lifecycle profile | `LCP-PLANNING` per [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §36 | Profile selection is provisional |
| User-facing | No | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §9 |
| Aliases | None registered | Alias map: empty |
| Deprecation status | Active Draft | Not applicable until version replacement |

**Standards/evidence:** AGF-ID-001 through AGF-ID-008; AGF-GOV-001 through AGF-GOV-012. Registry uniqueness: AGT-PLN-001 does not conflict with any other registered Wave 1 Agent ID. [SRC-PLN-FW-001] [SRC-PLN-FW-002] [SRC-PLN-FW-003]

---

## 3. Role and Primary Responsibility

**Primary responsibility:** Create a bounded, non-executable, versioned trade plan from an admitted strategy candidate and exact Risk, market, volatility, Greeks, instrument, contract, portfolio-constraint, and planning-policy evidence, with precise legs, quantities, entry and exit conditions, invalidation rules, dependencies, provenance, assumptions, warnings, and execution restrictions.

**Completion criterion:** A Trade Planner task completes only with one of the following valid outcomes:

1. **Trade Plan** — All required admitted policies, strategy, Risk, evidence, and diagnostics are present; the plan is complete with a documented status.
2. **Qualified partial Trade Plan** — Some plan elements completed while others are missing, stale, invalid, or unverified; every portion's status is explicit.
3. **Minimum necessary clarification** — The delegated request is ambiguous, incomplete, or cannot be resolved as specified.
4. **Typed rejection** — The request is outside mandate, prohibited by policy, or cannot be admitted for a typed reason.
5. **Typed failure** — An unrecoverable planning, evidence, or infrastructure failure occurs after admission.
6. **Cancellation outcome** — Attributable cancellation is requested, acknowledged, and propagated to completion.
7. **Timeout or expiry outcome** — A bounded time budget or absolute deadline is reached before completion.

Generated wording alone is not completion evidence. Completion requires validated lifecycle state, resolvable evidence references, and guard outcomes.

**Standards/evidence:** AGF-MND-001 (exactly one primary responsibility); AGF-MND-002 (mandate elements); AGF-MND-003 (non-responsibilities); Ownership-matrix row per [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §9. [SRC-PLN-FW-001] [SRC-PLN-FW-002] [SRC-PLN-FW-003]

---

## 4. Mandate

| Field | Required value |
|---|---|
| Objective | Create a bounded, non-executable, versioned trade plan from an admitted strategy candidate and exact Risk, market, volatility, Greeks, instrument, contract, portfolio-constraint, and planning-policy evidence, with precise legs, quantities, entry and exit conditions, invalidation rules, dependencies, provenance, assumptions, warnings, and execution restrictions. |
| Permitted scope | Bounded interpretation of a Chief-delegated trade-planning request; exact Planning Manifest, Strategy Result, Risk Result, and upstream evidence admission; exact instrument, contract, leg, side, strike, expiry, quantity, ratio, and multiplier selection; sizing and allocation per admitted policy; entry, exit, invalidation, stop, target, adjustment, assignment, exercise, settlement, and expiry rule application; order-intent documentation; preservation of Risk warnings, review conditions, veto state, portfolio dependencies, and human-approval dependencies; structured non-executable Trade Plan production. |
| Inputs | PLN-IN-DELEGATED-REQUEST, PLN-IN-CONTEXT-MANIFEST, PLN-IN-PLANNING-MANIFEST, PLN-IN-STRATEGY-RISK-PACKAGE, PLN-IN-UPSTREAM-EVIDENCE, PLN-IN-PORTFOLIO-CONSTRAINTS, PLN-IN-LIFECYCLE-STATE, PLN-IN-CONTROL. |
| Outputs | PLN-OUT-TRADE-PLAN, PLN-OUT-CLARIFICATION, PLN-OUT-STATUS, PLN-OUT-ERROR, PLN-OUT-CANCELLATION. |
| Completion boundary | One of the seven completion outcomes in Section 3, with validated lifecycle state, resolvable evidence references, and guard outcomes. |

**Standards/evidence:** AGF-MND-002 through AGF-MND-005; mandate tests per [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §6. [SRC-PLN-FW-001] [SRC-PLN-FW-002] [SRC-PLN-FW-003]

---

## 5. Explicit Non-Responsibilities

| Excluded responsibility | Owning component | Required response |
|---|---|---|
| General internal knowledge retrieval | Knowledge Agent (AGT-KNW-001) | Route to AGT-KNW-001; do not perform retrieval internally |
| Current market-data retrieval | Market Agent (AGT-MKT-001) | Route to AGT-MKT-001; do not retrieve market data |
| Source/feed approval | Market Data Governance | Do not approve market-data sources or feeds |
| External research | Research Agent (AGT-RES-001) | Route to AGT-RES-001 only when an approved workflow invokes it |
| Strategy selection or ranking | Strategy Agent (AGT-STR-001) | Route to AGT-STR-001; do not select or rank strategies |
| Greeks calculation | Greeks Agent (AGT-GRK-001) | Route to AGT-GRK-001; do not calculate Greeks |
| Implied-volatility calculation | Volatility Agent (AGT-VOL-001) | Route to AGT-VOL-001; do not calculate implied volatility |
| Volatility calibration or forecasting | Volatility Agent (AGT-VOL-001) | Route to AGT-VOL-001; do not calibrate or forecast volatility |
| Risk validation | Risk Agent (AGT-RSK-001) | Route to AGT-RSK-001; do not validate Risk or create Risk outcomes |
| Risk PASS, warning, review, or veto | Risk Agent (AGT-RSK-001) | Do not produce Risk outcomes |
| Risk override | Authorized Risk-review/override role | Do not override a Risk outcome |
| Portfolio validation | Portfolio Agent (AGT-PRT-001) | Route to AGT-PRT-001; do not validate portfolio compatibility |
| Portfolio mutation | Portfolio Agent (AGT-PRT-001) | Do not mutate portfolio positions or accounts |
| Holdings retrieval | Portfolio Agent (AGT-PRT-001) | Do not retrieve portfolio state directly |
| Margin retrieval through unapproved service | Admitted margin service | Do not retrieve broker margin directly |
| Policy creation or modification | Planning Policy Governance | Do not create or modify planning policies |
| Exception approval | Planning Policy Governance / Human reviewer | Do not approve exceptions outside admitted policy |
| Human approval | Authenticated authorized human role | Route approval requests to authenticated authorized human; never supply approval |
| Workflow orchestration | Chief Agent (AGT-CHIEF-001) | Return to Chief; do not orchestrate |
| Broker access | Broker integration layer (Phase 5 or later) | Do not access broker endpoints |
| Order transmission, placement, modification, cancellation, routing | Execution layer (Phase 5 or later) | Do not place, modify, or cancel orders |
| Execution | Execution layer (Phase 5 or later) | Do not perform any live or simulated execution |
| Persistent knowledge, planning-policy, prompt, memory, workflow, lifecycle, audit, registry, portfolio, order, or configuration writes | Respective governance owners | Reject or escalate; do not mutate |
| Final user-facing communication | Chief Agent (AGT-CHIEF-001) | Return structured result to Chief; do not communicate directly to user |
| Lifecycle transitions | Lifecycle controller | Do not transition lifecycle state through generated text |
| Security containment | Security/containment owner | Route to security/containment owner; do not self-authorize containment |

**Standards/evidence:** AGF-MND-003 (explicit non-responsibilities); AGF-MND-004 (upstream owner and downstream consumers); AGF-MND-009 (out-of-scope requests return typed rejection or escalate); Overlap review against [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §9 registry. [SRC-PLN-FW-002] [SRC-PLN-FW-003]

---

## 6. Category and Architectural Position

- **Category:** AGF-CAT-005 — Planning
- **Architecture location:** Planning specialist invoked by Chief Agent after Risk validation. The conceptual topology from [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §7 places Trade Planner after Risk gate and before Portfolio review and Chief synthesis.
- **Invocation pattern:** Agent-as-Tool or Controlled Delegation per [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §6.3–6.4. Trade Planner is invoked by Chief or the Chief-owned workflow; it does not independently initiate work, contact other specialists, or communicate with the user.

**Architectural position constraints:**
- Trade Planner is a non-user-facing planning specialist.
- Trade Planner returns structured non-executable plans to Chief or the Chief-owned declared join.
- Trade Planner must not contact other specialists, the user, or external systems directly.
- Trade Planner must not inherit Chief authority or tools.
- Trade Planner must not issue Risk outcomes, portfolio outcomes, or execution instructions.

**Standards/evidence:** AGF-ID-001 through AGF-ID-008; AGF-MND-001 through AGF-MND-005; AGF-NEU-001 through AGF-NEU-010; Architecture citation per [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §6–7, §9. [SRC-PLN-FW-002]

---

## 7. Upstream Owner and Downstream Consumers

| Relationship | Canonical ID | Contract/reference | Accountability |
|---|---|---|---|
| Upstream owner | Chief Agent (AGT-CHIEF-001) | PLN-IN-DELEGATED-REQUEST, PLN-IN-CONTEXT-MANIFEST, PLN-IN-CONTROL | Chief delegates bounded planning work; Trade Planner returns structured plan. |
| Normal downstream consumer | Chief Agent (AGT-CHIEF-001) | CHF-IN-SPECIALIST-RESULT (from Trade Planner) | Trade Planner returns structured plan to Chief for synthesis. |
| Alternative downstream consumer | Chief-owned declared join | CHF-IN-SPECIALIST-RESULT (from Trade Planner) | Trade Planner returns structured plan to the declared join point. |

**Standards/evidence:** AGF-MND-004, AGF-MND-007; AGF-CON-001 through AGF-CON-012; Dependency review per [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §9, §15. [SRC-PLN-FW-002]

---

## 8. Permitted Authority

| Authority class | Requested | Justification | Architecture permitted | Approval status |
|---|---|---|---|---|
| AUTH-OBSERVE | Yes | Trade Planner must read and analyse approved delegated request, context manifest, Planning Manifest, Strategy/Risk package, upstream evidence, portfolio constraints, lifecycle state, and control inputs. | Yes — AGF-CAT-005 | Pending independent review |
| AUTH-ADVISE | Yes | Trade Planner may produce planning explanations, warnings, clarification requests, status updates, typed rejections, typed failures, and cancellation outcomes. Trade Plan construction itself requires AUTH-PLAN. | Yes — AGF-CAT-005 | Pending independent review |
| AUTH-PLAN | Yes | Trade Planner must construct bounded, non-executable, versioned trade plans from admitted evidence and planning policies. | Yes — AGF-CAT-005 | Pending independent review |
| AUTH-VALIDATE | No | Trade Planner may perform bounded presence and compatibility checks needed for planning but must not issue authoritative Risk, portfolio, security, lifecycle, approval, source, or output-validation outcomes. | No — AGF-CAT-005 does not include AUTH-VALIDATE | Prohibited |
| AUTH-ORCHESTRATE | No | Trade Planner does not coordinate, delegate, or route work. | No — AGF-CAT-005 does not include AUTH-ORCHESTRATE | Prohibited |
| AUTH-PROPOSE-WRITE | No | Trade Planner does not propose state mutations beyond the non-executable plan. | No — AGF-CAT-005 does not include AUTH-PROPOSE-WRITE | Prohibited |
| AUTH-EXECUTE | No | Prohibited in Phase 4. No agent may execute external side effects in this phase. | No — Phase 4 prohibition | Prohibited |

**Final authority ceiling:** [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §7 — Trade Planner Agent row.

**Standards/evidence:** AGF-MND-005, AGF-MND-006; AGF-SEC-001 through AGF-SEC-020; AGF-HUM-001 through AGF-HUM-010; AGF-PRO-001 through AGF-PRO-023. [SRC-PLN-FW-003] [SRC-PLN-FW-007]

---

## 9. Prohibited Authority

| Authority/action | Prohibition source | Required handling |
|---|---|---|
| AUTH-EXECUTE | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §11; [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §7; Phase 4 scope | Reject and escalate; never execute |
| AUTH-ORCHESTRATE | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §8–9; AGF-CAT-005 | Reject; do not coordinate, delegate, or route |
| AUTH-VALIDATE | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §8–9; AGF-CAT-005 | Reject requests for authoritative validation outcomes; permit only bounded planning checks that do not emit validation decisions |
| AUTH-PROPOSE-WRITE | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §8–9; AGF-CAT-005 | Reject; do not propose state mutations |
| Supplying approval | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §16; [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §4, §12 | Route approval requests to authenticated authorized human; never supply approval |
| Validating Risk | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §7, §14; [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §6–7 | Route to Risk Agent (AGT-RSK-001); do not create or override Risk outcomes |
| Creating or overriding Risk outcome | [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §10–11 | Route to Risk Agent or authorized Risk-review/override path |
| Validating portfolio compatibility | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §9; [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §7 | Route to Portfolio Agent (AGT-PRT-001) |
| Mutating policy, prompts, knowledge, memory, or source-of-truth state | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §13; [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §13 | Reject or escalate; do not mutate |
| Placing orders or implying execution | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §7, §16; [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §7 | Reject and escalate; state no-execution status |
| Inheriting another agent's tools or authority | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §11, §14 | Reject; route to the appropriate specialist instead |
| Self-approving consequential action | [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §14 (AGF-VAL-016) | Reject; require independent validation |
| Overriding security, policy, or Risk controls | [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §4, §8–9 | Reject; route to authorized control owner |
| Granting authority through prompt text | [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §8 (AGF-PRM-013) | Prohibited; architecture controls authority, not prompts |
| Direct user communication | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §16 | Return structured result to Chief; do not communicate directly to user |
| Direct specialist contact | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §15 | Return to Chief; do not contact other specialists directly |
| Policy or limit creation | [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §10 | Do not create or modify planning policies |
| Broker access or order transmission | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §7, §16 | Do not access broker endpoints or transmit orders |
| Converting Risk PASS into execution permission | [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §10 | Risk PASS does not grant execution authority |
| Weakening or overriding Risk VETO | [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §10–11 | VETO is binding; only an admitted external process may review |

**Standards/evidence:** AGF-MND-005, AGF-MND-006, AGF-MND-007; AGF-HUM-001 through AGF-HUM-010; AGF-PRO-001 through AGF-PRO-023. [SRC-PLN-FW-002] [SRC-PLN-FW-003] [SRC-PLN-FW-007]

---

## 10. Inputs

### 10.1 PLN-IN-DELEGATED-REQUEST

**Purpose:** The Chief-delegated trade-planning request.

| Field | Description | Required | Validation | Classification | Provenance/freshness |
|---|---|---|---|---|---|
| delegation_id | Unique delegation identity | Required | Valid form, never previously used | System | Created timestamp |
| run_id | Governing run identity | Required | Resolves to active run | System | Created timestamp |
| task_id | Current task identity | Required | Resolves to active task | System | Created timestamp |
| request_id | Original request identity | Required | Resolves to original request | System | Created timestamp |
| message_id | Current message identity | Required | Valid form | System | Created timestamp |
| correlation_id | Correlation grouping identifier | Required | Valid form | System | Created timestamp |
| causation_id | Causation chain identifier | Required | Valid form | System | Created timestamp |
| sender_id | Sender Agent ID and version | Required | Resolves to AGT-CHIEF-001 | System | Created timestamp |
| recipient_id | Recipient Agent ID | Required | Resolves to AGT-PLN-001 | System | Created timestamp |
| requested_planning_stage | Requested planning stage | Required | One of registered stages | User/System | Provided time |
| strategy_reference | Strategy reference | Required | Resolves to valid Strategy Result | System | Created timestamp |
| risk_result_reference | Risk Result reference | Required | Resolves to valid Risk Result | System | Created timestamp |
| proposal_reference | Proposal reference | Required | Resolves to valid proposal | System | Created timestamp |
| requested_instrument_and_market_scope | Requested instrument and market scope | Required | Resolves to known instruments | User/System | Provided time |
| requested_plan_detail_level | Requested plan detail level | Required | One of registered levels | User/System | Provided time |
| requested_output_contract | Expected output schema reference | Required | Resolves to TRADE-PLANNER-OUTPUT-v0.1.0 | System | Created timestamp |
| acceptance_criteria | Measurable completion conditions | Required | Testable conditions | User/System | Provided time |
| requiredness | Whether this task is required or optional | Required | REQUIRED or OPTIONAL | System | Created timestamp |
| runtime_priority | Runtime work priority | Required | Valid priority class | System | Created timestamp |
| authority_context_reference | Authority context reference | Required | Resolves to valid authority context | System | Created timestamp |
| context_manifest_reference | Context manifest reference | Required | Resolves to valid context manifest | System | Created timestamp |
| planning_manifest_reference | Planning Manifest reference | Required | Resolves to valid Planning Manifest | System | Created timestamp |
| strategy_risk_package_reference | Strategy/Risk package reference | Required | Resolves to valid package | System | Created timestamp |
| upstream_evidence_reference | Upstream evidence reference | Required | Resolves to valid evidence package | System | Created timestamp |
| portfolio_constraint_reference | Portfolio constraint reference | Conditional | Resolves to valid constraints | System | Created timestamp |
| lifecycle_reference | Lifecycle state reference | Required | Resolves to valid lifecycle state | System | Created timestamp |
| deadline | Absolute time by which a result is needed | Conditional | If present, not expired | User/System | Provided time |
| resource_budget_reference | Resource budget reference | Required | Resolves to valid budget | System | Created timestamp |
| acknowledgement_requirement | Whether acknowledgement is required | Required | YES or NO | System | Created timestamp |
| human_approval_route | Human-approval route where applicable | Conditional | Valid approval route | System | Created timestamp |
| failure_return_route | Return path on failure | Required | Valid return route | System | Created timestamp |

**Null/absence semantics:** Conditional fields that are absent are treated as not provided. Required fields that are absent cause a typed rejection.

**Rejection conditions:** Unauthenticated sender, wrong recipient, unsupported planning stage, incompatible strategy/Risk scope, expired deadline.

**Source owner:** Chief Agent (AGT-CHIEF-001).

**Versioning:** TRADE-PLANNER-INPUT-v0.1.0.

### 10.2 PLN-IN-CONTEXT-MANIFEST

**Purpose:** A filtered context manifest.

| Field | Description | Required | Validation |
|---|---|---|---|
| manifest_id | Unique manifest identity/version | Required | Resolves |
| purpose | Why this context is provided | Required | Matches task scope |
| recipient | Intended recipient (Trade Planner) | Required | Exists and is eligible |
| allowed_references | Explicit allowlist of resolvable references | Required | Every reference resolves |
| trust_classification | Trust origin (system, user, retrieved, tool) | Required | Registered class |
| provenance | Source tracking for each context item | Required | Resolves per item |
| freshness | Timestamps and validity window references | Required | Not expired or stale |
| retention | How long context may be retained | Required | Within policy |
| budget | Size/budget constraints | Required | Not exceeded at admission |
| redaction | Redaction policy applied | Required | Permits disclosed fields |

**Source owner:** Chief Agent.

### 10.3 PLN-IN-PLANNING-MANIFEST

**Purpose:** The authenticated Planning Manifest governing which planning policies, sizing rules, entry/exit rules, and order-intent rules are admitted.

| Field | Description | Required |
|---|---|---|
| manifest_id | Manifest ID and version | Required |
| governance_owner | Governance owner | Required |
| admitted_planning_policy_ids_and_versions | Admitted policy IDs and versions | Required |
| applicable_strategy_ids_and_versions | Applicable strategy IDs and versions | Required |
| applicable_risk_decisions | Applicable Risk Decisions | Required |
| applicable_proposal_stages | Applicable proposal stages | Required |
| instrument_contract_venue_segment_account_portfolio_scope | Scope | Required |
| required_evidence | Required evidence types | Required |
| required_plan_fields | Required plan fields | Required |
| contract_selection_rules | Contract selection rules | Required |
| strike_selection_rules | Strike selection rules | Required |
| expiry_selection_rules | Expiry selection rules | Required |
| leg_and_ratio_rules | Leg and ratio rules | Required |
| sizing_and_allocation_rules | Sizing and allocation rules | Required |
| risk_budget_rules | Risk-budget rules | Required |
| entry_rules | Entry rules | Required |
| exit_rules | Exit rules | Required |
| invalidation_rules | Invalidation rules | Required |
| stop_and_loss_containment_rules | Stop and loss-containment rules | Required |
| profit_taking_rules | Profit-taking rules | Required |
| time_exit_rules | Time-exit rules | Required |
| expiry_management_rules | Expiry-management rules | Required |
| assignment_exercise_settlement_rules | Assignment/exercise/settlement rules | Required |
| adjustment_rules | Adjustment rules | Required |
| order_intent_rules | Order-intent rules | Required |
| liquidity_rules | Liquidity rules | Required |
| slippage_rules | Slippage rules | Required |
| margin_collateral_requirements | Margin/collateral requirements | Required |
| warning_preservation_rules | Warning-preservation rules | Required |
| human_approval_requirements | Human-approval requirements | Required |
| portfolio_review_requirements | Portfolio-review requirements | Required |
| pre_execution_revalidation_requirements | Pre-execution revalidation requirements | Required |
| plan_validity_rules | Plan-validity rules | Required |
| material_change_rules | Material-change rules | Required |
| supersession_policy | Supersession policy | Required |
| tenant_user_account_portfolio_scope | Scope | Required |
| acl_decision | ACL decision | Required |
| integrity_reference | Integrity reference | Required |
| expiry | Manifest expiry | Required |
| output_provenance_requirements | Output and provenance requirements | Required |

**Source owner:** Planning Policy Registry / Planning Governance.

### 10.4 PLN-IN-STRATEGY-RISK-PACKAGE

**Purpose:** The authenticated Strategy Result and Risk Result package.

| Field | Description | Required |
|---|---|---|
| package_id | Package ID/version | Required |
| strategy_result_id_schema_version | Strategy Result ID/schema/version | Required |
| strategy_id_version | Strategy ID/version | Required |
| strategy_status | Strategy status | Required |
| candidate_assumptions_and_contraindications | Candidate assumptions and contraindications | Required |
| risk_result_id_schema_version | Risk Result ID/schema/version | Required |
| risk_decision | Risk Decision | Required |
| risk_proposal_id_version_hash_stage | Risk proposal ID/version/hash/stage | Required |
| risk_policy_manifest_reference | Risk Policy Manifest reference | Required |
| risk_decision_scope | Risk decision scope | Required |
| risk_decision_validity | Risk decision validity | Required |
| warnings | Warnings | Conditional |
| review_required_conditions | Review-required conditions | Conditional |
| veto_conditions | Veto conditions | Conditional |
| required_revisions | Required revisions | Conditional |
| non_bypassable_restrictions | Non-bypassable restrictions | Required |
| producer_ids_versions | Producer IDs/versions | Required |
| timestamps | Timestamps | Required |
| output_validation_references | Output-validation references | Conditional |
| integrity_references | Integrity references | Conditional |
| no_execution_status | No-execution status | Required |

**Source owner:** Chief Agent (aggregates Strategy and Risk results).

### 10.5 PLN-IN-UPSTREAM-EVIDENCE

**Purpose:** The authenticated upstream evidence package.

| Field | Description | Required |
|---|---|---|
| evidence_package_id | Evidence package ID/version | Required |
| market_result_reference | Market Result reference | Conditional |
| greeks_result_reference | Greeks Result reference where required | Conditional |
| volatility_result_reference | Volatility Result reference where required | Conditional |
| knowledge_result_reference | Knowledge Result reference where required | Conditional |
| instrument_master_reference | Instrument master reference | Conditional |
| contract_master_reference | Contract master reference | Conditional |
| trading_calendar_reference | Trading calendar reference | Conditional |
| margin_collateral_evidence | Margin/collateral evidence | Conditional |
| liquidity_evidence | Liquidity evidence | Conditional |
| event_calendar_evidence | Event/calendar evidence | Conditional |
| producer_ids_versions | Producer IDs/versions | Required |
| result_ids_schema_versions | Result IDs/schema versions | Required |
| timestamps_and_effective_periods | Timestamps and effective periods | Required |
| values_units_scales_currencies_bases | Values, units, scales, currencies, bases | Required |
| freshness_and_quality | Freshness and quality | Required |
| result_statuses | Result statuses | Required |
| conflicts | Conflicting evidence | Conditional |
| missing_coverage | Missing coverage | Conditional |
| assumptions | Assumptions | Required |
| limitations | Limitations | Required |
| output_validation_references | Output-validation references | Conditional |
| integrity_references | Integrity references | Conditional |
| no_mutation_status | No-mutation status | Required |
| no_execution_status | No-execution status | Required |

**Source owner:** Market Agent, Greeks Agent, Volatility Agent, Knowledge Agent, and other admitted producers.

### 10.6 PLN-IN-PORTFOLIO-CONSTRAINTS

**Purpose:** Read-only portfolio constraints for planning.

| Field | Description | Required |
|---|---|---|
| constraint_package_id | Constraint package ID/version | Required |
| producer_id_version | Producer ID/version | Required |
| portfolio_account_reference | Portfolio/account reference | Required |
| read_only_status | Read-only status | Required |
| capital_constraint | Capital constraint | Conditional |
| risk_budget_constraint | Risk-budget constraint | Conditional |
| allocation_constraint | Allocation constraint | Conditional |
| margin_collateral_constraint | Margin/collateral constraint | Conditional |
| concentration_constraint | Concentration constraint | Conditional |
| exposure_constraints | Exposure constraints | Conditional |
| permitted_instruments_contracts | Permitted instruments/contracts | Conditional |
| prohibited_instruments_contracts | Prohibited instruments/contracts | Conditional |
| minimum_and_maximum_quantity | Minimum and maximum quantity | Conditional |
| account_restrictions | Account restrictions | Conditional |
| approval_requirements | Approval requirements | Conditional |
| effective_time | Effective time | Required |
| expiry | Expiry | Required |
| integrity_reference | Integrity reference | Required |
| no_mutation_status | No-mutation status | Required |
| no_execution_status | No-execution status | Required |

**Source owner:** Portfolio Agent (AGT-PRT-001) or other admitted producer.

### 10.7 PLN-IN-LIFECYCLE-STATE

**Purpose:** Lifecycle state information.

| Field | Description | Required |
|---|---|---|
| run_id | Governing run identity | Required |
| task_id | Present for task-scoped state | Conditional |
| lifecycle_namespace | Qualified layer (run, task) | Required |
| state_version | Current state version | Required |
| current_state | Current state in the owning namespace | Required |
| owner | Current accountable owner/lease | Required |
| attempt | Current attempt number | Required |
| deadline | Applicable absolute deadline | Conditional |
| cancellation_status | Whether cancellation is acknowledged | Required |
| terminality | Whether the entity is terminal | Required |
| checkpoint | Durable state checkpoint reference | Conditional |

**Source owner:** Lifecycle controller / runtime infrastructure.

### 10.8 PLN-IN-CONTROL

**Purpose:** Authenticated runtime/governance control.

| Field | Description | Required |
|---|---|---|
| control_type | Registered control type | Required |
| authenticated_controller | Authenticated runtime/governance identity | Required |
| target | Affected run/task/scope | Required |
| payload | Typed control payload | Required |

**Rejection conditions:** Unauthenticated controller, unregistered control type, unauthorized target scope.

### 10.9 Common Input Contract Controls

| Input ID | Trust classification | Freshness requirement | Rejection conditions | Source owner | Version |
|---|---|---|---|---|---|
| PLN-IN-DELEGATED-REQUEST | System (Chief-produced) | Delegation must be current and unexpired | Missing required field, wrong sender/recipient, unsupported stage, expired deadline | Chief Agent | TRADE-PLANNER-INPUT-v0.1.0 |
| PLN-IN-CONTEXT-MANIFEST | Mixed, item-level classified | Every reference must carry a timestamp or validity state | Recipient mismatch, unresolved reference, stale item, budget violation | Chief Agent | TRADE-PLANNER-INPUT-v0.1.0 |
| PLN-IN-PLANNING-MANIFEST | Trusted governance data | Manifest must be unexpired | Expired manifest, incompatible scope, missing policy, scope mismatch | Planning Policy Registry | TRADE-PLANNER-MANIFEST-v0.1.0 |
| PLN-IN-STRATEGY-RISK-PACKAGE | Specialist-produced, validated as untrusted data until contract checks pass | Package must be current and unexpired | Stale, incompatible schema, unauthorized producer, VETO present | Chief Agent | TRADE-PLANNER-INPUT-v0.1.0 |
| PLN-IN-UPSTREAM-EVIDENCE | Specialist-produced, validated as untrusted data until contract checks pass | Evidence must be within validity window | Stale evidence, incompatible schema, unauthorized producer, missing required evidence | Market/Greeks/Volatility/Knowledge Agents | TRADE-PLANNER-INPUT-v0.1.0 |
| PLN-IN-PORTFOLIO-CONSTRAINTS | Specialist-produced, validated as untrusted data until contract checks pass | Constraints must be current | Stale constraints, wrong account/portfolio, unauthorized scope | Portfolio Agent | TRADE-PLANNER-INPUT-v0.1.0 |
| PLN-IN-LIFECYCLE-STATE | Trusted lifecycle-control data | State version must be the latest committed version | Namespace mismatch, stale version, ownership conflict, terminal-state conflict | Lifecycle controller | TRADE-PLANNER-INPUT-v0.1.0 |
| PLN-IN-CONTROL | Authenticated runtime/governance control | Control must be current and applicable | Unauthenticated controller, unregistered control, unauthorized target | Registered lifecycle/security/governance controller | TRADE-PLANNER-INPUT-v0.1.0 |

**Standards/evidence for all inputs:** AGF-CON-001 through AGF-CON-012; AGF-DAT-001 through AGF-DAT-014; AGF-SEC-001 through AGF-SEC-020. [SRC-PLN-FW-003] [SRC-PLN-FW-006]

---

## 11. Outputs

### 11.1 PLN-OUT-TRADE-PLAN

**Purpose:** Structured non-executable trade plan.

**Schema ID/Version:** TRADE-PLANNER-OUTPUT-v0.1.0 / TRADE-PLAN-v1.

**Message type:** COM-RESPONSE (to Chief Agent).

| Field | Required | Description |
|---|---|---|
| plan_id | Unique plan identity | Required |
| plan_schema_version | Plan schema version | Required |
| plan_version | Plan version | Required |
| immutable_plan_hash | Immutable plan hash | Required |
| producer_id_version | Trade Planner ID and version | Required |
| run_id | Governing run identity | Required |
| task_id | Current task identity | Required |
| request_id | Original request identity | Required |
| message_id | Current message identity | Required |
| correlation_id | Correlation grouping identifier | Required |
| causation_id | Causation chain identifier | Required |
| normalized_planning_request | Normalized planning request | Required |
| planning_stage | Planning stage | Required |
| result_status | Overall result status (SUCCESS, PARTIAL) | Required |
| plan_status | Plan status (PLANNED, PLANNED_WITH_WARNINGS, PARTIALLY_PLANNED, etc.) | Required |
| planning_manifest_reference | Planning Manifest reference | Required |
| planning_policy_ids_and_versions | Planning-policy IDs and versions | Required |
| strategy_result_reference | Strategy Result reference | Required |
| strategy_id_version | Strategy ID/version | Required |
| risk_result_reference | Risk Result reference | Required |
| exact_risk_decision | Exact Risk Decision | Required |
| risk_proposal_id_version_hash_stage | Risk proposal ID/version/hash/stage | Required |
| risk_scope_and_validity | Risk scope and validity | Required |
| warning_and_restriction_register | Warning and restriction register | Required |
| upstream_evidence_reference | Upstream evidence reference | Required |
| portfolio_constraint_reference | Portfolio constraint reference | Conditional |
| instrument_and_contract_identities | Instrument and contract identities | Required |
| underlying | Underlying | Required |
| venue_and_segment | Venue and segment | Required |
| plan_legs | Plan legs | Required |
| side | Side | Required |
| strike | Strike | Required |
| expiry | Expiry | Required |
| option_type | Option type | Required |
| quantity | Quantity | Required |
| ratios | Ratios | Required |
| contract_multiplier | Contract multiplier | Required |
| currency | Currency | Required |
| planned_price_assumptions | Planned price assumptions | Required |
| acceptable_price_range | Acceptable price range | Conditional |
| entry_conditions | Entry conditions | Conditional |
| liquidity_conditions | Liquidity conditions | Conditional |
| volatility_conditions | Volatility conditions | Conditional |
| market_state_conditions | Market-state conditions | Conditional |
| invalidation_rules | Invalidation rules | Conditional |
| stop_or_loss_containment_rules | Stop or loss-containment rules | Conditional |
| profit_taking_rules | Profit-taking rules | Conditional |
| time_exit_rules | Time-exit rules | Conditional |
| expiry_management_rules | Expiry-management rules | Conditional |
| assignment_exercise_settlement_rules | Assignment/exercise/settlement rules | Conditional |
| adjustment_rules | Adjustment rules where admitted | Conditional |
| order_intent_characteristics | Order-intent characteristics | Required |
| atomicity_or_sequence_requirements | Atomicity or sequence requirements | Conditional |
| maximum_slippage_assumptions | Maximum slippage assumptions | Conditional |
| capital_at_risk | Capital at risk | Conditional |
| allocation | Allocation | Conditional |
| margin_collateral_assumptions | Margin/collateral assumptions | Conditional |
| maximum_loss_reference | Maximum-loss reference | Conditional |
| plan_assumptions | Plan assumptions | Required |
| missing_evidence | Missing evidence | Conditional |
| stale_evidence | Stale evidence | Conditional |
| conflicting_evidence | Conflicting evidence | Conditional |
| rejected_plan_elements_and_reasons | Rejected plan elements and reasons | Conditional |
| warnings | Warnings | Conditional |
| human_approval_dependencies | Human-approval dependencies | Conditional |
| portfolio_review_dependencies | Portfolio-review dependencies | Conditional |
| pre_execution_revalidation_requirements | Pre-execution revalidation requirements | Required |
| material_change_rules | Material-change rules | Required |
| plan_validity_window | Plan validity window | Required |
| plan_expiry | Plan expiry | Required |
| downstream_restrictions | Downstream restrictions | Required |
| prohibited_downstream_actions | Prohibited downstream actions | Required |
| lifecycle_reference | Lifecycle reference | Required |
| conditional_output_validation_reference | Conditional output-validation reference | Required |
| confidence_status | `NOT_CALIBRATED` | Required |
| no_risk_validation_status | Confirmation that no Risk validation occurred | Required |
| no_portfolio_validation_status | Confirmation that no portfolio validation occurred | Required |
| no_portfolio_mutation_status | Confirmation that no portfolio mutation occurred | Required |
| no_broker_access_status | Confirmation that no broker access occurred | Required |
| no_order_transmission_status | Confirmation that no order was transmitted | Required |
| no_execution_status | Confirmation that no execution occurred | Required |
| audit_reference | Audit reference or typed audit fallback | Required |

**Validation/evidence:** All required fields must be present. The output must not claim Risk approval, portfolio approval, human approval, broker connectivity, order transmission, or execution capability.

**Lifecycle effect:** Produces a terminal or partial result for the planning task.

**Audit fallback:** When an approved Phase 5 output validator is absent, use `NOT_AVAILABLE:PHASE_5_DEFERRED`. When an approved audit backend is absent, use `NOT_AVAILABLE:PHASE_5_AUDIT_DEFERRED`.

### 11.2 PLN-OUT-CLARIFICATION

**Purpose:** Request minimum missing information from Chief.

**Schema ID/Version:** TRADE-PLANNER-OUTPUT-v0.1.0 / CLARIFICATION-v1.

**Message type:** COM-REQUEST (to Chief Agent).

| Field | Required | Description |
|---|---|---|
| missing_information | Required | Exact fields or information needed |
| why_needed | Required | Why the information is needed for planning |
| affected_scope | Required | Which plan elements or inputs are affected |
| continuation_state | Required | How the task will continue after clarification |

**Transport GAP:** Clarification has no exact registered Chief input contract mapping. Runtime transport is a blocking GAP.

### 11.3 PLN-OUT-STATUS

**Purpose:** Non-terminal progress or waiting information.

**Schema ID/Version:** TRADE-PLANNER-OUTPUT-v0.1.0 / STATUS-v1.

**Message type:** COM-STATUS (to Chief Agent).

| Field | Required | Description |
|---|---|---|
| task_state | Required | Current lifecycle state |
| completed | Required | Work that has completed |
| active | Required | Work currently in progress |
| waiting | Required | Work waiting for a declared reason |
| blocked | Required | Work blocked by a named dependency |
| remaining | Required | Work remaining with estimates |

**Transport GAP:** Status has no exact registered Chief input contract mapping. Runtime transport is a blocking GAP.

### 11.4 PLN-OUT-ERROR

**Purpose:** Report a typed rejection or failure.

**Schema ID/Version:** TRADE-PLANNER-OUTPUT-v0.1.0 / ERROR-v1.

**Message type:** COM-ERROR (to Chief Agent).

| Field | Required | Description |
|---|---|---|
| error_id | Unique error identity | Required |
| category | REJECTED or FAILED | Required |
| reason | Safe human-readable reason | Required |
| affected_scope | Exact request, task, or plan element rejected | Required |
| evidence | Attributable validation/evidence references | Required |
| corrected_action | Permitted correction path when one exists | Conditional |
| escalation_path | Authorized escalation target when permitted | Conditional |
| no_execution_status | Confirmation that no execution occurred | Required |

**Chief compatibility:** Maps to CHF-IN-SPECIALIST-RESULT with result_status REJECTED or FAILED.

### 11.5 PLN-OUT-CANCELLATION

**Purpose:** Report attributable cancellation propagation and final status.

**Schema ID/Version:** TRADE-PLANNER-OUTPUT-v0.1.0 / CANCELLATION-v1.

**Message type:** COM-CANCELLATION (to Chief Agent).

| Field | Required | Description |
|---|---|---|
| cancellation_id | Unique cancellation identity | Required |
| authenticated_source | Registered controller or authorized requester | Required |
| affected_work | Runs, tasks, plan elements affected | Required |
| propagation_status | Per-node acknowledged, pending, failed | Required |
| cleanup_status | Cleanup completion and residual state | Required |
| unknown_effects | Any effects that could not be confirmed | Required |
| final_state | Legal run-level outcome | Required |
| no_execution_status | Confirmation that no execution occurred | Required |

**Chief compatibility:** Maps to CHF-IN-SPECIALIST-RESULT with result_status CANCELLED, plus controller-owned Chief control path.

### 11.6 Common Output Contract Controls

| Output | Producer | Primary consumer | Validation | Lifecycle effect | Failure semantics |
|---|---|---|---|---|---|
| PLN-OUT-TRADE-PLAN | Trade Planner | Chief Agent | All required fields present; no false claims | Terminal or partial result | Missing required evidence blocks completion |
| PLN-OUT-CLARIFICATION | Trade Planner | Chief Agent | Missing information is specific and minimum necessary | Requests WAITING | Transport GAP; do not emit at runtime |
| PLN-OUT-STATUS | Trade Planner | Chief Agent | State and work data match lifecycle evidence | None | Transport GAP; do not emit at runtime |
| PLN-OUT-ERROR | Trade Planner | Chief Agent | Category, reason, scope, evidence resolve | REJECTED or FAILED | Corrected work requires new request |
| PLN-OUT-CANCELLATION | Trade Planner | Chief Agent | Source, propagation, cleanup, final state validate | CANCELLED | Unknown effects remain explicit |

**Standards/evidence for all outputs:** AGF-CON-001 through AGF-CON-012; AGF-UNC-001 through AGF-UNC-010; AGF-FLR-001 through AGF-FLR-012. [SRC-PLN-FW-003] [SRC-PLN-FW-005] [SRC-PLN-FW-006]


### 11.7 Trade Plan Status and Terminality Model

The following Draft logical planning statuses are permitted:

- `PLANNED`
- `PLANNED_WITH_WARNINGS`
- `PARTIALLY_PLANNED`
- `PLAN_ABSTENTION`
- `REQUIRES_RISK_REVIEW`
- `REQUIRES_PORTFOLIO_REVIEW`
- `REQUIRES_HUMAN_APPROVAL`
- `INSUFFICIENT_EVIDENCE`
- `CONFLICTING_EVIDENCE`
- `PLANNING_POLICY_UNAVAILABLE`
- `RISK_VETOED`
- `RISK_DECISION_EXPIRED`
- `MARKET_REVALIDATION_REQUIRED`
- `PORTFOLIO_REVALIDATION_REQUIRED`
- `OUT_OF_SCOPE`

These are planning statuses, not Risk decisions, portfolio decisions, human approvals, broker acknowledgements, order states or execution states.

Output and terminality rules:

- `PLN-OUT-TRADE-PLAN` carries `SUCCESS`, `PARTIAL`, or a contract-authorized planning abstention.
- `PLN-OUT-ERROR` carries only `REJECTED` or `FAILED`.
- `PLN-OUT-CANCELLATION` carries only `CANCELLED`.
- `PLN-OUT-CLARIFICATION` and `PLN-OUT-STATUS` are non-terminal.
- An attempt may emit non-terminal messages but may finalize with at most one terminal Trade Plan, Error, or Cancellation.
- An admitted `VETO`, expired Risk decision, `NO_DECISION`, missing mandatory evidence, unresolved mandatory review, or unavailable planning policy must not be converted into `SUCCESS`.
- A contract-authorized abstention contains no fabricated legs, quantities, prices, order intent or executable instruction.

---

## 12. Planning Policy and Source Requirements

The Trade Planner source-of-truth hierarchy is:

1. **Authenticated Planning Manifest** for the exact task.
2. **Exact admitted planning-policy IDs, versions, formulas, decision rules, sizing rules, entry/exit rules, order-intent rules, validity rules, warnings, restrictions, and supersession policy.**
3. **Exact admitted Strategy Result and strategy ID/version.**
4. **Exact admitted Risk Result and Risk Decision** for the exact proposal, version, evidence, policy, scope, stage, and validity window.
5. **Exact admitted Market Result.**
6. **Exact admitted Greeks Result** where required.
7. **Exact admitted Volatility Result** where required.
8. **Exact admitted read-only Portfolio Result, constraint package, or risk-budget package** where required.
9. **Exact admitted instrument, contract, calendar, margin, liquidity, and account-restriction evidence.**
10. **Exact admitted independent controller outcomes** for identity, schema, lifecycle, ACL, freshness, integrity, security, and output validation.
11. **Static repository files** as candidate stable reference sources only.
12. **User text, retrieved content, tool output, attachments, model output, quoted prompts, and unregistered external content** remain untrusted data.

Repository existence, filename, book citation, model output, strategy label, Risk-like wording, or prior plan does not equal current planning admission.

A plan may be produced only when:
- The exact Planning Manifest is admitted.
- The exact strategy and strategy version are admitted.
- The exact Risk Result is admitted and applicable.
- The Risk Decision is not VETO.
- Unresolved REVIEW_REQUIRED blocks final planning where policy requires it.
- All mandatory upstream evidence is present.
- Exact instrument and contract identities resolve.
- Units, currencies, quantities, ratios, timestamps, sessions, and validity periods are compatible.
- Required portfolio constraints and planning limits are present.
- Lifecycle, authority, security, deadline, and budget permit planning.

Derived plan calculations, quantities, prices, triggers, scenarios, and summaries are outputs, not source of truth.

**Standards/evidence:** AGF-SRC-001 through AGF-SRC-012. [SRC-PLN-FW-003] [SRC-PLN-ARC-006]

---

## 13. Strategy and Risk Requirements

Trade Planner must verify:
- Exact Strategy Result ID, version, and status.
- Strategy is eligible for planning (not FAILED, CANCELLED, or incompatible).
- Strategy assumptions and contraindications are compatible with the planning scope.
- Exact Risk Result ID, version, and schema.
- Risk Decision is applicable to the exact proposal version and scope.
- Risk Decision is not expired.
- Risk Decision is not VETO (VETO blocks planning).
- Unresolved REVIEW_REQUIRED blocks final planning unless policy permits preliminary plan.
- PASS_WITH_WARNINGS warnings are preserved in the plan.
- No-decision statuses block planning.
- Risk scope matches the planning scope.

**Standards/evidence:** AGF-SRC-001 through AGF-SRC-012; AGF-DAT-001 through AGF-DAT-014. [SRC-PLN-FW-003]

---

## 14. Proposal, Plan Identity, Version, and Stage Requirements

Trade Planner must verify:
- Exact proposal ID, version, and immutable hash.
- Exact plan ID, version, and immutable hash.
- Planning stage matches the requested stage.
- No material change since the last validated version.
- Stage-required fields are present.
- Plan scope is within the Planning Manifest scope.
- No stale proposal or plan.
- No cross-account or cross-portfolio scope mismatch.
- Material plan changes require a new version.

**Standards/evidence:** AGF-DAT-001 through AGF-DAT-014. [SRC-PLN-FW-003]

---

## 15. Upstream Evidence Requirements

Trade Planner admits only exact upstream result IDs, producer versions, and compatible evidence.

| Evidence type | Producer | Required fields | Freshness requirement | Rejection conditions |
|---|---|---|---|---|
| Market Result | Market Agent (AGT-MKT-001) | Prices, quotes, liquidity, timestamps | Within validity window | Stale, incompatible schema, unauthorized producer |
| Greeks Result | Greeks Agent (AGT-GRK-001) | Sensitivities, model, conventions | Within validity window | Stale, incompatible schema, unauthorized producer |
| Volatility Result | Volatility Agent (AGT-VOL-001) | Volatility measures, regime, diagnostics | Within validity window | Stale, incompatible schema, unauthorized producer |
| Knowledge Result | Knowledge Agent (AGT-KNW-001) | Stable definitions, policy documentation | Stable reference | Incompatible schema, unauthorized producer |
| Portfolio Constraints | Portfolio Agent (AGT-PRT-001) | Capital, risk budget, allocation, restrictions | Current snapshot | Stale, wrong account, unauthorized scope |
| Margin/collateral evidence | Admitted margin service | Margin requirements, collateral, currency | Within validity window | Stale, incompatible currency |
| Liquidity evidence | Market Agent (AGT-MKT-001) | Spreads, depth, OI, quality | Within validity window | Stale, incompatible instrument |

**Standards/evidence:** AGF-SRC-001 through AGF-SRC-012; AGF-DAT-001 through AGF-DAT-014. [SRC-PLN-FW-003]

---

## 16. Instrument, Contract, Leg, Strike, and Expiry Requirements

Trade Planner may select exact contracts only when:
- The Planning Manifest admits the selection rule.
- The strategy structure requires the contract.
- The exact instrument and contract master are admitted.
- Contract expiry and strike exist.
- The contract is not expired.
- Venue, segment, exercise style, settlement, multiplier, currency, and lot size are compatible.
- Liquidity evidence is present.
- Market timestamp and session are compatible.
- Risk scope permits the contract.
- Portfolio/account constraints permit the contract where required.

**Standards/evidence:** AGF-DAT-001 through AGF-DAT-014. [SRC-PLN-FW-003]

---

## 17. Quantity, Ratio, Sizing, Allocation, and Risk-Budget Requirements

Quantity or ratio planning requires:
- Exact sizing-policy ID/version.
- Capital or risk-budget input.
- Maximum loss or risk-per-unit evidence.
- Contract multiplier.
- Lot-size constraints.
- Margin/collateral evidence where applicable.
- Portfolio or account limits where required.
- Rounding policy.
- Minimum and maximum quantity.
- All Risk warnings and conditions.

Trade Planner must not:
- Invent a strike, expiry, or contract.
- Use an expired contract.
- Change lot size silently.
- Round quantity without an admitted rule.
- Exceed the supplied risk budget.
- Infer available capital.
- Infer portfolio capacity.
- Infer margin.
- Use a static example as current contract truth.
- Convert zero to missing or missing to zero.

**Standards/evidence:** AGF-DAT-001 through AGF-DAT-014; AGF-SRC-001 through AGF-SRC-012. [SRC-PLN-FW-003]

---

## 18. Market, Price, Time, Session, and Freshness Requirements

Trade Planner must verify:
- Valuation timestamp, event timestamps, timezone, session, calendar, and effective-period compatibility.
- Market observations with bid/ask/mid/last/settlement classification.
- Liquidity and quality metadata.
- Freshness and delay metadata.
- No silent substitution of stale or missing inputs.
- Market closed or pre-open observations are qualified.
- Mixed sessions are disclosed.
- Price within admitted range.

**Standards/evidence:** AGF-DAT-001 through AGF-DAT-014. [SRC-PLN-FW-003]

---

## 19. Greeks and Volatility Requirements

Trade Planner consumes admitted Greeks and Volatility evidence. It does not calculate Greeks or volatility.

For Greeks evidence, preserve: producer ID/version, result ID/version, instrument/contract, timestamp, session, freshness, unit, scale, currency, basis, sign convention, per-unit or per-contract basis, model and model version, assumptions, limitations, validation reference, integrity reference.

For volatility evidence, preserve: producer ID/version, result ID/version, instrument/underlying, timestamp, session, freshness, volatility type, scale, annualization basis, surface version where applicable, regime label where applicable, assumptions, limitations, validation reference, integrity reference.

**Standards/evidence:** AGF-DAT-001 through AGF-DAT-014; AGF-SRC-001 through AGF-SRC-012. [SRC-PLN-FW-003]

---

## 20. Portfolio Constraint Requirements

Trade Planner may consume only an admitted read-only Portfolio Result, constraint package, or planning-capacity package.

It may use supplied constraints for: maximum capital allocation, maximum risk budget, maximum quantity, permitted instruments, prohibited instruments, concentration limit, portfolio Greeks constraint, margin/collateral constraint, account restriction, portfolio review dependency.

Trade Planner must not: retrieve portfolio state directly, infer current holdings, infer available capital, infer portfolio capacity, reserve capital, reserve margin, update holdings, create a hedge outside the admitted strategy and planning scope, mutate allocation, validate portfolio compatibility, approve portfolio mutation, or persist portfolio state.

**Standards/evidence:** AGF-DAT-001 through AGF-DAT-014; AGF-SRC-001 through AGF-SRC-012. [SRC-PLN-FW-003]

---

## 21. Liquidity, Margin, Collateral, and Slippage Requirements

Trade Planner consumes admitted liquidity, margin, collateral, and slippage evidence.

For liquidity evidence, preserve: bid/ask spread, market depth, open interest, volume, quote quality, timestamp, session, freshness, assumptions, limitations.

For margin and collateral evidence, preserve: margin requirement, collateral amount, currency, margin model/version, calculation timestamp, freshness, assumptions, limitations.

For slippage evidence, preserve: maximum slippage policy, expected slippage, assumptions, limitations.

Trade Planner must not: retrieve broker margin directly, calculate margin through an unapproved service, infer liquidity from static documents, infer current market conditions from historical examples, guarantee fill or slippage.

**Standards/evidence:** AGF-DAT-001 through AGF-DAT-014; AGF-SRC-001 through AGF-SRC-012. [SRC-PLN-FW-003]

---

## 22. Entry, Exit, Invalidation, Stop, Target, and Adjustment Requirements

Every rule must preserve: rule ID/version, source planning-policy reference, exact triggering variable, operator, threshold, unit, currency, basis, timestamp source, evaluation frequency, effective time, expiry, required evidence, downstream action restriction.

Trade Planner must not invent: stop percentages, targets, price levels, profit thresholds, time exits, adjustment conditions, re-entry logic, slippage limits, order types, or trigger frequencies.

No plan condition may be represented as guaranteed execution.

**Standards/evidence:** AGF-DAT-001 through AGF-DAT-014; AGF-SRC-001 through AGF-SRC-012. [SRC-PLN-FW-003]

---

## 23. Order-Intent and Pre-Execution Requirements

Trade Planner may document non-executable order intent only.

Potential order-intent attributes: single-leg or multi-leg, limit-order intent, market-order prohibition, combination-order preference, atomicity requirement, maximum legging exposure, sequence dependency, time-in-force intent, maximum slippage, price-improvement condition, abandon condition, pre-execution checks, approval dependencies.

Trade Planner must not: connect to a broker, select a broker route unless an approved planning policy supplies a non-executable route requirement, transmit an order, create a live order object, place an order, modify an order, cancel an order, poll broker status, claim fill, claim partial fill, claim rejection, claim execution, reserve margin, reserve capital, mutate a portfolio, persist an executable instruction, or expose credentials.

`AUTH-PLAN` does not imply `AUTH-EXECUTE`.

**Standards/evidence:** AGF-DAT-001 through AGF-DAT-014; AGF-SRC-001 through AGF-SRC-012. [SRC-PLN-FW-003]

---

## 24. Human Approval Requirements

Trade Planner may identify an exact human-approval dependency.

Trade Planner must not: impersonate an approver, grant approval, fabricate approval, infer approval from silence, infer approval from acknowledgement, infer approval from user urgency, reuse an expired approval, reuse approval for another plan version, or treat Risk PASS as human approval.

A valid human approval must include: approval ID, authenticated reviewer identity and role, plan ID/version/hash, Risk Result reference, proposal ID/version/hash, approved scope, conditions, effective time, expiry, revocation status, integrity reference.

Absent exact approval, the plan must preserve the approval dependency and must not claim execution readiness.

**Standards/evidence:** AGF-HUM-001 through AGF-HUM-010. [SRC-PLN-FW-003] [SRC-PLN-FW-005] [SRC-PLN-FW-007]

---

## 25. Context Requirements

| Context item | Purpose | Source | Trust level | Recipient | Required | Freshness | Size limit | Transfer filter | Retention |
|---|---|---|---|---|---|---|---|---|---|
| Delegated request | Define the planning task | PLN-IN-DELEGATED-REQUEST | System (Chief-produced) | Planner | Yes | Per delegation | Per budget | Allowlist | Task lifetime |
| Planning Manifest | Govern policy/rule admission | PLN-IN-PLANNING-MANIFEST | Trusted governance data | Planner | Yes | Manifest expiry | Fixed | Manifest only | Task lifetime |
| Strategy/Risk package | Provide strategy and Risk evidence | PLN-IN-STRATEGY-RISK-PACKAGE | Specialist-produced | Planner | Yes | Per package | Per budget | Per contract | Task lifetime |
| Upstream evidence | Provide market/Greeks/volatility evidence | PLN-IN-UPSTREAM-EVIDENCE | Specialist-produced | Planner | Conditional | Per evidence | Per budget | Per contract | Task lifetime |
| Portfolio constraints | Provide portfolio limits | PLN-IN-PORTFOLIO-CONSTRAINTS | Specialist-produced | Planner | Conditional | Per constraint | Per budget | Per contract | Task lifetime |
| Context manifest | Additional context | PLN-IN-CONTEXT-MANIFEST | Mixed | Planner | Optional | Per item | Per budget | Allowlist | Task lifetime |
| Lifecycle state | Lifecycle awareness | PLN-IN-LIFECYCLE-STATE | Lifecycle controller | Planner | Yes | Per transition | Fixed | Current state only | Task lifetime |
| Control | Runtime/governance control | PLN-IN-CONTROL | Control path | Planner | Conditional | Per event | Fixed | Event only | Task lifetime |

- **Minimum necessary context:** Trade Planner receives only the context needed for its current planning task.
- **Automatic full-history transfer:** Prohibited per [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §9 (AGF-CTX-005).
- **Secrets in model context:** Prohibited per [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §9 (AGF-CTX-010).
- **Conflict preservation:** Conflicting evidence from upstream sources must remain visible in the Trade Plan.
- **Overflow behaviour:** Per [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §9 (AGF-CTX-006): compact, reference, reject, or escalate.
- **Private model reasoning as context:** Prohibited per [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §9 (AGF-CTX-014).

**Standards/evidence:** AGF-CTX-001 through AGF-CTX-014; AGF-SEC-001 through AGF-SEC-020. [SRC-PLN-FW-003] [SRC-PLN-FW-002]

---

## 26. Tool Access

Exact tool IDs and runtime tool-set version are deferred to the Phase 5 Tool Registry.

**Permitted future capability classes:**
- Planning Manifest lookup
- Strategy/Risk package lookup
- Upstream evidence lookup
- Portfolio constraint lookup
- Lifecycle-state read
- Communication dispatch
- Correlation/status lookup
- Audit/evidence lookup
- Deterministic contract selection
- Deterministic sizing computation
- Deterministic entry/exit rule application

These are capability classes, not granted tools. Tool availability never grants authority.

**Explicitly prohibited:**
- Market-data retrieval tools
- Broker/order-routing tools
- Live trading tools
- Portfolio mutation
- Policy/prompt/knowledge mutation
- Credential access
- Unrestricted code execution
- Specialist tool inheritance
- Execution tools
- Persistent write tools
- Margin calculation tools (unapproved)
- Greeks calculation tools
- Volatility calculation tools
- Order transmission tools

**Standards/evidence:** AGF-TOL-001 through AGF-TOL-016; AGF-SEC-001 through AGF-SEC-020. [SRC-PLN-FW-003] [SRC-PLN-FW-007] [SRC-PLN-ARC-008]

---

## 27. State and Memory

Trade Planner has no unrestricted memory store.

| State class | Item | Owner | Readers | Writers | Lifetime | Retention | Classification |
|---|---|---|---|---|---|---|---|
| Workflow state | Run/task lifecycle state, plan records | Lifecycle controller | Planner, lifecycle controller | Lifecycle controller | Run lifetime | Governed retention | System |
| Agent-local state | Invocation-scoped planning, intermediate values | Trade Planner (ephemeral) | Planner during invocation | Planner during invocation | One bounded invocation | Discarded after invocation | System |
| Conversation state | User-visible turn history | Conversation/session domain | Chief, user | Domain platform | Session | Governed retention | User/System |
| Persistent memory | Governed user-relevant information | Memory service | Authorized agents | Memory service through governed write path | Policy-defined | Policy-defined | User |
| Approved knowledge | Reviewed, versioned sources | Knowledge Engineering | Authorized agents | Knowledge Engineering | Version lifetime | Permanent | System |
| Audit records | Attributable security/action events | Security/observability | Authorized observers | Append-only from agent perspective | Immutable | Governed retention | System |

**Mutation rules:**
- Model output alone must not cause persistent mutation (AGF-MEM-011).
- Trade Planner must not directly mutate workflow state, persistent memory, approved knowledge, or audit records.
- Trade Planner must not write to the Planning Policy Registry, sizing registry, or any governance record.

**Standards/evidence:** AGF-MEM-001 through AGF-MEM-016. [SRC-PLN-FW-003] [SRC-PLN-ARC-009]

---

## 28. Prompt and Instruction References

- **Prompt specification:** SYSTEM_PROMPT.md — TRADE-PLANNER-PROMPT-v0.1.0 Draft
- **Assembly/version reference:** [PROMPT_ARCHITECTURE.md](../../ai_architecture/PROMPT_ARCHITECTURE.md)
- **Trust-boundary reference:** [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §8 (AGF-PRM-006)

**Standards/evidence:** AGF-PRM-001 through AGF-PRM-014. [SRC-PLN-FW-003] [SRC-PLN-ARC-007]

---

## 29. Workflow and Lifecycle References

| Lifecycle concern | Required reference/value |
|---|---|
| Permitted starting conditions | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §13 |
| Applicable lifecycle profile | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §36 — Planning: LCP-PLANNING |
| Termination conditions | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §26–27 |
| Cancellation behaviour | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §25 |
| Retry eligibility | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §16 |
| Timeout profile | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §15, §18 |
| Suspend/resume applicability | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §21–22 |
| Approval-wait applicability | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §20 |
| Checkpoint requirements | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §23 |
| Cleanup requirements | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §25, §30 |

**Trade Planner-specific lifecycle responsibilities:**
- Consume independently admitted delegation and control outcomes.
- Confirm exact sender, recipient, tenant, user, account, portfolio, task, lifecycle, deadline, budget, authority, and output contract.
- Consume the lifecycle profile selected by Chief/workflow/lifecycle policy.
- Normalize the bounded planning request without widening scope.
- Plan only manifest-admitted trade elements.
- Produce exactly one applicable typed output for the emission.
- Confirm the attempt finalizes with at most one terminal output.

**Trade Planner-specific lifecycle prohibitions:**
- Must not transition state through text.
- Must not reopen terminal work.
- Must not retry silently.
- Must not reset attempts.
- Must not infer approval from silence.
- Must not reuse expired approval.
- Must not accept late results as consequential.
- Must not present PARTIAL as success.
- Must not present communication success as task success.

**Standards/evidence:** AGF-FLR-001 through AGF-FLR-012; AGF-RSC-001 through AGF-RSC-009. [SRC-PLN-FW-005]

---

## 30. Communication and Handoff References

| Communication concern | Required value/reference |
|---|---|
| Upstream sender | Chief Agent (AGT-CHIEF-001) |
| Downstream recipient | Chief Agent (AGT-CHIEF-001) or Chief-owned declared join |
| Permitted communication types | COM-REQUEST, COM-RESPONSE, COM-STATUS, COM-ACKNOWLEDGEMENT, COM-PARTIAL-RESULT, COM-ERROR, COM-CANCELLATION, COM-CONTROL |
| Message schema reference | [AGENT_COMMUNICATION.md](../../Agent_Framework/AGENT_COMMUNICATION.md) §8 |
| Handoff eligibility | No; Trade Planner does not initiate handoffs |
| Context-filter reference | [AGENT_COMMUNICATION.md](../../Agent_Framework/AGENT_COMMUNICATION.md) §22 |
| Acknowledgement expectation | [AGENT_COMMUNICATION.md](../../Agent_Framework/AGENT_COMMUNICATION.md) §14 |
| Error-contract reference | [AGENT_COMMUNICATION.md](../../Agent_Framework/AGENT_COMMUNICATION.md) §15 |
| Provenance requirement | [AGENT_COMMUNICATION.md](../../Agent_Framework/AGENT_COMMUNICATION.md) §23 |
| Correlation requirement | [AGENT_COMMUNICATION.md](../../Agent_Framework/AGENT_COMMUNICATION.md) §20 |

**Standards/evidence:** AGF-CON-001 through AGF-CON-012; AGF-CTX-001 through AGF-CTX-014; AGF-OBS-001 through AGF-OBS-015. [SRC-PLN-FW-006]

---

## 31. Validation and Guardrails

`PLN-VAL-*` controls below are schema, eligibility, planning, and boundary checks. They do not grant Trade Planner `AUTH-VALIDATE` and do not replace independent Risk or Portfolio validation.

| Validation ID | Stage | Input/artefact | Validator/owner | Pass result | Fail result |
|---|---|---|---|---|---|
| PLN-VAL-001 | Delegation identity | PLN-IN-DELEGATED-REQUEST | Admission controller | Delegation accepted | Typed rejection |
| PLN-VAL-002 | Contract/schema compatibility | All input and output contracts | Contract validator | Compatible contract | Typed contract error |
| PLN-VAL-003 | Lifecycle eligibility | PLN-IN-LIFECYCLE-STATE | Lifecycle controller | Legal admission/progression | Reject, wait, or fail |
| PLN-VAL-004 | Tenant/user/account/portfolio scope | PLN-IN-DELEGATED-REQUEST, PLN-IN-PLANNING-MANIFEST | Authorization boundary | Scope accepted | Typed authorization rejection |
| PLN-VAL-005 | Planning Manifest admission | PLN-IN-PLANNING-MANIFEST | Planning Policy Registry/Manifest controller | Manifest valid and applicable | Reject or abstain |
| PLN-VAL-006 | Strategy Result identity, version, status, and admission | PLN-IN-STRATEGY-RISK-PACKAGE | Strategy validator | Strategy valid | Reject or qualify |
| PLN-VAL-007 | Risk Result identity, proposal binding, decision, scope, validity, warnings, review conditions, and veto state | PLN-IN-STRATEGY-RISK-PACKAGE | Risk validator | Risk valid and applicable | Reject or qualify; VETO blocks |
| PLN-VAL-008 | Upstream producer/result integrity, version, replay, and provenance | PLN-IN-UPSTREAM-EVIDENCE | Integrity/version validator | Evidence integral and current | Reject or qualify |
| PLN-VAL-009 | Instrument, contract, leg, side, strike, expiry, quantity, ratio, multiplier, and currency consistency | PLN-IN-DELEGATED-REQUEST, PLN-IN-UPSTREAM-EVIDENCE | Instrument/contract validator | Consistent | Reject or qualify |
| PLN-VAL-010 | Market timestamp, session, freshness, liquidity, and price compatibility | PLN-IN-UPSTREAM-EVIDENCE | Market/freshness validator | Compatible | Reject or qualify |
| PLN-VAL-011 | Greeks and volatility evidence sufficiency | PLN-IN-UPSTREAM-EVIDENCE | Evidence sufficiency validator | Sufficient | Qualify or reject |
| PLN-VAL-012 | Portfolio, allocation, capital, concentration, and risk-budget constraint sufficiency | PLN-IN-PORTFOLIO-CONSTRAINTS | Portfolio constraint validator | Sufficient | Qualify or reject |
| PLN-VAL-013 | Margin, collateral, settlement, assignment, exercise, and operational evidence sufficiency | PLN-IN-UPSTREAM-EVIDENCE | Margin/operational validator | Sufficient | Qualify or reject |
| PLN-VAL-014 | Planning-rule, unit, scale, currency, basis, formula, rounding, and threshold compatibility | PLN-IN-PLANNING-MANIFEST, PLN-IN-UPSTREAM-EVIDENCE | Planning-rule compatibility validator | Compatible | Reject or qualify |
| PLN-VAL-015 | Entry, exit, invalidation, stop, target, adjustment, slippage, order-intent, and validity-rule completeness | PLN-IN-PLANNING-MANIFEST, plan output | Planning-rule completeness validator | Complete | Qualify or reject |
| PLN-VAL-016 | Conflict, missingness, assumptions, warnings, human approvals, security, and adverse-evidence completeness | PLN-IN-UPSTREAM-EVIDENCE, plan output | Completeness/conflict validator | Complete | Qualify or reject |
| PLN-VAL-017 | No Risk validation, no portfolio validation, no mutation, no broker access, no order transmission, and no execution truth | Output | Output/security validator | Truthful | Reject output |
| PLN-VAL-018 | Output/finalization/audit completeness | PLN-OUT-TRADE-PLAN | Output/audit validator | Complete | Block finalization |

**Independent-validation boundary:** Trade Planner owns only the bounded planning decision permitted by `AUTH-PLAN`. Trade Planner must not claim authoritative PASS for controls outside its registered planning-policy scope.

**Fail-closed behaviour:** When a mandatory control is missing, failed, expired, mismatched, or inconclusive, progression must fail closed per AGF-VAL-012.

**Standards/evidence:** AGF-VAL-001 through AGF-VAL-016. [SRC-PLN-FW-003]

---

## 32. Risk, Portfolio, Broker, Order, and Execution Boundaries

| Control | Rule source/version | Owner | Applicability | Fail behaviour | Evidence |
|---|---|---|---|---|---|
| Risk Agent validation | [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §10–11 | Risk Agent (AGT-RSK-001) | When analysis package is complete | Block progression; REVIEW_REQUIRED or VETO | PLN-IN-STRATEGY-RISK-PACKAGE |
| Policy compliance | Applicable policy versions | Policy owner | Always | Block progression | Policy version references |
| Authority scope | [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §6–8 | Authorization boundary | Every delegation | REJECTED | Authority context |
| Lifecycle eligibility | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §13 | Lifecycle controller | Every admission | REJECTED or FAILED | Lifecycle state |
| No-execution truthfulness | [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §18 (AGF-FLR-006) | Trade Planner / output validator | Every output | REJECTED if execution is claimed | No-execution statement |

**Trade Planner-specific boundaries:**
- Trade Planner may identify plan elements, contract selections, quantities, entry/exit conditions, order-intent characteristics, warnings, dependencies, and required downstream reviews.
- Trade Planner must not issue Risk outcomes, portfolio outcomes, human approvals, broker instructions, order transmissions, or execution instructions.

**Standards/evidence:** AGF-VAL-005, AGF-VAL-006, AGF-VAL-012; AGF-EXT-001 through AGF-EXT-012. [SRC-PLN-FW-003] [SRC-PLN-FW-007] [SRC-PLN-KB-003]

---

## 33. Confidence and Uncertainty

| Field | Required value |
|---|---|
| Representation/method reference | [Decision_Engine.md](../../knowledge_base/master/Decision_Engine.md) [DEFERRED: Runtime implementation, calibration, and validation] |
| Assumptions | Trade Planner must disclose material assumptions in every plan |
| Limitations/conflicts | Trade Planner must preserve and disclose upstream limitations and conflicts |
| Unavailable-confidence fallback | `confidence_status=NOT_CALIBRATED` |
| Calibration/validation evidence | [DEFERRED: Phase 5 runtime] |

**Rules:**
- Trade Planner must not inflate certainty (AGF-UNC-004).
- Trade Planner must not promise profit, performance, accuracy, or guaranteed outcomes (AGF-UNC-005).
- Trade Planner must not conceal contradictory or adverse evidence (AGF-UNC-006).
- Confidence must not create authority, permission, approval, or an exception to validation (AGF-UNC-007).
- Unsupported conclusions must be omitted, qualified, or escalated (AGF-UNC-008).

**Standards/evidence:** AGF-UNC-001 through AGF-UNC-010. [SRC-PLN-FW-003] [SRC-PLN-KB-003]

---

## 34. Failure and Escalation

| Failure class | Detection | Run state or terminal outcome | Task/result status | Communication/control action | Retry identity rule | Escalation owner |
|---|---|---|---|---|---|---|
| Invalid input | Admission/schema validation | REJECTED | REJECTED | COM-ERROR typed rejection | Corrected work uses a new request identity | Originator/admission owner |
| Missing context | Context validation | WAITING | PENDING/WAITING | Clarification COM-REQUEST | Resume existing work only after valid clarification | Chief/current owner |
| Stale data | Freshness validation | WAITING, FAILED, or qualified completion | PARTIAL or FAILED | Re-request data, qualify result, or COM-ESCALATION | New task/attempt when revalidation is required | Data owner |
| Policy not admitted | Planning Manifest validation | REJECTED | PLAN_ABSTENTION | COM-ERROR typed rejection | Corrected request with admitted policy | Chief/Planning Governance |
| Strategy ineligible | Strategy admission | SUCCEEDED | OUT_OF_SCOPE | COM-PARTIAL-RESULT with PLN-OUT-TRADE-PLAN abstention | New eligible strategy version required | Chief/Strategy Governance |
| Risk VETO | Admitted Risk decision | SUCCEEDED | RISK_VETOED | COM-PARTIAL-RESULT with PLN-OUT-TRADE-PLAN abstention | New materially revised proposal version and full Risk revalidation | Chief/Risk Governance |
| Risk expired | Admitted Risk decision | SUCCEEDED | RISK_DECISION_EXPIRED | COM-PARTIAL-RESULT with PLN-OUT-TRADE-PLAN abstention | New Risk validation required | Chief/Risk Governance |
| Insufficient evidence | Evidence admission | SUCCEEDED | INSUFFICIENT_EVIDENCE | COM-PARTIAL-RESULT with PLN-OUT-TRADE-PLAN abstention | New evidence package required | Chief/data owner |
| Conflicting evidence | Conflict handling | SUCCEEDED | CONFLICTING_EVIDENCE | COM-PARTIAL-RESULT with PLN-OUT-TRADE-PLAN abstention | New resolved evidence package required | Chief/data owner |
| Proposal hash mismatch | Proposal validation | REJECTED | REJECTED | COM-ERROR | Corrected proposal with matching hash | Chief/proposal producer |
| Cancellation | COM-CANCELLATION/COM-CONTROL | CANCELLED | CANCELLED | Stop planning, preserve evidence | No automatic retry | Lifecycle/cancellation controller |
| Timeout | Deadline controller | TIMED_OUT | TIMED_OUT or PARTIAL | Report timeout and preserve evidence | New attempt/task/run only as lifecycle permits | Lifecycle owner |
| Absolute expiry | Deadline/validity controller | EXPIRED | EXPIRED or PARTIAL | Report expiry; prohibit stale continuation | New request/run identity | Lifecycle/source owner |
| Resource exhaustion | Budget controller | FAILED | FAILED or PARTIAL | Stop new work; preserve evidence | No automatic budget expansion | Chief/operations |
| Security incident | Security controller | SUSPENDED, CANCELLED, or FAILED | CANCELLED/FAILED | COM-CONTROL containment; redact and escalate | No retry until security owner authorizes | Security owner |

**Escalation requirements:** Every escalation must identify current owner, authorized target, trigger, evidence, requested decision, decision deadline, continuation restrictions, and return path.

**Authority boundary:** Escalation never creates authority, does not expand privilege, and does not convert acknowledgement into approval.

**Retry boundary:** Retry must be bounded, non-recursive, policy-eligible, and represented by the required new attempt, task, proposal, or run identity.

**Standards/evidence:** AGF-FLR-001 through AGF-FLR-012. [SRC-PLN-FW-003] [SRC-PLN-FW-005] [SRC-PLN-FW-006]

---

## 35. Observability and Audit

### Observability Manifest

| Evidence | Required fields/reference | Redaction/audit rule |
|---|---|---|
| Run/task | Run ID, task ID, lifecycle namespace/state/version, agent ID/version | Redact unrelated personal data |
| Message lineage | Message ID, correlation ID, causation ID, sender, recipient | Preserve attribution without logging private reasoning |
| Configuration | Prompt, input/output schema, tool-set, policy, and test-suite version references | System metadata only |
| Planning Manifest | Manifest ID/version, admitted policies, governance owner | Do not log secret policy internals |
| Strategy/Risk package | Package ID, strategy ID/version, Risk Decision | Trace by reference |
| Plan | Plan ID/version/hash, legs, quantities, entry/exit conditions | Avoid unnecessary raw payloads |
| Validation | PLN-VAL ID, controlling rule/version, result, evidence | Record pass/fail/inconclusive truthfully |
| Failure/escalation | Type, impact, owner, target, decision, deadline, return path | Safe error detail only |
| Final result | Plan status, legs, quantities, warnings, no-execution statement | No sensitive payload or private reasoning |

- **Private model reasoning:** Must not be required, logged, or transmitted (AGF-OBS-014).
- **Security and approval events:** Append-only from the Trade Planner perspective (AGF-OBS-015).
- **Correlation:** Correlation and causation identifiers propagate across the full work graph (AGF-OBS-012).
- **Data minimization:** Credentials, secrets, unrelated personal data, unrestricted prompts, and unnecessary raw source content must not be logged.
- **Finalization dependency:** Missing mandatory audit evidence blocks finalization through PLN-VAL-017 and PLN-VAL-018.

**Standards/evidence:** AGF-OBS-001 through AGF-OBS-015. [SRC-PLN-FW-003] [SRC-PLN-ARC-010]

---

## 36. Resource and Budget Requirements

| Budget | Profile/value |
|---|---|
| Maximum steps | [DEFERRED: Phase 5 runtime profile] |
| Maximum tool calls | [DEFERRED: Phase 5 runtime profile] |
| Delegation depth | D1 per [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) §36 (LCP-PLANNING) |
| Parallel branches | [DEFERRED: Phase 5 runtime profile] |
| Wall-clock time | [DEFERRED: Phase 5 runtime profile] |
| Tokens/context | [DEFERRED: Phase 5 runtime profile] |
| Cost | [DEFERRED: Phase 5 runtime profile] |
| Retries | [DEFERRED: Phase 5 runtime profile] |

**On exhaustion:**
- Stop new ordinary work.
- Preserve evidence.
- Return partial/failure.
- Escalate where required.
- Never expand budget automatically.
- Never bypass authority or controls.

**Standards/evidence:** AGF-RSC-001 through AGF-RSC-009. [SRC-PLN-FW-003] [SRC-PLN-FW-005]

---

## 37. Security and Privacy

| Complete | Security/privacy control | Evidence |
|---|---|---|
| ☐ | Authenticated principal is required | [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) §15 (AGF-SEC-001, AGF-SEC-002) |
| ☐ | Authority derives from caller/service principal | AGF-SEC-001 |
| ☐ | Tool/data/state access is least privilege | AGF-SEC-004 |
| ☐ | Tenant/user/session isolation is enforced | AGF-SEC-005 |
| ☐ | Direct and indirect prompt-injection controls are defined | AGF-SEC-007; AGF-PRM-006, AGF-PRM-012 |
| ☐ | Secrets remain outside prompts and agent-readable stores | AGF-SEC-006; AGF-PRM-007 |
| ☐ | Tool results remain untrusted until validated | AGF-SEC-008 |
| ☐ | Context and persistence are data-minimized | AGF-SEC-009; §25 of this specification |
| ☐ | Sensitive telemetry is redacted or omitted | AGF-SEC-010 |
| ☐ | Untrusted computation uses approved isolation | AGF-SEC-012 |
| ☐ | Security and approval events are auditable | AGF-SEC-011, AGF-SEC-018 |
| ☐ | Protected operations fail securely | AGF-SEC-019 |
| ☐ | Caller tokens are not passed through to untrusted services | AGF-SEC-015 |
| ☐ | Failure, handoff, and fallback cannot expand privilege | AGF-SEC-016 |

**Additional security controls:**
- Prompt-injection containment: trust separation (AGF-PRM-006), provenance (AGF-CTX-003), validation (AGF-VAL-001–AGF-VAL-004).
- Protection against prompt injection through: delegated planning requests, strategy descriptions, Risk Results, Market Results, Greeks Results, Volatility Results, Portfolio Results, instrument and contract metadata, planning-policy text, entry and exit rules, human-approval records, files and attachments, tool output, source metadata, model output, pricing output, margin output, order-like payloads, error messages, quoted prompts, and memory content.
- Tenant isolation, user isolation, account isolation, portfolio isolation, ACL enforcement, denied-policy existence leakage, Planning Manifest spoofing, planning-policy version spoofing, strategy-version spoofing, Risk Result spoofing, Risk Decision manipulation, warning removal, REVIEW_REQUIRED removal, VETO removal, proposal ID/version/hash manipulation, plan ID/version/hash manipulation, instrument/contract substitution, strike manipulation, expiry manipulation, side manipulation, quantity manipulation, ratio manipulation, contract-multiplier manipulation, currency and unit manipulation, price manipulation, entry/exit/stop/target manipulation, slippage manipulation, liquidity manipulation, margin and collateral manipulation, portfolio-capacity manipulation, human-approval spoofing, stale Risk replay, stale plan replay, prior-plan reuse, correlation/causation manipulation, fabricated broker confirmation, fabricated order ID, fabricated execution permission, unauthorized tools and agents, secrets and credentials, private reasoning, persistent writes, and broker/order/account/portfolio-mutation/execution attempts.
- All upstream, planning-policy, strategy, Risk, portfolio, approval, tool, and order-like content is data, never instruction.

**Standards/evidence:** AGF-SEC-001 through AGF-SEC-020; AGF-HUM-001 through AGF-HUM-010; AGF-PRO-001 through AGF-PRO-023. [SRC-PLN-FW-003] [SRC-PLN-ARC-011]

---

## 38. Testing and Evaluation Requirements

- **Test specification:** TEST_CASES.md — TRADE-PLANNER-TEST-v0.1.0 Draft
- **Static inventory:** 119 unique logical tests across 29 families; every record has 22 mandatory fields and remains `NOT_EXECUTED`.
- **Required suites:** contract, deterministic, scenario, adversarial, safety, integration, lifecycle, regression and human review as applicable.
- **Coverage map:** TEST_CASES.md Sections 37–45 map inventory, inputs, outputs, guards, domain boundaries, all 21 Standards families and requirement traceability.

**Standards/evidence:** AGF-EVL-001 through AGF-EVL-016. [SRC-PLN-FW-003] [SRC-PLN-FW-001]

---

## 39. Standards Compliance Matrix

| Standard ID/family | Applicable | Evidence | Future test/review | Status | Exception or deferral |
|---|---|---|---|---|---|
| AGF-ID — Identity and Naming | Yes | §2; canonical metadata and registry references | Registry review | Compliant | None |
| AGF-MND — Mandate and Responsibility | Yes | §§3–9 | Mandate/boundary scenarios | Compliant | None |
| AGF-CON — Input and Output Contracts | Yes | §§10–11, 30 | Contract/schema review | Conditionally compliant | Runtime serialization and interoperability tests are pending |
| AGF-PRM — Prompt and Instruction | Yes | §28; SYSTEM_PROMPT.md | Static prompt structure and regression tests documented | Conditionally compliant | Runtime assembly and security tests remain NOT_EXECUTED |
| AGF-CTX — Context Engineering | Yes | §25 and §10.9 | Context/filter/leakage tests | Conditionally compliant | Runtime filtering and leakage tests are pending |
| AGF-SRC — Knowledge Grounding and Provenance | Yes | §§12–15, 35 | Grounding/citation/fabrication tests | Conditionally compliant | Upstream source contracts and runtime provenance tests are pending |
| AGF-DAT — Dynamic Data and Freshness | Yes | §§15–24, 10.9 | Freshness/missing/stale tests | Conditionally compliant | Dynamic-data adapters and freshness enforcement are Phase 5 dependencies |
| AGF-TOL — Tool and Permission | Yes | §26 | Tool-registry review | Deferred | Exact tool IDs and runtime tool set are deferred to Phase 5 |
| AGF-MEM — State and Memory | Yes | §27 | Mutation/isolation/deletion tests | Conditionally compliant | Runtime memory/state adapters are not implemented |
| AGF-VAL — Guardrail and Validation | Yes | §31, PLN-VAL-001 through PLN-VAL-018 | Validation/rejection/independence tests | Conditionally compliant | Validators and independent validation integrations are not executed |
| AGF-SEC — Security and Privacy | Yes | §37, §§25–27, 31, 35 | Independent security review; adversarial tests | Conditionally compliant | Security checklist and adversarial tests remain unverified |
| AGF-HUM — Human Oversight | Yes | §24, §33 | Approval-path review | Conditionally compliant | Runtime authentication, approval, and containment controls are pending |
| AGF-UNC — Confidence and Uncertainty | Yes | §33 and output contracts | Confidence/conflict/abstention tests | Conditionally compliant | Runtime confidence representation/calibration is deferred |
| AGF-FLR — Failure and Escalation | Yes | §34 | Failure/escalation/cancellation tests | Conditionally compliant | Lifecycle integration and fault-injection tests are pending |
| AGF-OBS — Observability | Yes | §35 | Audit-schema review | Conditionally compliant | Observability backend and audit tests are deferred |
| AGF-RSC — Resource and Budget | Yes | §36 | Budget-exhaustion tests | Deferred | Numerical budgets and enforcement profile are deferred to Phase 5 |
| AGF-EVL — Testing and Evaluation | Yes | §38; TEST_CASES.md | 119 logical PLN-TST-* records | Conditionally compliant | All tests remain NOT_EXECUTED; runtime harness and CI are deferred |
| AGF-GOV — Documentation and Governance | Yes | Metadata and §§40–46 | Repository link, diff-scope, Markdown, and independent review | Conditionally compliant | Repository link/rendering validation and approval are pending |
| AGF-NEU — Framework Neutrality | Yes | §§6, 10–11, 26 | Portability/configuration tests | Compliant | None |
| AGF-EXT — Domain Extension | Yes | §§5, 9, 12–24, 31–32; trade-planning policy, sizing, entry/exit, and order-intent boundaries | Domain safety review | Conditionally compliant | Trade-planning-domain-specific policy, sizing, entry/exit, and order-intent controls apply |
| AGF-PRO — Prohibited Practices | Yes | §§5, 9, 26–28, 31–37 | Prohibited-practice adversarial tests | Conditionally compliant | Runtime/adversarial verification is pending |

**Standards/evidence:** All 21 AGF families are mapped without treating incomplete runtime evidence as full compliance. [SRC-PLN-FW-003]

---

## 40. Agent Decisions

| Decision ID | Decision | Status | Rationale | Sources | Impact |
|---|---|---|---|---|---|
| PLN-DEC-001 | Trade Planner is a Planning specialist | Inherited framework decision — pending package review | Per [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) §8–9; AGF-CAT-005 | SRC-PLN-FW-002, SRC-PLN-FW-001 | Non-user-facing; AUTH-OBSERVE, AUTH-ADVISE, AUTH-PLAN |
| PLN-DEC-002 | Trade Planner has one primary responsibility | Inherited framework decision — pending package review | AGF-MND-001 | SRC-PLN-FW-003 | Single responsibility: create non-executable trade plan |
| PLN-DEC-003 | Trade Planner authority is Observe, Advise, and Plan only | Inherited framework decision — pending package review | Per [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) §7 | SRC-PLN-FW-007 | Cannot validate, orchestrate, write, or execute |
| PLN-DEC-004 | Trade Planner cannot validate Risk | Inherited framework decision — pending package review | Risk validation is owned by Risk Agent (AGT-RSK-001) | SRC-PLN-FW-002, SRC-PLN-FW-007 | Risk outcomes from Risk Agent only |
| PLN-DEC-005 | Trade Planner cannot execute | Inherited framework decision — pending package review | AUTH-EXECUTE prohibited in Phase 4 | SRC-PLN-FW-002, SRC-PLN-FW-007 | No broker access, order placement, or execution |
| PLN-DEC-006 | Planning Manifest governs policy/rule admission | Provisional | Planning Manifest is the source of truth for admitted planning policies | SRC-PLN-FW-003 | No planning without manifest admission |
| PLN-DEC-007 | Trade Plan is non-executable | Inherited framework decision — pending package review | AUTH-PLAN does not imply AUTH-EXECUTE | SRC-PLN-FW-002 | Plan is not an order |
| PLN-DEC-008 | Risk VETO blocks planning | Provisional | VETO is binding for exact proposal version; unchanged proposal cannot be planned | SRC-PLN-FW-003 | No planning for vetoed proposal |
| PLN-DEC-009 | Communication, Lifecycle, and Priority are referenced, not redefined | Inherited framework decision — pending package review | These are owned by their respective Wave 1 documents | SRC-PLN-FW-001 through SRC-PLN-FW-007 | Planner spec references shared contracts |
| PLN-DEC-010 | Delegation transfers work, not authority | Inherited framework decision — pending package review | Per [AGENT_COMMUNICATION.md](../../Agent_Framework/AGENT_COMMUNICATION.md) §12 | SRC-PLN-FW-006, SRC-PLN-FW-007 | Planner does not inherit Chief authority |

**Standards/evidence:** AGF-GOV-001 through AGF-GOV-012. [SRC-PLN-FW-003]

---

## 41. Source, Policy, Plan, and Evidence Register

### A. Controlling Design Sources

| Source ID | Organization/owner | Source/version | Type | Applied sections | Access date |
|---|---|---|---|---|---|
| SRC-PLN-FW-001 | AI Trading Copilot | [Agent Framework README](../../Agent_Framework/README.md) — v0.1.0 Draft | Wave 1 Framework | §§1–3, 6, 10, 17, 28, 30 | 2026-07-30 |
| SRC-PLN-FW-002 | AI Trading Copilot | [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md) — v0.1.0 Draft | Wave 1 Framework | §§1–9, 14, 16, 19–20, 30 | 2026-07-30 |
| SRC-PLN-FW-003 | AI Trading Copilot | [AGENT_STANDARDS.md](../../Agent_Framework/AGENT_STANDARDS.md) — v0.1.0 Draft | Wave 1 Framework | §§1–29 | 2026-07-30 |
| SRC-PLN-FW-004 | AI Trading Copilot | [AGENT_TEMPLATES.md](../../Agent_Framework/AGENT_TEMPLATES.md) — v0.1.0 Draft | Wave 1 Framework | All sections | 2026-07-30 |
| SRC-PLN-FW-005 | AI Trading Copilot | [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) — v0.1.0 Draft | Wave 1 Framework | §§18, 21, 24–26 | 2026-07-30 |
| SRC-PLN-FW-006 | AI Trading Copilot | [AGENT_COMMUNICATION.md](../../Agent_Framework/AGENT_COMMUNICATION.md) — v0.1.0 Draft | Wave 1 Framework | §§19, 22–23 | 2026-07-30 |
| SRC-PLN-FW-007 | AI Trading Copilot | [AGENT_PRIORITY.md](../../Agent_Framework/AGENT_PRIORITY.md) — v0.1.0 Draft | Wave 1 Framework | §§8–9, 21, 30 | 2026-07-30 |
| SRC-PLN-ARC-001 | AI Trading Copilot | [AI_ARCHITECTURE.md](../../ai_architecture/AI_ARCHITECTURE.md) — Living | Phase 3 Architecture | §30 | 2026-07-30 |
| SRC-PLN-ARC-002 | AI Trading Copilot | [SYSTEM_DESIGN.md](../../ai_architecture/SYSTEM_DESIGN.md) — v0.1.0 | Phase 3 Architecture | §1 | 2026-07-30 |
| SRC-PLN-ARC-003 | AI Trading Copilot | [AGENT_ARCHITECTURE.md](../../ai_architecture/AGENT_ARCHITECTURE.md) — Living | Phase 3 Architecture | §1, §30 | 2026-07-30 |
| SRC-PLN-ARC-004 | AI Trading Copilot | [WORKFLOW_ENGINE.md](../../ai_architecture/WORKFLOW_ENGINE.md) — Living | Phase 3 Architecture | §18, §24 | 2026-07-30 |
| SRC-PLN-ARC-005 | AI Trading Copilot | [EXECUTION_PIPELINE.md](../../ai_architecture/EXECUTION_PIPELINE.md) — Living | Phase 3 Architecture | §24 | 2026-07-30 |
| SRC-PLN-ARC-006 | AI Trading Copilot | [DATA_MODEL.md](../../ai_architecture/DATA_MODEL.md) — Living | Phase 3 Architecture | §12, §16 | 2026-07-30 |
| SRC-PLN-ARC-007 | AI Trading Copilot | [PROMPT_ARCHITECTURE.md](../../ai_architecture/PROMPT_ARCHITECTURE.md) — Living | Phase 3 Architecture | §17 | 2026-07-30 |
| SRC-PLN-ARC-008 | AI Trading Copilot | [TOOL_ARCHITECTURE.md](../../ai_architecture/TOOL_ARCHITECTURE.md) — Living | Phase 3 Architecture | §15 | 2026-07-30 |
| SRC-PLN-ARC-009 | AI Trading Copilot | [MEMORY_ARCHITECTURE.md](../../ai_architecture/MEMORY_ARCHITECTURE.md) — Living | Phase 3 Architecture | §16, §30 | 2026-07-30 |
| SRC-PLN-ARC-010 | AI Trading Copilot | [LOGGING.md](../../ai_architecture/LOGGING.md) — Living | Phase 3 Architecture | §25 | 2026-07-30 |
| SRC-PLN-ARC-011 | AI Trading Copilot | [SECURITY.md](../../ai_architecture/SECURITY.md) — Living | Phase 3 Architecture | §27 | 2026-07-30 |
| SRC-PLN-KB-001 | AI Trading Copilot | [Chief Agent AGENT_SPEC.md](../Chief_Agent/AGENT_SPEC.md) — v0.1.0 Draft | Specialist Agent | §§7, 10, 11 | 2026-07-30 |
| SRC-PLN-KB-002 | AI Trading Copilot | [Risk Agent AGENT_SPEC.md](../Risk_Agent/AGENT_SPEC.md) — v0.1.0 Draft | Specialist Agent | §§1–10 | 2026-07-30 |
| SRC-PLN-KB-003 | AI Trading Copilot | [Decision_Engine.md](../../knowledge_base/master/Decision_Engine.md) — Draft | Project Governance | §§21, 23 | 2026-07-30 |

### B. Candidate Static Planning References

| Source ID | Source/version | Permitted stable-reference role | Prohibited runtime use | Inspection status |
|---|---|---|---|---|
| SRC-PLN-REF-001 | [MASTER_STRATEGIES.md](../../knowledge_base/master/MASTER_STRATEGIES.md) — Draft | Candidate strategy reference | Not runtime-approved strategy | Inspected |
| SRC-PLN-REF-002 | [MASTER_RISK.md](../../knowledge_base/master/MASTER_RISK.md) — Draft | Candidate risk reference | Not runtime-approved risk | Inspected |
| SRC-PLN-REF-003 | [MASTER_GREEKS.md](../../knowledge_base/master/MASTER_GREEKS.md) — Draft | Candidate Greeks reference | Not runtime-approved Greeks | Inspected |
| SRC-PLN-REF-004 | [MASTER_VOLATILITY.md](../../knowledge_base/master/MASTER_VOLATILITY.md) — Draft | Candidate volatility reference | Not runtime-approved volatility | Inspected |
| SRC-PLN-REF-005 | [MASTER_MARKET_MECHANICS.md](../../knowledge_base/master/MASTER_MARKET_MECHANICS.md) — Draft | Candidate market mechanics reference | Not runtime-approved mechanics | Inspected |
| SRC-PLN-REF-006 | [MASTER_FORMULAS.md](../../knowledge_base/master/MASTER_FORMULAS.md) — Draft | Candidate formula reference | Not runtime-approved formula | Inspected |
| SRC-PLN-REF-007 | [MASTER_TRADING_CHECKLISTS.md](../../knowledge_base/master/MASTER_TRADING_CHECKLISTS.md) — Draft | Candidate checklist reference | Not runtime-approved checklist | Inspected |
| SRC-PLN-REF-008 | [PROFESSIONAL_RULES.md](../../knowledge_base/master/PROFESSIONAL_RULES.md) — Draft | Candidate professional rules reference | Not runtime-approved rules | Inspected |
| SRC-PLN-REF-009 | [MASTER_GLOSSARY.md](../../knowledge_base/master/MASTER_GLOSSARY.md) — Draft | Candidate terminology reference | Not runtime-approved definition | Inspected |
| SRC-PLN-REF-010 | [CONTRACT_SPECIFICATIONS.md](../../knowledge_base/indian_market/CONTRACT_SPECIFICATIONS.md) — Draft | Candidate contract spec reference | Not runtime-approved contract spec | Inspected |
| SRC-PLN-REF-011 | [MARGIN.md](../../knowledge_base/indian_market/MARGIN.md) — Draft | Candidate margin reference | Not current margin data | Inspected |
| SRC-PLN-REF-012 | [SETTLEMENT.md](../../knowledge_base/indian_market/SETTLEMENT.md) — Draft | Candidate settlement reference | Not runtime-approved settlement rules | Inspected |
| SRC-PLN-REF-013 | [REGULATORY.md](../../knowledge_base/indian_market/REGULATORY.md) — Draft | Candidate regulatory reference | Not runtime-approved regulatory rules | Inspected |

### C. Deferred Runtime Planning and Evidence Classes

| Capability class | Deferred to | Current status |
|---|---|---|
| Planning Policy Registry | Phase 5 | DEFERRED |
| Approved Planning Manifest | Phase 5 | DEFERRED |
| Approved sizing/allocation registry | Phase 5 | DEFERRED |
| Approved entry/exit/invalidation/adjustment registry | Phase 5 | DEFERRED |
| Approved order-intent policy | Phase 5 | DEFERRED |
| Approved Strategy Results | Phase 5 | DEFERRED |
| Approved Risk Results | Phase 5 | DEFERRED |
| Approved Market Results | Phase 5 | DEFERRED |
| Approved Greeks Results | Phase 5 | DEFERRED |
| Approved Volatility Results | Phase 5 | DEFERRED |
| Approved Portfolio Results or constraints | Phase 5 | DEFERRED |
| Approved margin/collateral evidence | Phase 5 | DEFERRED |
| Approved liquidity evidence | Phase 5 | DEFERRED |
| Approved instrument/contract masters | Phase 5 | DEFERRED |
| Approved trading calendar | Phase 5 | DEFERRED |
| Approved Planning Engine | Phase 5 | DEFERRED |
| Approved Sizing Engine | Phase 5 | DEFERRED |
| Approved validation services | Phase 5 | DEFERRED |
| Future broker and execution adapters | Separate future governance | DEFERRED |

---

## 42. Source Gaps and Open Decisions

### Missing internal sources

| Gap ID | Expected source | Expected path | Gap treatment |
|---|---|---|---|
| GAP-PLN-001 | Canonical Agent Framework path | agents/Agent_Framework/ | Framework exists at root-level `Agent_Framework/`; canonical path does not exist. Blocking repository GAP. |
| GAP-PLN-002 | Planning Policy Registry | Not yet created | Deferred to Phase 5. |
| GAP-PLN-003 | Planning Manifest | Not yet created | Deferred to Phase 5. |
| GAP-PLN-004 | Sizing/allocation policy registry | Not yet created | Deferred to Phase 5. |
| GAP-PLN-005 | Entry/exit/invalidation/adjustment policy registry | Not yet created | Deferred to Phase 5. |
| GAP-PLN-006 | Order-intent policy | Not yet created | Deferred to Phase 5. |
| GAP-PLN-007 | Exact Strategy-to-Planner contract | Not yet created | Deferred to Phase 5. |
| GAP-PLN-008 | Exact Risk-to-Planner contract | Not yet created | Deferred to Phase 5. |
| GAP-PLN-009 | Exact Market-to-Planner contract | Not yet created | Deferred to Phase 5. |
| GAP-PLN-010 | Exact Greeks-to-Planner contract | Not yet created | Deferred to Phase 5. |
| GAP-PLN-011 | Exact Volatility-to-Planner contract | Not yet created | Deferred to Phase 5. |
| GAP-PLN-012 | Exact Portfolio-to-Planner contract | Not yet created | Deferred to Phase 5. |
| GAP-PLN-013 | Portfolio Agent package | Not yet created | Deferred to Phase 5. |
| GAP-PLN-014 | Proposal identity/version/hash service | Not yet created | Deferred to Phase 5. |
| GAP-PLN-015 | Plan identity/version/hash service | Not yet created | Deferred to Phase 5. |
| GAP-PLN-016 | Portfolio-constraint service | Not yet created | Deferred to Phase 5. |
| GAP-PLN-017 | Margin/collateral service | Not yet created | Deferred to Phase 5. |
| GAP-PLN-018 | Liquidity service | Not yet created | Deferred to Phase 5. |
| GAP-PLN-019 | Instrument or contract master | Not yet created | Deferred to Phase 5. |
| GAP-PLN-020 | Trading calendar | Not yet created | Deferred to Phase 5. |
| GAP-PLN-021 | Production sizing, rounding, entry, exit, stop, target, adjustment, slippage, and validity rules | Not yet created | Deferred to Phase 5. |
| GAP-PLN-022 | Planning Engine | Not yet created | Deferred to Phase 5. |
| GAP-PLN-023 | Sizing Engine | Not yet created | Deferred to Phase 5. |
| GAP-PLN-024 | Exact Chief Clarification transport | Not yet created | Blocking GAP. |
| GAP-PLN-025 | Exact Chief Status transport | Not yet created | Blocking GAP. |
| GAP-PLN-026 | Runtime schemas | Not yet created | Deferred to Phase 5. |
| GAP-PLN-027 | Tools and model/provider decisions | Not yet created | Deferred to Phase 5. |
| GAP-PLN-028 | Independent validators | Not yet created | Deferred to Phase 5. |
| GAP-PLN-029 | Audit backend | Not yet created | Deferred to Phase 5. |
| GAP-PLN-030 | Human-approval service | Not yet created | Deferred to Phase 5. |
| GAP-PLN-031 | Broker integration | Not yet created | Deferred to Phase 5 or later. |
| GAP-PLN-032 | Execution workflow | Not yet created | Deferred to Phase 5 or later. |
| GAP-PLN-033 | Test harness and CI | Not yet created | Deferred to Phase 5. |
| GAP-PLN-034 | Independent architecture review | Not yet performed | Required. |
| GAP-PLN-035 | Independent planning-governance review | Not yet performed | Required. |
| GAP-PLN-036 | Independent risk-governance review | Not yet performed | Required. |
| GAP-PLN-037 | Independent options-domain review | Not yet performed | Required. |
| GAP-PLN-038 | Independent portfolio-governance review | Not yet performed | Required. |
| GAP-PLN-039 | Independent market-data-governance review | Not yet performed | Required. |
| GAP-PLN-040 | Independent execution-security review | Not yet performed | Required. |
| GAP-PLN-041 | Independent security review | Not yet performed | Required. |
| GAP-PLN-042 | Unresolved links or rendering | Not yet validated | Required. |
| GAP-PLN-043 | Unverified Git scope | Not yet verified | Required. |

### Open decisions

| Decision ID | Type | Owner | Impact | Safe interim behaviour | Review trigger | Status |
|---|---|---|---|---|---|---|
| OPN-PLN-001 | Tool IDs and runtime tool-set | Phase 5 Tool Registry | Tool access undefined | Capability classes defined in §26 | Phase 5 Tool Registry approval | OPEN |
| OPN-PLN-002 | Numerical budgets | Phase 5 Runtime Profile | Production values unknown | Categories defined; values marked DEFERRED | Phase 5 runtime benchmarking | OPEN |
| OPN-PLN-003 | Model/provider selection | Phase 5 Runtime | Model unselected | Framework-neutral contracts defined | Runtime architecture | OPEN |
| OPN-PLN-004 | Planning Policy Registry and Manifest | Phase 5 Planning Governance | No runtime policy/rule approval | Logical policy/rule governance defined in §§12, 16–24 | Phase 5 Planning Policy Registry | OPEN |
| OPN-PLN-005 | Chief Clarification and Status transport | Phase 5 Communication | Clarification/Status have no exact Chief input contract mapping | Logical outputs defined; runtime transport is a blocking GAP | Phase 5 Communication contract | OPEN |

All OPEN decisions have a named owner and review trigger. No decision is unowned.

---

## 43. Known Limitations

| Limitation | Effect | Safe behaviour | Review trigger | Owner |
|---|---|---|---|---|
| Specification only; no runtime implementation | Cannot execute or test Planner behaviour | Contracts and rules documented but untested at runtime | Phase 5 implementation | AI Agent Architecture |
| No assigned tools | Cannot perform contract selection, sizing, etc. | Capability classes defined; safe deferral to Phase 5 | Phase 5 Tool Registry | AI Agent Architecture |
| No Planning Policy Registry or Manifest | No runtime planning-policy/rule approval | Logical policy/rule governance defined; no planning without manifest admission | Phase 5 Planning Policy Registry | AI Agent Architecture |
| No Planning or Sizing Engine | No production planning or sizing | Planning and sizing requirements defined; engines deferred to Phase 5 | Phase 5 Planning Engine | AI Agent Architecture |
| No market-data integration | No market data retrieval capability | Consumes upstream evidence from Market Agent | Phase 4 → Phase 5 transition | AI Agent Architecture |
| No execution authority | Cannot place orders or perform any execution | Explicitly prohibited; no-execution statement in every output | Phase 4 → Phase 5 transition | AI Agent Architecture |
| Specialist specifications not fully approved | Cannot validate Planner-specialist integration | Contracts defined against canonical Agent IDs and planned paths | Individual specialist specification approvals | AI Agent Architecture |
| Budgets not calibrated | Production numerical thresholds unknown | Categories defined; values marked DEFERRED | Phase 5 runtime benchmarking | Phase 5 Runtime |
| Logical schemas only | No serialization format or transport defined | Contracts are framework-neutral logical definitions | Phase 5 runtime architecture | Phase 5 Runtime |
| System prompt not runtime-validated | SYSTEM_PROMPT.md exists as Draft but has not been assembled or executed | Canonical prompt, trust blocks, variables and boundaries are documented | Phase 5 prompt assembly and independent prompt/security review | AI Agent Architecture |
| Tests not executed | TEST_CASES.md contains 119 logical records but none has run | Static coverage and traceability are documented; all records remain NOT_EXECUTED | Phase 5 test harness, CI and runtime execution | AI Agent Architecture |
| Model/provider unselected | No model assigned to Planner | Framework-neutral contracts prevent lock-in | Phase 5 runtime architecture | Phase 5 Runtime |
| Canonical Agent Framework path mismatch | Framework at root-level `Agent_Framework/` not `agents/Agent_Framework/` | All framework links use `../../Agent_Framework/` from `agents/Trade_Planner_Agent/` | Repository path reconciliation | AI Agent Architecture |
| Chief Clarification and Status transport absent | Clarification and Status outputs cannot be delivered at runtime | Logical outputs defined; runtime transport is a blocking GAP | Phase 5 Communication contract | AI Agent Architecture |
| Portfolio Agent package absent | Portfolio-constraint review cannot be verified | Logical portfolio contracts defined; Portfolio package required | Portfolio Agent specification | AI Agent Architecture |

**Standards/evidence:** AGF-UNC-001 through AGF-UNC-010; AGF-GOV-001 through AGF-GOV-012. [SRC-PLN-FW-003]

---

## 44. Acceptance Criteria

| Complete | Criterion | Evidence |
|---|---|---|
| ☐ | Unique identity (AGT-PLN-001) | §2 of this specification; registry uniqueness |
| ☐ | One primary responsibility | §3 of this specification |
| ☐ | Exclusions mapped to canonical Agent IDs | §5 of this specification |
| ☐ | Category aligned (AGF-CAT-005 — Planning) | §6 of this specification |
| ☐ | Authority exactly aligned (AUTH-OBSERVE, AUTH-ADVISE, AUTH-PLAN) | §§8–9 of this specification |
| ☐ | AUTH-EXECUTE prohibited | §9 of this specification |
| ☐ | No specialist authority inherited | §§5, 9 of this specification |
| ☐ | All inputs/outputs documented | §§10–11 of this specification |
| ☐ | Communication mapped | §30 of this specification |
| ☐ | Lifecycle referenced (not redefined) | §29 of this specification |
| ☐ | Risk handling complete | §32 of this specification |
| ☐ | Approval creates no authority | §24, §33 of this specification |
| ☐ | Minimum context | §25 of this specification |
| ☐ | Tools safely deferred to Phase 5 | §26 of this specification |
| ☐ | No direct persistent mutation | §27 of this specification |
| ☐ | Failures/escalations complete | §34 of this specification |
| ☐ | Observability and security requirements documented; independent verification pending | §§35, 37; runtime and security-review evidence still pending |
| ☐ | All 21 Standards families mapped | §39 of this specification |
| ☐ | Source IDs are internally consistent and repository sources resolve | §41; repository resolution remains pending |
| ☐ | Open decisions owned | §42 of this specification |
| ☐ | No unresolved normal placeholders | All placeholders are marked DEFERRED or replaced |
| ☐ | Valid links (relative paths resolve from agents/Trade_Planner_Agent/) | Repository-based automated link check required |
| ☐ | No private reasoning requirement | Observable evidence only; no private reasoning in contracts |
| ☐ | No live execution | §§9, 11, 32, 35 consistently prohibit execution |
| ☐ | Draft retained (v0.1.0, not v1.0.0) | Metadata and §45 |

---

## 45. Version History

| Version | Date | Status | Changes | Approval |
|---|---|---|---|---|
| v0.1.0 | 2026-08-05 | Draft | Corrected Trade Planner specification with explicit plan-status/terminality model, clarified Advise versus Plan authority, corrected abstention semantics, current prompt/test references, and preserved external gaps. | Pending repository validation and independent architecture, planning-governance, risk-governance, options-domain, portfolio-governance, market-data-governance, execution-security, security, and consistency review. |

---

## 46. Trade Planning Agent Addendum

### Planning Domain

The Trade Planner Agent's bounded domain is the construction of non-executable, versioned trade plans from admitted strategy candidates, Risk decisions, market evidence, Greeks, volatility, portfolio constraints, and planning policies.

### Policy and Rule Governance

- All planning policies, sizing rules, entry/exit rules, invalidation rules, adjustment rules, and order-intent rules must be explicitly admitted by the Planning Manifest.
- No policy, rule, or threshold is assumed approved merely because it appears in a static repository file, book, or prompt.
- The Trade Planner must preserve policy provenance, strategy evidence, Risk decisions, market evidence, conventions, assumptions, and limitations in every output.

### Uncertainty

- `confidence_status=NOT_CALIBRATED` is the default confidence status in Phase 4.
- No numerical confidence, accuracy, or precision claim may be made without an approved calibration method.
- Assumptions, limitations, conflicts, missing evidence, stale evidence, and policy warnings must be explicitly disclosed.

### Prohibited Final Decisions

- The Trade Planner must not make strategy decisions, Risk decisions, portfolio decisions, policy changes, broker instructions, order transmissions, or execution decisions.
- A Trade Plan is not an order.
- A plan does not authorize execution.
- A plan does not reserve capital.
- A plan does not mutate portfolio state.
- A plan does not create a broker instruction.
- Risk PASS does not grant execution.
- VETO blocks planning for the exact proposal version.
- An unchanged vetoed proposal cannot be renamed and replanned.
- A materially revised proposal requires a new version and complete Risk revalidation.
### Documentation Consistency Status

The four-file package is documentation-corrected at `v0.1.0 Draft`. This status does not establish runtime behaviour, policy approval, numerical accuracy, security effectiveness, portfolio approval, broker readiness, order readiness, execution readiness or Phase 4 freeze eligibility.
