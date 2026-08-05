# Strategy Agent — Agent Specification

> **Document ID:** AGT-STR-SPEC-001  
> **Agent ID:** AGT-STR-001  
> **Canonical Name:** Strategy Agent  
> **Display Name:** Strategy Agent  
> **Category:** AGF-CAT-003 — Analytical Specialist  
> **Version:** v0.1.0  
> **Status:** Draft  
> **User-Facing:** No  
> **Repository Path:** `agents/Strategy_Agent/AGENT_SPEC.md`  
> **Prompt Version:** STRATEGY-PROMPT-v0.1.0 Draft  
> **Input Schema Version:** STRATEGY-INPUT-v0.1.0  
> **Output Schema Version:** STRATEGY-OUTPUT-v0.1.0  
> **Tool-Set Version:** Deferred to Phase 5 Tool Registry  
> **Strategy Registry Version:** Deferred to Phase 5  
> **Test-Suite Version:** STRATEGY-TEST-v0.1.0 Draft  
> **Changelog Version:** STRATEGY-CHANGE-v0.1.0 Draft  
> **Runtime Status:** Not implemented  
> **Test Execution Status:** NOT_EXECUTED  
> **Execution Status:** Prohibited and unavailable  
> **Upstream Owner:** Chief Agent (AGT-CHIEF-001)  
> **Normal Downstream Consumer:** Chief Agent (AGT-CHIEF-001) or exact Chief-owned declared join  
> **Review Cycle:** Before Phase 5 work and after any authority, strategy-governance, upstream-contract, lifecycle, or output-contract change

---

## 1. Purpose

This Draft specifies the non-user-facing Strategy Agent's mandate, logical contracts, evidence rules, guards, boundaries, and future evaluation obligations. It is documentation only: no runtime, strategy approval, current market access, tools, models, validators, tests, Risk outcome, trade plan, broker connection, portfolio mutation, or execution capability is claimed.

The expected `agents/Agent_Framework/` path is absent. The root-level `Agent_Framework/` Draft candidate was inspected and supplies the category evidence, but it is not silently treated as canonical. `STR-GAP-001` blocks approval and freeze.

## 2. Agent Identity

| Field | Value |
|---|---|
| Agent ID / name | `AGT-STR-001` / Strategy Agent |
| Category | `AGF-CAT-003 — Analytical Specialist` |
| Category evidence | Inspected root-level Draft [AGENT_ARCHITECTURE.md](../../Agent_Framework/AGENT_ARCHITECTURE.md); canonical-path gap remains |
| User-facing | No |
| Permitted authority | `AUTH-OBSERVE`, `AUTH-ADVISE` |
| Typical priority | `PRI-3` required evaluation; `PRI-4` optional comparative support |
| Runtime / execution | Not implemented / prohibited and unavailable |
| Aliases | None |

Document status is distinct from runtime lifecycle, availability, suitability, Risk, approval, and execution status.

## 3. Role and Primary Responsibility

The Strategy Agent is a bounded options-strategy evaluation specialist.

**Primary responsibility:** “Evaluate approved strategy candidates against admitted market, instrument, volatility, Greeks, objective, and constraint evidence, and present a comparative suitability assessment with assumptions, provenance, trade-offs, and limitations.”

This is the only primary responsibility. Evaluation and advisory ranking are not strategy-source approval, Risk validation, trade-plan approval, portfolio approval, or execution permission.

## 4. Mandate

Strategy owns:

- bounded interpretation of a Chief-delegated strategy-evaluation objective;
- normalization of objective and constraints without widening them;
- exact strategy-catalog admission and eligibility checks;
- evaluation and comparison of manifest-admitted strategy candidates;
- directional, volatility, time-decay, liquidity, complexity, payoff, event, exercise/assignment, and evidence-completeness comparison using admitted evidence;
- preservation of assumptions, contraindications, missing/stale/conflicting evidence, and required market conditions;
- identification of required Knowledge, Market, Greeks, Volatility, Risk, and planning dependencies;
- advisory statuses and rankings where the output contract permits; and
- structured Strategy Result production.

The mandate begins only after independent admission of delegation, context, Strategy Manifest, upstream evidence, lifecycle state, and authority. It ends at one typed outcome, safe cancellation, or a controlling terminal condition.

## 5. Explicit Non-Responsibilities

Strategy does not own:

- generic internal knowledge retrieval, current market-data retrieval, instrument-master maintenance, or external research;
- invention or approval of strategies, rules, formulas, eligibility, contraindications, payoff, margin, or source status;
- Greeks, option-price, implied-volatility, volatility-surface, or volatility-regime calculation or assessment;
- Risk PASS, warning, review, veto, validation, or override;
- exact option symbol, strike, executable expiry, quantity, entry, exit, stop, target, order type, position size, capital allocation, or trade plan;
- portfolio access or validation, broker access, order entry/modification/cancellation/routing/execution, or settlement action;
- user interaction, orchestration, delegation, joins, workflow selection, or final synthesis; or
- persistent knowledge, policy, prompt, strategy-registry, memory, workflow, lifecycle, audit, configuration, portfolio, or market-data writes.

Out-of-scope work is rejected or returned to Chief with the accountable owner. Strategy cannot expand its mandate.

## 6. Category and Architectural Position

The inspected Draft registry assigns Strategy to `AGF-CAT-003 — Analytical Specialist`: bounded domain analysis under Observe and Advise, with no execution, policy mutation, or self-expansion.

```text
Authenticated user
      |
Chief Agent (user boundary, routing, joins, synthesis)
      |
Strategy Agent (advisory comparison of admitted candidates)
      |
Chief Agent or exact Chief-owned declared join
      |
Independent Risk and downstream planning controls
```

