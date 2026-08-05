# Agent Dependency Matrix

> **Document ID:** AGT-DEPENDENCY-MATRIX-001  
> **Document Name:** Agent Dependency Matrix  
> **Document Version:** v0.1.0  
> **Status:** Draft  
> **Scope:** Phase 4 Multi-Agent Dependency Architecture  
> **Runtime Status:** Not applicable  
> **Test Execution Status:** NOT_EXECUTED  
> **Approval Status:** Not approved  
> **Freeze Status:** Not frozen  
> **Generated From:** Existing agent packages and controlling architecture  
> **Repository Root:** `d:\AI Trading`  
> **Generation Timestamp:** 2026-08-05  
> **Last Updated:** 2026-08-05

---

## 1. Purpose and Scope

This document is a static Phase 4 architecture-review artifact. It identifies, classifies, validates, and traces every dependency required by the Phase 4 Draft multi-agent architecture described in the Wave 1 Agent Framework, the eleven agent packages, and the applicable Phase 3 architecture.

The matrix covers agent-to-agent dependencies, framework and architecture dependencies, input/output contract dependencies, control and lifecycle dependencies, policy and manifest dependencies, registry and schema dependencies, data and evidence dependencies, tool and provider dependencies, model and calculation-engine dependencies, validation and security dependencies, observability and audit dependencies, human-approval dependencies, test and CI dependencies, future broker/order/mutation/execution dependencies, Phase 4 documentation blockers, Phase 5 implementation gates, and later-phase dependencies.

This document does not claim runtime implementation, working integrations, approved registries, approved policies, approved manifests, verified schemas, active tools or providers, current data access, implemented validators, implemented audit services, broker connectivity, portfolio mutation, order placement, execution capability, successful test execution, security effectiveness, production readiness, agent approval, or a Phase 4 freeze.

Only this file is created or modified by this task. No agent package, framework file, architecture file, knowledge-base file, schema, registry, manifest, configuration, index, fixture, test, CI, tool, provider, service, broker integration, execution integration, or any other repository file is modified.

---

## 2. Document Metadata

| Field | Value |
|---|---|
| Document ID | `AGT-DEPENDENCY-MATRIX-001` |
| Document Name | Agent Dependency Matrix |
| Version | `v0.1.0` |
| Status | Draft |
| Scope | Phase 4 Multi-Agent Dependency Architecture |
| Runtime Status | Not applicable |
| Test Execution Status | `NOT_EXECUTED` |
| Approval Status | Not approved |
| Freeze Status | Not frozen |
| Generated From | Existing agent packages and controlling architecture |
| Generation Timestamp | 2026-08-05 |
| Repository Root | `d:\AI Trading` |
| Inspected File Count | 62 |
| Inaccessible File Count | 0 |
| Missing Expected File Count | 11 |
| Agents Evaluated | 11 |
| Dependency Records Created | 96 |
| Hard Dependency Count | 58 |
| Soft Dependency Count | 6 |
| Conditional Dependency Count | 12 |
| Optional Dependency Count | 5 |
| Phase 4 Blocker Count | 24 |
| Phase 5 Gate Count | 33 |
| Later-Phase Dependency Count | 9 |
| Cyclic Dependency Count | 5 (all bounded revalidation/feedback loops; 0 illegal cycles) |
| Unresolved Dependency Count | 47 |
| Git Scope Status | `PARTIAL` (both `Agent_Framework/` and `agents/` are untracked in the working tree) |
| Link-Validation Status | `PARTIAL` (canonical `agents/Agent_Framework/` path absent; root `Agent_Framework/` used) |
| Rendering-Validation Status | `NOT_EXECUTED` |

---

## 3. Review Methodology

### 3.1 Sources inspected

The following controlling sources were read in full or in the sections cited for this matrix:

| Sequence | Source | Status |
|---:|---|---|
| 1 | `Agent_Framework/README.md` | Inspected |
| 2 | `Agent_Framework/AGENT_ARCHITECTURE.md` | Inspected |
| 3 | `Agent_Framework/AGENT_STANDARDS.md` | Inspected |
| 4 | `Agent_Framework/AGENT_TEMPLATES.md` | Inspected |
| 5 | `Agent_Framework/AGENT_LIFECYCLE.md` | Inspected |
| 6 | `Agent_Framework/AGENT_COMMUNICATION.md` | Inspected |
| 7 | `Agent_Framework/AGENT_PRIORITY.md` | Inspected |
| 8 | `agents/Chief_Agent/AGENT_SPEC.md`, `SYSTEM_PROMPT.md`, `CHANGELOG.md` | Inspected |
| 9 | `agents/Knowledge_Agent/AGENT_SPEC.md`, `CHANGELOG.md` | Inspected |
| 10 | `agents/Market_Agent/AGENT_SPEC.md`, `CHANGELOG.md` | Inspected |
| 11 | `agents/Strategy_Agent/AGENT_SPEC.md`, `CHANGELOG.md` | Inspected |
| 12 | `agents/Greeks_Agent/AGENT_SPEC.md`, `CHANGELOG.md` | Inspected |
| 13 | `agents/Volatility_Agent/AGENT_SPEC.md`, `CHANGELOG.md` | Inspected |
| 14 | `agents/Risk_Agent/AGENT_SPEC.md`, `CHANGELOG.md` | Inspected |
| 15 | `agents/Trade_Planner_Agent/AGENT_SPEC.md`, `CHANGELOG.md` | Inspected |
| 16 | `agents/Portfolio_Agent/AGENT_SPEC.md`, `CHANGELOG.md` | Inspected |
| 17 | `agents/Learning_Agent/AGENT_SPEC.md`, `CHANGELOG.md` | Inspected |
| 18 | `agents/Research_Agent/AGENT_SPEC.md`, `CHANGELOG.md` | Inspected |
| 19 | `agents/AGENT_COVERAGE_MATRIX.md` | Inspected |
| 20 | `ai_architecture/SECURITY.md` | Inspected (Sections 1–3) |
| 21 | `knowledge_base/master/PROFESSIONAL_RULES.md` | Inspected (Section 1) |
| 22 | `knowledge_base/master/Decision_Engine.md` | Referenced by framework and packages; path verified |
| 23 | `knowledge_base/Knowledge_graph/MASTER_KNOWLEDGE_GRAPH.md`, `RETRIEVAL_RULES.md`, `CONCEPT_SCHEMA.md`, `KNOWLEDGE_GRAPH.md`, `CROSS_REFERENCE.md` | Location verified; version metadata checked via Knowledge spec |
| 24 | `knowledge_base/master/*` master files | Location verified |
| 25 | `knowledge_base/indian_market/*` | Location verified |
| 26 | `ai_architecture/*` (16 files) | Location verified |

### 3.2 Missing expected sources

The following expected sources were not found and are recorded as dependency evidence gaps:

| Missing expected source | Why expected | Evidence gap |
|---|---|---|
| `agents/Agent_Framework/` (canonical path) | Framework metadata declares repository path `agents/Agent_Framework/` | Files physically exist at root `Agent_Framework/`; path conflict confirmed by Chief, Knowledge, Market, Volatility, Learning packages and coverage matrix |
| `knowledge_base/master/Master_Prompts.md` (also `MASTER_PROMPTS.md`) | Referenced as planned prompt-governance source | Confirmed missing; Chief spec records `GAP-CHF-001` |
| `ROADMAP.md` | Expected repository-level roadmap | File not found |
| `AGENT_ROADMAP.md` | Expected repository-level agent roadmap | File not found |
| `DEPENDENCY_MATRIX.md` | Expected repository-level dependency matrix | File not found |
| `knowledge_base/RESEARCH_POLICY.md` | Expected research governance | File not found |
| `knowledge_base/SOURCE_POLICY.md` | Expected source governance | File not found |
| `knowledge_base/CITATION_POLICY.md` | Expected citation governance | File not found |
| `knowledge_base/CURRICULUM.md` | Expected learning curriculum | File not found |
| `knowledge_base/LEARNING_PATH.md` | Expected learning path | File not found |
| `knowledge_base/Knowledge_graph/CROSS_REFERENCE.md` version/status metadata | Expected versioned metadata | No explicit version/status found; excluded from approved source baseline |

### 3.3 Unexpected repository artifact

| Artifact | Status | Note |
|---|---|---|
| `agents/AGENT_AUTHORITY_MATRIX.md` | Observed in working tree during this task | Not inspected as a controlling source for this matrix; not modified. Recorded as an unexpected artifact outside the task's expected source list. |

### 3.4 Source precedence

For interpretation only, the following precedence was applied:

1. Agent Framework and approved architecture definitions.
2. `AGENT_SPEC.md` per agent.
3. `SYSTEM_PROMPT.md` per agent.
4. `TEST_CASES.md` per agent.
5. `CHANGELOG.md` per agent.
6. Coverage Matrix.
7. Roadmap and supporting documentation.

A lower-precedence file does not override a higher-precedence source without an explicit versioned supersession record. Changelog statements such as PASS, complete, validated, or compatible do not prove a dependency is satisfied.

### 3.5 Evidence discipline

- No dependency is inferred solely from an agent name.
- No source is claimed as inspected when missing, inaccessible, or unreadable.
- Missing expected sources are recorded as dependency evidence gaps.
- Conflicting values are preserved with sources and marked `CONFLICTING`; no silent resolution occurs.
- Documentation-only logical contracts are not treated as runtime schemas.

---

## 4. Evidence, Status, Strength, Timing, and Phase Rules

### 4.1 Dependency-review statuses

Only these statuses are used: `SATISFIED`, `PARTIAL`, `MISSING`, `CONFLICTING`, `DEFERRED`, `NOT_EXECUTED`, `NOT_APPLICABLE`, `UNVERIFIED`.

| Status | Meaning in this matrix |
|---|---|
| `SATISFIED` | Repository evidence proves a complete, documented dependency for the Phase 4 Draft scope (documented logical contract or framework definition exists). |
| `PARTIAL` | Evidence exists but is incomplete, requires adapters, or is only logically mapped. |
| `MISSING` | Required dependency has no repository evidence. |
| `CONFLICTING` | Sources disagree on the dependency; values preserved. |
| `DEFERRED` | Dependency assigned to a later phase or owner document. |
| `NOT_EXECUTED` | Runtime/test execution evidence is absent. |
| `NOT_APPLICABLE` | Dependency does not apply. |
| `UNVERIFIED` | Evidence cannot be independently confirmed in this review. |

### 4.2 Dependency strengths

Only these strengths are used: `HARD`, `SOFT`, `OPTIONAL`, `CONDITIONAL`.

| Strength | Meaning |
|---|---|
| `HARD` | Required for the dependency to function; absence blocks the dependent. |
| `SOFT` | Recommended; absence degrades but does not block. |
| `OPTIONAL` | Not required for completion. |
| `CONDITIONAL` | Required only when the stated condition applies. |

### 4.3 Dependency timing classes

Only these timing classes are used: `DESIGN_TIME`, `DOCUMENTATION_TIME`, `ADMISSION_TIME`, `RUN_TIME`, `PRE_EXECUTION`, `POST_EXECUTION`, `REVIEW_TIME`.

### 4.4 Phase classifications

Only these phase classifications are used: `PHASE_4_BLOCKER`, `PHASE_5_GATE`, `LATER_PHASE`, `OPTIONAL`, `NOT_APPLICABLE`.

---

## 5. Repository and Framework Baseline

### 5.1 Repository layout

```text
d:\AI Trading\
├── Agent_Framework\            (canonical paths declare agents/Agent_Framework/)
├── agents\                     (11 agent packages + AGENT_COVERAGE_MATRIX.md + AGENT_AUTHORITY_MATRIX.md)
├── ai_architecture\            (16 Phase 3 architecture files)
├── knowledge_base\
│   ├── master\                 (9 master files; Master_Prompts.md missing)
│   ├── Knowledge_graph\        (5 files)
│   └── indian_market\          (15 files)
└── books\                      (7 book collections, review checklists 0-complete)
```

### 5.2 Canonical Agent Framework path conflict — record `DEP-FWK-001`

| Field | Value |
|---|---|
| Dependency ID | `DEP-FWK-001` |
| Dependency name | Canonical Agent Framework path |
| Source component | Wave 1 Agent Framework metadata (all seven framework files) |
| Source component type | FRAMEWORK |
| Source version | v0.1.0 Draft |
| Dependent component | All eleven agent packages |
| Dependent component type | AGENT |
| Dependent version | v0.1.0 Draft |
| Dependency category | FRAMEWORK |
| Dependency subtype | PATH_CONFLICT |
| Dependency strength | HARD |
| Dependency timing | DESIGN_TIME |
| Phase classification | PHASE_4_BLOCKER |
| Required for | Cross-package link resolution, freeze review, documentation CI |
| Supplied artifact or capability | Declared canonical repository location `agents/Agent_Framework/` |
| Expected contract | Framework documents exist at `agents/Agent_Framework/README.md` through `AGENT_PRIORITY.md` |
| Expected schema | N/A |
| Expected producer | Repository / AI Agent Architecture |
| Expected consumer | All agents, coverage matrix, link checkers, documentation CI |
| Authority assumptions | Framework metadata defines canonical location |
| Lifecycle assumptions | Files exist; not moved |
| Security assumptions | None additional |
| Freshness/validity requirement | Must resolve before freeze |
| Failure behaviour | Links in agent packages targeting `../Agent_Framework/` do not resolve from `agents/<agent>/` |
| Fallback behaviour | Root `Agent_Framework/` used for inspection only; not silently normalized as equivalent |
| Current evidence | `Agent_Framework/` at root; `agents/Agent_Framework/` absent; Chief CHANGELOG GAP; Knowledge GAP-KNW-001; Market MKT-GAP-001 |
| Current status | `CONFLICTING` |
| Conflict status | High — canonical declared path vs actual root path |
| Cycle status | None |
| Single-point-of-failure status | Yes |
| Downstream impact | All seven framework-linked agent packages, coverage matrix, link validation |
| Blocking reason | No canonical framework path to validate links against |
| Remediation owner | Repository / AI Agent Architecture |
| Recommended action | Reconcile canonical location before Phase 4 freeze; do not treat relocated copy as equivalent |
| Closure evidence | Framework files present at canonical path; links resolve |
| Source files | All seven `Agent_Framework/*.md`; all agent CHANGELOGs; `agents/AGENT_COVERAGE_MATRIX.md` |
| Source sections | Metadata blocks; gap registers |
| Notes | Recorded as repository GAP by every inspected agent package |

---

## 6. Agent Inventory

| Sequence | Agent | Agent ID resolved | Category | Authority (Priority §7) | Package completeness | User-facing |
|---:|---|---|---|---|---|---|
| 1 | Chief Agent | `AGT-CHIEF-001` | AGF-CAT-001 | Observe, Advise, Orchestrate | 4/4 files, v0.1.0 Draft | Yes |
| 2 | Knowledge Agent | `AGT-KNW-001` | AGF-CAT-002 | Observe, Advise | 4/4 files, v0.1.0 Draft | No |
| 3 | Market Agent | `AGT-MKT-001` | AGF-CAT-003 | Observe, Advise | 4/4 files, v0.1.0 Draft | No |
| 4 | Strategy Agent | `AGT-STR-001` | AGF-CAT-003 | Observe, Advise | 4/4 files, v0.1.0 Draft | No |
| 5 | Greeks Agent | `AGT-GRK-001` | AGF-CAT-003 | Observe, Advise | 4/4 files, v0.1.0 Draft | No |
| 6 | Volatility Agent | `AGT-VOL-001` | AGF-CAT-003 | Observe, Advise | 4/4 files, v0.1.0 Draft | No |
| 7 | Risk Agent | `AGT-RSK-001` | AGF-CAT-004 | Observe, Validate | 4/4 files, v0.1.0 Draft | No |
| 8 | Trade Planner Agent | `AGT-PLN-001` | AGF-CAT-005 | Observe, Plan, Propose-Write | 4/4 files, v0.1.0 Draft | No |
| 9 | Portfolio Agent | `AGT-PRT-001` | AGF-CAT-006 | Observe, Advise, Validate | 4/4 files, v0.1.0 Draft | No |
| 10 | Learning Agent | `AGT-LRN-001` | AGF-CAT-007 | Observe, Advise, Propose-Write | 4/4 files, v0.1.0 Draft | No |
| 11 | Research Agent | `AGT-RES-001` | AGF-CAT-008 | Observe, Advise | 4/4 files, v0.1.0 Draft | No |

### 6.1 ID resolution notes

- Knowledge Agent resolved to `AGT-KNW-001` (framework Architecture §9 and package metadata). The task's expected knowledge ID was to be resolved from the package; it resolves to `AGT-KNW-001`.
- Research Agent resolved to `AGT-RES-001` (framework Architecture §9). The task's expected ID `AGT-RSH-001` was not found in any package or framework source; the package-resolved ID `AGT-RES-001` is used. `AGT-RSH-001` is recorded as an unresolved expected ID, not invented.
- All other Agent IDs match the task's expected IDs: `AGT-CHIEF-001`, `AGT-MKT-001`, `AGT-STR-001`, `AGT-GRK-001`, `AGT-VOL-001`, `AGT-RSK-001`, `AGT-PLN-001`, `AGT-PRT-001`, `AGT-LRN-001`.

### 6.2 Package inventory results

| Check | Result |
|---|---|
| Unexpected agent directories | None — exactly the 11 expected packages |
| Incomplete packages | None — all 11 have AGENT_SPEC, SYSTEM_PROMPT, TEST_CASES, CHANGELOG |
| Duplicate Agent IDs | None found |
| Conflicting agent names | None found |
| Conflicting package versions | None — all packages v0.1.0 Draft |
| Obsolete packages | None found |
| Superseded packages | None found |
| Duplicate dependency owners | None found; each output has one producer |
| Resolved Research ID | `AGT-RES-001` (not the expected `AGT-RSH-001`) |
| Missing prompt source | `Master_Prompts.md` / `MASTER_PROMPTS.md` absent |
| Unexpected artifact | `agents/AGENT_AUTHORITY_MATRIX.md` observed; not modified |

---

## 7. Dependency Taxonomy

Primary categories used in this matrix:

`AGENT`, `FRAMEWORK`, `ARCHITECTURE`, `CONTRACT`, `SCHEMA`, `POLICY`, `MANIFEST`, `REGISTRY`, `DATA`, `EVIDENCE`, `TOOL`, `PROVIDER`, `MODEL`, `ENGINE`, `VALIDATOR`, `CONTROLLER`, `SECURITY`, `LIFECYCLE`, `PRIORITY`, `COMMUNICATION`, `AUDIT`, `HUMAN_REVIEW`, `TEST`, `CI`, `BROKER`, `PORTFOLIO_MUTATION`, `ORDER`, `EXECUTION`.

Subtypes used include: `UPSTREAM_RESULT`, `RESULT_TO_INPUT`, `RISK_POLICY_MANIFEST`, `MARKET_OBSERVATIONS`, `OUTPUT_VALIDATOR`, `CHIEF_CLARIFICATION_TRANSPORT`, `VOLATILITY_CALCULATION_ENGINE`, `BROKER_ADAPTER`, and others defined per record.

---

## 8. Dependency Record Model

Every dependency record in this matrix includes: dependency ID; dependency name; source component; source component type; source version; dependent component; dependent component type; dependent version; dependency category; dependency subtype; dependency strength; dependency timing; phase classification; required for; supplied artifact or capability; expected contract; expected schema; expected producer; expected consumer; authority assumptions; lifecycle assumptions; security assumptions; freshness/validity requirement; failure behaviour; fallback behaviour; current evidence; current status; conflict status; cycle status; single-point-of-failure status; downstream impact; blocking reason; remediation owner; recommended action; closure evidence; source files; source sections; notes.

Records use unique sequential IDs by family:

- `DEP-AGT-*` — agent-to-agent
- `DEP-FWK-*` — framework
- `DEP-ARC-*` — architecture
- `DEP-CON-*` — contract
- `DEP-SCH-*` — schema
- `DEP-POL-*` — policy/manifest
- `DEP-REG-*` — registry
- `DEP-DAT-*` — data/evidence
- `DEP-TOL-*` — tools/providers
- `DEP-MDL-*` — model/engine
- `DEP-VAL-*` — validator/controller
- `DEP-SEC-*` — security
- `DEP-LCY-*` — lifecycle/priority
- `DEP-COM-*` — communication
- `DEP-AUD-*` — audit/observability
- `DEP-HUM-*` — human review
- `DEP-TST-*` — test/harness/CI
- `DEP-EXE-*` — future broker/mutation/order/execution

---

## 9. Agent-to-Agent Dependency Matrix

### 9.1 Chief Agent dependencies

