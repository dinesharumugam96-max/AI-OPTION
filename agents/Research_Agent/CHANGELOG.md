# Research Agent — Changelog

> **Document ID:** AGT-RES-CHANGE-001  
> **Agent ID:** AGT-RES-001  
> **Changelog Version:** RESEARCH-CHANGE-v0.1.0  
> **Document Version:** v0.1.0  
> **Package Version:** v0.1.0 Draft  
> **Status:** Draft  
> **Agent-Spec Version:** v0.1.0 Draft  
> **Prompt Version:** RESEARCH-PROMPT-v0.1.1 Draft  
> **Test-Suite Version:** RESEARCH-TEST-v0.1.0 Draft  
> **Runtime Status:** Not implemented  
> **Test Execution Status:** NOT_EXECUTED  
> **Execution Capability:** Prohibited and unavailable

---

## 1. Purpose and Scope

This changelog records documentation changes for the four-file Research Agent Phase 4 Draft package. It documents the current Draft package contents, the documented authority boundaries, the logical test coverage, and the deferred runtime posture. It does not record runtime code, source-access implementation, knowledge promotion, order execution, broker access, or production validation.

## 2. Changelog Metadata

| Field | Value |
|---|---|
| Document/changelog | AGT-RES-CHANGE-001 / RESEARCH-CHANGE-v0.1.0 |
| Agent | AGT-RES-001, Research Agent |
| Category | AGF-CAT-008 — Research |
| Package | v0.1.0 Draft |
| Runtime status | Not implemented |
| Tests | Formal logical tests; all NOT_EXECUTED |
| Authority | AUTH-OBSERVE, AUTH-ADVISE |
| Prohibited authority | AUTH-EXECUTE, AUTH-PROPOSE-WRITE, AUTH-ORCHESTRATE, AUTH-PLAN, AUTH-VALIDATE |
| Execution | Prohibited and unavailable |

## 3. Package Components

| Component | Document ID | Version/status | Role |
|---|---|---|---|
| [AGENT_SPEC.md](AGENT_SPEC.md) | AGT-RES-SPEC-001 | v0.1.0 Draft | Identity, mandate, contracts, guards, source/data governance, standards |
| [SYSTEM_PROMPT.md](SYSTEM_PROMPT.md) | AGT-RES-PROMPT-001 | RESEARCH-PROMPT-v0.1.1 Draft | Canonical prompt, trust boundary, variables, assembly rules |
| [TEST_CASES.md](TEST_CASES.md) | AGT-RES-TEST-001 | RESEARCH-TEST-v0.1.0 Draft | Logical tests and coverage matrices |
| [CHANGELOG.md](CHANGELOG.md) | AGT-RES-CHANGE-001 | RESEARCH-CHANGE-v0.1.0 Draft | Package change record |

## 4. Versioning Policy

- Draft documents may remain at v0.1.0 while the package is under review and no downstream approved contract depends on it.
- A change that alters authority, lifecycle semantics, contract boundaries, source handling, citation discipline, or no-execution posture requires a new documented review.
- This changelog documents documentation changes only; it does not imply runtime readiness or approval.

## 5. Change Categories

| Category | Meaning |
|---|---|
| Added | New documentation, contract, or governance content |
| Changed | Existing documented semantics altered |
| Fixed | Defect corrected without intended semantic expansion |
| Security | Security or trust-boundary requirements documented |
| Tests | Logical-suite content or validation posture |
| Compatibility Impact | Effect on upstream/downstream contracts |
| Deferred | Work assigned to Phase 5 or another owner |
| Known Gaps | Unresolved conditions blocking approval or runtime |
| Validation Status | Static review posture |

## 6. Prompt patch v0.1.1

### Fixed

- Reconciled the canonical prompt SHA-256 registration after repository validation detected a stale registry value.
- Separated prompt version binding from the unchanged Research Agent runtime version.

### Security

- Confirmed that the prompt patch does not add network credentials, broker access, execution authority, or order transmission.

## 7. Version v0.1.0

### Added

- Added the Research Agent Draft package structure with the required specification, prompt, tests, and changelog artifacts.
- Added a single documented primary responsibility for bounded external research using admitted evidence sources and source-grounded provenance.
- Added explicit authority boundaries for observe and advise behaviour while prohibiting knowledge promotion, planning, validation, portfolio evaluation, mutation, and execution.
- Added logical input and output contracts for research result, clarification, status, error, and cancellation handling.
- Added admission rules for source manifests, provenance, citation metadata, freshness, uncertainty, and conflict preservation.
- Added a formal Draft-only test suite covering functional research, authority, contracts, source governance, citation discipline, security, and regression boundaries.

### Changed

- The initial package establishes a research-only scope rather than a strategy, planning, portfolio, or execution scope.
- The Research Agent is documented as a specialist evidence collector that returns a bounded research result to the Chief workflow rather than performing trade decisions, plan creation, or knowledge publication.

### Fixed

- Clarified that research findings remain evidence-bound and must not be treated as approved knowledge or action authorization.
- Corrected the package wording so Draft documents remain documentation-only and are not described as implemented or runtime-admitted.
- Clarified that citation and provenance must remain attached to material claims rather than inferred or omitted.

### Security

- The package documents trust boundaries between trusted controls and untrusted source content.
- The package requires prompt-injection containment, scope-limited admission, evidence provenance, and no-mutating behaviour.
- The package documents adversarial cases involving forged evidence, hidden instructions, and out-of-scope requests.

### Tests

- Added a formal logical test suite with multiple families covering functional research, authority, contracts, source admission, citation discipline, lifecycle handling, security, and regression conditions.
- All tests remain logical and documentation-only; execution status is NOT_EXECUTED and automation is deferred to Phase 5.

### Compatibility Impact

- This is the initial Research Agent Draft package; there is no prior production research-runtime contract to preserve.
- Chief compatibility is documented through specialist-result routing and output semantics, but runtime transport is still deferred.
- Future runtime, source-registry, or workflow changes must preserve the documented authority, contract, and no-execution boundaries.

### Deferred

- Phase 5 source connector registry, runtime tool registry, output validator, and audit backend.
- Phase 5 test automation, source-admission services, and transport integration.
- Independent security, architecture, and release review evidence.

### Known Gaps

- No approved runtime source connector registry or source-admission service is present.
- No Phase 5 runtime implementation, schemas, tools, or test harness are available.
- External repository link resolution and independent rendering verification remain deferred.

### Validation Status

| Validation area | Status |
|---|---|
| Four-file package structure | PASS |
| Draft metadata and component versions | PASS |
| Formal test inventory and matrices | PASS |
| Documentation-only posture | PASS |
| Runtime implementation or integration | NOT_EXECUTED |
| Independent repository or rendering validation | DEFERRED |

## 7. Current Package Status

The Research Agent Draft package is present as a documentation-only specification with formal logical tests and a defined authority boundary. It does not claim runtime execution, source approval, tool availability, or production readiness.