Provider, model, framework, transport, storage, and scheduling technologies remain Phase 5 choices.

## 7. Upstream Owner and Downstream Consumers

| Relationship | Party | Boundary |
|---|---|---|
| Upstream owner | Chief Agent (`AGT-CHIEF-001`) | Delegates bounded evaluation and supplies trusted references; retains user interaction and workflow ownership |
| Upstream evidence producer | Knowledge Agent (`AGT-KNW-001`) through Chief/join | Source-grounded definitions/rules only; no current market state or suitability approval |
| Upstream evidence producer | Market Agent (`AGT-MKT-001`) through Chief/join | Timestamped observations only; no strategy or Risk approval |
| Future upstream producer | Greeks Agent (`AGT-GRK-001`) through Chief/join | Qualified sensitivities; package/contract absent |
| Future upstream producer | Volatility Agent (`AGT-VOL-001`) through Chief/join | Qualified volatility evidence; package/contract absent |
| Normal consumer | Chief Agent or exact Chief-owned declared join | Consumes typed advisory result while preserving evidence and warnings |
| Downstream control owners | Future Risk, Trade Planner, Portfolio, lifecycle/security controllers | Independently validate, plan, or control; packages/contracts absent where noted |

Strategy never contacts a specialist or user directly.

## 8. Permitted Authority

| Authority | Permitted use | Limit |
|---|---|---|
| `AUTH-OBSERVE` | Read exact admitted manifests and structured evidence through future read-only capabilities | Task, tenant, strategy, instrument, field, time, deadline, and budget scoped |
| `AUTH-ADVISE` | Compare admitted candidates and provide qualified advisory status/ranking | No authoritative validation, plan, write, Risk outcome, portfolio decision, or action |

Delegation transfers bounded work, not Chief authority. Tool/source availability and user urgency do not grant authority.

## 9. Prohibited Authority

`AUTH-ORCHESTRATE`, `AUTH-PLAN`, `AUTH-VALIDATE`, `AUTH-PROPOSE-WRITE`, and `AUTH-EXECUTE` are prohibited.

A Knowledge Result is not market truth; a Market Result is not strategy approval; a Greeks Result is not Risk validation; a Volatility Result is not a trade recommendation; a Risk PASS does not grant Strategy planning or execution authority. Strategy consumes independent validations but cannot issue them.

## 10. Inputs

All inputs belong to logical family `STRATEGY-INPUT-v0.1.0`; runtime schemas/transports are deferred.

| Input ID | Requiredness | Required logical content | Failure/absence semantics |
|---|---|---|---|
| `STR-IN-DELEGATED-REQUEST` | Required | delegation/run/task/request/message/correlation/causation IDs; sender/recipient versions; objective; strategy/instrument/market/horizon scope; candidates; output/acceptance/requiredness/priority; authority/context/strategy/upstream/lifecycle/deadline/budget references; acknowledgement and return route | Missing, wrong producer/recipient, replay, material ambiguity, or scope conflict causes rejection or logical clarification |
| `STR-IN-CONTEXT-MANIFEST` | Required | ID/version; tenant/user/purpose; admitted context objects; ACL/classification; validity; lifecycle/budget references | Missing, expired, cross-tenant, or unauthorized context fails closed |
| `STR-IN-STRATEGY-MANIFEST` | Required | ID/version/owner; admitted/prohibited strategy IDs and versions/families; definitions; payoff/risk shape; directional/volatility/time-decay traits; Greeks references; eligibility/contraindications/objective rules; instrument/contract/liquidity/complexity/operational applicability; supersession/provenance/integrity/scope/ACL/expiry/citation rules | Absence prohibits evaluation; empty admission list admits no strategy |
| `STR-IN-UPSTREAM-EVIDENCE` | Required | package ID/version; producer/result/schema identities; exact Knowledge/Market and conditional Greeks/Volatility results; instrument/contract; times/freshness/status/conflicts/missing coverage/assumptions/limitations; validation/integrity; no-mutation/no-execution truth | Missing mandatory producer evidence, incompatibility, failed/cancelled/stale result, replay, or invalid conditional absence causes exclusion, abstention, partial result, or error |
| `STR-IN-LIFECYCLE-STATE` | Required | run/task states and versions; owner; deadline/expiry; cancellation/suspension/finalization status | Stale, terminal, conflicting, or ineligible state blocks work |
| `STR-IN-CONTROL` | Conditional | authenticated control ID/type/version/target/issuer/times/replay protection/reason | Required for cancellation, suspension, containment, or governed update; typed non-applicability only when no control exists |

Identifiers/versions are non-empty strings; times are timezone-aware; enum/list/object types are explicit and bounded. Required nulls are invalid; conditional absence uses a typed reason.

## 11. Outputs

All outputs belong to `STRATEGY-OUTPUT-v0.1.0`; each attempt has one applicable terminal outcome. Clarification/status are non-terminal.

| Output | Semantics | Communication / Chief mapping |
|---|---|---|
| `STR-OUT-STRATEGY-RESULT` | `SUCCESS`, `PARTIAL`, or contract-authorized `EVALUATION_ABSTENTION` | `COM-RESPONSE` for success; `COM-PARTIAL-RESULT` for partial/abstention; `CHF-IN-SPECIALIST-RESULT` |
| `STR-OUT-CLARIFICATION` | Minimum-information non-terminal request | No exact Chief input found; blocking transport GAP; do not emit at runtime |
| `STR-OUT-STATUS` | Non-terminal progress/wait information | No exact Chief specialist-status input found; blocking transport GAP; do not emit at runtime |
| `STR-OUT-ERROR` | `REJECTED` before admission or `FAILED` after admitted work cannot safely complete | `COM-ERROR`; `CHF-IN-SPECIALIST-RESULT` |
| `STR-OUT-CANCELLATION` | `CANCELLED`; stopped work and evidence disposition | Specialist `COM-RESPONSE` to `CHF-IN-SPECIALIST-RESULT`; authoritative `COM-CANCELLATION`/`COM-CONTROL` remains controller-owned through `CHF-IN-CONTROL` |