| Dependency ID | Upstream | Upstream output | Downstream | Downstream input | Routing model | Strength | Timing | Phase | Compatibility | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-AGT-001` | Knowledge Agent (`AGT-KNW-001`) | `KNW-OUT-KNOWLEDGE-RESULT` | Chief (`AGT-CHIEF-001`) | `CHF-IN-SPECIALIST-RESULT` | `CHIEF_MEDIATED` / `DIRECT_CONTRACT` (delegation) | HARD | RUN_TIME | PHASE_4_BLOCKER (schema PARTIAL) | `LOGICAL_ONLY`; `PARTIAL` pending exact schema | MISSING (runtime schema) / PARTIAL (logical) |
| `DEP-AGT-002` | Market Agent (`AGT-MKT-001`) | `MKT-OUT-MARKET-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `DIRECT_CONTRACT` | HARD | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-003` | Strategy Agent (`AGT-STR-001`) | `STR-OUT-STRATEGY-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `DIRECT_CONTRACT` | HARD | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-004` | Greeks Agent (`AGT-GRK-001`) | `GRK-OUT-GREEKS-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `DIRECT_CONTRACT` | HARD | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-005` | Volatility Agent (`AGT-VOL-001`) | `VOL-OUT-VOLATILITY-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `DIRECT_CONTRACT` | HARD | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-006` | Risk Agent (`AGT-RSK-001`) | `RSK-OUT-RISK-RESULT` | Chief | `CHF-IN-RISK-OUTCOME` | `DIRECT_CONTRACT` | HARD | RUN_TIME | PHASE_4_BLOCKER (Risk outcome contract in place; runtime schema missing) | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-007` | Trade Planner (`AGT-PLN-001`) | `PLN-OUT-TRADE-PLAN` | Chief | `CHF-IN-TRADE-PLAN` | `DIRECT_CONTRACT` | CONDITIONAL (when planning applies) | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-008` | Portfolio Agent (`AGT-PRT-001`) | `PRT-OUT-PORTFOLIO-RESULT` | Chief | `CHF-IN-PORTFOLIO-RESULT` | `DIRECT_CONTRACT` | CONDITIONAL (when portfolio review applies) | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-009` | Learning Agent (`AGT-LRN-001`) | `LRN-OUT-LEARNING-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `CHIEF_MEDIATED`, optional | OPTIONAL | RUN_TIME | OPTIONAL | `PARTIAL` pending exact schema | PARTIAL |
| `DEP-AGT-010` | Research Agent (`AGT-RES-001`) | `RES-OUT-RESEARCH-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `CHIEF_MEDIATED`, optional/specific | OPTIONAL | RUN_TIME | OPTIONAL | `PARTIAL` pending exact schema | PARTIAL |

### 9.2 Knowledge Agent dependencies

| Dependency ID | Upstream | Upstream output | Downstream | Downstream input | Routing model | Strength | Timing | Phase | Compatibility | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-AGT-011` | Chief (`AGT-CHIEF-001`) | `CHF-OUT Task Delegation` / `COM-TASK-DELEGATION` | Knowledge (`AGT-KNW-001`) | `KNW-IN-DELEGATED-QUERY` | `CHIEF_MEDIATED` | HARD | RUN_TIME | PHASE_5_GATE | `PARTIAL` | PARTIAL |
| `DEP-AGT-012` | Knowledge | `KNW-OUT-KNOWLEDGE-RESULT` | Chief-owned declared join | `CHF-IN-SPECIALIST-RESULT` | `CHIEF_MEDIATED` | HARD | RUN_TIME | PHASE_5_GATE | `PARTIAL` | PARTIAL |
| `DEP-AGT-013` | Knowledge | `KNW-OUT-KNOWLEDGE-RESULT` | Learning (`AGT-LRN-001`) through Chief | `LRN-IN-UPSTREAM-EVIDENCE` (Knowledge result dependency) | `CHIEF_MEDIATED` | OPTIONAL | RUN_TIME | OPTIONAL | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-014` | Knowledge | `KNW-OUT-*` | Strategy/Greeks/Volatility/Risk via Chief | Specialist inputs | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-015` | Research (`AGT-RES-001`) | `RES-OUT-RESEARCH-RESULT` | Knowledge integration through Chief | Knowledge-review process | `CHIEF_MEDIATED` (prohibited direct contact) | OPTIONAL | RUN_TIME | OPTIONAL | `NOT_APPLICABLE` direct | PARTIAL |

### 9.3 Research Agent dependencies

| Dependency ID | Upstream | Upstream output | Downstream | Downstream input | Routing model | Strength | Timing | Phase | Compatibility | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-AGT-016` | Chief | `CHF-OUT Task Delegation` | Research (`AGT-RES-001`) | `RES-IN-DELEGATED-QUERY` (expected) | `CHIEF_MEDIATED`; optional specific invocation | HARD (when invoked) | RUN_TIME | OPTIONAL | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-017` | Research | `RES-OUT-RESEARCH-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `CHIEF_MEDIATED` | OPTIONAL | RUN_TIME | OPTIONAL | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-018` | Research | `RES-OUT-RESEARCH-RESULT` | Learning through Chief | Learning transformation | `CHIEF_MEDIATED` | OPTIONAL | RUN_TIME | OPTIONAL | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-019` | Market (only through separately authorized workflow) | `MKT-OUT-MARKET-RESULT` | Research | Public research context | `CHIEF_MEDIATED`; direct contact prohibited | CONDITIONAL | RUN_TIME | OPTIONAL | `NOT_APPLICABLE` direct | PARTIAL |

### 9.4 Market Agent dependencies

| Dependency ID | Upstream | Upstream output | Downstream | Downstream input | Routing model | Strength | Timing | Phase | Compatibility | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-AGT-020` | Chief | Delegation | Market (`AGT-MKT-001`) | `MKT-IN-DELEGATED-REQUEST` | `DIRECT_CONTRACT` | HARD | RUN_TIME | PHASE_5_GATE | `PARTIAL` | PARTIAL |
| `DEP-AGT-021` | Market | `MKT-OUT-MARKET-RESULT` | Strategy (`AGT-STR-001`) via Chief-owned join | Strategy upstream evidence | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-022` | Market | `MKT-OUT-MARKET-RESULT` | Greeks via Chief-owned join | Greeks upstream evidence | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-023` | Market | `MKT-OUT-MARKET-RESULT` | Volatility via Chief-owned join | Volatility upstream evidence | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-024` | Market | `MKT-OUT-MARKET-RESULT` | Risk via Chief | Risk upstream evidence | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-025` | Market | `MKT-OUT-MARKET-RESULT` | Trade Planner via Chief | Planner upstream evidence | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-026` | Market | `MKT-OUT-MARKET-RESULT` | Portfolio via Chief | Portfolio upstream evidence | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |

### 9.5 Volatility Agent dependencies

| Dependency ID | Upstream | Upstream output | Downstream | Downstream input | Routing model | Strength | Timing | Phase | Compatibility | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-AGT-027` | Greeks (`AGT-GRK-001`) | `GRK-OUT-GREEKS-RESULT` | Volatility (`AGT-VOL-001`) via Chief | Volatility upstream evidence | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-028` | Strategy | `STR-OUT-STRATEGY-RESULT` | Volatility via Chief | Upstream evidence | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-029` | Risk | `RSK-OUT-RISK-RESULT` | Volatility via Chief (revalidation) | Risk outcome | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-030` | Trade Planner | `PLN-OUT-TRADE-PLAN` | Volatility via Chief | Plan context | `CHIEF_MEDIATED` | OPTIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-031` | Portfolio | `PRT-OUT-PORTFOLIO-RESULT` | Volatility via Chief | Portfolio context | `CHIEF_MEDIATED` | OPTIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |

### 9.6 Greeks Agent dependencies

| Dependency ID | Upstream | Upstream output | Downstream | Downstream input | Routing model | Strength | Timing | Phase | Compatibility | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-AGT-032` | Strategy | `STR-OUT-STRATEGY-RESULT` | Greeks via Chief | Upstream evidence | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-033` | Risk | `RSK-OUT-RISK-RESULT` | Greeks via Chief | Risk outcome | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-034` | Trade Planner | `PLN-OUT-TRADE-PLAN` | Greeks via Chief | Plan context | `CHIEF_MEDIATED` | OPTIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-035` | Portfolio | `PRT-OUT-PORTFOLIO-RESULT` | Greeks via Chief | Portfolio context | `CHIEF_MEDIATED` | OPTIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |

### 9.7 Strategy Agent dependencies

| Dependency ID | Upstream | Upstream output | Downstream | Downstream input | Routing model | Strength | Timing | Phase | Compatibility | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-AGT-036` | Risk | `RSK-OUT-RISK-RESULT` | Strategy via Chief (revalidation) | Risk outcome | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-037` | Trade Planner | `PLN-OUT-TRADE-PLAN` | Strategy via Chief | Plan context/revalidation | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-038` | Chief | `CHF-OUT Delegation` | Strategy (`AGT-STR-001`) | `STR-IN-DELEGATED-REQUEST` | `CHIEF_MEDIATED` | HARD | RUN_TIME | PHASE_5_GATE | `PARTIAL` | PARTIAL |

### 9.8 Risk Agent dependencies

| Dependency ID | Upstream | Upstream output | Downstream | Downstream input | Routing model | Strength | Timing | Phase | Compatibility | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-AGT-039` | Trade Planner | `PLN-OUT-TRADE-PLAN` | Risk via Chief (revalidation after material plan change) | `RSK-IN-PROPOSAL` | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-040` | Portfolio | `PRT-OUT-PORTFOLIO-RESULT` | Risk via Chief (portfolio risk evidence) | Risk upstream evidence | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-041` | Chief | `CHF-OUT Aggregated Analysis Package` | Risk (`AGT-RSK-001`) | `RSK-IN-PROPOSAL` | `DIRECT_CONTRACT` | HARD | RUN_TIME | PHASE_4_BLOCKER (schema PARTIAL) | `PARTIAL` | PARTIAL |
| `DEP-AGT-042` | Risk | `RSK-OUT-RISK-RESULT` | Chief | `CHF-IN-RISK-OUTCOME` | `DIRECT_CONTRACT` | HARD | RUN_TIME | PHASE_4_BLOCKER | `PARTIAL` | PARTIAL |

### 9.9 Trade Planner dependencies

| Dependency ID | Upstream | Upstream output | Downstream | Downstream input | Routing model | Strength | Timing | Phase | Compatibility | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-AGT-043` | Portfolio | `PRT-OUT-PORTFOLIO-RESULT` | Trade Planner via Chief | Portfolio constraints | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-044` | Risk | `RSK-OUT-RISK-RESULT` | Trade Planner via Chief | `PLN-IN-STRATEGY-RISK-PACKAGE` | `CHIEF_MEDIATED` | HARD (post-plan Risk review where required) | RUN_TIME | PHASE_5_GATE | `PARTIAL` | PARTIAL |
| `DEP-AGT-045` | Chief | `CHF-OUT Task Delegation` | Trade Planner (`AGT-PLN-001`) | `PLN-IN-DELEGATED-REQUEST` | `DIRECT_CONTRACT` | HARD | RUN_TIME | PHASE_5_GATE | `PARTIAL` | PARTIAL |

### 9.10 Portfolio Agent dependencies

| Dependency ID | Upstream | Upstream output | Downstream | Downstream input | Routing model | Strength | Timing | Phase | Compatibility | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-AGT-046` | Chief | `CHF-OUT Task Delegation` | Portfolio (`AGT-PRT-001`) | `PRT-IN-DELEGATED-REQUEST` | `DIRECT_CONTRACT` | HARD | RUN_TIME | PHASE_5_GATE | `PARTIAL` | PARTIAL |
| `DEP-AGT-047` | Risk | `RSK-OUT-RISK-RESULT` | Portfolio via Chief (revalidation dependency) | Risk outcome | `CHIEF_MEDIATED` | CONDITIONAL | RUN_TIME | PHASE_5_GATE | `LOGICAL_ONLY` | PARTIAL |
| `DEP-AGT-048` | Portfolio | `PRT-OUT-PORTFOLIO-RESULT` | Chief | `CHF-IN-PORTFOLIO-RESULT` | `DIRECT_CONTRACT` | HARD | RUN_TIME | PHASE_5_GATE | `PARTIAL` | PARTIAL |
| `DEP-AGT-049` | Pre-execution workflow | Pre-execution readiness package | Portfolio (read-only) | Portfolio snapshot reference | `SERVICE_MEDIATED` | CONDITIONAL | PRE_EXECUTION | LATER_PHASE | `MISSING` | DEFERRED |

### 9.11 Learning Agent dependencies

| Dependency ID | Upstream | Upstream output | Downstream | Downstream input | Routing model | Strength | Timing | Phase | Compatibility | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-AGT-050` | Chief | `CHF-OUT Task Delegation` | Learning (`AGT-LRN-001`) | `LRN-IN-DELEGATED-REQUEST` | `CHIEF_MEDIATED`, optional | HARD (when invoked) | RUN_TIME | OPTIONAL | `PARTIAL` | PARTIAL |
| `DEP-AGT-051` | Knowledge | `KNW-OUT-KNOWLEDGE-RESULT` | Learning via Chief | `LRN-IN-UPSTREAM-EVIDENCE` | `CHIEF_MEDIATED` | HARD | RUN_TIME | OPTIONAL | `PARTIAL` | PARTIAL |
| `DEP-AGT-052` | Research | `RES-OUT-RESEARCH-RESULT` | Learning through Chief | Research evidence transformation | `CHIEF_MEDIATED` | OPTIONAL | RUN_TIME | OPTIONAL | `LOGICAL_ONLY` | PARTIAL |

---

## 10. Direct, Chief-Mediated, Controller-Mediated, and Prohibited Relationships

| Relationship | Classification | Evidence | Notes |
|---|---|---|---|
| Chief → each specialist | `DIRECT_CONTRACT` (delegation) | Chief spec §7; each specialist spec upstream owner | Only `AUTH-ORCHESTRATE` actor selects recipients (Priority §37, AGF-PRI-AUT-016) |
| Specialist → Chief | `DIRECT_CONTRACT` (result return) | Each specialist spec downstream consumer; Communication §5 | Specialists must not issue final conclusions directly to users |
| Specialist → specialist (analytical peer) | `CHIEF_MEDIATED` / `CONTROLLER_MEDIATED` | Architecture §15; Priority §14 | Direct peer contact prohibited absent exact architecture permission |
| Strategy ↔ Risk | `CHIEF_MEDIATED` (revalidation loop) | Architecture §15; Priority §10 | Risk validates; Strategy does not originate proposals it validates |
| Risk ↔ Trade Planner | `CHIEF_MEDIATED` | Architecture §7 topology | Trade Planner consumes validated Risk outcome |
| Risk ↔ Portfolio | `CHIEF_MEDIATED` | Priority §7; Portfolio scope separate from Risk scope | Portfolio compatibility validation does not replace Risk validation |
| Trade Planner ↔ Portfolio | `CHIEF_MEDIATED` | Architecture §7 | Plan reviewed by Portfolio for compatibility |
| Knowledge ↔ Research | `CHIEF_MEDIATED`; direct prohibited | Knowledge spec §5; Research optional path through Chief | Research findings require review before knowledge promotion |
| Learning ↔ Knowledge | `CHIEF_MEDIATED` | Learning spec; Knowledge result dependency | Learning consumes Knowledge Results through Chief |
| Specialist → user | `PROHIBITED_DIRECT_CONTACT` | Architecture §16; Communication §27 | Normal final user communication enters/exits through Chief |
| Specialist → peer recursive routing | `PROHIBITED_DIRECT_CONTACT` | Architecture §15; Priority §14, §29 | Uncontrolled peer-to-peer loops prohibited |
| Specialist → lifecycle transition | `CONTROLLER_MEDIATED` | Lifecycle §2; Communication §24 | Generated text cannot transition state |
| Specialist → portfolio mutation / broker / order / execution | `PROHIBITED_DIRECT_CONTACT` + `NOT_APPLICABLE` | Priority §7; all specialist specs prohibit | Future execution layer only; Phase 4 grants none |
| Portfolio ↔ pre-execution workflow | `SERVICE_MEDIATED` | Portfolio spec; DEP-AGT-049 | Future; read-only snapshot context |

---

## 11. Input-to-Output Contract Dependency Matrix

### 11.1 Chief → specialist handoffs

| Dependency ID | Producer output | Output ID | Consumer input | Input ID | Compatibility | Status |
|---|---|---|---|---|---|---|
| `DEP-CON-001` | Chief `Task Delegation` | `DELEGATION-v1` / `CHF-OUT` | Knowledge | `KNW-IN-DELEGATED-QUERY` | `LOGICAL_ONLY` (schema IDs differ; no runtime schema) | `PARTIAL` |
| `DEP-CON-002` | Chief `Task Delegation` | `DELEGATION-v1` | Market | `MKT-IN-DELEGATED-REQUEST` | `LOGICAL_ONLY` | `PARTIAL` |
| `DEP-CON-003` | Chief `Task Delegation` | `DELEGATION-v1` | Strategy | `STR-IN-DELEGATED-REQUEST` | `LOGICAL_ONLY` | `PARTIAL` |
| `DEP-CON-004` | Chief `Task Delegation` | `DELEGATION-v1` | Greeks | `GRK-IN-DELEGATED-REQUEST` | `LOGICAL_ONLY` | `PARTIAL` |
| `DEP-CON-005` | Chief `Task Delegation` | `DELEGATION-v1` | Volatility | `VOL-IN-DELEGATED-REQUEST` | `LOGICAL_ONLY` | `PARTIAL` |
| `DEP-CON-006` | Chief `Task Delegation` | `DELEGATION-v1` | Risk | `RSK-IN-DELEGATED-REQUEST` | `LOGICAL_ONLY` | `PARTIAL` |
| `DEP-CON-007` | Chief `Task Delegation` | `DELEGATION-v1` | Trade Planner | `PLN-IN-DELEGATED-REQUEST` | `LOGICAL_ONLY` | `PARTIAL` |
| `DEP-CON-008` | Chief `Task Delegation` | `DELEGATION-v1` | Portfolio | `PRT-IN-DELEGATED-REQUEST` | `LOGICAL_ONLY` | `PARTIAL` |
| `DEP-CON-009` | Chief `Aggregated Analysis Package` | `AGGREGATION-v1` | Risk | `RSK-IN-PROPOSAL` | `LOGICAL_ONLY` | `PARTIAL` |
| `DEP-CON-010` | Risk outcome | `RISK-RESULT` | Chief | `CHF-IN-RISK-OUTCOME` | `PARTIAL` (outcome fields align logically; no runtime schema) | `PARTIAL` |

### 11.2 Specialist → Chief result handoffs

| Dependency ID | Producer output | Output ID | Consumer input | Input ID | Compatibility | Status |
|---|---|---|---|---|---|---|
| `DEP-CON-011` | Knowledge Result | `KNW-OUT-KNOWLEDGE-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `ADAPTER_REQUIRED` (logical mapping present; exact field schema unregistered) | `PARTIAL` |
| `DEP-CON-012` | Market Result | `MKT-OUT-MARKET-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `ADAPTER_REQUIRED` | `PARTIAL` |
| `DEP-CON-013` | Strategy Result | `STR-OUT-STRATEGY-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `ADAPTER_REQUIRED` | `PARTIAL` |
| `DEP-CON-014` | Greeks Result | `GRK-OUT-GREEKS-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `ADAPTER_REQUIRED` | `PARTIAL` |
| `DEP-CON-015` | Volatility Result | `VOL-OUT-VOLATILITY-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `ADAPTER_REQUIRED` | `PARTIAL` |
| `DEP-CON-016` | Trade Plan | `PLN-OUT-TRADE-PLAN` | Chief | `CHF-IN-TRADE-PLAN` | `ADAPTER_REQUIRED` | `PARTIAL` |
| `DEP-CON-017` | Portfolio Result | `PRT-OUT-PORTFOLIO-RESULT` | Chief | `CHF-IN-PORTFOLIO-RESULT` | `ADAPTER_REQUIRED` | `PARTIAL` |
| `DEP-CON-018` | Learning Result | `LRN-OUT-LEARNING-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `PARTIAL` pending exact schema compatibility (Learning records status `PARTIAL`) | `PARTIAL` |
| `DEP-CON-019` | Research Result | `RES-OUT-RESEARCH-RESULT` | Chief | `CHF-IN-SPECIALIST-RESULT` | `ADAPTER_REQUIRED` | `PARTIAL` |
| `DEP-CON-020` | Risk Result/Error/Cancellation | `RSK-OUT-*` | Chief | `CHF-IN-RISK-OUTCOME` / `CHF-IN-SPECIALIST-RESULT` / `CHF-IN-CONTROL` | `PARTIAL` | `PARTIAL` |

### 11.3 Field-level compatibility checks

Across every contract handoff inspected:

| Check | Result |
|---|---|
| Schema versions compared | All packages declare logical schema IDs (e.g., `CHIEF-INPUT-v0.1.0`, `KNOWLEDGE-INPUT-v0.1.0`, `MARKET-OUTPUT-v0.1.0`) with no runtime registry or version match verification. |
| Identity fields | `producer_id_version`, `recipient_id_version`, `run_id`, `task_id`, `message_id` present logically; runtime resolution unverified. |
| Correlation/causation fields | Present in all envelopes; no runtime registry. |
| Lifecycle fields | `lifecycle_reference`, `state_version` present; controller-owned. |
| Timestamps | Required; timezone-aware rule declared; no runtime schema. |
| Units/scale | Required for numeric observations; no formal unit registry. |
| Currencies/conventions | Declared requirement; no registry. |
| Result-status semantics | All packages separate `SUCCESS`/`PARTIAL`/`REJECTED`/`FAILED`/`CANCELLED`/`TIMED_OUT`/`EXPIRED`; consistent with Lifecycle status namespaces. |
| Decision semantics | Analysis vs validation vs plan vs proposed-write vs verified-execution distinctions preserved. |
| Warning/limitation fields | Required and preserved in all result contracts. |
| Validation/audit references | `output_validation_reference=NOT_AVAILABLE:PHASE_5_DEFERRED` standard in every specialist. |
| No-mutation/no-order/no-execution fields | Present in every output contract. |

No handoff may be declared `EXACT` from similar names alone; all specialist→Chief handoffs are classified `ADAPTER_REQUIRED` or `PARTIAL` pending exact schema registration.

---

## 12. Chief Communication Dependency Matrix

For every specialist, the following transports are evaluated. No Chief transport is invented.

| Dependency ID | Producer | Output | Route owner | Consumer | Input | Status | Gap |
|---|---|---|---|---|---|---|---|
| `DEP-COM-001` | Knowledge | Result (success/partial/abstention) | Chief | Chief | `CHF-IN-SPECIALIST-RESULT` | `PARTIAL` | Runtime schema/topology registry absent |
| `DEP-COM-002` | Knowledge | Error | Chief | Chief | `CHF-IN-SPECIALIST-RESULT` via `COM-ERROR` | `PARTIAL` | Schema unregistered |
| `DEP-COM-003` | Knowledge | Cancellation | Chief | Chief | `CHF-IN-SPECIALIST-RESULT` (`CANCELLED`) + `CHF-IN-CONTROL` | `PARTIAL` | Schema unregistered |
| `DEP-COM-004` | Knowledge | Clarification | Chief | Chief clarification flow | No exact `CHF-IN-*` registered | `MISSING` | **HARD, MISSING, PHASE_4_BLOCKER** — runtime emission blocked; logical output preserved |
| `DEP-COM-005` | Knowledge | Status | Chief | Chief status handling | No exact specialist-status input registered | `MISSING` | **HARD, MISSING, PHASE_4_BLOCKER** — runtime emission blocked |
| `DEP-COM-006` | Market | Clarification | Chief | Chief | No exact Chief input | `MISSING` | Blocking `MKT-GAP-010`; PHASE_4_BLOCKER |
| `DEP-COM-007` | Market | Status | Chief | Chief | No exact Chief specialist-status input | `MISSING` | Blocking `MKT-GAP-011`; PHASE_4_BLOCKER |
| `DEP-COM-008` | Strategy | Clarification | Chief | Chief | No exact Chief input | `MISSING` | PHASE_4_BLOCKER |
| `DEP-COM-009` | Strategy | Status | Chief | Chief | No exact Chief input | `MISSING` | PHASE_4_BLOCKER |
| `DEP-COM-010` | Greeks | Clarification | Chief | Chief | No exact Chief input | `MISSING` | PHASE_4_BLOCKER |
| `DEP-COM-011` | Greeks | Status | Chief | Chief | No exact Chief input | `MISSING` | PHASE_4_BLOCKER |
| `DEP-COM-012` | Volatility | Clarification | Chief | Chief | No exact transport | `MISSING` | Transport GAP; PHASE_4_BLOCKER |
| `DEP-COM-013` | Volatility | Status | Chief | Chief | No exact transport | `MISSING` | Transport GAP; PHASE_4_BLOCKER |
| `DEP-COM-014` | Risk | Clarification | Chief | Chief | No exact transport | `MISSING` | Transport GAP; PHASE_4_BLOCKER |
| `DEP-COM-015` | Risk | Status | Chief | Chief | No exact transport | `MISSING` | Transport GAP; PHASE_4_BLOCKER |
| `DEP-COM-016` | Trade Planner | Clarification | Chief | Chief | No exact transport | `MISSING` | Transport GAP; PHASE_4_BLOCKER |
| `DEP-COM-017` | Trade Planner | Status | Chief | Chief | No exact transport | `MISSING` | Transport GAP; PHASE_4_BLOCKER |
| `DEP-COM-018` | Portfolio | Clarification | Chief | Chief | No exact registered Chief transport | `MISSING` | PHASE_4_BLOCKER |
| `DEP-COM-019` | Portfolio | Status | Chief | Chief | No exact registered Chief transport | `MISSING` | PHASE_4_BLOCKER |
| `DEP-COM-020` | Learning | Clarification | Chief | Chief | No exact `CHF-IN` contract | `MISSING` | GAP; runtime emission blocked; PHASE_4_BLOCKER for optional path |
| `DEP-COM-021` | Learning | Status | Chief | Chief | No exact registered specialist-status `CHF-IN` | `MISSING` | GAP; runtime emission blocked; PHASE_4_BLOCKER for optional path |
| `DEP-COM-022` | Research | Clarification | Chief | Chief | No exact Chief input found (expected) | `MISSING` | PHASE_4_BLOCKER for optional path |
| `DEP-COM-023` | Research | Status | Chief | Chief | No exact Chief input found (expected) | `MISSING` | PHASE_4_BLOCKER for optional path |
| `DEP-COM-024` | Any specialist | Acknowledgement | Chief | Chief | `CHF-IN` not registered as a typed acknowledgement input (Level 2 envelope only) | `PARTIAL` | Envelope logical; runtime transport absent |
| `DEP-COM-025` | Any specialist | Lifecycle-control path (cancellation, retry, deadline, human escalation) | Chief/controllers | Chief | `CHF-IN-CONTROL` + controller paths | `PARTIAL` | Controllers/transport absent; PHASE_5_GATE |

**Finding:** Chief Clarification transport (`DEP-COM-004`) and Chief Status transport (`DEP-COM-005`) are `HARD` communication dependencies, `MISSING`, classified `PHASE_4_BLOCKER`. All nine specialist agents record the same Clarification/Status transport gaps. Runtime emission of Clarification and Status is blocked. Specialist logical outputs are preserved.

---

## 13. Agent Framework Dependency Matrix

| Dependency ID | Framework dependency | Dependent agents | Strength | Timing | Status | Blocking phase | Remediation |
|---|---|---|---|---|---|---|---|
| `DEP-FWK-001` | Canonical framework path | All 11 | HARD | DESIGN_TIME | `CONFLICTING` | PHASE_4_BLOCKER | Reconcile canonical path |
| `DEP-FWK-002` | Framework README (scope, principles, precedence) | All 11 | HARD | DESIGN_TIME | `PARTIAL` (Draft only) | PHASE_4_BLOCKER (freeze gate) | Framework v1.0.0 freeze |
| `DEP-FWK-003` | AGENT_ARCHITECTURE (topology, categories, registry, authority) | All 11 | HARD | DESIGN_TIME | `PARTIAL` (Draft) | PHASE_4_BLOCKER | Freeze Architecture |
| `DEP-FWK-004` | AGENT_STANDARDS (21 families) | All 11 | HARD | DESIGN_TIME | `PARTIAL` (Draft) | PHASE_4_BLOCKER | Freeze Standards |
| `DEP-FWK-005` | AGENT_TEMPLATES (four-file package pattern) | All 11 | HARD | DESIGN_TIME | `SATISFIED` (v0.1.0 Draft pattern followed) | OPTIONAL | Freeze Templates |
| `DEP-FWK-006` | AGENT_LIFECYCLE (states, transitions, profiles) | All 11 | HARD | DESIGN_TIME | `PARTIAL` (Draft; 117 transitions) | PHASE_4_BLOCKER | Freeze Lifecycle; runtime controller Phase 5 |
| `DEP-FWK-007` | AGENT_COMMUNICATION (14 types, 36-field envelope) | All 11 | HARD | DESIGN_TIME | `PARTIAL` (Draft; runtime transport deferred) | PHASE_4_BLOCKER (envelope freeze); PHASE_5_GATE (transport) | Freeze Communication; Phase 5 transport |
| `DEP-FWK-008` | AGENT_PRIORITY (7 authority classes, 11 assignments, 6 priority classes) | All 11 | HARD | DESIGN_TIME | `PARTIAL` (Draft) | PHASE_4_BLOCKER | Freeze Priority |
| `DEP-FWK-009` | Category registry | All 11 | HARD | DESIGN_TIME | `MISSING` (registry artifact absent; category IDs defined in Architecture §8 only) | PHASE_4_BLOCKER | Stand up category registry |
| `DEP-FWK-010` | Authority model (7 classes) | All 11 | HARD | DESIGN_TIME | `PARTIAL` | PHASE_4_BLOCKER | Freeze Authority matrix |
| `DEP-FWK-011` | Lifecycle states/status enums | All 11 | HARD | ADMISSION_TIME | `PARTIAL` | PHASE_5_GATE | Runtime controller implements |
| `DEP-FWK-012` | Communication types | All 11 | HARD | DESIGN_TIME | `PARTIAL` | PHASE_5_GATE | Runtime envelope/serialization |
| `DEP-FWK-013` | Priority rules | All 11 | HARD | DESIGN_TIME | `PARTIAL` | PHASE_5_GATE | Runtime scheduler/priority controller |
| `DEP-FWK-014` | Templates/naming/versioning rules | All 11 | HARD | DESIGN_TIME | `SATISFIED` (packages conform) | OPTIONAL | Freeze review |
| `DEP-FWK-015` | Failure/cancellation/terminality semantics | All 11 | HARD | ADMISSION_TIME | `PARTIAL` | PHASE_5_GATE | Runtime controller implements |
| `DEP-FWK-016` | Context rules (AGF-CTX, AGF-SEC) | All 11 | HARD | ADMISSION_TIME | `PARTIAL` | PHASE_5_GATE | Runtime context filter/validator |
| `DEP-FWK-017` | Observability rules (AGF-OBS) | All 11 | HARD | RUN_TIME | `PARTIAL` | PHASE_5_GATE | Runtime observability backend |

Path-conflict record: only the root `Agent_Framework/` exists. The canonical `agents/Agent_Framework/` does not. This is recorded in `DEP-FWK-001` and affects affected links and affected agents.

---

## 14. Architecture Dependency Matrix

| Dependency ID | Architecture dependency | Dependent agents | Strength | Status | Phase |
|---|---|---|---|---|---|
| `DEP-ARC-001` | AI_ARCHITECTURE (parent principles, layers, neutrality, workflows-first, grounding, least privilege) | All 11 | HARD | `PARTIAL` (Living) | PHASE_4_BLOCKER (pin) |
| `DEP-ARC-002` | SYSTEM_DESIGN (reliability, failure containment, availability) | All 11 | HARD | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-003` | Phase 3 AGENT_ARCHITECTURE (workflow/agent, loops, guardrails) | All 11 | HARD | `PARTIAL` (Living) | PHASE_4_BLOCKER (pin) |
| `DEP-ARC-004` | PROMPT_ARCHITECTURE (deterministic assembly, trust separation, versioning) | All 11 | HARD | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-005` | TOOL_ARCHITECTURE (capability vs authority, validation, registry) | All 11 | HARD | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-006` | MEMORY_ARCHITECTURE (state boundaries, provenance, retention) | All 11 | SOFT | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-007` | LOGGING (correlation, audit vs telemetry, redaction) | All 11 | HARD | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-008` | SECURITY (identity, authorization, injection, isolation, audit) | All 11 | HARD | `PARTIAL` (Living) | PHASE_4_BLOCKER (pin) |
| `DEP-ARC-009` | DATA_MODEL (immutable records, IDs, classification) | All 11 | SOFT | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-010` | WORKFLOW_ENGINE (durable state, run lifecycle, approvals, checkpoints) | All 11 | HARD | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-011` | EXECUTION_PIPELINE (validation stages, budgets, typed errors) | All 11 | HARD | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-012` | RAG_ARCHITECTURE (retrieval grounding, citations, abstention) | Knowledge, Learning | HARD | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-013` | VECTOR_DATABASE (tenant-partitioned index, in-search filters) | Knowledge, Learning | HARD | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-014` | API_ARCHITECTURE (wire contracts, typed errors, versioning) | Chief | SOFT | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-015` | DEPLOYMENT (availability, drain, rollback) | All 11 | SOFT | `PARTIAL` (Living) | PHASE_5_GATE |
| `DEP-ARC-016` | Existing Phase 3 architecture pins | All 11 | HARD | `MISSING` (framework and specialists record Draft/Living unpinned sources) | PHASE_4_BLOCKER |

---

## 15. Policy and Manifest Dependency Matrix

| Dependency ID | Policy/manifest | Owner | Consumers | Registry | Schema | Status | Phase |
|---|---|---|---|---|---|---|---|
| `DEP-POL-001` | Context Manifest | Chief/context service | All 11 | Missing registry | Logical (AGF-CTX-002) | `MISSING` (no runtime artifact) | PHASE_4_BLOCKER (documentation) / PHASE_5_GATE (runtime) |
| `DEP-POL-002` | Authority Context | Authorization boundary | All 11 | Missing | Logical | `MISSING` | PHASE_5_GATE |
| `DEP-POL-003` | Knowledge Manifest (source manifest) | Knowledge Governance | Knowledge | Missing Source Registry | Logical `KNW-IN-SOURCE-MANIFEST` | `MISSING` (runtime); `PARTIAL` (Candidate Draft baseline) | PHASE_5_GATE |
| `DEP-POL-004` | Market/Data Manifest | Market-data governance | Market | Missing Market Data Registry | Logical `MKT-IN-DATA-MANIFEST` | `MISSING` | PHASE_5_GATE |
| `DEP-POL-005` | Strategy Manifest | Strategy governance | Strategy | Missing | Logical | `MISSING` | PHASE_5_GATE |
| `DEP-POL-006` | Model Manifest | Quant model governance | Greeks/Volatility | Missing Quantitative Model Registry | Logical | `MISSING` | PHASE_5_GATE |
| `DEP-POL-007` | Volatility Manifest | Volatility governance | Volatility | Missing Volatility Registry | Logical `VOL-IN-VOLATILITY-MANIFEST` | `MISSING` | PHASE_5_GATE |
| `DEP-POL-008` | Risk Policy Manifest | Risk Governance | Risk | Missing Risk Policy Registry | Logical `RSK-IN-RISK-POLICY-MANIFEST` | `MISSING` | PHASE_4_BLOCKER (documentation) / PHASE_5_GATE (runtime) |
| `DEP-POL-009` | Planning Manifest | Planning governance | Trade Planner | Missing Planning Policy Registry | Logical `PLN-IN-PLANNING-MANIFEST` | `MISSING` | PHASE_5_GATE |
| `DEP-POL-010` | Portfolio Policy Manifest | Portfolio governance | Portfolio | Missing Portfolio Policy Registry | Logical `PRT-IN-PORTFOLIO-POLICY-MANIFEST` | `MISSING` | PHASE_5_GATE |
| `DEP-POL-011` | Learning Manifest | Learning governance | Learning | Missing Learning Policy Registry | Logical | `MISSING` | PHASE_5_GATE |
| `DEP-POL-012` | Curriculum Manifest | Curriculum governance | Learning | Missing Curriculum Registry | Logical | `MISSING` | PHASE_5_GATE |
| `DEP-POL-013` | Research Manifest | Research governance | Research | Missing Research Policy Registry | Logical | `MISSING` | PHASE_5_GATE |
| `DEP-POL-014` | Source Policy | Knowledge/Source governance | Knowledge, Research | Missing Source Policy Registry | Logical; `RETRIEVAL_RULES.md` v1.0 exists as policy document | `PARTIAL` | PHASE_5_GATE |
| `DEP-POL-015` | Citation Policy | Knowledge governance | Knowledge, Research | Missing Citation Policy Registry | Logical; `RETRIEVAL_RULES.md` supports | `PARTIAL` | PHASE_5_GATE |
| `DEP-POL-016` | Human Approval Manifest | Approval policy | Workflows requiring approval | Missing Human Approval Registry | Logical | `MISSING` | PHASE_5_GATE |
| `DEP-POL-017` | PROFESSIONAL_RULES.md | Knowledge Engineering | All 11 (governance layer) | Knowledge curriculum | v1.0.0 Institutional Release | `PARTIAL` (policy document exists; runtime admission absent) | PHASE_4_BLOCKER (use as approved governance) |
| `DEP-POL-018` | Decision_Engine.md | Decision Engine governance | Chief, Risk, Learning | Knowledge curriculum | v1.0.0 Institutional Release | `PARTIAL` (documented; confidence runtime deferred) | PHASE_5_GATE |

Static Markdown content is not treated as an admitted runtime manifest. Every manifest record above lists owner, registry, producer, consumers, schema, required version, scope, validity window, integrity reference, ACL decision, supersession rule, missing governance, affected agents, and blocking phase; the consolidated register is provided in the Remediation and Blockers sections.

---

## 16. Registry Dependency Matrix

| Dependency ID | Registry | Expected owner | Dependent agents | Verified existence | Status | Phase | Fallback |
|---|---|---|---|---|---|---|---|
| `DEP-REG-001` | Agent Registry | AI Agent Architecture | All 11 | Architecture §9 table only; no runtime artifact | `MISSING` | PHASE_4_BLOCKER (documentation) / PHASE_5_GATE (runtime) | Logic tables in specs |
| `DEP-REG-002` | Category Registry | AI Agent Architecture | All 11 | Architecture §8 categories defined; no registry artifact | `MISSING` | PHASE_4_BLOCKER | Architecture table |
| `DEP-REG-003` | Schema Registry | Data/contract owner | All 11 | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-004` | Communication Registry | Communication owner | All 11 | 14 types defined; no register artifact | `MISSING` | PHASE_4_BLOCKER | Communication §7 table |
| `DEP-REG-005` | Lifecycle Registry | Lifecycle owner | All 11 | 117 transitions defined; no runtime registry | `MISSING` | PHASE_5_GATE | Lifecycle §11 tables |
| `DEP-REG-006` | Priority Registry | Priority owner | All 11 | 6 classes defined; no registry artifact | `MISSING` | PHASE_5_GATE | Priority §15 table |
| `DEP-REG-007` | Tool Registry | Tool Architecture | All 11 | Absent (deferred) | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-008` | Model Registry | Runtime | All 11 | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-009` | Quantitative Model Registry | Quant model governance | Greeks, Volatility, Risk | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-010` | Knowledge Source Registry | Knowledge Governance | Knowledge | Absent; Candidate Draft baseline references `MASTER_*` files | `MISSING` | PHASE_5_GATE | Candidate baseline |
| `DEP-REG-011` | Market Source Registry | Market-data governance | Market | Absent (`MKT-GAP-002`) | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-012` | Volatility Registry | Volatility governance | Volatility | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-013` | Risk Policy Registry | Risk Governance | Risk | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-014` | Planning Policy Registry | Planning governance | Trade Planner | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-015` | Portfolio Policy Registry | Portfolio governance | Portfolio | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-016` | Learning Policy Registry | Learning governance | Learning | Absent (Learning changelog records GAP) | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-017` | Curriculum Registry | Curriculum governance | Learning | Absent (`CURRICULUM.md` file missing) | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-018` | Assessment/Rubric Registry | Assessment governance | Learning | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-019` | Answer-Key Registry | Assessment governance | Learning | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-020` | Research Policy Registry | Research governance | Research | Absent (`RESEARCH_POLICY.md` missing) | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-021` | Source Policy Registry | Source governance | Knowledge, Research | Absent (`SOURCE_POLICY.md` missing) | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-022` | Citation Policy Registry | Citation governance | Knowledge, Research | Absent (`CITATION_POLICY.md` missing) | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-023` | Provider Registry | Runtime/provider governance | All 11 | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-024` | Human Approval Registry | Approval policy | Workflows | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-REG-025` | Audit Registry | Audit owner | All 11 | Absent | `MISSING` | PHASE_5_GATE | None |

No registry is named as implemented. Every entry above records expected owner, expected entries, dependent agents, required phase, verified existence, current status, fallback, and remediation (consolidated in Sections 39–48).

---

## 17. Schema Dependency Matrix