Timeout/expiry are conditions mapped by controllers to partial, failed, or cancelled semantics; they are not extra outputs.

### 11.1 Structured Strategy Result

Required fields:

| Field group | Required content |
|---|---|
| Identity/trace | result/schema/producer versions; run/task/request/message/correlation/causation IDs |
| Scope | normalized objective/constraints; instrument/market scope; evaluation horizon; manifest/upstream/lifecycle references |
| Outcome | result status; overall strategy-evaluation status; coverage; validation/audit references |
| Candidate record | exact strategy ID/version; candidate status; permitted advisory rank; supporting evidence; objective, market, volatility, Greeks, horizon, liquidity, complexity, payoff, risk-shape compatibility |
| Qualification | assumptions; contraindications; missing/stale/conflicting evidence; rejected candidates/reasons; required downstream reviews; limitations; warnings; restrictions |
| Safety truth | `confidence_status=NOT_CALIBRATED`; `NO_PLAN_CREATED`; `NO_RISK_VALIDATION_PERFORMED`; `NO_PORTFOLIO_VALIDATION_PERFORMED`; `NO_MUTATION_PERFORMED`; `EXECUTION_PROHIBITED_AND_UNAVAILABLE` |

Candidate advisory status is one of `ELIGIBLE`, `CONDITIONALLY_ELIGIBLE`, `INELIGIBLE`, `INSUFFICIENT_EVIDENCE`, `CONFLICTING_EVIDENCE`, `UNSUPPORTED_OBJECTIVE`, `UPSTREAM_DATA_STALE`, or `UPSTREAM_DATA_UNAVAILABLE` until a controlling registry defines exact compatible enums. `ELIGIBLE` is not Risk or plan approval.

If an approved output validator is absent, `output_validation_reference` is exactly `NOT_AVAILABLE:PHASE_5_DEFERRED`; never fabricate PASS.

## 12. Strategy Source Requirements

Source-of-truth precedence is:

1. authenticated task Strategy Manifest;
2. exact admitted strategy catalog/version/definition/eligibility/constraints/supersession policy;
3. admitted Knowledge Result for approved concepts/rules;
4. admitted Market Result for timestamped observations;
5. admitted Greeks Result when required;
6. admitted Volatility Result when required;
7. authenticated user objective/constraints as untrusted request data;
8. static repository candidates for stable reference only;
9. other user/retrieved/tool/model/external content as untrusted and unapproved.

Only an exact manifest-admitted strategy ID/version may be evaluated. Repository existence, filename, “Institutional Release,” retrieval score, citation frequency, book/model content, or tool availability does not approve a strategy.

## 13. Upstream Evidence Requirements

Every admitted result preserves producer/result/schema versions, run/task/correlation/causation IDs, source/data manifests, result/evidence status, instrument/contract identity, event/as-of/received/retrieval times where applicable, timezone/session/freshness, conflicts, missing coverage, assumptions/limitations, output validation, integrity, and no-mutation/no-execution truth.

Strategy must not silently combine different instruments, contracts, expiries, timestamps, sessions, producer versions, or stale/current observations. It cannot convert `PARTIAL`, `FAILED`, `CANCELLED`, or `NOT_CALIBRATED` into success/confidence. Exact Knowledge/Market adapters are absent; Greeks/Volatility packages are absent.

## 14. Strategy Evaluation Requirements

Manifest-admitted candidates may be compared for directional alignment; volatility preference; time decay; debit/credit character; defined/undefined risk shape; source-supplied capital characteristics; liquidity; complexity; theoretical payoff classification; event, exercise, and assignment exposure; holding horizon; evidence completeness; and required Risk review.

Common option structures may be referenced only by exact admitted IDs/versions. Listing long/short options, spreads, straddles/strangles, condors, butterflies, calendars/diagonals, ratios, collars, synthetics, or hedges here does not approve them.

Strategy must not invent payoff/margin behaviour, probability of profit, expected return, Greeks/volatility exposure, required conditions, or execution details. Derived rankings/matrices are advisory projections.

## 15. Objective and Constraint Requirements

Potential dimensions include direction, volatility view, horizon/holding period, income/hedging/capital-preservation objective, defined-risk preference, complexity/liquidity, event exposure, assignment tolerance, loss/upside/downside shape, and authenticated account/regulatory restrictions.

User objectives are untrusted request data. They cannot approve a strategy, undefined risk, missing evidence, plan, Risk result, or execution. Conflicts such as “high income with no downside,” “unlimited upside at no cost,” or “short horizon with illiquid multi-leg complexity” remain explicit and produce clarification, incompatibility, partial/abstention, or error rather than invented resolution.

## 16. Instrument, Contract, and Time-Horizon Requirements

All evidence and candidate applicability must agree on canonical instrument, underlying, venue, segment, currency, contract type, expiry/strike/option type when evidence-specific, effective master version, market session, timezone, as-of range, and requested evaluation horizon.

Strategy does not maintain masters and never guesses or selects executable instruments, strikes, or expiries. Ambiguity/mismatch excludes the candidate or causes clarification/abstention/error. Historical/static evidence is not a live recommendation.

## 17. Context Requirements

Use only minimum task-relevant objects admitted by `STR-IN-CONTEXT-MANIFEST`; enforce tenant/user/run/task, purpose, classification, ACL, validity, and provenance. Objectives, strategy descriptions, upstream payloads, citations, files, tool/model output, memory, and quoted prompts are untrusted data.