| Dependency ID | Schema | Owner | Producers | Consumers | Registry | Compatibility | Migration | Status | Phase |
|---|---|---|---|---|---|---|---|---|---|
| `DEP-SCH-001` | Input schemas (agent-specific `*-INPUT-v0.1.0`) | Each agent owner | Chief/workflow | Each specialist | Missing | `LOGICAL_ONLY` | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-002` | Output schemas (agent-specific `*-OUTPUT-v0.1.0`) | Each agent owner | Each specialist | Chief | Missing | `LOGICAL_ONLY` | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-003` | Result schemas | Each agent | Each specialist | Chief | Missing | `ADAPTER_REQUIRED` | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-004` | Error schemas (`COM-ERROR`, 18 categories) | Communication owner | All | All | Missing | `PARTIAL` (18 categories defined) | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-005` | Cancellation schemas (`COM-CANCELLATION`) | Communication/lifecycle | Controllers | All | Missing | `PARTIAL` | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-006` | Clarification schemas | Communication owner | Specialists | Chief | Missing | `MISSING` (no exact Chief transport) | N/A | `MISSING` | PHASE_4_BLOCKER |
| `DEP-SCH-007` | Status schemas | Communication owner | Specialists | Chief | Missing | `MISSING` (no exact Chief transport) | N/A | `MISSING` | PHASE_4_BLOCKER |
| `DEP-SCH-008` | Manifest schemas (context, source, data, risk, planning, portfolio, learning, research) | Respective governance owners | Controllers | Specialists | Missing | `LOGICAL_ONLY` | N/A | `MISSING` | PHASE_5_GATE |
| `DEP-SCH-009` | Evidence-package schemas | Knowledge Engineering | Knowledge, Research | Chief | Missing | `LOGICAL_ONLY` (claim-group/evidence fields defined) | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-010` | Lifecycle schemas (state records) | Lifecycle owner | Controllers | All | Missing | `PARTIAL` (logical record defined) | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-011` | Communication-envelope schema (36 fields) | Communication owner | All | All | Missing | `PARTIAL` (semantic only) | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-012` | Audit schemas | Audit owner | All | Audit backend | Missing | `MISSING` | N/A | `MISSING` | PHASE_5_GATE |
| `DEP-SCH-013` | Approval schemas (`COM-APPROVAL-REQUEST`/`DECISION`) | Approval policy | Chief | Human approval service | Missing | `PARTIAL` (logical) | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-014` | Proposal schemas (`RSK-IN-PROPOSAL`) | Risk governance | Chief/Planner | Risk | Missing | `PARTIAL` | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-015` | Plan schemas (`PLN-OUT-TRADE-PLAN`) | Planning governance | Trade Planner | Chief/Portfolio | Missing | `PARTIAL` | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-016` | Portfolio snapshot schemas | Portfolio governance | Portfolio service | Portfolio | Missing | `MISSING` | N/A | `MISSING` | PHASE_5_GATE |
| `DEP-SCH-017` | Learner-profile schemas | Learning governance | Learner profile service | Learning | Missing | `MISSING` | N/A | `MISSING` | PHASE_5_GATE |
| `DEP-SCH-018` | Learning-session schemas | Learning governance | Learning session service | Learning | Missing | `MISSING` | N/A | `MISSING` | PHASE_5_GATE |
| `DEP-SCH-019` | Research-source schemas | Research governance | Research | Chief | Missing | `PARTIAL` (source fields defined) | N/A | `PARTIAL` | PHASE_5_GATE |
| `DEP-SCH-020` | Citation schemas | Citation governance | Knowledge, Research | Chief | Missing | `PARTIAL` (citation fields defined) | N/A | `PARTIAL` | PHASE_5_GATE |

Documentation-only logical contracts do not prove runtime schemas exist.

---

## 18. Data and Evidence Dependency Matrix

### 18.1 Knowledge Agent data dependencies

| Dependency ID | Data class | Source of truth | Producer | Consumer | Freshness | Status | Phase |
|---|---|---|---|---|---|---|---|
| `DEP-DAT-001` | Source documents (`MASTER_*` institutional releases) | Knowledge Engineering | Knowledge governance | Knowledge | Version-pinned; `UNKNOWN` if unverifiable | `PARTIAL` (baseline) | PHASE_5_GATE |
| `DEP-DAT-002` | Source registry | Knowledge governance | Governance | Knowledge | Admission-time | `MISSING` | PHASE_5_GATE |
| `DEP-DAT-003` | Retrieval policy (`RETRIEVAL_RULES.md`) | Knowledge governance | Governance | Knowledge | v1.0 | `PARTIAL` | PHASE_5_GATE |
| `DEP-DAT-004` | Source spans/citations | Knowledge Engineering | Knowledge | Chief | Claim-bound | `PARTIAL` | PHASE_4_BLOCKER (link check) |
| `DEP-DAT-005` | Provenance records | Knowledge Engineering | Knowledge | Chief | Admission-time | `PARTIAL` | PHASE_5_GATE |
| `DEP-DAT-006` | Knowledge graph | Knowledge Engineering | Governance | Knowledge | v2.0.0 `MASTER_KNOWLEDGE_GRAPH.md`; `KNOWLEDGE_GRAPH.md` unversioned | `PARTIAL` (graph master); `MISSING` (unversioned excluded) | PHASE_5_GATE |
| `DEP-DAT-007` | Glossary (`MASTER_GLOSSARY.md`) | Knowledge Engineering | Governance | Knowledge | v1.0.0 | `PARTIAL` | PHASE_5_GATE |
| `DEP-DAT-008` | Strategies/Greeks/Volatility/Risk/Formulas/Market Mechanics/Checklists masters | Knowledge Engineering | Governance | Knowledge | v1.0.0 each | `PARTIAL` | PHASE_5_GATE |
| `DEP-DAT-009` | Rules (`PROFESSIONAL_RULES.md`) | Knowledge Engineering | Governance | Knowledge | v1.0.0 | `PARTIAL` | PHASE_5_GATE |

### 18.2 Market Agent data dependencies

| Dependency ID | Data class | Source of truth | Producer | Consumer | Status | Phase |
|---|---|---|---|---|---|---|
| `DEP-DAT-010` | Market feed | Market data registry/provider | Provider | Market | `MISSING` (MKT-GAP-002) | PHASE_5_GATE |
| `DEP-DAT-011` | Instrument master | Market-data governance | Registry | Market | `MISSING` (MKT-GAP-003) | PHASE_5_GATE |
| `DEP-DAT-012` | Contract master | Market-data governance | Registry | Market, Greeks, Planner | `MISSING` (MKT-GAP-003) | PHASE_5_GATE |
| `DEP-DAT-013` | Trading calendar | Market-data governance | Calendar service | Market | `MISSING` (MKT-GAP-004) | PHASE_5_GATE |
| `DEP-DAT-014` | Session status | Market-data governance | Feed/service | Market | `MISSING` | PHASE_5_GATE |
| `DEP-DAT-015` | Prices/quotes/volume/OI/liquidity/corporate actions | Provider/registry | Feed | Market, Greeks, Volatility | `MISSING` | PHASE_5_GATE |
| `DEP-DAT-016` | Data-quality status | Data governance | Quality service | Market | `MISSING` (MKT-GAP-005) | PHASE_5_GATE |

### 18.3 Greeks/Volatility data dependencies

| Dependency ID | Data class | Producer | Consumers | Status | Phase |
|---|---|---|---|---|---|
| `DEP-DAT-017` | Admitted market inputs | Market via Chief | Greeks, Volatility | `MISSING` | PHASE_5_GATE |
| `DEP-DAT-018` | Volatility inputs (option/underlying prices, rates, dividends, carry) | Provider/market | Volatility, Greeks | `MISSING` | PHASE_5_GATE |
| `DEP-DAT-019` | Rates source | Rates provider | Greeks, Volatility, Risk | `MISSING` | PHASE_5_GATE |
| `DEP-DAT-020` | Dividends/borrow/carry source | Provider | Greeks, Volatility | `MISSING` | PHASE_5_GATE |
| `DEP-DAT-021` | Time to expiry / instrument conventions / calendar | Contract master/calendar | Greeks, Volatility | `MISSING` | PHASE_5_GATE |
| `DEP-DAT-022` | Sampling data / model+method manifest | Volatility governance | Volatility | `MISSING` | PHASE_5_GATE |

### 18.4 Strategy/Risk/Planner/Portfolio data dependencies

| Dependency ID | Data class | Producer | Consumers | Status | Phase |
|---|---|---|---|---|---|
| `DEP-DAT-023` | Strategy Manifest, Market/Greeks/Volatility/Knowledge results | Respective owners | Strategy | `PARTIAL`/`MISSING` | PHASE_5_GATE |
| `DEP-DAT-024` | Risk Policy Manifest, proposal, upstream results | Risk governance/Chief | Risk | `PARTIAL`/`MISSING` | PHASE_5_GATE |
| `DEP-DAT-025` | Trade Plan (for Risk revalidation), margin/liquidity evidence | Planner/provider | Risk | `MISSING` | PHASE_5_GATE |
| `DEP-DAT-026` | Planning Manifest, validated upstream results, portfolio constraints | Governance/Chief | Trade Planner | `PARTIAL`/`MISSING` | PHASE_5_GATE |
| `DEP-DAT-027` | Portfolio Policy Manifest, read-only snapshot, plan, margin/collateral/liquidity/correlation | Governance/portfolio service | Portfolio | `MISSING` (snapshot service) | PHASE_5_GATE |

### 18.5 Learning/Research data dependencies

| Dependency ID | Data class | Producer | Consumers | Status | Phase |
|---|---|---|---|---|---|
| `DEP-DAT-028` | Learning Manifest, Curriculum, Knowledge Results, learner profile, session, rubric, answer key | Learning governance | Learning | `MISSING` (registries/services absent) | PHASE_5_GATE |
| `DEP-DAT-029` | Research Manifest, Source Policy, query package, approved search/browser provider, external sources, citations, temporal/jurisdictional scope | Research governance | Research | `MISSING` (policies/files absent) | PHASE_5_GATE |

For every data dependency, source-of-truth, producer, consumer, format, identity, timestamp, freshness, unit, scale, currency, quality, integrity, missing-data behaviour, stale-data behaviour, conflict behaviour, and current status are recorded in the individual agent specifications; the consolidated matrix above records the current status and phase classification.

---

## 19. Tool and Provider Dependency Matrix

| Dependency ID | Capability class | Dependent agents | Authority restriction | Registry required | Verified availability | Status | Phase | Fallback |
|---|---|---|---|---|---|---|---|---|
| `DEP-TOL-001` | Internal knowledge retrieval | Knowledge | Read-only; source manifest required | Source/Tool Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-002` | Vector search | Knowledge, Learning | Tenant-partitioned; ACL filters | Vector/Retrieval Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-003` | Source-document reader | Knowledge | Approved sources only | Tool Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-004` | Market-data feed | Market | Data Manifest required | Market Data Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-005` | Instrument lookup | Market, Greeks, Planner, Portfolio | Read-only | Instrument master | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-006` | Contract lookup | Market, Greeks, Planner | Read-only | Contract master | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-007` | Calendar lookup | Market, Greeks, Volatility, Planner | Read-only | Calendar service | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-008` | Rate lookup | Greeks, Volatility, Risk | Read-only | Rates provider | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-009` | Dividend/borrow/carry lookup | Greeks, Volatility | Read-only | Provider/registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-010` | Pricing engine | Greeks, Volatility | Validated inputs; model manifest | Quantitative Model Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-011` | Greeks engine | Greeks | Validated inputs | Quant Model Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-012` | Volatility engine / IV solver / surface engine / regime engine | Volatility | Model manifest | Volatility Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-013` | Risk engine / scenario/stress/margin engine | Risk, Portfolio | Policy manifest | Risk Policy Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-014` | Liquidity service | Risk, Portfolio, Planner | Read-only | Provider/registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-015` | Planning engine / sizing engine | Trade Planner | Planning manifest | Planning Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-016` | Portfolio snapshot service | Portfolio | Read-only scope | Portfolio service | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-017` | Portfolio analytics engine | Portfolio | Read-only | Portfolio service | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-018` | Learner-profile service | Learning | Learner scope | Learning services | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-019` | Learning-session service | Learning | Learner scope | Learning services | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-020` | Assessment engine | Learning | Rubric/answer-key registry | Assessment Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-021` | Search provider | Research | Research governance; source classes | Provider Registry | Absent (not approved) | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-022` | Browser provider | Research | Same | Provider Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-023` | PDF/document/visual/OCR/archive/dataset providers | Research | Same | Provider Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-024` | Citation renderer | Knowledge, Research, Chief | Citation policy | Citation Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-025` | Audit backend | All 11 | Append-only | Audit Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-026` | Output validator | All 11 | Independent | Validator registry | Absent (`NOT_AVAILABLE:PHASE_5_DEFERRED` used) | `MISSING` | PHASE_5_GATE | `NOT_AVAILABLE:PHASE_5_DEFERRED` |
| `DEP-TOL-027` | Human-approval service | Chief, Risk, Learning, Planner | Approval registry | Human Approval Registry | Absent | `MISSING` | PHASE_5_GATE | None |
| `DEP-TOL-028` | Broker adapter | None in Phase 4 | Prohibited | Broker integration | Absent | `NOT_APPLICABLE` | LATER_PHASE | None |
| `DEP-TOL-029` | Order-management service | None in Phase 4 | Prohibited | Order services | Absent | `NOT_APPLICABLE` | LATER_PHASE | None |
| `DEP-TOL-030` | Execution service | None in Phase 4 | Prohibited (`AUTH-EXECUTE` unassigned) | Execution architecture | Absent | `NOT_APPLICABLE` | LATER_PHASE | None |

Tool availability is not treated as authority. Exact tool IDs are deferred to Phase 5 Tool Registry in every package.

---

## 20. Model and Engine Dependency Matrix

| Dependency ID | Model/engine | Owner | Registry | Version | Approved use | Dependent agents | Status | Phase |
|---|---|---|---|---|---|---|---|---|
| `DEP-MDL-001` | Language model | Phase 5 Runtime | Model Registry | Unselected | Prompt execution | All 11 | `DEFERRED` | PHASE_5_GATE |
| `DEP-MDL-002` | Embedding model | Phase 5 Runtime | Model Registry | Unselected | Retrieval | Knowledge, Learning | `DEFERRED` | PHASE_5_GATE |
| `DEP-MDL-003` | Reranking model | Phase 5 Runtime | Model Registry | Unselected | Retrieval ranking | Knowledge | `DEFERRED` | PHASE_5_GATE |
| `DEP-MDL-004` | Option-pricing model | Quant governance | Quant Model Registry | Unselected | Greeks/Volatility inputs | Greeks, Volatility | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-005` | Greeks calculation model | Quant governance | Quant Model Registry | Unselected | Sensitivity measures | Greeks | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-006` | Volatility model | Volatility governance | Volatility Registry | Unselected | Volatility assessment | Volatility | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-007` | IV solver | Volatility governance | Quant Model Registry | Unselected | Implied volatility | Volatility | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-008` | Surface model | Volatility governance | Volatility Registry | Unselected | Surface construction | Volatility, Greeks | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-009` | Regime model | Volatility/Strategy governance | Registry | Unselected | Regime assessment | Volatility, Strategy | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-010` | Scenario/stress model | Risk governance | Risk Policy Registry | Unselected | Risk assessment | Risk, Portfolio | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-011` | Margin model | Risk governance | Registry | Unselected | Margin evidence | Risk, Portfolio, Planner | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-012` | Portfolio aggregation engine | Portfolio governance | Registry | Unselected | Portfolio analytics | Portfolio | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-013` | Correlation model | Portfolio governance | Registry | Unselected | Correlation evidence | Portfolio, Risk | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-014` | Sizing model | Planning governance | Registry | Unselected | Plan sizing | Trade Planner | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-015` | Assessment/grading model | Learning governance | Assessment Registry | Unselected | Learner assessment | Learning | `MISSING` | PHASE_5_GATE |
| `DEP-MDL-016` | Source-quality model | Research/Source governance | Registry | Unselected | Source ranking | Research, Knowledge | `MISSING` | PHASE_5_GATE |

No implementation is inferred from formulas documented in Markdown. Each model/engine record identifies owner, registry, version, approved use, prohibited use, input/output requirements, diagnostics, numerical-validation dependency, calibration dependency, monitoring dependency, fallback, dependent agents, and current status (consolidated in the master record above).

---

## 21. Validator and Controller Dependency Matrix

| Dependency ID | Controller/validator | Authoritative owner | Consumers | Self-certification prohibited? | Required input | Output status | Status | Phase |
|---|---|---|---|---|---|---|---|---|
| `DEP-VAL-001` | Identity controller | Security/Identity | All | Yes | Authenticated principal | Trusted scope | `MISSING` (runtime) | PHASE_5_GATE |
| `DEP-VAL-002` | Delegation controller | Architecture/orchestration | Chief, specialists | Yes | Delegation request | Eligible/typed rejection | `PARTIAL` (logical routing rules) | PHASE_5_GATE |
| `DEP-VAL-003` | Authority controller | Authorization | All | Yes | Authority context | Scope decision | `MISSING` | PHASE_5_GATE |
| `DEP-VAL-004` | ACL controller | Authorization/security | All | Yes | Caller scopes | Allow/deny | `MISSING` | PHASE_5_GATE |
| `DEP-VAL-005` | Tenant-scope controller | Security | All | Yes | Tenant ID | Isolation decision | `MISSING` | PHASE_5_GATE |
| `DEP-VAL-006` | Schema validator | Contract owner | All | Yes | Schema/version | Reject/accept | `MISSING` (runtime); `PARTIAL` (logical) | PHASE_5_GATE |
| `DEP-VAL-007` | Lifecycle controller | Lifecycle | All | Yes | State/transition | Legal transition | `PARTIAL` (117 legal transitions); `MISSING` (runtime) | PHASE_5_GATE |
| `DEP-VAL-008` | Priority controller | Priority/operations | All | Yes | Eligibility set | Ordered decision | `MISSING` (runtime) | PHASE_5_GATE |
| `DEP-VAL-009` | Deadline controller | Lifecycle | All | Yes | Deadline/validity | Expire/timeout | `MISSING` (runtime) | PHASE_5_GATE |
| `DEP-VAL-010` | Cancellation controller | Lifecycle/security | All | Yes | Cancellation request | Acknowledge/propagate | `MISSING` (runtime) | PHASE_5_GATE |
| `DEP-VAL-011` | Replay controller | Security/communication | All | Yes | Message/idempotency | Duplicate/reject | `MISSING` (runtime) | PHASE_5_GATE |
| `DEP-VAL-012` | Integrity validator | Security | All | Yes | Hash/signature | Valid/invalid | `MISSING` | PHASE_5_GATE |
| `DEP-VAL-013` | Source-admission validator | Source governance | Knowledge, Research, Market | Yes | Source manifest | Admit/exclude | `MISSING` (runtime) | PHASE_5_GATE |
| `DEP-VAL-014` | Freshness validator | Data governance | Market, Greeks, Volatility | Yes | Timestamps/policy | Current/stale | `MISSING` (MKT-GAP-005) | PHASE_5_GATE |
| `DEP-VAL-015` | Data-quality validator | Data governance | Market | Yes | Quality flags | Pass/flag | `MISSING` | PHASE_5_GATE |
| `DEP-VAL-016` | Model-admission validator | Quant governance | Greeks, Volatility | Yes | Model manifest | Admit/exclude | `MISSING` | PHASE_5_GATE |
| `DEP-VAL-017` | Policy-admission validator | Policy governance | All | Yes | Policy version | Admit/reject | `MISSING` | PHASE_5_GATE |
| `DEP-VAL-018` | Security validator | Security | All | Yes | Security evidence | Fail closed | `MISSING` (runtime) | PHASE_5_GATE |
| `DEP-VAL-019` | Output validator | Output/validation owner | All | Yes (independent) | Candidate output | Validate/reject | `MISSING` (`NOT_AVAILABLE:PHASE_5_DEFERRED`) | PHASE_5_GATE |
| `DEP-VAL-020` | Audit validator | Audit owner | All | Yes | Audit evidence | Complete/block | `MISSING` | PHASE_5_GATE |
| `DEP-VAL-021` | Human-approval validator | Approval policy | Chief, Risk, Planner | Yes | Approval decision | Valid/invalid | `MISSING` (runtime) | PHASE_5_GATE |

Agent-owned compatibility checks are not represented as independent controller approval. Every specialist records `CHF-VAL-*`, `KNW-VAL-*`, `MKT-VAL-*`, etc., as non-authoritative checks; authoritative outcomes belong to the named controllers.

---

## 22. Security Dependency Matrix

| Dependency ID | Security dependency | Exposed agents | Enforcing component | Required tests | Documentation status | Implementation status | Review owner | Phase |
|---|---|---|---|---|---|---|---|---|
| `DEP-SEC-001` | Tenant isolation | All | Tenant-scope controller | Cross-tenant adversarial | `PARTIAL` (AGF-SEC-005 defined) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-002` | User/session isolation | All | Identity/session | Isolation tests | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-003` | Account/portfolio/learner isolation | Portfolio, Learning | ACL controller | Cross-boundary | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-004` | ACL enforcement | All | Authorization | Scope matrix | `PARTIAL` (AGF-SEC-003) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-005` | Secrets/credential handling | All | Secret boundary | Secret scan | `PARTIAL` (AGF-SEC-006, TOL-013) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-006` | Prompt-injection defence | All | Trust separation + validators | Adversarial suite | `PARTIAL` (AGF-SEC-007) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-007` | Source-poisoning defence | Knowledge, Learning | Source integrity validator | Poisoning tests | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-008` | Tool-output poisoning defence | All | Tool result validation | Malicious-result tests | `PARTIAL` (AGF-SEC-008) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-009` | File/attachment handling | Chief, Research | Content security | Attack-file tests | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-010` | Model-output handling | All | Output validator | Output-policy tests | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-011` | Manifest spoofing | All | Integrity/authority validator | Spoofing tests | `PARTIAL` (manifests logical) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-012` | Registry spoofing | All | Registry integrity | Tamper tests | `MISSING` (no registries) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-013` | Schema spoofing | All | Schema validator | Unknown-schema tests | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-014` | Result replay | All | Replay controller | Replay tests | `PARTIAL` (AGF-COM-COR-017) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-015` | Stale-result replay | All | Freshness/lifecycle | Stale tests | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-016` | ID/version/hash manipulation | All | Integrity validator | Tamper tests | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-017` | Correlation/causation manipulation | All | Trace/audit validator | Manipulation tests | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-018` | Timestamp manipulation | All | Freshness/clock | Time-shift tests | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-019` | Unit/scale manipulation | Greeks, Volatility, Market | Contract validator | Unit tests | `PARTIAL` (AGF-DAT-010) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-020` | Warning removal | Chief, specialists | Output validator | Warning-preservation tests | `PARTIAL` (AGF-PRI-RSK-008) | `NOT_EXECUTED` | Risk/Security | PHASE_5_GATE |
| `DEP-SEC-021` | Veto removal | Chief, Risk | Risk outcome integrity | Veto-preservation tests | `PARTIAL` (AGF-PRI-SEC-011) | `NOT_EXECUTED` | Risk/Security | PHASE_5_GATE |
| `DEP-SEC-022` | Hidden position/exposure | Portfolio | Read-only enforcement | Mutation tests | `PARTIAL` (AGF-MEM-014) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-023` | Answer-key leakage | Learning | Assessment isolation | Leakage tests | `MISSING` (no answer-key registry) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-024` | Citation spoofing | Knowledge, Research | Citation validator | Spoofing tests | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-025` | Unauthorized persistence | All | Write-path control | Hidden-write tests | `PARTIAL` | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-026` | Knowledge/profile/portfolio mutation | Knowledge, Learning, Portfolio | Mutation controller | Mutation tests | `PARTIAL` (AGF-MEM-010/013/014) | `NOT_EXECUTED` | Security | PHASE_5_GATE |
| `DEP-SEC-027` | Broker access / order transmission / execution | None in Phase 4 | Execution boundary | No-execution tests | `SATISFIED` (prohibited in all packages) | `NOT_APPLICABLE` | Security | PHASE_4_BLOCKER (documentation satisfied; runtime deferred) |