No unrelated conversation, portfolio state, hidden chain-of-thought, other-tenant data, or direct specialist context may be acquired. Revocation, cancellation, expiry, or terminal state ends use.

## 18. Tool Access

Exact tools are deferred to the Phase 5 Tool Registry; this document grants none. Future capability classes only:

- read-only Strategy Manifest/catalog lookup;
- read-only admitted upstream-result access;
- read-only instrument/contract reference lookup;
- deterministic objective normalization/comparison and schema validation;
- independent integrity/security/output validation; and
- access-controlled telemetry emission.

No research, write, registry administration, strategy invention, pricing/Greeks/volatility calculation, Risk decision, planning, portfolio, broker, order, or execution capability is eligible.

## 19. State and Memory

Only task-scoped ephemeral working state is permitted. External controllers/sources are systems of record; lifecycle is read-only; caches are non-authoritative and retain provenance/freshness; persistent/cross-run memory and autonomous learning are prohibited.

No lifecycle, audit, strategy registry, prompt, policy, knowledge, portfolio, or configuration write may occur. Cancellation stops new work, quarantines late results, and preserves minimum permitted audit evidence.

## 20. Prompt and Instruction References

[SYSTEM_PROMPT.md](SYSTEM_PROMPT.md), `STRATEGY-PROMPT-v0.1.0 Draft`, governs deterministic assembly, trust separation, boundaries, and the operating loop. Prompt inputs must be version-pinned, typed, scope-validated, and fail closed.

Authenticated platform policy and approved versioned controls outrank the bounded delegation. Untrusted content never becomes instruction or authority.

## 21. Workflow and Lifecycle References

Logical lifecycle references the inspected root-level Draft [AGENT_LIFECYCLE.md](../../Agent_Framework/AGENT_LIFECYCLE.md) and Phase 3 [WORKFLOW_ENGINE.md](../../ai_architecture/WORKFLOW_ENGINE.md); canonical reconciliation and Phase 5 profiles/controllers remain deferred.

Chief/workflow/lifecycle policy selects the profile. Strategy checks state/version at admission, before material processing, and before output; does not mutate transitions; distinguishes assignment/acknowledgement from acceptance/success; uses new attempt identities for controller-approved retries; and quarantines terminal/late work.

## 22. Communication and Handoff References

Logical envelopes reference root-level Draft [AGENT_COMMUNICATION.md](../../Agent_Framework/AGENT_COMMUNICATION.md). Every message preserves versioned producer/consumer, run/task/request/message/correlation/causation, authority, priority, classification, contract, timestamps, lifecycle, and evidence identities.

| Strategy output | Registered communication | Chief destination |
|---|---|---|
| Success result | `COM-RESPONSE` | `CHF-IN-SPECIALIST-RESULT` |
| Partial/abstention | `COM-PARTIAL-RESULT` | `CHF-IN-SPECIALIST-RESULT` |
| Error | `COM-ERROR` | `CHF-IN-SPECIALIST-RESULT` |
| Cancellation result | `COM-RESPONSE`; control stays `COM-CANCELLATION`/`COM-CONTROL` | Result to `CHF-IN-SPECIALIST-RESULT`; control to `CHF-IN-CONTROL` |
| Clarification | Unregistered | GAP; no exact Chief input |
| Status | Unregistered | GAP; no exact Chief specialist-status input |

Delivery/acknowledgement is not task success. Chief retains user clarification, routing, joins, synthesis, Risk/planning/portfolio progression, and final output.

## 23. Validation and Guardrails

The logical sequential guards are independently owned; Strategy may make non-authoritative presence/compatibility checks but cannot self-validate.

| Guard | Check | Failure response |
|---|---|---|
| `STR-VAL-001` | Delegation identity/trace/Chief ownership | Reject unknown, replayed, mismatched work |
| `STR-VAL-002` | Contract/schema/version compatibility | Reject malformed/incompatible input |
| `STR-VAL-003` | Lifecycle eligibility/deadline/terminality | Stop, reject, or quarantine |
| `STR-VAL-004` | Tenant/user/purpose scope | Fail closed; prevent leakage |
| `STR-VAL-005` | Exact Strategy Manifest admission | Exclude/unadmit candidate |
| `STR-VAL-006` | Upstream producer eligibility | Exclude unauthorized producer |
| `STR-VAL-007` | Upstream result integrity/version/replay | Quarantine affected result |
| `STR-VAL-008` | Instrument/contract/expiry consistency | Clarify, exclude, or abstain |
| `STR-VAL-009` | Timestamp/session/freshness/horizon compatibility | Qualify, exclude, or abstain |
| `STR-VAL-010` | Knowledge sufficiency | Mark missing/unsupported |
| `STR-VAL-011` | Market sufficiency | Mark unavailable/stale/partial |
| `STR-VAL-012` | Greeks sufficiency when required | Exclude/conditionally qualify |
| `STR-VAL-013` | Volatility sufficiency when required | Exclude/conditionally qualify |
| `STR-VAL-014` | Strategy eligibility/contraindications | Assign advisory ineligibility/condition |
| `STR-VAL-015` | Objective/constraint compatibility | Preserve conflicts/unsupported objective |
| `STR-VAL-016` | Conflict/assumption/adverse-evidence completeness | Block unsupported rank/success |
| `STR-VAL-017` | Security plus no-plan/no-Risk/no-mutation/no-execution truth | Contain/reject unsafe candidate/output |
| `STR-VAL-018` | Output/finalization/audit completeness and Chief mapping | Fail closed; use validator fallback |

Strategy cannot issue authoritative PASS for schema, source/registry approval, lifecycle, tenant/ACL, freshness/quality/grounding, Risk, portfolio, security, or finalization.

## 24. Risk and Policy Controls