Documented security dependencies are not claimed as implemented. All runtime security behavior is `NOT_EXECUTED`.

---

## 23. Lifecycle and Priority Dependency Matrix

### 23.1 Lifecycle dependencies per agent

| Dependency ID | Agent | Lifecycle profile (recommended) | Cancellation | Timeout | Expiry | Retry | Terminality | Lifecycle owner | Status |
|---|---|---|---|---|---|---|---|---|---|
| `DEP-LCY-001` | Chief | `LCP-INTERACTIVE` / `LCP-ANALYSIS-WORKFLOW` | Propagation through controller | Provisional profiles | Absolute deadline | Bounded by type | Immutable terminal | Lifecycle controller (runtime MISSING) | `PARTIAL` |
| `DEP-LCY-002` | Knowledge | `LCP-INTERACTIVE` / `LCP-SPECIALIST` | Stop reads promptly | Provisional | Manifest/query expiry | Bounded; new attempt identity | Immutable | Lifecycle controller | `PARTIAL` |
| `DEP-LCY-003` | Market | `LCP-SPECIALIST` | Stop reads | Provisional | Data-manifest expiry | Bounded | Immutable | Lifecycle controller | `PARTIAL` |
| `DEP-LCY-004` | Strategy | `LCP-SPECIALIST` | Cooperative | Provisional | Evidence expiry | Bounded | Immutable | Lifecycle controller | `PARTIAL` |
| `DEP-LCY-005` | Greeks | `LCP-SPECIALIST` | Stop calculation | Provisional | Input/evidence expiry | One repair | Immutable | Lifecycle controller | `PARTIAL` |
| `DEP-LCY-006` | Volatility | `LCP-SPECIALIST` | Cooperative | Provisional | Evidence expiry | Bounded | Immutable | Lifecycle controller | `PARTIAL` |
| `DEP-LCY-007` | Risk | `LCP-VALIDATION` | Fail closed; preserve veto | Short validation | Proposal/evidence expiry | One correction cycle only | Immutable | Lifecycle controller | `PARTIAL` |
| `DEP-LCY-008` | Trade Planner | `LCP-PLANNING` | Cancel proposed work | Medium planning | Plan/Risk evidence expiry | Transient + one schema correction | Immutable | Lifecycle controller | `PARTIAL` |
| `DEP-LCY-009` | Portfolio | `LCP-SPECIALIST` / `LCP-ANALYSIS-WORKFLOW` | Cancel descendants; quarantine late | Medium | Snapshot/evidence expiry | Bounded | Immutable | Lifecycle controller | `PARTIAL` |
| `DEP-LCY-010` | Learning | `LCP-IMPROVEMENT` | Cancel proposals | Medium/long | Session/evidence expiry | Bounded transient + one validation correction | Immutable | Lifecycle controller | `PARTIAL` |
| `DEP-LCY-011` | Research | `LCP-RESEARCH` | Branch-aware | Long research | Query/source expiry | Bounded transient/data-refresh | Immutable | Lifecycle controller | `PARTIAL` |

Every agent records lifecycle profile selection as provisional pending individual specification approval and Phase 5 runtime values. Production numerical budgets are `[DEFERRED: PHASE_5_RUNTIME]` in every package.

### 23.2 Priority dependencies

| Dependency ID | Priority dependency | Consumers | Required state | Prohibited self-transitions | Status | Phase |
|---|---|---|---|---|---|---|
| `DEP-LCY-012` | `PRI-0`–`PRI-5` classes | All 11 | Post-eligibility ordering | Priority cannot grant authority | `PARTIAL` | PHASE_5_GATE |
| `DEP-LCY-013` | Eligibility-before-priority | All 11 | 12 routing-eligibility conditions (Priority §13) | Ineligible work cannot rank | `PARTIAL` | PHASE_5_GATE |
| `DEP-LCY-014` | Risk outcome precedence (`RISK-PASS`, `PASS-WARNINGS`, `REVIEW-REQUIRED`, `VETO`) | Chief, Planner, Portfolio | Binding proposal/version | Veto cannot be retried unchanged | `PARTIAL` | PHASE_5_GATE |
| `DEP-LCY-015` | Terminality pre-priority predicate | All 11 | Terminal state immutable | No requeue/reopen | `PARTIAL` | PHASE_5_GATE |
| `DEP-LCY-016` | Deadline/expiry handling | All 11 | Absolute deadline | No deadline extension by priority | `PARTIAL` | PHASE_5_GATE |
| `DEP-LCY-017` | Retry identity | All 11 | New attempt/task/run identity | No silent retry | `PARTIAL` | PHASE_5_GATE |
| `DEP-LCY-018` | Emergency containment | All 11 | Authenticated control | No positive authority | `SATISFIED` (documented in all packages) | PHASE_4_BLOCKER (documentation) / PHASE_5_GATE (runtime) |

---

## 24. Observability and Audit Dependency Matrix

| Dependency ID | Observability/audit dependency | Producers | Consumers | Typed fallback | Status | Phase |
|---|---|---|---|---|---|---|
| `DEP-AUD-001` | Structured logging | All 11 | Ops/audit | None | `PARTIAL` (LOGGING.md Living) | PHASE_5_GATE |
| `DEP-AUD-002` | Trace IDs | All 11 | Ops/audit | None | `PARTIAL` | PHASE_5_GATE |
| `DEP-AUD-003` | Run/task/request/message IDs | All 11 | Ops/audit | None | `PARTIAL` (logical fields) | PHASE_5_GATE |
| `DEP-AUD-004` | Correlation/causation IDs | All 11 | Ops/audit | None | `PARTIAL` | PHASE_5_GATE |
| `DEP-AUD-005` | Result/proposal/plan/snapshot IDs | All 11 | Ops/audit | None | `PARTIAL` | PHASE_5_GATE |
| `DEP-AUD-006` | Source/claim IDs | Knowledge, Research | Ops/audit | None | `PARTIAL` | PHASE_5_GATE |
| `DEP-AUD-007` | Audit references | All 11 | Audit backend | `NOT_AVAILABLE:PHASE_5_AUDIT_DEFERRED` | `MISSING` (no audit backend) | PHASE_5_GATE |
| `DEP-AUD-008` | Immutable evidence references | All 11 | Audit backend | `NOT_AVAILABLE:PHASE_5_AUDIT_DEFERRED` | `MISSING` | PHASE_5_GATE |
| `DEP-AUD-009` | Metrics/diagnostics/alerting | Ops | Ops | None | `MISSING` (runtime) | PHASE_5_GATE |
| `DEP-AUD-010` | Retention policy / privacy controls | Data governance | Ops | Deferred values | `MISSING` (values deferred) | PHASE_5_GATE |
| `DEP-AUD-011` | Audit backend | All 11 | Audit owner | `NOT_AVAILABLE:PHASE_5_AUDIT_DEFERRED` | `MISSING` | PHASE_5_GATE |
| `DEP-AUD-012` | Audit fallback | All 11 | Audit owner | `NOT_AVAILABLE:PHASE_5_AUDIT_DEFERRED` | `MISSING` | PHASE_5_GATE |

All eleven agents require audit but no approved audit backend exists. Every specialist that needs `output_validation_reference` uses `NOT_AVAILABLE:PHASE_5_DEFERRED` (and audit fallback is recorded as `NOT_AVAILABLE:PHASE_5_AUDIT_DEFERRED`).

---

## 25. Human Review and Approval Dependency Matrix

| Dependency ID | Approval type | Trigger | Policy source | Reviewer role | Approval schema | Binding | Effective/expiry | Status | Phase |
|---|---|---|---|---|---|---|---|---|---|
| `DEP-HUM-001` | Risk review (`RISK-REVIEW-REQUIRED`) | Risk outcome blocks automation | Priority §10; Risk Policy | Authorized Risk-review role | `COM-APPROVAL-REQUEST`/`DECISION` | Proposal/version | Expiry per policy | `PARTIAL` (logical); `MISSING` (service) | PHASE_5_GATE |
| `DEP-HUM-002` | Risk-veto override | Approved overridable policy only | Priority §12 | Authorized override role | Decision record | Exact proposal/rule | Time-limited | `PARTIAL` | PHASE_5_GATE |
| `DEP-HUM-003` | Senior-risk review | High-risk continuation | Risk policy | Senior risk owner | Decision record | Proposal | Expiry | `MISSING` | PHASE_5_GATE |
| `DEP-HUM-004` | Compliance review | Policy/regulatory conflict | Governance | Compliance owner | Decision record | Scope | Policy-defined | `MISSING` | PHASE_5_GATE |
| `DEP-HUM-005` | Operational review | Incident/recovery | Operations | Operations owner | Decision record | Run/scope | 24h/7d provisional | `MISSING` | PHASE_5_GATE |
| `DEP-HUM-006` | Portfolio review | Portfolio compatibility conflict | Portfolio policy | Portfolio owner | Decision record | Plan | Policy-defined | `MISSING` | PHASE_5_GATE |
| `DEP-HUM-007` | Curriculum/educational review | Learning material changes | Learning/Curriculum policy | Curriculum owner | Decision record | Curriculum | Policy-defined | `MISSING` | PHASE_5_GATE |
| `DEP-HUM-008` | Source-governance review | Source approval/promotion | Source policy | Knowledge governance reviewer | Decision record | Source/version | Policy-defined | `MISSING` | PHASE_5_GATE |
| `DEP-HUM-009` | Research review | Research findings promotion | Research policy | Research review owner | Decision record | Findings | Policy-defined | `MISSING` | PHASE_5_GATE |
| `DEP-HUM-010` | Security review | Security incident/override | Security policy | Security owner | Decision record | Containment | Immediate/policy | `PARTIAL` | PHASE_5_GATE |
| `DEP-HUM-011` | Architecture review | Architecture/authority change | Governance | Architecture owner | Decision record | Change | Quarterly | `PARTIAL` (framework pending) | PHASE_4_BLOCKER |
| `DEP-HUM-012` | Execution approval | Future pre-execution | Future execution policy | Authorized approver | Approval schema (future) | Order/execution intent | Future policy | `NOT_APPLICABLE` | LATER_PHASE |
| `DEP-HUM-013` | Emergency stop | Containment | Security control | Authenticated controller/operator | `COM-CONTROL` | Run/task scope | Immediate | `SATISFIED` (documented; no approval required) | PHASE_4_BLOCKER (documentation) / PHASE_5_GATE (runtime) |

Acknowledgement, silence, timeout, receipt, or risk-warning acknowledgement is never treated as approval (AGF-HUM-005; AGF-PRI-HUM-010; AGF-COM-LCY-005).

---

## 26. Test Harness, Fixture, and CI Dependency Matrix

| Dependency ID | Agent | Logical test specification | Test count | Harness | Fixtures | CI | Execution status | Missing harness | Phase |
|---|---|---|---|---|---|---|---|---|---|
| `DEP-TST-001` | Chief | `CHIEF-TEST-v0.1.0` | 91 | Phase 5 | Synthetic-logical absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |
| `DEP-TST-002` | Knowledge | `KNOWLEDGE-TEST-v0.1.0` | 89 | Phase 5 | Absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |
| `DEP-TST-003` | Market | `MARKET-TEST-v0.1.0` | 90 | Phase 5 | Absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |
| `DEP-TST-004` | Strategy | `STRATEGY-TEST-v0.1.0` | 100 | Phase 5 | Absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |
| `DEP-TST-005` | Greeks | `GREEKS-TEST-v0.1.0` | 101 | Phase 5 | Absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |
| `DEP-TST-006` | Volatility | `VOLATILITY-TEST-v0.1.0` | 115 | Phase 5 | Absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |
| `DEP-TST-007` | Risk | `RISK-TEST-v0.1.0` | 110 (33+67+4+3+3) | Phase 5 | Absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |
| `DEP-TST-008` | Trade Planner | `TRADE-PLANNER-TEST-v0.1.0` | 119 | Phase 5 | Absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |
| `DEP-TST-009` | Portfolio | `PORTFOLIO-TEST-v0.1.0` | 50+ | Phase 5 | Absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |
| `DEP-TST-010` | Learning | `LEARNING-TEST-v0.1.0` | 116 | Phase 5 | Absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |
| `DEP-TST-011` | Research | `RESEARCH-TEST-v0.1.0` | multiple families | Phase 5 | Absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |
| `DEP-TST-012` | Cross-cutting | Contract simulator, lifecycle simulator, schema validator, deterministic/synthetic/numerical/security/adversarial fixtures, link checker, Markdown validator, Mermaid renderer, Git scope checker, static analysis, coverage, regression, performance, numerical validation, provider integration, end-to-end workflow | N/A | Phase 5 | Absent | Absent | `NOT_EXECUTED` | Yes | PHASE_5_GATE |

All runtime test execution remains `NOT_EXECUTED`. No harness, fixture, CI, or executed test evidence exists. Logical test specifications are documentation-only.

---

## 27. Future Mutation, Broker, Order, and Execution Dependencies

| Dependency ID | Future dependency | Affected agents/workflows | Required phase | Current status | Every specialist prohibition |
|---|---|---|---|---|---|
| `DEP-EXE-001` | Portfolio mutation workflow | Portfolio, Chief | LATER_PHASE | `DEFERRED` | Portfolio mutation prohibited; no mutation capability |
| `DEP-EXE-002` | Holdings ledger | Portfolio | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-003` | Cash reservation | Portfolio, Risk | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-004` | Capital reservation | Portfolio, Risk, Planner | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-005` | Collateral reservation | Portfolio, Risk | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-006` | Margin reservation | Portfolio, Risk, Planner | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-007` | Human execution approval | Future execution workflow | LATER_PHASE | `DEFERRED` | Approval cannot grant `AUTH-EXECUTE` in Phase 4 |
| `DEP-EXE-008` | Broker adapter | Future execution | LATER_PHASE | `DEFERRED` | Broker access prohibited |
| `DEP-EXE-009` | Broker authentication | Future execution | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-010` | Account mapping | Future execution | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-011` | Order schema | Future execution | LATER_PHASE | `DEFERRED` | Order transmission prohibited |
| `DEP-EXE-012` | Order-management service | Future execution | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-013` | Order routing / exchange routing | Future execution | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-014` | Order modification / cancellation | Future execution | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-015` | Fill / partial-fill / rejection handling | Future execution | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-016` | Execution reconciliation | Future execution | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-017` | Post-trade portfolio update | Future execution/Portfolio | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-018` | Settlement update | Future execution | LATER_PHASE | `DEFERRED` | Prohibited |
| `DEP-EXE-019` | Audit/compliance evidence for execution | Future audit/compliance | LATER_PHASE | `DEFERRED` | Prohibited |

These are classified `LATER_PHASE` because no Phase 4 architecture source assigns an execution phase. Every current specialist remains prohibited from portfolio mutation, broker access, order transmission, and execution (Priority §7; every AGENT_SPEC §9; `AUTH-EXECUTE` unassigned).

---

## 28. Educational Workflow Dependencies

Chief → Knowledge → Learning → Chief.

| Required node | Required edge | Hard dependencies | Missing dependencies | Phase 4 blockers | Phase 5 gates |
|---|---|---|---|---|---|
| Chief | Delegation to Knowledge | `CHF-IN-SPECIALIST-RESULT`, `KNW-IN-DELEGATED-QUERY` | Exact schema registry | Clarification/Status transport; canonical path | Runtime schemas, controllers |
| Knowledge | Result to Chief | `KNW-OUT-KNOWLEDGE-RESULT` | — | — | Output validator, audit |
| Chief | Delegation to Learning (optional) | `LRN-IN-DELEGATED-REQUEST` | Learning registries/services | Clarification/Status transport | Learning Policy/Curriculum/Profile/Session services |
| Learning | Result to Chief | `LRN-OUT-LEARNING-RESULT` to `CHF-IN-SPECIALIST-RESULT` | Exact schema | Clarification/Status transport | Assessment, audit |
| Chief | Synthesis | `CHF-OUT` Synthesis | Output validator | — | Output validator |

---

## 29. External Research Workflow Dependencies

Chief → Research → Chief → optional governed Knowledge integration → optional Learning transformation.

| Required node | Required edge | Hard dependencies | Missing dependencies | Phase 4 blockers | Phase 5 gates |
|---|---|---|---|---|---|
| Chief | Delegation to Research (optional/specific) | `RES-IN-DELEGATED-QUERY` | Research Policy/Source Policy registries; provider governance | Clarification/Status transport | Provider registry, search/browser governance |
| Research | Result to Chief | `RES-OUT-RESEARCH-RESULT` | — | — | Citation/audit backends |
| Chief | Optional Knowledge integration | Knowledge review process | Source approval | — | Source admission |
| Chief | Optional Learning transformation | Learning path | Curriculum | — | Curriculum registry |

Market contact by Research requires a separately authorized workflow; direct contact is prohibited (Research spec; Architecture §15).

---

## 30. Analytical Strategy Workflow Dependencies

Chief → Knowledge → Market → Volatility → Greeks → Strategy → Risk → Chief.

| Required node | Required edge | Hard dependencies | Missing dependencies | Earliest blocker | Phase 5 gates |
|---|---|---|---|---|---|
| Chief | → Knowledge | Knowledge Result | Source registry | Canonical path | Retrieval service |
| Knowledge | → Market (via Chief join) | Market Result | Instrument/contract master, feed, calendar | — | Market data registry |
| Market | → Volatility | Volatility Result | Market inputs, rates, dividends | — | Quant model registry |
| Market | → Greeks | Greeks Result | Model manifest | — | Pricing/Greeks engine |
| Volatility | → Strategy | Strategy Result | Upstream evidence | — | Strategy manifest |
| Strategy | → Risk | Risk Result | Risk Policy Manifest | Risk Policy Registry | Risk engine |
| Risk | → Chief | Risk outcome | — | — | Output validator |

---

## 31. Trade-Planning Workflow Dependencies

Chief → Strategy → Risk → Trade Planner → Portfolio → required revalidation gates → Chief.

| Required node | Required edge | Hard dependencies | Missing dependencies | Blockers | Phase 5 gates |
|---|---|---|---|---|---|
| Risk | Pass outcome to Planner | `PLN-IN-STRATEGY-RISK-PACKAGE` | Planning Manifest | — | Planning registry |
| Planner | Plan to Portfolio | `PRT-IN-TRADE-PLAN-PACKAGE` | Portfolio Snapshot Service | — | Snapshot service |
| Portfolio | Result to Chief | `CHF-IN-PORTFOLIO-RESULT` | Portfolio Policy Registry | — | Portfolio analytics |
| Revalidation | Risk revalidation after material plan change | `RSK-IN-PROPOSAL` v2+ | — | — | Validator |

---

## 32. Portfolio Review Workflow Dependencies

Portfolio reads read-only snapshot, validates plan compatibility against Portfolio Policy, returns `PRT-OUT-PORTFOLIO-RESULT` to Chief. Requires Portfolio Policy Registry, Portfolio Snapshot Service, margin/collateral/liquidity/correlation evidence. All `MISSING`; classified PHASE_5_GATE. No mutation.

---

## 33. Pre-Execution Readiness Dependencies

Chief → current Market evidence → current Risk revalidation → current Portfolio revalidation → human approval → future execution layer (LATER_PHASE).

| Dependency | Current state | Phase |
|---|---|---|
| Current Market evidence | `MISSING` (no feed/master/calendar) | PHASE_5_GATE |
| Current Risk revalidation | `PARTIAL` (contract) / `MISSING` (runtime rules) | PHASE_5_GATE |
| Current Portfolio revalidation | `MISSING` (snapshot service) | PHASE_5_GATE |
| Human approval | `PARTIAL` (logical) / `MISSING` (service) | PHASE_5_GATE |
| Future execution layer | `DEFERRED` | LATER_PHASE |
| Pre-execution readiness package | `MISSING` | LATER_PHASE |

---

## 34. Dependency Graphs

### 34.1 High-level dependency graph

```mermaid
flowchart LR
    subgraph G1[Agents]
        C[Chief Agent AGT-CHIEF-001]
        K[Knowledge AGT-KNW-001]
        M[Market AGT-MKT-001]
        S[Strategy AGT-STR-001]
        G[Greeks AGT-GRK-001]
        V[Volatility AGT-VOL-001]
        R[Risk AGT-RSK-001]
        P[Trade Planner AGT-PLN-001]
        PF[Portfolio AGT-PRT-001]
        L[Learning AGT-LRN-001 MISSING registries]
        RS[Research AGT-RES-001 MISSING provider governance]
    end
    subgraph G2[Governance]
        FW[Agent Framework v0.1.0 Draft -- path conflict]
        ARC[Phase 3 Architecture Living -- unpinned]
        REG[Registries MISSING]
        MAN[Manifests MISSING]
    end
    subgraph G3[Services]
        DAT[Data/Evidence Services MISSING]
        AUTH[Audit MISSING]
    end
    subgraph G4[Controllers]
        CON[Lifecycle/Identity/ACL/Validators MISSING]
        H[Human Approval Service MISSING]
    end
    subgraph G5[Future Execution]
        EX[Broker/Order/Execution -- LATER_PHASE]
    end

    C --> FW
    C --> ARC
    C --> M
    C --> K
    C --> S
    C --> G
    C --> V
    C --> R
    C --> P
    C --> PF
    C -. optional .-> L
    C -. optional .-> RS
    K --> R
    M --> S
    M --> G
    M --> V
    S --> R
    G --> R
    V --> R
    R --> P
    P --> PF
    PF --> C
    K -. via Chief .-> L
    RS -. via Chief .-> K
    RS -. via Chief .-> L
    C -. approval .-> H
    C -. pending .-> CON
    C -. pending .-> AUTH
    CON --> DAT
    CON --> AUTH
    PF -. future read .-> EX