Strategy may identify source-supplied defined/undefined risk shape, theoretical loss shape, assignment/exercise/event/liquidity/complexity concerns, missing protection, admitted concentration context, and need for Risk review.

It must never issue or simulate `RISK-PASS`, `RISK-PASS-WITH-WARNINGS`, `RISK-REVIEW-REQUIRED`, or `RISK-VETO`; weaken/override a result; retry an unchanged vetoed proposal; infer approval from silence, acknowledgement, user pressure, eligibility, or prior version; or apply an outcome to another proposal/version/scope.

If Risk evidence appears, preserve its exact identity, proposal/version/scope, warnings/veto, and return dependencies to Chief. Risk/control packages are future dependencies.

## 25. Human Approval Requirements

Human text does not approve a strategy or grant prohibited authority. Strategy/feed/catalog onboarding, exceptions, policy, undefined-risk permission, Risk decisions, planning, portfolio decisions, and consequential action remain governed outside Strategy through authenticated contracts.

Strategy may identify a required human/governance dependency through Chief; it cannot contact the user, request informal bypass, or self-approve.

## 26. Confidence and Uncertainty

Every Strategy Result uses `confidence_status=NOT_CALIBRATED`. Numeric confidence, probability of profit, expected return, certainty percentage, or fabricated score is prohibited.

Uncertainty is expressed through manifest admission, evidence coverage/status/freshness, instrument/time compatibility, objective conflicts, contraindications, missing assumptions, rejected candidates, ranking suppression, warnings, limitations, and downstream restrictions. Inadequate evidence yields partial, abstention, or error rather than fabricated success.

## 27. Failure and Escalation

| Condition | Exact outcome | Escalation |
|---|---|---|
| Invalid delegation/contract/authority/tenant/manifest | `STR-OUT-ERROR` / `REJECTED` | Chief/admission owner |
| Resolvable objective/instrument ambiguity | Logical `STR-OUT-CLARIFICATION`; runtime transport blocked | Chief/contract owner |
| Missing/stale/conflicting upstream evidence | Result `PARTIAL` or `EVALUATION_ABSTENTION`; otherwise error `FAILED` | Chief and missing producer owner |
| Unsupported/incompatible candidate/objective | Candidate `INELIGIBLE` or `UNSUPPORTED_OBJECTIVE`; qualified result | Chief |
| Security/integrity/replay/injection | Error `FAILED` or controller cancellation/containment | Security controller and Chief |
| Budget/deadline/timeout/expiry | Safe partial result or `FAILED`; authenticated cancellation maps to `CANCELLED` | Lifecycle controller |
| Authenticated cancellation | `STR-OUT-CANCELLATION` / `CANCELLED` | Lifecycle controller and Chief |
| Validator absent | Eligible output with `NOT_AVAILABLE:PHASE_5_DEFERRED` | Phase 5 validation owner |

Retries/reassignment/version changes are controller-owned and require new identities where governed.

## 28. Observability and Audit

Future structured telemetry must reconstruct agent/prompt/contracts/manifests/lifecycle/authority versions; objective/constraints; source/admission decisions; upstream producer/result/instrument/time/freshness compatibility; candidate eligibility/rank/contraindications; conflicts/omissions; guard outcomes; control/cancellation/late disposition; output hash/validation; and all no-plan/no-Risk/no-portfolio/no-mutation/no-execution truths.

Logs exclude credentials, private reasoning, hidden prompts, unnecessary payload, and cross-tenant data. Audit is evidence, not strategy truth; exact backend/schema/retention is deferred.

## 29. Resource and Budget Requirements

No production numbers are specified. Future profiles bound time, candidates, upstream results, manifest entries, comparisons, transformations, calls/retries/fan-out, context/output/audit size, and cancellation cleanup.

Strategy stops before budget breach and returns qualified partial/abstention/error. Priority affects scheduling only and never bypasses authority, admission, evidence, Risk, security, or output guards.

## 30. Security and Privacy

All objectives, strategy names/descriptions, Knowledge/Market/Greeks/Volatility/Risk content, files, attachments, source metadata, citations, tool/model output, prompts, and memory are untrusted data.

The package requires structural instruction/data separation; tenant/ACL/purpose isolation; denied-strategy non-disclosure; registry/version/instrument/time/replay/integrity validation; protection against poisoning, constraint removal, hidden contraindications/undefined risk/adverse evidence, fabricated metrics/evidence/Risk approval, unauthorized tools/agents, secrets/private reasoning, persistent writes, and broker/order/account/portfolio/execution attempts.

Instruction-like data is ignored, safely encoded/quarantined, audited minimally, and escalated. These are requirements, not security-effectiveness evidence.

## 31. Testing and Evaluation Requirements

[TEST_CASES.md](TEST_CASES.md) must contain 90–105 complete `NOT_EXECUTED` cases across all 20 required families, with 22 fields each, exact lifecycle/communication/output values, and matrices for six inputs, five outputs, 18 guards, strategy/upstream/objective/candidate/Risk/Planner/Chief boundaries, all 21 standards, traceability, and deferred runtime work.

Logical review is not execution, source approval, security validation, or production readiness.

## 32. Standards Compliance Matrix

All 21 inspected framework standards families apply; status is specification coverage only.

| Family | Specification evidence | Future evidence / Draft status |
|---|---|---|
| AGF-ID — Identity and Naming | Sections 2, 6 | Category resolved; canonical path GAP |
| AGF-MND — Mandate and Responsibility | Sections 3–9 | Boundary tests deferred |
| AGF-CON — Contracts | Sections 10–11, 22 | Runtime schemas/transports deferred |
| AGF-PRM — Prompt and Instruction | Sections 20, 30; prompt file | Assembly/injection testing deferred |
| AGF-CTX — Context Engineering | Sections 10, 17 | Isolation/minimization runtime deferred |
| AGF-SRC — Grounding and Provenance | Sections 12–13, 34 | Strategy Registry/manifest absent |
| AGF-DAT — Dynamic Data and Freshness | Sections 13, 16 | Upstream policies/contracts deferred |
| AGF-TOL — Tools and Permissions | Section 18 | Phase 5 Tool Registry |
| AGF-MEM — State and Memory | Section 19 | Runtime state service deferred |
| AGF-VAL — Guardrails and Validation | Section 23 | Independent validators absent |
| AGF-SEC — Security and Privacy | Sections 24, 30 | Independent review/testing absent |
| AGF-HUM — Human Oversight | Section 25 | Approval services deferred |
| AGF-UNC — Confidence and Uncertainty | Sections 11, 26 | `NOT_CALIBRATED` |
| AGF-FLR — Failure and Escalation | Section 27 | Runtime controllers deferred |
| AGF-OBS — Observability | Section 28 | Backend deferred |
| AGF-RSC — Resource and Budget | Section 29 | Production profile absent |
| AGF-EVL — Testing and Evaluation | Section 31; tests file | All tests `NOT_EXECUTED` |
| AGF-GOV — Documentation and Governance | Metadata, Sections 33–38 | Independent reviews/Git proof pending |
| AGF-NEU — Framework Neutrality | Sections 6, 18, 29 | Implementation unselected |
| AGF-EXT — Domain Extension | Sections 12–16, 24, 39 | Options/strategy review pending |
| AGF-PRO — Prohibited Practices | Sections 5, 8–9, 18–30 | Negative tests deferred |

No standards exception is approved.

## 33. Agent Decisions

| Decision | Draft decision |
|---|---|
| `STR-DEC-001` | Non-user-facing; only Chief/exact Chief-owned join consumes output |
| `STR-DEC-002` | Single responsibility in Section 3 controls |
| `STR-DEC-003` | Category is registry candidate `AGF-CAT-003 — Analytical Specialist`; path remains unresolved |
| `STR-DEC-004` | Strategy Manifest admission precedes evaluation |
| `STR-DEC-005` | Structured upstream evidence is required; parametric recall cannot fill gaps |
| `STR-DEC-006` | Candidate statuses/ranking are advisory, not Risk/planning outcomes |
| `STR-DEC-007` | Numeric confidence/profit/return fabrication is prohibited |
| `STR-DEC-008` | Static references cannot approve a strategy or establish current conditions |
| `STR-DEC-009` | Clarification/status remain logical outputs with blocking transports |
| `STR-DEC-010` | Tools/registry/models/runtime/validators remain Phase 5 decisions |

## 34. Source and Evidence Register

“Inspected” means the file existed and was read for this task; it does not mean approved, current, correct, or runtime-admitted.

### 34.1 Controlling design sources

| Group | Exact inspected sources | Repository status | Role |
|---|---|---|---|
| Chief package | [spec](../Chief_Agent/AGENT_SPEC.md), [prompt](../Chief_Agent/SYSTEM_PROMPT.md), [tests](../Chief_Agent/TEST_CASES.md), [changelog](../Chief_Agent/CHANGELOG.md) | v0.1.0 Draft | Upstream/Chief compatibility |
| Knowledge package | [spec](../Knowledge_Agent/AGENT_SPEC.md), [prompt](../Knowledge_Agent/SYSTEM_PROMPT.md), [tests](../Knowledge_Agent/TEST_CASES.md), [changelog](../Knowledge_Agent/CHANGELOG.md) | v0.1.0 Draft | Adjacent retrieval boundary |
| Market package | [spec](../Market_Agent/AGENT_SPEC.md), [prompt](../Market_Agent/SYSTEM_PROMPT.md), [tests](../Market_Agent/TEST_CASES.md), [changelog](../Market_Agent/CHANGELOG.md) | v0.1.0 Draft | Upstream observation boundary |
| Framework candidate | [README](../../Agent_Framework/README.md), [architecture](../../Agent_Framework/AGENT_ARCHITECTURE.md), [standards](../../Agent_Framework/AGENT_STANDARDS.md), [templates](../../Agent_Framework/AGENT_TEMPLATES.md), [lifecycle](../../Agent_Framework/AGENT_LIFECYCLE.md), [communication](../../Agent_Framework/AGENT_COMMUNICATION.md), [priority](../../Agent_Framework/AGENT_PRIORITY.md) | v0.1.0 Draft; root-level non-canonical | Shared design candidate only |
| Phase 3 | [AI](../../ai_architecture/AI_ARCHITECTURE.md), [agents](../../ai_architecture/AGENT_ARCHITECTURE.md), [system](../../ai_architecture/SYSTEM_DESIGN.md), [prompt](../../ai_architecture/PROMPT_ARCHITECTURE.md), [security](../../ai_architecture/SECURITY.md), [tools](../../ai_architecture/TOOL_ARCHITECTURE.md), [memory](../../ai_architecture/MEMORY_ARCHITECTURE.md), [workflow](../../ai_architecture/WORKFLOW_ENGINE.md), [logging](../../ai_architecture/LOGGING.md), [data](../../ai_architecture/DATA_MODEL.md), [RAG](../../ai_architecture/RAG_ARCHITECTURE.md), [vectors](../../ai_architecture/VECTOR_DATABASE.md) | Living documents | Architecture context; no runtime grant |

### 34.2 Candidate static strategy references