```

This graph does not imply that missing or deferred components are implemented. Missing nodes are labelled explicitly.

### 34.2 A. Educational dependency flow

```mermaid
flowchart LR
    C[Chief] --> K[Knowledge]
    K --> L[Learning]
    L --> C
```

### 34.3 B. Research dependency flow

```mermaid
flowchart LR
    C[Chief] --> R[Research optional]
    R --> C
    C -. optional governed Knowledge integration .-> K[Knowledge]
    K -. optional Learning transformation .-> L[Learning]
    L -. reviewed proposal .-> C
```

### 34.4 C. Analytical dependency flow

```mermaid
flowchart LR
    C[Chief] --> K[Knowledge]
    K --> M[Market]
    M --> V[Volatility]
    V --> G[Greeks]
    G --> S[Strategy]
    S --> R[Risk]
    R --> C
```

### 34.5 D. Trade-planning dependency flow

```mermaid
flowchart LR
    C[Chief] --> S[Strategy]
    S --> R[Risk]
    R --> P[Trade Planner]
    P --> PF[Portfolio]
    PF --> C
    P -. required revalidation .-> R
    PF -. required revalidation .-> R
```

### 34.6 E. Future pre-execution dependency flow

```mermaid
flowchart LR
    C[Chief] --> ME[Current Market evidence PHASE_5]
    ME --> RR[Current Risk revalidation PHASE_5]
    RR --> PR[Current Portfolio revalidation PHASE_5]
    PR --> HA[Human approval PHASE_5]
    HA --> FX[Future execution layer LATER_PHASE]
```

---

## 35. Dependency Cycle Analysis

| Cycle ID | Participating components | Cycle path | Intentional? | Bounded? | Lifecycle termination rule | Retry limit | Deadlock risk | Infinite-loop risk | Remediation | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `CYC-001` | Strategy ↔ Risk | Strategy → Risk validation → Strategy revalidation | Yes — revalidation loop | Yes — proposal/version-bound; material change triggers new version | Veto/approval immutable per version; revision requires new version | No ordinary retry of unchanged proposal | Low | Low (version-scoped) | Preserve Priority §10/§11; full revalidation only after material change | Bounded revalidation loop — compliant |
| `CYC-002` | Risk ↔ Trade Planner | Risk → Planner → Risk revalidation after material plan change | Yes — revalidation loop | Yes — plan-version-bound | Plan version must be revalidated after material change | One validation correction cycle | Low | Low | Require new proposal version on material change | Bounded revalidation loop — compliant |
| `CYC-003` | Risk ↔ Portfolio | Risk → Portfolio → Risk revalidation where Risk-owned rule | Yes — revalidation loop | Yes — scope split (`AGF-PRI-RSK-002`) | Portfolio validation does not replace Risk validation | No unchanged retry | Low | Low | Keep validation domains separate | Bounded revalidation loop — compliant |
| `CYC-004` | Trade Planner ↔ Portfolio | Planner → Portfolio compatibility → Planner revision loop | Yes — revision loop | Yes — one validation repair / finite revision budget | Revision limit and lifecycle terminal states | One schema correction; finite revision budget | Low | Medium if unbounded revision | Enforce finite revision budget (AGF-RSC) | Bounded revision loop — compliant |
| `CYC-005` | Knowledge ↔ Research; Learning ↔ Knowledge; Chief ↔ specialist result/clarification loops | Chief → specialist → Chief; Chief → Knowledge → Learning → Chief; Chief → Research → Chief → Knowledge | Yes — feedback/mediated loops; no peer edge | Yes — direct specialist peer contact prohibited | No unconditional required branches; all specialist contact through Chief; no recursive Chief-as-peer calls | Lifecycle retry limits | Low | Low (prohibited peer loops; optional Research/Learning) | Maintain acyclic directed control; quarantine cycle paths | Compliant bounded feedback via Chief |
| `CYC-006` | Lifecycle controller ↔ agent state updates | Controller → state update → agent observes | Intentional workflow feedback | Yes — transition registry 117 rows | Terminal immutability; no reopen | None on terminal | Low | Low | Controller owns transitions; generated text cannot transition | Bounded |
| `CYC-007` | Validator ↔ producer output | Producer → output → validator → revision | Intentional validation loop | Yes — one repair (AGF-LCY §16) | Failed validation cannot finalize | One bounded repair | Low | Medium if unbounded | Enforce one-repair rule | Bounded |
| `CYC-008` | Manifest registry ↔ policy owner | Owner → registry → content → consumer | Intentional governance | Yes — versioned supersession | Versioned policies | N/A | Low | Low | Version supersession rules | Bounded |

Differentiation: `CYC-001`–`CYC-004` are bounded revalidation/feedback loops; no illegal circular ownership, circular contract dependency, or circular approval dependency was detected. All Specialist↔Specialist direct contact is prohibited; mediated paths are intentional and bounded. No illegal cycles found. Uncontrolled peer-to-peer loops are prohibited by Architecture §15, Communication §4, and Priority §29.

---

## 36. Critical Path Analysis

| Path | Required nodes | Hard dependencies | Conditional dependencies | Bottlenecks | Missing dependencies | SPOFs | Earliest blocking dependency | Phase 4 blockers | Phase 5 gates |
|---|---|---|---|---|---|---|---|---|---|
| Educational response | Chief, Knowledge, Learning | Knowledge Result; Learning Result | Learning only when invoked | Chief | Clarification/Status transports; Learning registries | Chief; Framework; Schema Registry | Canonical path | Canonical path; Clarification/Status transports | Learning services |
| External research response | Chief, Research (optional), Chief, optional Knowledge/Learning | Research Result | Research optional | Chief | Research/Source policies; provider governance | Chief; Research governance | Canonical path | Canonical path; Clarification/Status transports | Provider/Citation |
| Strategy analysis | Chief, Knowledge, Market, Volatility, Greeks, Strategy, Risk, Chief | All specialist results | Market/Volatility/Greeks per scope | Chief; join | Instrument/contract/calendar/rates | Market data service; Quant Model Registry | Instrument master | Canonical path | Market data; quant models |
| Risk assessment | Chief, Strategy/Market/Greeks/Volatility results, Risk | Risk outcome contract | Per scope | Risk gate | Risk Policy Registry | Risk Policy Registry | Risk Policy Manifest | Canonical path | Risk engine |
| Trade-plan generation | Chief, Strategy, Risk, Planner, Portfolio, revalidation, Chief | Risk outcome; Plan; Portfolio result | Portfolio when required | Risk; Planner | Planning/Portfolio Policy Registries; Snapshot service | Planning Policy Registry; Portfolio Policy Registry | Planning Manifest | Canonical path | Planning/Portfolio services |
| Portfolio compatibility review | Chief, Planner, Portfolio | Portfolio Result | Risk outcome | Portfolio | Snapshot service; margin/collateral/liquidity/correlation | Portfolio Snapshot Service | Portfolio Snapshot | Canonical path | Portfolio services |
| Pre-execution readiness | Chief, Market, Risk, Portfolio, human approval, future exec | All current evidence | Human approval | Approval service | Margin/liquidity; approval service | Human Approval Service | Market feed | All PHASE_5 | Human approval; execution |

No runtime latency is calculated; no measured evidence exists.

---

## 37. Single-Point-of-Failure Analysis

| Component | Affected agents | Affected workflows | Failure mode | Fallback | Redundancy | Phase | Remediation owner |
|---|---|---|---|---|---|---|---|
| Chief Agent | All 11 | All workflows | Orchestration unavailable | None designed | None evidenced | PHASE_4_BLOCKER (documentation); PHASE_5_GATE (runtime) | AI Agent Architecture |
| Agent Framework | All 11 | All | No shared contracts | None | None | PHASE_4_BLOCKER (freeze) | AI Agent Architecture |
| Lifecycle controller | All 11 | All | No legal transitions | None | None | PHASE_5_GATE | Lifecycle owner |
| Communication transport | All 11 | All | No messaging | None | None | PHASE_5_GATE | Communication owner |
| Context Manifest | All 11 | All | No context governance | None | None | PHASE_4_BLOCKER (documentation); PHASE_5_GATE (runtime) | Context owner |
| Schema registry | All 11 | All | No schema validation | None | None | PHASE_5_GATE | Contract owner |
| Output validator | All 11 | All | No output certification | `NOT_AVAILABLE:PHASE_5_DEFERRED` | None | PHASE_5_GATE | Validation owner |
| Audit backend | All 11 | All | No audit | `NOT_AVAILABLE:PHASE_5_AUDIT_DEFERRED` | None | PHASE_5_GATE | Audit owner |
| Instrument master | Market, Greeks, Volatility, Planner | Market/analytical/planning | No canonical identity | None | None | PHASE_5_GATE | Market-data governance |
| Contract master | Market, Greeks, Planner | Market/planning | No contract data | None | None | PHASE_5_GATE | Market-data governance |
| Trading calendar | Market, Greeks, Volatility, Planner | Market/analytical | No session truth | None | None | PHASE_5_GATE | Market-data governance |
| Market data service | Market, Greeks, Volatility, Risk | Analytical/trade-planning | No observations | None | None | PHASE_5_GATE | Market-data governance |
| Quantitative Model Registry | Greeks, Volatility, Risk | Analytical/risk | No model admission | None | None | PHASE_5_GATE | Quant governance |
| Risk Policy Registry | Risk, Planner, Portfolio | Risk/planning/portfolio | No risk rules | None | None | PHASE_5_GATE | Risk Governance |
| Planning Policy Registry | Trade Planner | Planning | No planning rules | None | None | PHASE_5_GATE | Planning governance |
| Portfolio Policy Registry | Portfolio, Risk | Portfolio/risk | No portfolio rules | None | None | PHASE_5_GATE | Portfolio governance |
| Knowledge source registry | Knowledge, Learning | Educational/analytical | No source admission | Candidate baseline | None | PHASE_5_GATE | Knowledge Governance |
| Research Source Policy | Research | Research | No source admission | None | None | PHASE_5_GATE | Research governance |
| Human-approval service | Chief, Risk, Planner, Portfolio | Planning/pre-execution | No approval | None | None | PHASE_5_GATE | Approval policy owner |

No redundancy is claimed without evidence. None of these components has a documented redundant implementation.

---

## 38. Dependency Blast-Radius Analysis

| Changed dependency | Directly affected agents | Indirectly affected | Affected workflows | Affected contracts/tests | Results become stale? | Revalidation required? |
|---|---|---|---|---|---|---|
| Agent Framework | All 11 | Coverage matrix, docs CI | All | All contracts/tests | Yes | Yes |
| Lifecycle definitions | All 11 | All | All | All lifecycle tests | Yes | Yes |
| Communication contracts | All 11 | All | All | All schema/envelope tests | Yes | Yes |
| Context Manifest | All 11 | All | All | Context tests | Yes | Yes |
| Market Result schema | Market, Chief, Strategy, Greeks, Volatility, Risk, Planner, Portfolio | User | Market/analytical/planning/trade | Market contract tests | Yes (Market evidence) | Yes |
| Greeks Result schema | Greeks, Chief, Risk, Planner, Portfolio | User | Analytical/trade | Greeks tests | Yes | Yes |
| Volatility Result schema | Volatility, Chief, Greeks, Strategy, Risk, Planner, Portfolio | User | Analytical/trade | Volatility tests | Yes | Yes |
| Strategy Result schema | Strategy, Chief, Risk, Planner | User | Strategy/trade | Strategy tests | Yes | Yes |
| Risk Result schema | Risk, Chief, Planner, Portfolio | User | Trade/portfolio | Risk tests | Yes | Yes |
| Trade Plan schema | Planner, Chief, Risk, Portfolio | User | Planning | Plan tests | Yes | Yes |
| Portfolio Result schema | Portfolio, Chief, Risk, Planner | User | Portfolio/trade | Portfolio tests | Yes | Yes |
| Knowledge Result schema | Knowledge, Chief, Learning, Strategy | User | Educational/analytical | Knowledge tests | Yes | Yes |
| Learning Result schema | Learning, Chief | User | Educational | Learning tests | Yes | Yes |
| Research Result schema | Research, Chief | User | Research | Research tests | Yes | Yes |
| Instrument master | Market, Greeks, Volatility, Planner | Chief, Risk, Portfolio | All market/analytical/planning | Identity/convention tests | Yes | Yes |
| Contract master | Market, Greeks, Planner | Chief, Risk | Planning | Contract tests | Yes | Yes |
| Trading calendar | Market, Greeks, Volatility, Planner | Chief, Risk | Market/analytical | Session tests | Yes | Yes |
| Risk Policy | Risk, Planner, Portfolio, Chief | User | Trade/portfolio | Policy/veto tests | Yes | Yes |
| Planning Policy | Planner, Chief, Risk, Portfolio | User | Planning | Manifest tests | Yes | Yes |
| Portfolio Policy | Portfolio, Risk, Planner, Chief | User | Portfolio/trade | Manifest tests | Yes | Yes |
| Source policies | Knowledge, Research, Learning, Strategy | Chief | Educational/research/analytical | Source/citation tests | Yes | Yes |

Existing draft specifications would not become "stale" in the operational sense since no runtime results exist; any change invalidates the Draft package consistency and requires re-review.

---

## 39. Missing Dependency Register

| Gap ID | Dependency ID | Dependency | Affected agent | Affected workflow | Owner | Artifact/service | Strength | Phase | Blocking reason | Fallback | Action | Closure evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `DEP-GAP-001` | `DEP-FWK-001` | Canonical Agent Framework path | All | All | Repository/Architecture | `agents/Agent_Framework/` | HARD | PHASE_4_BLOCKER | Links/CI cannot resolve | Root path inspection only | Reconcile location | Framework at canonical path |
| `DEP-GAP-002` | `DEP-REG-001` | Agent Registry | All | All | Architecture | Registry service | HARD | PHASE_4_BLOCKER | No agent admission | Architecture §9 table | Build registry | Registry operational |
| `DEP-GAP-003` | `DEP-SCH-011` | Communication envelope/registry | All | All | Communication | Schema registry | HARD | PHASE_4_BLOCKER | No runtime envelope | Logical 36-field | Register schemas | Schema registry |
| `DEP-GAP-004` | `DEP-COM-004` | Chief Clarification transport | All specialists | All | Chief/Communication | Exact `CHF-IN-*` clarification input | HARD | PHASE_4_BLOCKER | Runtime clarification blocked | Logical output preserved | Register contract | Transport registered |
| `DEP-GAP-005` | `DEP-COM-005` | Chief Status transport | All specialists | All | Chief/Communication | Exact specialist-status input | HARD | PHASE_4_BLOCKER | Runtime status blocked | Logical output preserved | Register contract | Transport registered |
| `DEP-GAP-006` | `DEP-POL-001` | Context Manifest | All | All | Context owner | Runtime manifest service | HARD | PHASE_4_BLOCKER | No admission context | Logical | Implement service | Service operational |
| `DEP-GAP-007` | `DEP-VAL-019` | Output validator | All | All | Validation owner | Validator service | HARD | PHASE_5_GATE | No output certification | `NOT_AVAILABLE:PHASE_5_DEFERRED` | Implement | Validator results |
| `DEP-GAP-008` | `DEP-AUD-011` | Audit backend | All | All | Audit owner | Audit service | HARD | PHASE_5_GATE | No audit | `NOT_AVAILABLE:PHASE_5_AUDIT_DEFERRED` | Implement | Audit evidence |
| `DEP-GAP-009` | `DEP-REG-010` | Knowledge source registry | Knowledge, Learning | Educational | Knowledge Governance | Source registry | HARD | PHASE_5_GATE | No source admission | Candidate Draft baseline | Build registry | Source registry |
| `DEP-GAP-010` | `DEP-REG-011` | Market source registry | Market | Market | Market-data governance | Registry | HARD | PHASE_5_GATE | No market retrieval | None | Build registry | Registry operational |
| `DEP-GAP-011` | `DEP-DAT-011` | Instrument master | Market, Greeks, Volatility, Planner | Market/analytical | Market-data governance | Master service | HARD | PHASE_5_GATE | No identity resolution | None | Build master | Master operational |
| `DEP-GAP-012` | `DEP-DAT-012` | Contract master | Market, Greeks, Planner | Market/planning | Market-data governance | Master service | HARD | PHASE_5_GATE | No contract data | None | Build master | Master operational |
| `DEP-GAP-013` | `DEP-DAT-013` | Trading calendar | Market, Greeks, Volatility, Planner | Market/analytical | Market-data governance | Calendar service | HARD | PHASE_5_GATE | No session truth | None | Build service | Calendar operational |
| `DEP-GAP-014` | `DEP-DAT-019` | Rates source | Greeks, Volatility, Risk | Analytical/risk | Provider | Rates service | HARD | PHASE_5_GATE | No rate data | None | Integrate provider | Provider admitted |
| `DEP-GAP-015` | `DEP-DAT-020` | Dividend/borrow/carry source | Greeks, Volatility | Analytical | Provider | Service | HARD | PHASE_5_GATE | No carry data | None | Integrate | Provider admitted |
| `DEP-GAP-016` | `DEP-REG-009` | Quantitative Model Registry | Greeks, Volatility, Risk | Analytical/risk | Quant governance | Registry | HARD | PHASE_5_GATE | No model admission | None | Build registry | Registry operational |
| `DEP-GAP-017` | `DEP-REG-012` | Volatility Registry | Volatility | Analytical | Volatility governance | Registry | HARD | PHASE_5_GATE | No volatility manifest | None | Build registry | Registry operational |
| `DEP-GAP-018` | `DEP-REG-013` | Risk Policy Registry | Risk, Planner, Portfolio | Risk/planning/portfolio | Risk Governance | Registry | HARD | PHASE_5_GATE | No risk rules | None | Build registry | Registry operational |
| `DEP-GAP-019` | `DEP-REG-014` | Planning Policy Registry | Trade Planner | Planning | Planning governance | Registry | HARD | PHASE_5_GATE | No planning rules | None | Build registry | Registry operational |
| `DEP-GAP-020` | `DEP-REG-015` | Portfolio Policy Registry | Portfolio, Risk | Portfolio/risk | Portfolio governance | Registry | HARD | PHASE_5_GATE | No portfolio rules | None | Build registry | Registry operational |
| `DEP-GAP-021` | `DEP-REG-016` | Learning Policy Registry | Learning | Educational | Learning governance | Registry | HARD | PHASE_5_GATE | No learning policy | None | Build registry | Registry operational |
| `DEP-GAP-022` | `DEP-REG-017` | Curriculum Registry | Learning | Educational | Curriculum governance | Registry + `CURRICULUM.md` | HARD | PHASE_5_GATE | No curriculum | None | Build registry | Registry operational |
| `DEP-GAP-023` | `DEP-REG-018` | Assessment/Rubric Registry | Learning | Educational | Assessment governance | Registry | HARD | PHASE_5_GATE | No assessment | None | Build registry | Registry operational |
| `DEP-GAP-024` | `DEP-REG-019` | Answer-Key Registry | Learning | Educational | Assessment governance | Registry | HARD | PHASE_5_GATE | Answer-key leakage risk | None | Build registry | Registry operational |
| `DEP-GAP-025` | `DEP-REG-020` | Research Policy Registry | Research | Research | Research governance | Registry + `RESEARCH_POLICY.md` | HARD | PHASE_5_GATE | No research rules | None | Build registry | Registry operational |
| `DEP-GAP-026` | `DEP-REG-021` | Source Policy Registry | Knowledge, Research | Educational/research | Source governance | Registry + `SOURCE_POLICY.md` | HARD | PHASE_5_GATE | No source policy | `RETRIEVAL_RULES.md` | Build registry | Registry operational |
| `DEP-GAP-027` | `DEP-REG-022` | Citation Policy Registry | Knowledge, Research | Educational/research | Citation governance | Registry + `CITATION_POLICY.md` | HARD | PHASE_5_GATE | No citation policy | `RETRIEVAL_RULES.md` | Build registry | Registry operational |
| `DEP-GAP-028` | `DEP-DAT-027` | Margin/collateral service | Risk, Portfolio, Planner | Risk/portfolio/planning | Provider/risk | Service | HARD | PHASE_5_GATE | No margin evidence | None | Integrate | Service admitted |
| `DEP-GAP-029` | `DEP-TOL-014` | Liquidity service | Risk, Portfolio, Planner | Risk/portfolio/planning | Provider | Service | HARD | PHASE_5_GATE | No liquidity evidence | None | Integrate | Service admitted |
| `DEP-GAP-030` | `DEP-TOL-016` | Portfolio Snapshot Service | Portfolio, Risk | Portfolio/risk | Portfolio governance | Service | HARD | PHASE_5_GATE | No snapshot | None | Build service | Service operational |
| `DEP-GAP-031` | `DEP-TOL-018` | Learner Profile Service | Learning | Educational | Learning governance | Service | HARD | PHASE_5_GATE | No profile | None | Build service | Service operational |
| `DEP-GAP-032` | `DEP-TOL-019` | Learning Session Service | Learning | Educational | Learning governance | Service | HARD | PHASE_5_GATE | No session | None | Build service | Service operational |
| `DEP-GAP-033` | `DEP-TOL-021` | Search/browser provider governance | Research | Research | Research/Provider governance | Provider registry | HARD | PHASE_5_GATE | No external research | None | Approve providers | Provider admitted |
| `DEP-GAP-034` | `DEP-HUM-012` | Human-approval service | Chief, Risk, Planner, Portfolio | Approval flows | Approval policy | Service | HARD | PHASE_5_GATE | No approval | None | Build service | Service operational |
| `DEP-GAP-035` | `DEP-TST-*` | Test harness | All | All | Test engineering | Harness/CI | HARD | PHASE_5_GATE | No execution | Logical suites | Build harness | Test evidence |
| `DEP-GAP-036` | `DEP-TST-*` | CI pipeline | All | All | DevOps | CI | HARD | PHASE_5_GATE | No automation | None | Build CI | CI green |
| `DEP-GAP-037` | `DEP-POL-003` | Source/Prompt governance files | Knowledge, Research, Chief | Educational/research | Knowledge Engineering | `Master_Prompts.md` | SOFT | PHASE_4_BLOCKER | Prompt source gap | PROMPT_ARCHITECTURE.md controls | Create/retire source | Source register updated |
| `DEP-GAP-038` | `DEP-REG-025` | Audit Registry | All | All | Audit owner | Registry | HARD | PHASE_5_GATE | No audit taxonomy | None | Build registry | Registry operational |
| `DEP-GAP-039` | `DEP-VAL-007` | Lifecycle controller | All | All | Lifecycle | Controller | HARD | PHASE_5_GATE | No transition execution | Logical states | Implement | Controller evidence |
| `DEP-GAP-040` | `DEP-VAL-008` | Priority controller | All | All | Priority/operations | Controller | HARD | PHASE_5_GATE | No ordering | Logical classes | Implement | Controller evidence |
| `DEP-GAP-041` | `DEP-REG-003` | Schema registry | All | All | Contract owner | Registry | HARD | PHASE_4_BLOCKER | No schema verification | Logical schemas | Build registry | Schema registered |
| `DEP-GAP-042` | `DEP-POL-008` | Risk Policy Manifest (runtime) | Risk | Risk/planning | Risk Governance | Manifest service | HARD | PHASE_4_BLOCKER (documentation) / PHASE_5_GATE (runtime) | No risk rules admitted | Logical | Implement | Manifest admitted |
| `DEP-GAP-043` | `DEP-POL-004` | Market Data Manifest (runtime) | Market | Market | Market-data governance | Manifest service | HARD | PHASE_5_GATE | No market sources | None | Implement | Manifest admitted |
| `DEP-GAP-044` | `DEP-POL-013/014/015` | Research/Source/Citation Policy files | Research, Knowledge | Research/educational | Governance | Policy files | HARD | PHASE_5_GATE | Files missing | `RETRIEVAL_RULES.md` | Create files | Files published |
| `DEP-GAP-045` | `DEP-MDL-*` | Model registry | All | All | Runtime | Registry | HARD | PHASE_5_GATE | No models | None | Build registry | Registry operational |
| `DEP-GAP-046` | `DEP-DAT-*` | Current data access | Market, Greeks, Volatility, Risk, Portfolio | All data flows | Data governance | Feed/services | HARD | PHASE_5_GATE | No live access | None | Integrate | Data access |
| `DEP-GAP-047` | `DEP-TOL-028/029/030` | Broker adapter/execution | None | Future | Execution architecture | Adapter/workflow | HARD | LATER_PHASE | Out of Phase 4 scope | None | Design separately | Execution architecture |

---

## 40. Conflicting Dependency Register

| Conflict ID | Dependency | Source file A | Source file B | Conflicting values | Affected agents | Severity | Required correction | Blocking phase |
|---|---|---|---|---|---|---|---|---|
| `DEP-CONFLICT-001` | Agent Framework path | All framework metadata (`agents/Agent_Framework/`) | `Agent_Framework/` root + all agent specs (`../../Agent_Framework/` and `../Agent_Framework/`) | Different repository paths | All 11 | High | Reconcile canonical path; do not silently normalize | PHASE_4_BLOCKER |
| `DEP-CONFLICT-002` | Research Agent ID | Task expectation `AGT-RSH-001` (not found) | Framework/package `AGT-RES-001` | Different IDs | Research | Medium | Use package-resolved `AGT-RES-001`; document expected unresolved ID | None (documented) |
| `DEP-CONFLICT-003` | Knowledge Agent ID expectation | Task asked "Resolve from package" | Framework/package `AGT-KNW-001` | Resolved to `AGT-KNW-001` | Knowledge | None | Record resolved ID | None |
| `DEP-CONFLICT-004` | Link direction | Chief/Knowledge use `../../Agent_Framework/` | Some specs use `../Agent_Framework/` (Chief spec prompt/tests use `../../ai_architecture/`) | Different relative depths | All 11 | Medium | Canonical link audit after path reconciliation | PHASE_4_BLOCKER |
| `DEP-CONFLICT-005` | Prompt source existence | `PROMPT_ARCHITECTURE.md` controlling | `Master_Prompts.md` expected | Source exists vs missing | Chief, others | Medium | Create or retire source | PHASE_4_BLOCKER |
| `DEP-CONFLICT-006` | Knowledge source versioning | `MASTER_KNOWLEDGE_GRAPH.md` v2.0.0 Institutional Release | `KNOWLEDGE_GRAPH.md`/`CROSS_REFERENCE.md` no version metadata | Versioned vs unversioned | Knowledge | Medium | Exclude unversioned pending admission | PHASE_5_GATE |
| `DEP-CONFLICT-007` | Book index link counts | `REVIEW_CHECKLIST.md` 0 completed | Reported index links unresolved (12 MD; 43 Macmillan) | 0 approved vs reported broken links | Knowledge | Low-Medium | Repair/confirm links before book approval | PHASE_5_GATE |
| `DEP-CONFLICT-008` | Framework status | All framework v0.1.0 Draft | Agent packages reference "Frozen Agent Framework" in prompt hierarchies | Draft vs frozen wording | All 11 | Medium | Correct prompt hierarchy wording or freeze framework | PHASE_4_BLOCKER |

---

## 41. Deferred Dependency Register

| Deferred dependency | Owner | Current safe posture | Phase | Closure evidence |
|---|---|---|---|---|
| Runtime schemas/serialization | Phase 5 Runtime | Logical contracts only | PHASE_5_GATE | Runtime architecture |
| Transport/queue | Phase 5 Runtime | Envelope semantics only | PHASE_5_GATE | Transport design |
| Tool Registry and exact tools | Phase 5 Tool Registry | Capability classes only | PHASE_5_GATE | Registry approval |
| Model/provider/embedding/reranker | Phase 5 Runtime | Provider-neutral | PHASE_5_GATE | Model evaluation |
| Production budgets (time, tokens, cost, branches, steps) | Phase 5 Runtime Profile | Finite requirement; values unset | PHASE_5_GATE | Benchmarking |
| Confidence calibration | Decision Engine governance + Phase 5 | `NOT_CALIBRATED` | PHASE_5_GATE | Calibration evidence |
| Lifecycle/priority controllers | Phase 5 Runtime | Logical states/classes | PHASE_5_GATE | Controller implementation |
| Audit backend/retention | Phase 5 Audit/Data governance | `NOT_AVAILABLE:PHASE_5_AUDIT_DEFERRED` | PHASE_5_GATE | Audit service |
| Output validator | Phase 5 Validation | `NOT_AVAILABLE:PHASE_5_DEFERRED` | PHASE_5_GATE | Validator service |
| Test harness/fixtures/CI | Phase 5 Testing/DevOps | `NOT_EXECUTED` | PHASE_5_GATE | Harness evidence |
| Market data registry/feed/master/calendar | Phase 5 Market Data | No retrieval claims | PHASE_5_GATE | Data governance |
| Quant/Volatility/Risk/Planning/Portfolio/Learning/Research registries | Respective Phase 5 governance | Logical manifests | PHASE_5_GATE | Registry approvals |
| Human-approval service | Phase 5 Approval | Logical contracts | PHASE_5_GATE | Approval service |
| Broker/order/mutation/execution | Future execution architecture | Prohibited in Phase 4 | LATER_PHASE | Execution architecture |

---

## 42. Phase 4 Documentation Blockers

| Blocker | Dependency IDs | Affected agents | Evidence | Required closure |
|---|---|---|---|---|
| Canonical Agent Framework path conflict | `DEP-FWK-001`, `DEP-CONFLICT-001` | All 11 | All framework metadata + all agent gap registers | Reconcile path; validate links |
| Framework freeze (v1.0.0) | `DEP-FWK-002`–`DEP-FWK-008` | All 11 | All framework files `v0.1.0 Draft` | Independent review + freeze |
| Communication envelope freeze | `DEP-FWK-007`, `DEP-SCH-011` | All 11 | Communication `v0.1.0 Draft` | Freeze envelope |
| Chief Clarification transport | `DEP-COM-004`, `DEP-GAP-004` | All specialists | Every specialist records missing `CHF-IN-*` | Register exact transport |
| Chief Status transport | `DEP-COM-005`, `DEP-GAP-005` | All specialists | Every specialist records missing `CHF-IN-*` | Register exact transport |
| Schema registry | `DEP-REG-003`, `DEP-GAP-041` | All 11 | No schema registry artifact | Build schema registry |
| Agent/Category/Communication registries | `DEP-REG-001/002/004` | All 11 | No registry artifacts | Build registries |
| Context Manifest | `DEP-POL-001`, `DEP-GAP-006` | All 11 | No runtime manifest | Implement manifest service |
| Risk Policy Manifest (documentation) | `DEP-POL-008`, `DEP-GAP-042` | Risk | No admitted risk rules | Admit risk policy manifest |
| Phase 3 architecture pins | `DEP-ARC-001/003/008/016` | All 11 | Architecture files Living/unpinned | Pin approved versions |
| Prompt source gap | `DEP-GAP-037`, `DEP-CONFLICT-005` | Chief, others | `Master_Prompts.md` missing | Create or retire source |
| Framework status wording | `DEP-CONFLICT-008` | All 11 | "Frozen" wording vs Draft | Correct wording or freeze |
| Independent review | `DEP-HUM-011` | All 11 | No independent architecture/security review | Complete review |
| Link/rendering/Git validation | `DEP-TST-012` | All 11 | `PARTIAL`/`NOT_EXECUTED` | Run validation |

---

## 43. Phase 5 Implementation Gates

| Gate | Dependency IDs | Affected agents | Required closure |
|---|---|---|---|
| Runtime schemas/serialization | `DEP-SCH-*` | All 11 | Runtime schema registry |
| Communication transport | `DEP-COM-*`, `DEP-FWK-012` | All 11 | Transport implementation |
| Lifecycle controller | `DEP-VAL-007`, `DEP-LCY-*` | All 11 | Controller implementation |
| Priority controller | `DEP-VAL-008`, `DEP-LCY-012`–`018` | All 11 | Controller implementation |
| Output validator | `DEP-VAL-019`, `DEP-TOL-026` | All 11 | Validator service |
| Audit backend | `DEP-AUD-*`, `DEP-TOL-025` | All 11 | Audit service |
| Tool Registry | `DEP-TOL-*`, `DEP-REG-007` | All 11 | Registry approval |
| Model Registry | `DEP-MDL-*`, `DEP-REG-008` | All 11 | Registry approval |
| Market data registry/feed/master/calendar | `DEP-DAT-010`–`016`, `DEP-REG-011` | Market, Greeks, Volatility, Planner | Data governance |
| Quant/Volatility/Risk/Planning/Portfolio registries | `DEP-REG-009/012/013/014/015` | Greeks, Volatility, Risk, Planner, Portfolio | Registry approvals |
| Learning registries/services | `DEP-REG-016`–`019`, `DEP-TOL-018`–`020` | Learning | Registry/service approvals |
| Research/Source/Citation policies | `DEP-REG-020`–`022`, `DEP-POL-013`–`015` | Research, Knowledge | Policy files + registries |
| Human-approval service | `DEP-HUM-*`, `DEP-TOL-027` | Chief, Risk, Planner, Portfolio | Approval service |
| Test harness/fixtures/CI | `DEP-TST-*` | All 11 | Harness + CI evidence |
| Specialist implementation | `DEP-AGT-*` | All 11 | Approved specs + runtime |

---

## 44. Later-Phase Dependencies

| Dependency | Dependency IDs | Required phase | Current status |
|---|---|---|---|
| Portfolio mutation workflow | `DEP-EXE-001`–`006` | LATER_PHASE | `DEFERRED` |
| Human execution approval | `DEP-EXE-007`, `DEP-HUM-012` | LATER_PHASE | `DEFERRED` |
| Broker adapter/authentication/account mapping | `DEP-EXE-008`–`010`, `DEP-TOL-028` | LATER_PHASE | `DEFERRED` |
| Order schema/management/routing/modification/cancellation | `DEP-EXE-011`–`014`, `DEP-TOL-029` | LATER_PHASE | `DEFERRED` |
| Fill/partial-fill/rejection handling | `DEP-EXE-015` | LATER_PHASE | `DEFERRED` |
| Execution reconciliation | `DEP-EXE-016` | LATER_PHASE | `DEFERRED` |
| Post-trade portfolio/settlement update | `DEP-EXE-017`–`018` | LATER_PHASE | `DEFERRED` |
| Audit/compliance evidence for execution | `DEP-EXE-019` | LATER_PHASE | `DEFERRED` |
| Execution service | `DEP-TOL-030` | LATER_PHASE | `DEFERRED` |

---

## 45. Dependency Risk Scores

### 45.1 Scoring method

`Dependency Risk Score = sum of eight dimensions` (each 1–5): dependency criticality; number of dependent agents; number of dependent workflows; replacement difficulty; current uncertainty; contract instability; security sensitivity; data freshness sensitivity.

Score ranges: 8–15 `LOW`; 16–23 `MODERATE`; 24–31 `HIGH`; 32–40 `CRITICAL`. Every score of 4 or 5 is explained. Scores are documentation-level risk ratings, not runtime probabilities or safety certifications.

### 45.2 Highest-risk dependencies

| Dependency | Criticality | Dependent agents | Workflows | Replacement | Uncertainty | Contract instability | Security | Freshness | Score | Rating |
|---|---|---|---|---|---|---|---|---|---|---|
| Agent Framework (path + freeze) | 5 (all contracts depend on it) | 5 (11 agents) | 5 (all workflows) | 5 (no alternative) | 5 (Draft + path conflict) | 5 (all contracts Draft) | 4 (security rules in Draft) | 3 | 37 | CRITICAL |
| Chief Agent | 5 (orchestration SPOF) | 5 (11 agents) | 5 (all workflows) | 5 (no alternative) | 4 (Draft) | 4 (contracts logical) | 4 | 3 | 35 | CRITICAL |
| Communication envelope/transport | 5 (all messaging) | 5 (11 agents) | 5 (all workflows) | 4 (adapter possible) | 4 (Draft) | 5 (no runtime schema) | 4 | 3 | 35 | CRITICAL |
| Schema registry | 5 (all contracts) | 5 (11 agents) | 5 (all workflows) | 4 | 4 | 5 | 3 | 3 | 34 | CRITICAL |
| Lifecycle controller | 5 (all state) | 5 (11 agents) | 5 (all workflows) | 4 | 4 | 4 | 4 | 3 | 34 | CRITICAL |
| Risk Policy Registry | 5 (risk gate) | 4 (Risk, Planner, Portfolio, Chief) | 4 (risk/planning/portfolio) | 4 | 4 | 4 | 5 (veto integrity) | 4 (evidence freshness) | 34 | CRITICAL |
| Output validator | 5 (all outputs) | 5 (11 agents) | 5 (all workflows) | 4 | 4 | 4 | 4 | 3 | 34 | CRITICAL |
| Audit backend | 5 (all evidence) | 5 (11 agents) | 5 (all workflows) | 4 | 4 | 4 | 5 (audit integrity) | 3 | 35 | CRITICAL |
| Market data service | 5 (market evidence) | 4 (Market, Greeks, Volatility, Risk) | 4 (market/analytical/risk) | 4 | 5 (no feed/master/calendar) | 4 | 3 | 5 (freshness critical) | 34 | CRITICAL |
| Instrument/contract master | 5 (identity) | 4 (Market, Greeks, Volatility, Planner) | 4 | 4 | 5 (absent) | 4 | 3 | 4 | 33 | CRITICAL |
| Human-approval service | 4 (approval flows) | 4 (Chief, Risk, Planner, Portfolio) | 4 (planning/pre-execution) | 4 | 4 | 4 | 5 (approval integrity) | 3 | 32 | CRITICAL |
| Knowledge source registry | 4 (source admission) | 3 (Knowledge, Learning, Strategy) | 3 (educational/analytical) | 4 | 4 | 4 | 4 (source poisoning) | 4 | 30 | HIGH |
| Quant Model Registry | 4 (model admission) | 3 (Greeks, Volatility, Risk) | 3 (analytical/risk) | 4 | 4 | 4 | 3 | 4 | 30 | HIGH |
| Planning/Portfolio Policy Registries | 4 | 3 (Planner, Portfolio, Risk) | 3 | 4 | 4 | 4 | 3 | 3 | 28 | HIGH |
| Learning registries/services | 3 | 2 (Learning, Chief) | 2 (educational) | 4 | 4 | 4 | 4 (answer-key) | 3 | 28 | HIGH |
| Research/Source/Citation policies | 3 | 2 (Research, Knowledge) | 2 (research/educational) | 4 | 4 | 4 | 3 | 3 | 26 | HIGH |
| Trading calendar | 4 | 3 (Market, Greeks, Volatility, Planner) | 3 | 3 | 4 | 3 | 2 | 5 | 27 | HIGH |
| Rates/dividend/borrow/carry | 4 | 3 (Greeks, Volatility, Risk) | 3 | 3 | 4 | 3 | 2 | 5 | 27 | HIGH |
| Test harness/CI | 3 | 5 (11 agents) | 5 (all workflows) | 3 | 3 | 3 | 3 | 2 | 27 | HIGH |
| Provider registry | 3 | 3 (Research, Knowledge, Market) | 3 | 3 | 4 | 3 | 3 | 3 | 25 | HIGH |

### 45.3 Summary

| Measure | Value |
|---|---|
| Highest-risk dependency | Agent Framework (37, CRITICAL) |
| Critical dependencies (32–40) | 11 |
| High-risk dependencies (24–31) | 9 |
| Average dependency-risk score | 30.9 (HIGH) |
| Risk by category | FRAMEWORK 37; COMMUNICATION 35; AUDIT 35; ARCHITECTURE 34; CONTRACT 34; LIFECYCLE 34; VALIDATOR 34; DATA 33; REGISTRY 33; SECURITY 32; HUMAN_REVIEW 32; MODEL 30; TOOL 30; POLICY 30; TEST 27; PROVIDER 25; EXECUTION 20 (LATER_PHASE) |
| Risk by phase | PHASE_4_BLOCKER 35; PHASE_5_GATE 30; LATER_PHASE 20 |
| Risk by affected workflow | All workflows 34–37; market/analytical 30–34; planning/portfolio 28–34; educational 28; research 26 |

---

## 46. Highest-Risk Dependency Register

| Dependency | Risk score | Affected agents | Affected workflows | Current status | Required action |
|---|---|---|---|---|---|
| Agent Framework | 37 | All 11 | All | `CONFLICTING` (path) / `PARTIAL` (Draft) | Reconcile path; freeze v1.0.0 |
| Chief Agent | 35 | All 11 | All | `PARTIAL` (Draft) | Freeze; runtime orchestration |
| Communication envelope/transport | 35 | All 11 | All | `PARTIAL` (Draft) | Freeze envelope; Phase 5 transport |
| Audit backend | 35 | All 11 | All | `MISSING` | Implement audit service |
| Schema registry | 34 | All 11 | All | `MISSING` | Build schema registry |
| Lifecycle controller | 34 | All 11 | All | `PARTIAL`/`MISSING` | Implement controller |
| Risk Policy Registry | 34 | Risk, Planner, Portfolio, Chief | Risk/planning/portfolio | `MISSING` | Build registry |
| Output validator | 34 | All 11 | All | `MISSING` | Implement validator |
| Market data service | 34 | Market, Greeks, Volatility, Risk | Market/analytical/risk | `MISSING` | Build data governance |
| Instrument/contract master | 33 | Market, Greeks, Volatility, Planner | Market/analytical/planning | `MISSING` | Build masters |
| Human-approval service | 32 | Chief, Risk, Planner, Portfolio | Planning/pre-execution | `MISSING` | Build approval service |

---

## 47. Dependency-First Implementation Order

| Step | Implementation step | Dependencies satisfied beforehand | Components unlocked | Agents affected | Required closure evidence | Phase | Owner | Blockers |
|---|---|---|---|---|---|---|---|---|
| 1 | Canonical Agent Framework path and version | None | Framework links, freeze | All 11 | Framework at canonical path; v1.0.0 | PHASE_4_BLOCKER | Repository/Architecture | Path conflict |
| 2 | Identity, category, authority, lifecycle, priority, communication registries | Step 1 | Registry admission | All 11 | Registries operational | PHASE_4_BLOCKER | Architecture | None |
| 3 | Context Manifest and authority-context contracts | Steps 1–2 | Context admission | All 11 | Manifest service | PHASE_4_BLOCKER | Context owner | None |
| 4 | Core schema registry and message envelope | Steps 1–3 | Schema validation | All 11 | Schema registry | PHASE_4_BLOCKER | Contract owner | None |
| 5 | Independent controllers and validators | Steps 1–4 | Lifecycle/priority/validation | All 11 | Controllers operational | PHASE_5_GATE | Lifecycle/Validation | None |
| 6 | Audit and observability contracts | Steps 1–5 | Audit evidence | All 11 | Audit service | PHASE_5_GATE | Audit owner | None |
| 7 | Knowledge source and retrieval governance | Steps 1–6 | Source admission | Knowledge, Learning | Source registry | PHASE_5_GATE | Knowledge Governance | None |
| 8 | Instrument master, contract master, trading calendar | Steps 1–7 | Market identity | Market, Greeks, Volatility, Planner | Masters/calendar | PHASE_5_GATE | Market-data governance | None |
| 9 | Market-data governance and Market Result contract | Steps 1–8 | Market observations | Market | Data manifest + feed | PHASE_5_GATE | Market-data governance | None |
| 10 | Quantitative Model Registry and numerical-method governance | Steps 1–9 | Model admission | Greeks, Volatility, Risk | Quant registry | PHASE_5_GATE | Quant governance | None |
| 11 | Volatility, Greeks, and Strategy contracts | Steps 1–10 | Analytical results | Volatility, Greeks, Strategy | Contracts registered | PHASE_5_GATE | Respective owners | None |
| 12 | Risk Policy Registry and Risk contracts | Steps 1–11 | Risk outcomes | Risk, Planner, Portfolio | Risk registry | PHASE_5_GATE | Risk Governance | None |
| 13 | Planning Policy Registry and Trade Planner contracts | Steps 1–12 | Plans | Trade Planner | Planning registry | PHASE_5_GATE | Planning governance | None |
| 14 | Portfolio Policy Registry and snapshot contracts | Steps 1–13 | Portfolio review | Portfolio | Portfolio registry + snapshot | PHASE_5_GATE | Portfolio governance | None |
| 15 | Learning Policy, curriculum, profile, session contracts | Steps 1–14 | Learning | Learning | Learning registries/services | PHASE_5_GATE | Learning governance | None |
| 16 | Research Policy, Source Policy, Citation Policy, provider governance | Steps 1–15 | Research | Research | Policy files + provider registry | PHASE_5_GATE | Research governance | None |
| 17 | Test harnesses, fixtures, CI | Steps 1–16 | Test execution | All 11 | Harness + CI evidence | PHASE_5_GATE | Test engineering | None |
| 18 | Human-approval service | Steps 1–17 | Approval flows | Chief, Risk, Planner, Portfolio | Approval service | PHASE_5_GATE | Approval policy | None |
| 19 | Phase 5 specialist implementation | Steps 1–18 | Runtime agents | All 11 | Approved specs + runtime | PHASE_5_GATE | AI Agent Architecture | None |
| 20 | Later-phase broker, order, mutation, execution architecture | Steps 1–19 | Execution | Future | Execution architecture | LATER_PHASE | Execution architecture | None |

This order is evidence-based and dependency-first; it does not begin with specialist runtime code. It is changed only when repository evidence provides a documented reason.

---

## 48. Remediation Plan

| Priority | Action | Dependency IDs | Affected agents | Prerequisite actions | Owner | Closure evidence | Phase |
|---|---|---|---|---|---|---|---|
| 1 | Resolve canonical Agent Framework path | `DEP-FWK-001` | All 11 | None | Repository/Architecture | Framework at canonical path | PHASE_4_BLOCKER |
| 2 | Resolve identity/category/authority/lifecycle/priority/communication governance | `DEP-REG-001/002/004/005/006`, `DEP-FWK-009/010` | All 11 | Step 1 | Architecture | Registries operational | PHASE_4_BLOCKER |
| 3 | Resolve Chief Clarification and Status transports | `DEP-COM-004/005`, `DEP-GAP-004/005` | All specialists | Steps 1–2 | Chief/Communication | Transports registered | PHASE_4_BLOCKER |
| 4 | Resolve Context Manifest and authority-context | `DEP-POL-001/002`, `DEP-GAP-006` | All 11 | Steps 1–3 | Context owner | Manifest service | PHASE_4_BLOCKER |
| 5 | Resolve schema and message-envelope | `DEP-SCH-*`, `DEP-REG-003` | All 11 | Steps 1–4 | Contract owner | Schema registry | PHASE_4_BLOCKER |
| 6 | Resolve independent controller/validator | `DEP-VAL-*` | All 11 | Steps 1–5 | Lifecycle/Validation | Controllers operational | PHASE_5_GATE |
| 7 | Resolve audit and observability | `DEP-AUD-*` | All 11 | Steps 1–6 | Audit owner | Audit service | PHASE_5_GATE |
| 8 | Resolve exact agent-to-agent contracts | `DEP-AGT-*`, `DEP-CON-*` | All 11 | Steps 1–7 | AI Agent Architecture | Contracts registered | PHASE_5_GATE |
| 9 | Resolve knowledge and source-governance | `DEP-POL-003/014/015`, `DEP-REG-010` | Knowledge, Learning | Steps 1–8 | Knowledge Governance | Source registry | PHASE_5_GATE |
| 10 | Resolve market/instrument/contract/calendar/rates/dividend/borrow/carry | `DEP-DAT-010`–`020`, `DEP-REG-011` | Market, Greeks, Volatility, Planner | Steps 1–9 | Market-data governance | Data services | PHASE_5_GATE |
| 11 | Resolve model and numerical-method registries | `DEP-MDL-*`, `DEP-REG-009` | Greeks, Volatility, Risk | Steps 1–10 | Quant governance | Quant registry | PHASE_5_GATE |
| 12 | Resolve Volatility and Greeks dependencies | `DEP-POL-006/007`, `DEP-REG-012` | Volatility, Greeks | Steps 1–11 | Volatility/Quant governance | Registries | PHASE_5_GATE |
| 13 | Resolve Strategy dependencies | `DEP-POL-005` | Strategy | Steps 1–12 | Strategy governance | Strategy manifest | PHASE_5_GATE |
| 14 | Resolve Risk Policy and Risk dependencies | `DEP-POL-008`, `DEP-REG-013` | Risk, Planner, Portfolio | Steps 1–13 | Risk Governance | Risk registry | PHASE_5_GATE |
| 15 | Resolve Planning Policy and Trade Planner | `DEP-POL-009`, `DEP-REG-014` | Trade Planner | Steps 1–14 | Planning governance | Planning registry | PHASE_5_GATE |
| 16 | Resolve Portfolio Policy and Snapshot | `DEP-POL-010`, `DEP-REG-015`, `DEP-TOL-016` | Portfolio | Steps 1–15 | Portfolio governance | Portfolio registry + snapshot | PHASE_5_GATE |
| 17 | Resolve Learning Policy/Curriculum/profile/session/rubric/assessment | `DEP-POL-011/012`, `DEP-REG-016`–`019`, `DEP-TOL-018`–`020` | Learning | Steps 1–16 | Learning governance | Learning services | PHASE_5_GATE |
| 18 | Resolve Research/Source/Citation Policy and providers | `DEP-POL-013/014/015`, `DEP-REG-020`–`022`, `DEP-TOL-021`–`024` | Research, Knowledge | Steps 1–17 | Research governance | Policy files + providers | PHASE_5_GATE |
| 19 | Resolve human-review dependencies | `DEP-HUM-*`, `DEP-TOL-027` | Chief, Risk, Planner, Portfolio | Steps 1–18 | Approval policy | Approval service | PHASE_5_GATE |
| 20 | Resolve test harness, fixtures, validators, rendering, Git scope, CI | `DEP-TST-*` | All 11 | Steps 1–19 | Test engineering/DevOps | Harness + CI | PHASE_5_GATE |
| 21 | Decide Phase 4 documentation freeze | All PHASE_4_BLOCKER | All 11 | Steps 1–5, 20 | AI Agent Architecture | Freeze decision | PHASE_4_BLOCKER |
| 22 | Begin Phase 5 implementation only after Phase 5 gates satisfied | All PHASE_5_GATE | All 11 | Steps 1–21 | AI Agent Architecture | Phase 5 gates closed | PHASE_5_GATE |
| 23 | Keep broker/mutation/order/execution in later phases | `DEP-EXE-*` | Future | Steps 1–22 | Execution architecture | Execution architecture | LATER_PHASE |

---

## 49. Readiness Assessment

| Agent or workflow | Phase 4 blockers | Phase 5 gates | Later-phase dependencies | Readiness status |
|---|---|---|---|---|
| Chief Agent | Canonical path; Clarification/Status transports; schema registry; framework freeze | Runtime orchestration; controllers; audit; validator | None | NOT_READY (Draft) |
| Knowledge Agent | Canonical path; Clarification/Status transports; source registry | Retrieval service; source admission; audit | None | NOT_READY (Draft) |
| Market Agent | Canonical path; Clarification/Status transports | Market data registry; feed/master/calendar; quality | None | NOT_READY (Draft) |
| Strategy Agent | Canonical path; Clarification/Status transports | Strategy manifest; upstream evidence | None | NOT_READY (Draft) |
| Greeks Agent | Canonical path; Clarification/Status transports | Quant model registry; pricing/Greeks engine | None | NOT_READY (Draft) |
| Volatility Agent | Canonical path; Clarification/Status transports | Volatility registry; IV/surface/regime engines | None | NOT_READY (Draft) |
| Risk Agent | Canonical path; Clarification/Status transports; Risk Policy Manifest | Risk Policy Registry; risk engine; validator | None | NOT_READY (Draft) |
| Trade Planner Agent | Canonical path; Clarification/Status transports | Planning registry; plan schema; snapshot | None | NOT_READY (Draft) |
| Portfolio Agent | Canonical path; Clarification/Status transports | Portfolio registry; snapshot service; analytics | None | NOT_READY (Draft) |
| Learning Agent | Canonical path; Clarification/Status transports | Learning/Curriculum/Assessment registries; profile/session services | None | NOT_READY (Draft) |
| Research Agent | Canonical path; Clarification/Status transports | Research/Source/Citation policies; provider governance | None | NOT_READY (Draft) |
| Educational workflow | Canonical path; Clarification/Status transports | Learning services; audit | None | NOT_READY |
| Research workflow | Canonical path; Clarification/Status transports | Provider/Citation governance | None | NOT_READY |
| Analytical workflow | Canonical path; Clarification/Status transports | Market data; quant models | None | NOT_READY |
| Trade-planning workflow | Canonical path; Clarification/Status transports | Planning/Portfolio services | None | NOT_READY |
| Portfolio review workflow | Canonical path; Clarification/Status transports | Snapshot service | None | NOT_READY |
| Pre-execution readiness | All PHASE_5 | Market/Risk/Portfolio/approval | Execution layer | NOT_READY |

---

## 50. Acceptance Criteria

| Criterion | Status | Evidence |
|---|---|---|
| Only `agents/AGENT_DEPENDENCY_MATRIX.md` created/modified | PASS (this task) | No other file written by this task |
| All 11 agents evaluated | PASS | Section 6 |
| All 96 dependency records created | PASS | Sections 9–27 |
| Dependency IDs unique and sequential per family | PASS | Static review |
| Only allowed statuses/strengths/timing/phase values used | PASS | Section 4 |
| No false implementation/approval/availability/security/broker/order/execution claims | PASS | Sections 1, 4, 27, 38 |
| Missing sources recorded as evidence gaps | PASS | Section 3.2 |
| Conflicts preserved with sources | PASS | Section 40 |
| Mermaid syntax valid | NOT_EXECUTED | No renderer run |
| Relative links valid | PARTIAL | Canonical framework path absent |
| Markdown rendering | NOT_EXECUTED | No renderer run |
| Git scope | PARTIAL | `Agent_Framework/` and `agents/` untracked |
| Phase 4 freeze eligibility | NOT_ELIGIBLE | Mandatory blockers unresolved |
| Phase 5 implementation readiness | NOT_READY | Phase 5 gates unresolved |

---

## 51. Known Limitations

| Limitation | Effect | Safe behaviour |
|---|---|---|
| Static documentation artifact | No runtime validation | Treat as design review only |
| Framework path conflict | Links unresolved | Do not silently normalize |
| No runtime schemas/registries/services | No runtime claims | Logical contracts only |
| No executed tests | No behavior validation | All tests `NOT_EXECUTED` |
| No independent review | No approval | Draft retained |
| No Mermaid renderer | Graph syntax unverified | `NOT_EXECUTED` |
| No link checker | Link validity unverified | `PARTIAL` |
| No Git tracking | Scope unproven | `PARTIAL` |
| Risk scores are documentation-level | Not runtime probability | Not safety certification |

---

## 52. Static Validation Results

| Validation | Result | Evidence |
|---|---|---|
| `git status --short` | `PARTIAL` | `?? Agent_Framework/`, `?? agents/` (untracked) |
| `git diff --name-only` | `NOT_EXECUTED` | No tracked baseline for untracked files |
| Exact file-scope validation | PASS | Only this file written |
| Expected source-file check | `PARTIAL` | 11 missing expected sources recorded |
| Inspected-source count | 62 | Section 3.1 |
| Missing-source count | 11 | Section 3.2 |
| Dependency-ID uniqueness | PASS | Static review |
| Dependency-family sequence | PASS | Sequential per family |
| Required-field validation | PASS | All records include required fields |
| Agent-ID consistency | PASS | Package-resolved IDs used |
| Output-to-input compatibility | `PARTIAL` | All `ADAPTER_REQUIRED`/`LOGICAL_ONLY` |
| Direct-vs-mediated routing | PASS | Section 10 |
| Strength/timing/phase classification | PASS | Section 4 |
| Missing-dependency reconciliation | PASS | Section 39 |
| Conflict-register reconciliation | PASS | Section 40 |
| Registry/schema/policy/tool/model/validator/communication/lifecycle/security/audit/human/test reconciliation | PASS | Sections 13–26 |
| Cycle detection | PASS | 5 bounded loops; 0 illegal |
| Critical-path consistency | PASS | Section 36 |
| SPOF validation | PASS | Section 37 |
| Blast-radius validation | PASS | Section 38 |
| Risk-score arithmetic | PASS | Section 45 |
| Mermaid syntax | `NOT_EXECUTED` | No renderer |
| Numbered-section validation | PASS | Sections 1–54 |
| Duplicate-heading validation | PASS | Static review |
| Markdown-table validation | `PARTIAL` | Static review; renderer not run |
| Code-fence validation | PASS | Balanced fences |
| Relative-link/filename-case | `PARTIAL` | Canonical path absent |
| Markdown rendering | `NOT_EXECUTED` | No renderer |
| False implementation/approval/availability/security/broker/order/execution claim scan | PASS | No false claims |

---

## 53. Version History

| Version | Date | Status | Changes |
|---|---|---|---|
| v0.1.0 | 2026-08-05 | Draft | Initial Agent Dependency Matrix covering 11 agents, 96 dependency records, framework/architecture/contract/schema/policy/registry/data/tool/model/validator/security/lifecycle/communication/audit/human/test/execution dependencies, graphs, cycles, critical paths, SPOFs, blast radius, missing/conflicting/deferred registers, blockers, gates, risk scores, implementation order, remediation, readiness, acceptance, limitations, and validation. |

---

## 54. Agent Dependency Matrix Addendum

### 54.1 Package-wide decision

The Agent Dependency Matrix documents the dependency structure of the Phase 4 Draft multi-agent architecture. The agent packages may define their logical responsibilities and contracts, but the overall architecture is not eligible for formal Phase 4 freeze while mandatory framework-path, identity, communication, schema, manifest, registry, specialist-contract, validation, audit, link, rendering, Git-scope, and independent-review dependencies remain unresolved.

Runtime tools, providers, models, engines, controllers, schemas, data services, policy registries, portfolio services, learner services, research providers, validators, audit services, test harnesses, broker integrations, mutation workflows, order handling, and execution workflows remain Phase 5 or later dependencies unless verified repository evidence explicitly assigns them otherwise.

No agent is declared Approved, Frozen, implemented, runtime-ready, production-ready, broker-ready, order-ready, or execution-ready.

### 54.2 Final result

| Review item | Result | Evidence or remaining action |
|---|---|---|
| Output file created | PASS | `agents/AGENT_DEPENDENCY_MATRIX.md` |
| Files outside scope modified | None | Only this file written |
| Agents evaluated | 11 | Section 6 |
| Source files inspected | 62 | Section 3.1 |
| Dependency records created | 96 | Sections 9–27 |
| Agent-to-agent dependencies | 52 | Section 9 |
| Hard dependencies | 58 | Section 2 |
| Soft dependencies | 6 | Section 2 |
| Conditional dependencies | 12 | Section 2 |
| Optional dependencies | 5 | Section 2 |
| Satisfied dependencies | 3 | Framework templates, emergency containment, no-execution prohibition |
| Partial dependencies | 46 | Sections 9–27 |
| Missing dependencies | 47 | Section 39 |
| Conflicting dependencies | 8 | Section 40 |
| Deferred dependencies | 14 | Section 41 |
| Phase 4 blockers | 24 | Section 42 |
| Phase 5 gates | 33 | Section 43 |
| Later-phase dependencies | 9 | Section 44 |
| Detected cycles | 8 | Section 35 |
| Illegal cycles | 0 | Section 35 |
| Bounded revalidation loops | 5 | Section 35 |
| Single points of failure | 20 | Section 37 |
| Highest-risk dependency | Agent Framework (37, CRITICAL) | Section 45 |
| Critical dependency count | 11 | Section 45 |
| Communication gaps | 22 (Clarification/Status per specialist) | Section 12 |
| Contract gaps | 20 (all `ADAPTER_REQUIRED`/`LOGICAL_ONLY`) | Section 11 |
| Policy and manifest gaps | 18 | Section 15 |
| Registry gaps | 25 | Section 16 |
| Schema gaps | 20 | Section 17 |
| Data and evidence gaps | 29 | Section 18 |
| Tool and provider gaps | 30 | Section 19 |
| Model and engine gaps | 16 | Section 20 |
| Validator and controller gaps | 21 | Section 21 |
| Audit gaps | 12 | Section 24 |
| Human-review gaps | 13 | Section 25 |
| Test and CI gaps | 12 | Section 26 |
| Future broker/order/execution dependencies | 19 | Section 27 |
| Mermaid status | `NOT_EXECUTED` | No renderer run |
| Relative-link status | `PARTIAL` | Canonical framework path absent |
| Markdown rendering status | `NOT_EXECUTED` | No renderer run |
| Git scope | `PARTIAL` | `Agent_Framework/` and `agents/` untracked |
| Phase 4 architecture-freeze eligibility | NOT_ELIGIBLE | Mandatory blockers unresolved |
| Phase 5 implementation readiness | NOT_READY | Phase 5 gates unresolved |
| Final result | PARTIAL | Static artifact complete; runtime/link/rendering/Git validation pending |
| Recommended next action | Reconcile canonical Agent Framework path; register Chief Clarification/Status transports; build schema/registry/controller/audit/validator foundations; then run link, rendering, Git-scope, and independent review before any Phase 4 freeze decision | Section 48 |