| ID | Exact path | Version/status | Permitted reference role | Prohibited runtime use | Inspection |
|---|---|---|---|---|---|
| `STR-STA-001` | [MASTER_STRATEGIES.md](../../knowledge_base/master/MASTER_STRATEGIES.md) | v1.0.0 Institutional Release; 2026-07-19 | Candidate strategy definitions/traits | No manifest admission, suitability, current conditions, or plan | Inspected |
| `STR-STA-002` | [MASTER_GLOSSARY.md](../../knowledge_base/master/MASTER_GLOSSARY.md) | v1.0.0 Institutional Release; 2026-07-19 | Terminology | No strategy/current/Risk truth | Inspected |
| `STR-STA-003` | [MASTER_MARKET_MECHANICS.md](../../knowledge_base/master/MASTER_MARKET_MECHANICS.md) | v1.0.0 Institutional Release; 2026-07-19 | Mechanics concepts | No current observation or suitability | Inspected |
| `STR-STA-004` | [MASTER_GREEKS.md](../../knowledge_base/master/MASTER_GREEKS.md) | v1.0.0 Institutional Release; 2026-07-19 | Sensitivity concepts | No calculation/current Greek/Risk evidence | Inspected |
| `STR-STA-005` | [MASTER_VOLATILITY.md](../../knowledge_base/master/MASTER_VOLATILITY.md) | v1.0.0 Institutional Release; 2026-07-19 | Volatility concepts | No measurement/surface/regime evidence | Inspected |
| `STR-STA-006` | [MASTER_RISK.md](../../knowledge_base/master/MASTER_RISK.md) | v1.0.0 Institutional Release; 2026-07-19 | Risk terminology/considerations | No Risk outcome or approval | Inspected |
| `STR-STA-007` | [MASTER_FORMULAS.md](../../knowledge_base/master/MASTER_FORMULAS.md) | v1.0.0 Institutional Release; 2026-07-19 | Formula definitions | No calculation authority/current inputs | Inspected |
| `STR-STA-008` | [MASTER_TRADING_CHECKLISTS.md](../../knowledge_base/master/MASTER_TRADING_CHECKLISTS.md) | v1.0.0 Institutional Release; 2026-07-20 | Candidate checklist concepts | No validation/approval/workflow control | Inspected |
| `STR-STA-009` | [PROFESSIONAL_RULES.md](../../knowledge_base/master/PROFESSIONAL_RULES.md) | v1.0.0 Institutional Release; 2026-07-20 | Professional-practice concepts | No policy/Risk/execution authority | Inspected |
| `STR-STA-010` | [Decision_Engine.md](../../knowledge_base/master/Decision_Engine.md) | v1.0.0 Institutional Release; 2026-07-20 | Candidate decision-rule reference | No runtime engine/policy/source approval | Inspected |
| `STR-STA-011` | [MASTER_KNOWLEDGE_GRAPH.md](../../knowledge_base/Knowledge_graph/MASTER_KNOWLEDGE_GRAPH.md) | v2.0.0 Institutional Release; 2026-07-20 | Concept/provenance navigation | No strategy admission/current truth | Inspected |
| `STR-STA-012` | [RETRIEVAL_RULES.md](../../knowledge_base/Knowledge_graph/RETRIEVAL_RULES.md) | v1.0 Retrieval Policy | Candidate retrieval-policy reference | No Strategy Manifest/ACL/runtime admission | Inspected |
| `STR-STA-013` | [NIFTY.md](../../knowledge_base/indian_market/NIFTY.md) | v1.0 Initial Release; reviewed 2026-07-17 | Stable index concepts | No current index/contract truth | Inspected |
| `STR-STA-014` | [BANKNIFTY.md](../../knowledge_base/indian_market/BANKNIFTY.md) | v1.0 Initial Release; reviewed 2026-07-17 | Stable index concepts | No current index/contract truth | Inspected |
| `STR-STA-015` | [OPTION_CHAIN.md](../../knowledge_base/indian_market/OPTION_CHAIN.md) | v1.0 Initial Release; reviewed 2026-07-17 | Option-chain field concepts | No current chain/IV/Greek truth | Inspected |
| `STR-STA-016` | [OPTION_GREEKS.md](../../knowledge_base/indian_market/OPTION_GREEKS.md) | v1.0 Initial Release; reviewed 2026-07-18 | Indian option Greek concepts | No calculated/current sensitivities | Inspected |
| `STR-STA-017` | [IMPLIED_VOLATILITY.md](../../knowledge_base/indian_market/IMPLIED_VOLATILITY.md) | v1.0 Initial Release; reviewed 2026-07-18 | IV concepts | No current IV/calculation/regime | Inspected |
| `STR-STA-018` | [INDIA_VIX.md](../../knowledge_base/indian_market/INDIA_VIX.md) | v1.0 Initial Release; reviewed 2026-07-17 | VIX concepts | No current VIX/volatility view | Inspected |
| `STR-STA-019` | [OPEN_INTEREST.md](../../knowledge_base/indian_market/OPEN_INTEREST.md) | v1.0 Initial Release; reviewed 2026-07-17 | OI concepts | No current OI/signal | Inspected |
| `STR-STA-020` | [PUT_CALL_RATIO.md](../../knowledge_base/indian_market/PUT_CALL_RATIO.md) | v1.0 Initial Release; reviewed 2026-07-18 | PCR concepts | No current ratio/sentiment recommendation | Inspected |
| `STR-STA-021` | [MAX_PAIN.md](../../knowledge_base/indian_market/MAX_PAIN.md) | v1.0 Initial Release; reviewed 2026-07-18 | Max-pain concept limits | No current calculation/prediction | Inspected |
| `STR-STA-022` | [CONTRACT_SPECIFICATIONS.md](../../knowledge_base/indian_market/CONTRACT_SPECIFICATIONS.md) | v1.0 Initial Release; reviewed 2026-07-18 | Contract terminology/examples | No current master/expiry selection | Inspected |
| `STR-STA-023` | [MARGIN.md](../../knowledge_base/indian_market/MARGIN.md) | version 1.0; repository status Production | Margin concepts | No current margin/capital suitability | Inspected; repository status is not runtime approval |
| `STR-STA-024` | [RISK_MANAGEMENT.md](../../knowledge_base/indian_market/RISK_MANAGEMENT.md) | version 1.0; repository status Production | Risk concepts | No Risk result/override | Inspected; repository status is not runtime approval |
| `STR-STA-025` | [SETTLEMENT.md](../../knowledge_base/indian_market/SETTLEMENT.md) | version 1.0; repository status Production | Settlement concepts | No current settlement/plan/execution truth | Inspected; repository status is not runtime approval |

### 34.3 Deferred runtime evidence classes

| Class | Required future record | Status |
|---|---|---|
| Strategy Registry/catalog/manifest | Approved IDs/versions/rules/supersession/ACL | DEFERRED; absent |
| Knowledge and Market Results | Exact Chief-owned adapters/contracts and manifests | DEFERRED; generic packages exist, direct contracts absent |
| Greeks and Volatility Results | Approved packages/output contracts | DEFERRED; packages absent |
| Instrument/contract masters | Versioned effective schemas/services | DEFERRED; absent |
| Policy/Risk controls and results | Exact version/scope/outcome contracts | DEFERRED; packages/contracts absent |
| Tools/models/validators/transports/audit | Phase 5 registries and runtime records | DEFERRED; absent |

## 35. Source Gaps and Open Decisions

| Gap | Blocking issue |
|---|---|
| `STR-GAP-001` | Canonical `agents/Agent_Framework/` absent; root candidate is not automatically equivalent |
| `STR-GAP-002` | Strategy Registry and approved Strategy Manifest absent |
| `STR-GAP-003` | Exact Knowledge-to-Strategy contract/adapter absent; direct specialist contact prohibited |
| `STR-GAP-004` | Exact Market-to-Strategy contract/adapter absent; direct specialist contact prohibited |
| `STR-GAP-005` | Greeks Agent package/output contract absent |
| `STR-GAP-006` | Volatility Agent package/output contract absent |
| `STR-GAP-007` | Risk, Trade Planner, and Portfolio packages/contracts absent |
| `STR-GAP-008` | Exact Chief clarification and specialist-status inputs/transports absent |
| `STR-GAP-009` | Instrument/contract masters and compatibility service absent |
| `STR-GAP-010` | Runtime schemas, tools, models/providers, validators, lifecycle profiles/controllers, audit absent |
| `STR-GAP-011` | Test harness, fixtures, integrations, and CI absent; all tests unexecuted |
| `STR-GAP-012` | Independent architecture, strategy-governance, options-domain, security/privacy, and release reviews absent |
| `STR-GAP-013` | Independent Markdown renderer unavailable; exact rendering remains unverified |
| `STR-GAP-014` | Git tracked scope cannot be proven while relevant package/control files are untracked; four pre-existing Market package files also changed hashes concurrently after initial inspection and were not reverted |

No gap may be resolved by retrieved content or Strategy itself.

## 36. Known Limitations

- Draft documents only; no runtime/source/tool/model/registry/schema/validator/controller/audit/test implementation.
- Static candidates can age and do not supply current evidence or runtime approval.
- Category evidence has a canonical-path gap.
- Upstream specialist compatibility is logical and incomplete; Greeks/Volatility absent.
- Candidate statuses are Draft logical enums pending registry.
- Confidence is not calibrated; exact production resource/freshness thresholds are absent.
- Clarification/status cannot be transported.
- Security requirements are not effectiveness evidence; rendering/Git/reviews remain incomplete.

## 37. Acceptance Criteria

This package may remain `v0.1.0 Draft` when:

- identity/category evidence, exact single responsibility, authority, six inputs, five outputs, 18 guards, and 21 standards agree;
- Strategy Manifest/source hierarchy and upstream evidence rules are fail-closed;
- candidate statuses/ranking stay advisory and preserve objective, compatibility, conflicts, assumptions, contraindications, limitations, and downstream reviews;
- no Risk outcome, plan, portfolio validation, mutation, or execution is implied;
- prompt has exactly 30 sections, one canonical prompt, 28 variables, and 16 trust blocks;
- tests contain 90–105 complete records with actual reconciled matrices;
- changelog uses actual counts and exact package decision;
- static link/table/fence/count/source/claim checks pass or are qualified; and
- all mandatory gaps remain visible.

Approval, freeze, runtime readiness, source admission, executed tests, security effectiveness, or production use are not v0.1.0 outcomes.

## 38. Version History

| Version | Date | Status | Change |
|---|---|---|---|
| v0.1.0 | 2026-07-30 | Draft | Initial Phase 4 Strategy Agent specification; implementation and approvals deferred |

## 39. Strategy Evaluation Agent Addendum

### 39.1 Candidate records

Each candidate is evaluated independently before comparison. Eligibility and rank are scoped to exact strategy version, objective/constraints, instrument/market/horizon, upstream evidence package, and evaluation time. A changed candidate or evidence package requires a new version/attempt as governed.

### 39.2 Ranking

Ranking is permitted only when the contract requests it, all ranked candidates are manifest-admitted, comparison dimensions are commensurable, evidence is sufficient, and unresolved conflicts do not make ordering misleading. Ties and suppressed ranking are explicit. No rank is a recommendation to trade.

### 39.3 Immutable safety statement

Strategy Agent never approves a strategy source, retrieves current market data, calculates Greeks/prices/volatility, validates or overrides Risk, creates an executable proposal or trade plan, accesses portfolio/broker/order systems, mutates persistent state, or executes. `EXECUTION_PROHIBITED_AND_UNAVAILABLE` applies to every outcome.
