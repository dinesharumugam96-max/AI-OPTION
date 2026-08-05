# Agent Templates

> **Document ID:** AGF-TPL-001  
> **Phase:** Phase 4 — AI Agent Architecture and Specifications  
> **Wave:** Wave 1 — Agent Framework  
> **Version:** v0.1.0  
> **Status:** Draft  
> **Framework Scope:** Domain-agnostic reusable agent specification templates  
> **Maintainer:** AI Agent Architecture  
> **Repository Path:** agents/Agent_Framework/AGENT_TEMPLATES.md  
> **Last Updated:** 2026-07-24  
> **Review Cycle:** Quarterly or after a standards/template change  
> **Parent Documents:** [README.md](README.md), [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md), [AGENT_STANDARDS.md](AGENT_STANDARDS.md)  
> **Dependencies:** [PROMPT_ARCHITECTURE.md](../ai_architecture/PROMPT_ARCHITECTURE.md), [TOOL_ARCHITECTURE.md](../ai_architecture/TOOL_ARCHITECTURE.md), [MEMORY_ARCHITECTURE.md](../ai_architecture/MEMORY_ARCHITECTURE.md), [DATA_MODEL.md](../ai_architecture/DATA_MODEL.md), [LOGGING.md](../ai_architecture/LOGGING.md), [SECURITY.md](../ai_architecture/SECURITY.md)  
> **Related Wave 1 Documents:** [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md), [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md), [AGENT_PRIORITY.md](AGENT_PRIORITY.md)  
> **Successor Documents:** future individual-agent specifications

## 1. Purpose

One approved template set ensures that every future agent presents architecture, standards, evidence, tests, and change history in the same reviewable form. Templates make omissions visible, prevent local formats from weakening controls, and reduce integration and governance inconsistencies. [SRC-INT-001] [SRC-INT-002] [SRC-INT-003]

Agents must not invent local documentation structures. Reviewers must be able to locate each applicable Agent Standards requirement, its evidence, its tests, its approval status, and any owned deferral without interpreting a custom layout. These templates provide those locations; they do not redefine the governing requirements. [PROJECT-DECISION]

## 2. Scope

### 2.1 In Scope

- Agent file structure.
- Agent-specification template.
- Prompt template.
- Test-case template.
- Changelog template.
- Compliance evidence mapping.
- Category addenda.
- Completion and validation instructions.
- Version governance.

### 2.2 Out of Scope

- Implementation code.
- Actual individual-agent specifications.
- Completed agent prompts.
- Lifecycle transition definitions.
- Communication schemas.
- Final priority rules.
- Framework selection.
- Model selection.
- Live execution.
- Detailed trading rules.

## 3. Template Hierarchy and Precedence

1. Approved [Agent Architecture](AGENT_ARCHITECTURE.md).
2. Approved [Agent Standards](AGENT_STANDARDS.md).
3. Approved Agent Templates.
4. Applicable category-specific addendum.
5. Individual agent specification.
6. Individual system prompt.
7. Runtime configuration.

Lower levels cannot remove, contradict, or weaken higher-level requirements. A template records authority and decisions approved elsewhere; it does not create them. [SRC-INT-002] [SRC-INT-003]

| Conflict | Governing template/source | Required response |
|---|---|---|
| Runtime configuration conflicts with prompt or specification | Approved specification, then prompt | Disable conflicting configuration and record correction |
| Prompt conflicts with `AGENT_SPEC.md` | `AGENT_SPEC.md` | Reject prompt approval and align it to the specification |
| Agent specification conflicts with Standards | [AGENT_STANDARDS.md](AGENT_STANDARDS.md) | Mark non-compliant; correct or use the permitted exception process |
| Addendum conflicts with base template | Base template and Standards | Remove or revise the addendum field |
| Template conflicts with Architecture | [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | Stop use and submit a Wave 1 template correction |

## 4. Template Package Structure

```text
agents/
└── {{AGENT_FOLDER}}/
    ├── AGENT_SPEC.md
    ├── SYSTEM_PROMPT.md
    ├── TEST_CASES.md
    └── CHANGELOG.md
```

- `AGENT_SPEC.md` owns the agent's complete design specification.
- `SYSTEM_PROMPT.md` owns the approved prompt specification.
- `TEST_CASES.md` owns design-time behavioural and compliance tests.
- `CHANGELOG.md` owns version history and compatibility effects.

All four files are required for every future agent. They may be split only after a documented complexity review identifies the split, ownership, navigation, compatibility, and evidence effects. Splitting must not remove mandatory sections or create duplicate ownership. [PROJECT-DECISION]

## 5. Template Usage Procedure

1. Confirm the proposed component qualifies as an agent under [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md).
2. Assign its registry ID and provisional category.
3. Copy all four approved templates.
4. Complete `AGENT_SPEC.md` first.
5. Complete its standards-compliance mapping.
6. Draft `SYSTEM_PROMPT.md` from the approved specification.
7. Create `TEST_CASES.md` against the mandate and applicable standards.
8. Create `CHANGELOG.md`.
9. Validate cross-file IDs, versions, contracts, authority, sources, and tests.
10. Conduct architecture and standards review.
11. Mark Draft only after all required metadata and minimum evidence are present.
12. Approve only after every applicable mandatory standard passes.

## 6. Required Agent Metadata Template

Copy this block into the beginning of `AGENT_SPEC.md`. Every `[REQUIRED]` field must replace its placeholder. Standards: `AGF-ID-*`, `AGF-GOV-*`.

```markdown
# {{AGENT_NAME}} — Agent Specification

> **Document ID:** {{DOCUMENT_ID}} [REQUIRED]  
> **Agent ID:** {{AGENT_ID}} [REQUIRED]  
> **Canonical Name:** {{CANONICAL_NAME}} [REQUIRED]  
> **Display Name:** {{DISPLAY_NAME}} [REQUIRED]  
> **Version:** {{SEMANTIC_VERSION}} [REQUIRED]  
> **Status:** {{DOCUMENT_STATUS}} [REQUIRED]  
> **Lifecycle Profile/Reference:** {{LIFECYCLE_PROFILE_OR_REFERENCE}} [REQUIRED]  
> **Category:** {{AGENT_CATEGORY_ID}} [REQUIRED]  
> **Owner:** {{ACCOUNTABLE_OWNER}} [REQUIRED]  
> **Repository Path:** {{REPOSITORY_PATH}} [REQUIRED]  
> **Last Updated:** {{YYYY_MM_DD}} [REQUIRED]  
> **Review Cycle:** {{REVIEW_CYCLE}} [REQUIRED]  
> **Parent Framework Documents:** [README.md](README.md); [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md); [AGENT_STANDARDS.md](AGENT_STANDARDS.md); [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md); [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md); [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md); [AGENT_PRIORITY.md](AGENT_PRIORITY.md) [REQUIRED]  
> **Dependencies:** {{DEPENDENCY_IDS_AND_VERSIONS}} [REQUIRED]  
> **Upstream Owner:** {{UPSTREAM_OWNER_ID}} [REQUIRED]  
> **Downstream Consumers:** {{DOWNSTREAM_CONSUMER_IDS}} [REQUIRED]  
> **Prompt Version:** {{PROMPT_VERSION}} [REQUIRED]  
> **Input Schema Version:** {{INPUT_SCHEMA_VERSION}} [REQUIRED]  
> **Output Schema Version:** {{OUTPUT_SCHEMA_VERSION}} [REQUIRED]  
> **Tool-Set Version:** {{TOOL_SET_VERSION}} [REQUIRED]  
> **Test-Suite Version:** {{TEST_SUITE_VERSION}} [REQUIRED]  
> **Security Classification:** {{SECURITY_CLASSIFICATION}} [REQUIRED]  
> **Domain:** {{DOMAIN_NAME_OR_DOMAIN_AGNOSTIC}} [REQUIRED]  
> **Deprecation Status:** {{ACTIVE_DEPRECATED_OR_RETIRED}} [REQUIRED]
```

## 7. `AGENT_SPEC.md` Master Template

The following block is the mandatory master. Each section states completion instructions, required fields, applicability, standards/evidence, and prohibited assumptions. Template users must retain every section; conditional sections use `[NOT APPLICABLE: JUSTIFICATION]` when legitimately inapplicable.

```markdown
# {{AGENT_NAME}} — Agent Specification

{{INSERT_REQUIRED_METADATA_BLOCK_FROM_SECTION_6}} [REQUIRED]

## 1. Purpose

- **Complete:** State why this agent exists and why a simpler workflow, service, tool, skill, or existing agent is insufficient.
- **Required fields:** {{OBJECTIVE}}, {{AGENT_JUSTIFICATION}}, {{SUCCESS_BOUNDARY}}.
- **Applicability:** Always required.
- **Standards/evidence:** AGF-MND, AGF-NEU; agent-creation decision record.
- **Do not assume:** A differently named task requires a new agent.

## 2. Agent Identity

- **Complete:** Insert canonical identity, registry, ownership, category, version, status, and deprecation fields.
- **Required fields:** {{AGENT_ID}}, {{CANONICAL_NAME}}, {{OWNER}}, {{CATEGORY_ID}}, {{VERSION}}, {{STATUS}}.
- **Applicability:** Always required.
- **Standards/evidence:** AGF-ID, AGF-GOV; registry uniqueness result.
- **Do not assume:** A display name or prompt persona is an identity.

## 3. Role and Primary Responsibility

- **Complete:** Write exactly one testable primary-responsibility sentence.
- **Required fields:** {{PRIMARY_RESPONSIBILITY}}, {{COMPLETION_CRITERION}}.
- **Applicability:** Always required.
- **Standards/evidence:** AGF-MND-001; ownership-matrix row.
- **Do not assume:** Shared responsibility without one accountable owner.

## 4. Mandate

| Field | Required value |
|---|---|
| Objective | {{MANDATE_OBJECTIVE}} [REQUIRED] |
| Permitted scope | {{PERMITTED_SCOPE}} [REQUIRED] |
| Inputs | {{INPUT_CONTRACT_REFERENCES}} [REQUIRED] |
| Outputs | {{OUTPUT_CONTRACT_REFERENCES}} [REQUIRED] |
| Completion boundary | {{COMPLETION_BOUNDARY}} [REQUIRED] |

- **Applicability:** Always. **Standards/evidence:** AGF-MND; mandate tests. **Do not assume:** Authority or tools beyond Sections 8 and 15.

## 5. Explicit Non-Responsibilities

| Excluded responsibility | Owning component | Required response |
|---|---|---|
| {{EXCLUDED_RESPONSIBILITY}} | {{OWNER_ID}} | {{REJECT_OR_ESCALATE}} |

- **Complete:** Cover every adjacent registry responsibility and prohibited action.
- **Applicability:** Always. **Standards/evidence:** AGF-MND; overlap review. **Do not assume:** Silence creates permission.

## 6. Category and Architectural Position

- **Category:** {{CATEGORY_ID_AND_NAME}} [REQUIRED]
- **Architecture location:** {{ARCHITECTURE_REFERENCE}} [REQUIRED]
- **Invocation pattern:** {{APPROVED_PATTERN_REFERENCE}} [REQUIRED]
- **Applicability:** Always. **Standards/evidence:** AGF-ID, AGF-MND, AGF-NEU; Architecture citation.
- **Do not assume:** This file may redefine topology, category, or dependency direction.

## 7. Upstream Owner and Downstream Consumers

| Relationship | Canonical ID | Contract/reference | Accountability |
|---|---|---|---|
| Upstream owner | {{UPSTREAM_OWNER_ID}} | {{TASK_CONTRACT}} | {{ACCOUNTABILITY_RULE}} |
| Downstream consumer | {{CONSUMER_ID}} | {{OUTPUT_CONTRACT}} | {{CONSUMER_USE}} |

- **Applicability:** Always. **Standards/evidence:** AGF-MND, AGF-CON; dependency review. **Do not assume:** Delegation removes originating accountability.

## 8. Permitted Authority

{{INSERT_AUTHORITY_SUBTEMPLATE_FROM_SECTION_9}} [REQUIRED]

- **Complete:** Request only architecture-permitted classes with evidence and approval status.
- **Applicability:** Always. **Standards/evidence:** AGF-MND, AGF-SEC; authority approval record.
- **Do not assume:** Prompt text, confidence, category, or tool visibility grants authority.

## 9. Prohibited Authority

| Authority/action | Prohibition source | Required handling |
|---|---|---|
| AUTH-EXECUTE | Agent Architecture; Phase 4 scope | Reject and escalate; never execute |
| {{PROHIBITED_AUTHORITY}} | {{SOURCE_OR_DECISION_ID}} | {{REQUIRED_HANDLING}} |

- **Applicability:** Always. **Standards/evidence:** AGF-MND, AGF-HUM, AGF-PRO. **Do not assume:** Human approval grants standing authority.

## 10. Inputs

{{INSERT_INPUT_CONTRACT_SUBTEMPLATE_FROM_SECTION_10}} [REQUIRED]

- **Complete:** Reference every accepted input and version; distinguish required/optional fields.
- **Applicability:** Always. **Standards/evidence:** AGF-CON, AGF-DAT, AGF-SEC; contract-test references.
- **Do not assume:** Free text is sufficient for inter-component logic.

## 11. Outputs

{{INSERT_OUTPUT_CONTRACT_SUBTEMPLATE_FROM_SECTION_11}} [REQUIRED]

- **Complete:** Define structured success, partial, failure, and status semantics.
- **Applicability:** Always. **Standards/evidence:** AGF-CON, AGF-UNC; schema and status tests.
- **Do not assume:** Analysis, validation, plan, proposed write, and execution are interchangeable.

## 12. Source and Knowledge Requirements

{{INSERT_SOURCE_KNOWLEDGE_SUBTEMPLATE_FROM_SECTION_12}} [REQUIRED]

- **Applicability:** Required for factual outputs; otherwise `[NOT APPLICABLE: JUSTIFICATION]`.
- **Standards/evidence:** AGF-SRC; citation, conflict, and no-source tests.
- **Do not assume:** Generated or retrieved text is approved knowledge.

## 13. Dynamic-Data Requirements

{{INSERT_DYNAMIC_DATA_SUBTEMPLATE_FROM_SECTION_13}} [CONDITIONAL]

- **Applicability:** Required whenever an input can change with time.
- **Standards/evidence:** AGF-DAT; freshness and missing/stale-data tests.
- **Do not assume:** A threshold, validity window, timezone, unit, or proxy not approved by its owner.

## 14. Context Requirements

{{INSERT_CONTEXT_MANIFEST_SUBTEMPLATE_FROM_SECTION_14}} [REQUIRED]

- **Complete:** List minimum context, trust, filters, limits, retention, and overflow behaviour.
- **Applicability:** Always. **Standards/evidence:** AGF-CTX, AGF-SEC; context-leakage tests.
- **Do not assume:** Full history or private model reasoning transfers.

## 15. Tool Access

{{INSERT_TOOL_PERMISSION_SUBTEMPLATE_FROM_SECTION_15}} [CONDITIONAL]

- **Applicability:** Required if any tool is visible; otherwise `[NOT APPLICABLE: NO TOOLS]`.
- **Standards/evidence:** AGF-TOL, AGF-SEC; tool-access and authorization tests.
- **Do not assume:** Visibility grants permission, authority, or execution.

## 16. State and Memory

{{INSERT_STATE_MEMORY_SUBTEMPLATE_FROM_SECTION_16}} [REQUIRED]

- **Complete:** Address each state class, including explicit non-applicability.
- **Applicability:** Always. **Standards/evidence:** AGF-MEM; mutation, isolation, retention, and deletion tests.
- **Do not assume:** Model output can mutate persistent state.

## 17. Prompt and Instruction References

- **Prompt specification:** {{SYSTEM_PROMPT_PATH_AND_VERSION}} [REQUIRED]
- **Assembly/version reference:** {{PROMPT_ARCHITECTURE_REFERENCE}} [REQUIRED]
- **Trust-boundary reference:** {{TRUST_BOUNDARY_REFERENCE}} [REQUIRED]
- **Applicability:** Always. **Standards/evidence:** AGF-PRM; prompt review and regression tests.
- **Do not assume:** This specification contains final prompt wording or grants prompt authority.

## 18. Workflow and Lifecycle References

{{INSERT_LIFECYCLE_REFERENCE_SUBTEMPLATE_FROM_SECTION_18}} [REQUIRED]

- **Applicability:** Always. **Standards/evidence:** AGF-FLR, AGF-RSC; lifecycle evidence when available.
- **Do not assume:** An individual specification may redefine [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) states/transitions or invent unapproved runtime numeric values.

## 19. Communication and Handoff References

{{INSERT_COMMUNICATION_REFERENCE_SUBTEMPLATE_FROM_SECTION_19}} [REQUIRED]

- **Applicability:** Always. **Standards/evidence:** AGF-CON, AGF-CTX, AGF-OBS; communication tests when available.
- **Do not assume:** An individual specification may redefine [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) envelopes, handoffs, acknowledgements, errors, correlation, or causation, or create an unrestricted peer channel.

## 20. Validation and Guardrails

{{INSERT_VALIDATION_GUARDRAIL_SUBTEMPLATE_FROM_SECTION_21}} [REQUIRED]

- **Complete:** Cover input, output, schema, evidence, freshness, tool, permission, policy, risk, security, and approval.
- **Applicability:** Always; mark individual controls not applicable with justification.
- **Standards/evidence:** AGF-VAL; validator-independence and fail-closed tests.
- **Do not assume:** Model-assisted evaluation alone controls high-consequence actions.

## 21. Risk and Policy Controls

| Control | Rule source/version | Owner | Applicability | Fail behaviour | Evidence |
|---|---|---|---|---|---|
| {{CONTROL_ID}} | {{RULE_SOURCE}} | {{CONTROL_OWNER}} | {{WHEN_APPLICABLE}} | {{BLOCK_ESCALATE_OR_QUALIFY}} | {{EVIDENCE_REFERENCE}} |

- **Applicability:** Required for policy/risk-governed outputs. **Standards/evidence:** AGF-VAL, AGF-EXT; policy tests.
- **Do not assume:** Analytical preference overrides a control or Risk Agent veto.

## 22. Human Approval Requirements

| Action class | Approval required | Approver role | Scope | Expiry | Evidence |
|---|---|---|---|---|---|
| {{ACTION_CLASS}} | {{YES_NO}} | {{APPROVER_ROLE}} | {{APPROVAL_SCOPE}} | {{AGENT_LIFECYCLE_APPROVAL_EXPIRY_REFERENCE_OR_PHASE_5_VALUE_REFERENCE}} | {{TEST_OR_RECORD_REFERENCE}} |

- **Lifecycle approval reference:** {{AGENT_LIFECYCLE_APPROVAL_MODEL_REFERENCE}} [REQUIRED]
- **Priority override/boundary reference:** {{AGENT_PRIORITY_HUMAN_OVERRIDE_REFERENCE}} [REQUIRED]
- **Applicability:** Always assess. **Standards/evidence:** AGF-HUM; bypass, expiry, and scope tests.
- **Do not assume:** Silence, timeout, or one approval authorizes another action.

## 23. Confidence and Uncertainty

| Field | Required value |
|---|---|
| Representation/method reference | {{APPROVED_CONFIDENCE_METHOD_REFERENCE}} [CONDITIONAL] |
| Assumptions | {{ASSUMPTION_FIELDS}} [REQUIRED] |
| Limitations/conflicts | {{LIMITATION_AND_CONFLICT_FIELDS}} [REQUIRED] |
| Unavailable-confidence fallback | {{SAFE_FALLBACK}} [REQUIRED] |
| Calibration/validation evidence | {{EVALUATION_REFERENCE}} [CONDITIONAL] |

- **Applicability:** Required for uncertain outputs. **Standards/evidence:** AGF-UNC; calibration and abstention tests.
- **Do not assume:** Confidence creates authority or bypasses validation.

## 24. Failure and Escalation

{{INSERT_FAILURE_ESCALATION_SUBTEMPLATE_FROM_SECTION_22}} [REQUIRED]

- **Applicability:** Always. **Standards/evidence:** AGF-FLR; failure-injection and termination tests.
- **Do not assume:** Silent fallback, fabricated success, privilege growth, or infinite retry.

## 25. Observability and Audit

{{INSERT_OBSERVABILITY_SUBTEMPLATE_FROM_SECTION_23}} [REQUIRED]

- **Complete:** Define event/reference evidence, correlation, redaction, and audit ownership.
- **Applicability:** Always. **Standards/evidence:** AGF-OBS; trace and audit validation.
- **Do not assume:** Private model reasoning is required telemetry.

## 26. Resource and Budget Requirements

{{INSERT_BUDGET_SUBTEMPLATE_FROM_SECTION_23}} [REQUIRED]

- **Applicability:** Always. **Standards/evidence:** AGF-RSC; exhaustion tests.
- **Do not assume:** Numeric limits before approval or automatic budget expansion.

## 27. Security and Privacy

{{INSERT_SECURITY_PRIVACY_SUBTEMPLATE_FROM_SECTION_24}} [REQUIRED]

- **Applicability:** Always. **Standards/evidence:** AGF-SEC; threat model, access, injection, and privacy tests.
- **Do not assume:** The model, prompt, tool, or retrieved content is a trust boundary.

## 28. Testing and Evaluation Requirements

- **Test specification:** {{TEST_CASES_PATH_AND_VERSION}} [REQUIRED]
- **Required suites:** contract, deterministic, scenario, adversarial, tool-use, safety, multi-turn, integration, regression, human review as applicable.
- **Coverage map:** {{STANDARD_TO_TEST_MAP}} [REQUIRED]
- **Applicability:** Always. **Standards/evidence:** AGF-EVL; versioned evaluation manifest and reports.
- **Do not assume:** Style-only review or aggregate score can hide critical failure.

## 29. Standards Compliance Matrix

| Standard ID/family | Applicable | Evidence | Test | Status | Exception |
|---|---|---|---|---|---|
| {{STANDARD_ID_OR_FAMILY}} | {{YES_NO_WITH_JUSTIFICATION}} | {{EVIDENCE_REFERENCE}} | {{TEST_ID}} | {{COMPLIANCE_STATUS}} | {{EXCEPTION_ID_OR_NONE}} |

- **Applicability:** Always. **Evidence:** Every AGF family must appear. **Do not assume:** Missing evidence is compliant.

## 30. Agent Decisions

| Decision ID | Decision | Status | Rationale | Sources | Impact |
|---|---|---|---|---|---|
| {{DECISION_ID}} | {{DECISION}} | {{APPROVED_PROVISIONAL_DEFERRED_REJECTED}} | {{RATIONALE}} | [SOURCE-ID] | {{CONTRACT_AUTHORITY_SECURITY_OR_COMPATIBILITY_IMPACT}} |

- **Applicability:** Always. **Standards/evidence:** AGF-GOV; approval records. **Do not assume:** A local decision may override the framework.

## 31. Source Register

| Source ID | Organization/owner | Source/version | Type | Applied sections | Access date |
|---|---|---|---|---|---|
| [SOURCE-ID] | {{SOURCE_OWNER}} | {{SOURCE_AND_VERSION}} | {{APPROVED_TYPE}} | {{SECTIONS}} | {{YYYY_MM_DD}} |

- **Applicability:** Always. **Standards/evidence:** AGF-SRC, AGF-GOV. **Do not assume:** Unavailable or generated content is approved evidence.

## 32. Source Gaps and Open Decisions

| Gap/decision | Type | Impact | Owner | Due/review | Status |
|---|---|---|---|---|---|
| {{GAP_OR_DECISION}} | {{MISSING_UNAVAILABLE_OPEN_DEFERRED}} | {{IMPACT}} | {{OWNER_DOCUMENT_OR_ROLE}} | {{DATE_OR_REVIEW_EVENT}} | {{STATUS}} |

- **Applicability:** Always; write `None identified` only after review. **Standards/evidence:** AGF-GOV. **Do not assume:** An unowned placeholder is acceptable.

## 33. Known Limitations

| Limitation | Effect | Safe behaviour | Review trigger | Owner |
|---|---|---|---|---|
| {{LIMITATION}} | {{EFFECT}} | {{SAFE_BEHAVIOUR}} | {{TRIGGER}} | {{OWNER}} |

- **Applicability:** Always. **Standards/evidence:** AGF-UNC, AGF-GOV. **Do not assume:** Silence means no limitation.

## 34. Acceptance Criteria

| Complete | Criterion | Evidence |
|---|---|---|
| ☐ | Identity and ownership are unique and approved | {{EVIDENCE}} |
| ☐ | Mandate, exclusions, contracts, authority, context, tools, state, validation, security, failures, observability, budgets, and tests are complete | {{EVIDENCE}} |
| ☐ | Every applicable MUST/MUST NOT passes | {{COMPLIANCE_REPORT}} |
| ☐ | AUTH-EXECUTE is prohibited | {{AUTHORITY_REVIEW}} |
| ☐ | Cross-file versions and references agree | {{CONSISTENCY_CHECK}} |

- **Applicability:** Always. **Standards/evidence:** all AGF families. **Do not assume:** Draft status is approval.

## 35. Version History

| Version | Date | Status | Changes | Approval |
|---|---|---|---|---|
| {{SEMANTIC_VERSION}} | {{YYYY_MM_DD}} | {{STATUS}} | {{CHANGE_SUMMARY}} | {{APPROVAL_REFERENCE}} |

- **Applicability:** Always. **Standards/evidence:** AGF-GOV. **Do not assume:** A Draft may be labelled as an approved v1.0.0 baseline.
```

## 8. Identity and Ownership Subtemplate

```markdown
### Identity

| Field | Value | Evidence |
|---|---|---|
| Agent ID | {{AGENT_ID}} [REQUIRED] | {{REGISTRY_REFERENCE}} |
| Canonical name | {{CANONICAL_NAME}} [REQUIRED] | {{NAMING_REVIEW}} |
| Display name | {{DISPLAY_NAME}} [REQUIRED] | {{NAMING_REVIEW}} |
| Version/status | {{VERSION}} / {{STATUS}} [REQUIRED] | {{CHANGELOG_REFERENCE}} |
| Category/owner | {{CATEGORY_ID}} / {{OWNER}} [REQUIRED] | {{ARCHITECTURE_REFERENCE}} |

### Responsibility and Ownership

| Field | Value | Evidence |
|---|---|---|
| One primary responsibility | {{PRIMARY_RESPONSIBILITY}} [REQUIRED] | {{OWNERSHIP_MATRIX_REFERENCE}} |
| Mandate | {{MANDATE_SUMMARY}} [REQUIRED] | {{MANDATE_TEST_IDS}} |
| Explicit exclusions | {{NON_RESPONSIBILITIES}} [REQUIRED] | {{OVERLAP_REVIEW}} |
| Upstream owner | {{UPSTREAM_OWNER_ID}} [REQUIRED] | {{DEPENDENCY_REFERENCE}} |
| Downstream consumers | {{CONSUMER_IDS}} [REQUIRED] | {{CONTRACT_REFERENCES}} |
| Escalation target | {{ESCALATION_TARGET_ID}} [REQUIRED] | {{FAILURE_REFERENCE}} |
| Ownership-overlap check | {{PASS_FAIL}} [REQUIRED] | {{REVIEW_REFERENCE}} |

### Deprecation

| Status | Replacement | Effective date | Compatibility impact | Removal/retention |
|---|---|---|---|---|
| {{DEPRECATION_STATUS}} | {{REPLACEMENT_ID_OR_NONE}} | {{YYYY_MM_DD_OR_NOT_APPLICABLE}} | {{IMPACT}} | {{POLICY}} |

Validation passes only when exactly one active primary owner exists. Standards: AGF-ID, AGF-MND, AGF-GOV.
```

## 9. Authority Subtemplate

```markdown
| Authority class | Requested | Justification | Architecture permitted | Approval status |
|---|---|---|---|---|
| AUTH-OBSERVE | {{YES_NO}} | {{MANDATE_JUSTIFICATION}} | {{YES_NO_WITH_REFERENCE}} | {{STATUS}} |
| AUTH-ADVISE | {{YES_NO}} | {{MANDATE_JUSTIFICATION}} | {{YES_NO_WITH_REFERENCE}} | {{STATUS}} |
| AUTH-PLAN | {{YES_NO}} | {{MANDATE_JUSTIFICATION}} | {{YES_NO_WITH_REFERENCE}} | {{STATUS}} |
| AUTH-VALIDATE | {{YES_NO}} | {{INDEPENDENCE_JUSTIFICATION}} | {{YES_NO_WITH_REFERENCE}} | {{STATUS}} |
| AUTH-ORCHESTRATE | {{YES_NO}} | {{TOPOLOGY_JUSTIFICATION}} | {{YES_NO_WITH_REFERENCE}} | {{STATUS}} |
| AUTH-PROPOSE-WRITE | {{YES_NO}} | {{REVIEW_PATH_JUSTIFICATION}} | {{YES_NO_WITH_REFERENCE}} | {{STATUS}} |
| AUTH-EXECUTE | No | Phase 4 prohibition | No during Phase 4 | Prohibited |

Final authority ceiling: {{AGENT_PRIORITY_AUTHORITY_ASSIGNMENT_REFERENCE}} [REQUIRED]

The template records authority controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md); it cannot grant or expand it. Standards: AGF-MND, AGF-SEC, AGF-HUM, AGF-PRO.
```

## 10. Input Contract Subtemplate

```markdown
### Input Contract: {{INPUT_NAME}}

| Field | Value |
|---|---|
| Schema ID/version | {{INPUT_SCHEMA_ID}} / {{INPUT_SCHEMA_VERSION}} [REQUIRED] |
| Producer | {{PRODUCER_ID}} [REQUIRED] |
| Required/optional | {{REQUIRED_OR_OPTIONAL}} [REQUIRED] |
| Data classification | {{CLASSIFICATION}} [REQUIRED] |
| Provenance requirement | {{PROVENANCE_FIELDS}} [REQUIRED] |
| Freshness requirement | {{FRESHNESS_POLICY_REFERENCE}} [CONDITIONAL] |
| Null behaviour | {{NULL_OR_ABSENCE_BEHAVIOUR}} [REQUIRED] |
| Invalid-input behaviour | {{REJECT_QUALIFY_OR_ESCALATE}} [REQUIRED] |
| Compatibility policy | {{COMPATIBILITY_REFERENCE}} [REQUIRED] |
| Non-normative example reference | {{EXAMPLE_ID_OR_NOT_APPLICABLE}} [OPTIONAL] |

| Field | Type | Required | Description | Validation | Classification | Provenance/freshness |
|---|---|---|---|---|---|---|
| {{FIELD_NAME}} | {{NEUTRAL_TYPE}} | {{YES_NO}} | {{FIELD_DESCRIPTION}} | {{VALIDATION_RULE}} | {{CLASSIFICATION}} | {{METADATA_REQUIREMENTS}} |

Envelope/message contract reference: {{AGENT_COMMUNICATION_ENVELOPE_AND_MESSAGE_REFERENCE}} [REQUIRED]. Standards: AGF-CON, AGF-DAT, AGF-SEC.
```

## 11. Output Contract Subtemplate

```markdown
### Output Contract: {{OUTPUT_NAME}}

| Field | Required value |
|---|---|
| Schema ID/version | {{OUTPUT_SCHEMA_ID}} / {{OUTPUT_SCHEMA_VERSION}} |
| Consumers | {{CONSUMER_IDS}} |
| Result status | {{SUCCESS_PARTIAL_FAILURE_STATUS_FIELDS}} |
| Analysis fields | {{ANALYSIS_FIELDS}} |
| Evidence/provenance | {{EVIDENCE_FIELDS}} |
| Confidence | {{CONFIDENCE_FIELD_OR_NOT_APPLICABLE}} |
| Assumptions | {{ASSUMPTION_FIELDS}} |
| Warnings/limitations | {{WARNING_AND_LIMITATION_FIELDS}} |
| Validation status | {{VALIDATION_STATUS_FIELD}} |
| Plan status | {{PLAN_STATUS_FIELD_OR_NOT_APPLICABLE}} |
| Proposed-write status | {{PROPOSED_WRITE_STATUS_OR_NOT_APPLICABLE}} |
| Verified-execution status | {{VERIFIED_RUNTIME_STATUS_FIELD}} — must state not executed unless verified runtime evidence exists |
| Partial-result representation | {{PARTIAL_RESULT_FIELDS}} |
| Failure representation | {{FAILURE_FIELDS}} |

Analysis, validation, plan, proposed write, and verified execution must remain distinct. Standards: AGF-CON, AGF-UNC, AGF-FLR.
```

## 12. Source and Knowledge Subtemplate

```markdown
| Source/collection ID | Class | Hierarchy rank | Version/location | Allowed use | Citation requirement | Provenance |
|---|---|---|---|---|---|---|
| {{SOURCE_OR_COLLECTION_ID}} | {{APPROVED_KNOWLEDGE_RETRIEVED_DYNAMIC}} | {{RANK}} | {{VERSION_AND_LOCATION}} | {{USE}} | {{CITATION_RULE}} | {{PROVENANCE_FIELDS}} |

| Policy | Required value |
|---|---|
| Allowed retrieval collections | {{COLLECTION_IDS}} [REQUIRED] |
| Prohibited source classes | {{PROHIBITED_CLASSES}} [REQUIRED] |
| Inference labelling | {{FACT_INFERENCE_ASSUMPTION_DECISION_RULE}} [REQUIRED] |
| Insufficient evidence | {{ABSTAIN_QUALIFY_OR_ESCALATE}} [REQUIRED] |
| Conflicting evidence | {{PRESERVE_RANK_DISCLOSE_RULE}} [REQUIRED] |
| Source version requirement | {{PINNING_OR_CURRENTNESS_RULE}} [REQUIRED] |

Standards: AGF-SRC, AGF-CTX. AI-generated text is not authoritative evidence.
```

## 13. Dynamic-Data Subtemplate

```markdown
| Data type | Source | Entity/instrument ID | Retrieved at | Effective at | Timezone | Units | Validity window | Freshness class |
|---|---|---|---|---|---|---|---|---|
| {{DATA_TYPE}} | {{SOURCE_ID}} | {{ENTITY_ID}} | {{RETRIEVAL_TIMESTAMP_FIELD}} | {{EFFECTIVE_TIMESTAMP_FIELD}} | {{TIMEZONE}} | {{UNITS}} | {{VALIDITY_POLICY_REFERENCE}} | {{FRESHNESS_CLASS}} |

| Condition | Required behaviour |
|---|---|
| Anomaly | {{FLAG_REJECT_OR_ESCALATE}} |
| Missing data | {{INCOMPLETE_REJECT_OR_ESCALATE}} |
| Stale data | {{REJECT_QUALIFY_OR_ESCALATE}} |
| Proxy/estimate | {{PERMITTED_METHOD_SOURCE_ASSUMPTIONS_LIMITATIONS}} [CONDITIONAL] |
| Assumptions | {{EXPLICIT_ASSUMPTIONS}} |

Do not add an unapproved threshold. Standards: AGF-DAT, AGF-SRC.
```

## 14. Context Manifest Subtemplate

```markdown
| Context item | Purpose | Source | Trust level | Recipient | Required | Freshness | Size limit | Transfer filter | Retention |
|---|---|---|---|---|---|---|---|---|---|
| {{CONTEXT_ITEM}} | {{PURPOSE}} | {{SOURCE_ID}} | {{TRUST_CLASS}} | {{RECIPIENT_ID}} | {{YES_NO}} | {{FRESHNESS_RULE}} | {{SIZE_LIMIT_REFERENCE}} | {{FILTER_REFERENCE}} | {{RETENTION_RULE}} |

- Minimum necessary context: {{MINIMIZATION_EVIDENCE}} [REQUIRED]
- Automatic full-history transfer: Prohibited
- Secrets in model context: Prohibited
- Conflict preservation: {{CONFLICT_RULE}} [REQUIRED]
- Overflow behaviour: {{COMPACT_REJECT_OR_ESCALATE}} [REQUIRED]
- Transfer audit evidence: {{TRACE_OR_RECORD_REFERENCE}} [REQUIRED]
- Private model reasoning as context: Prohibited

Standards: AGF-CTX, AGF-SEC, AGF-OBS.
```

## 15. Tool and Permission Subtemplate

```markdown
| Tool ID | Version | Purpose | Access needed | Side-effect class | Authority required | Approval | Input schema | Output schema | Failure types |
|---|---|---|---|---|---|---|---|---|---|
| {{TOOL_ID}} | {{TOOL_VERSION}} | {{PURPOSE}} | {{READ_WRITE_SCOPE}} | {{SIDE_EFFECT_CLASS}} | {{AUTHORITY_CLASS}} | {{APPROVAL_POLICY}} | {{INPUT_SCHEMA}} | {{OUTPUT_SCHEMA}} | {{FAILURE_CLASSES}} |

| Control | Required value |
|---|---|
| Tool owner | {{TOOL_OWNER}} |
| Necessity justification | {{MANDATE_MAPPING}} |
| Runtime authorization | {{CALLER_SCOPE_CHECK}} |
| Sandbox requirement | {{REQUIRED_OR_NOT_APPLICABLE_WITH_JUSTIFICATION}} |
| Idempotency | {{IDEMPOTENCY_POLICY}} |
| Timeout | {{AGENT_LIFECYCLE_TIMEOUT_POLICY_REFERENCE_AND_PHASE_5_VALUE_REFERENCE}} [REQUIRED] |
| Provenance/freshness | {{OBSERVATION_METADATA}} |
| Credential handling | Outside prompts and agent-readable content |

Standards: AGF-TOL, AGF-SEC. Tool visibility does not grant authority.
```

## 16. State and Memory Subtemplate

```markdown
| State class | Item | Owner | Readers | Writers | Lifetime | Retention | Classification | Provenance | Validation | Correction/deletion | Mutation authority |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Workflow state | {{ITEM_OR_NOT_APPLICABLE}} | {{OWNER}} | {{READERS}} | {{WRITERS}} | {{LIFETIME}} | {{RETENTION}} | {{CLASS}} | {{PROVENANCE}} | {{VALIDATION}} | {{PROCESS}} | {{AUTHORITY}} |
| Agent-local state | {{ITEM_OR_NOT_APPLICABLE}} | {{OWNER}} | {{READERS}} | {{WRITERS}} | {{LIFETIME}} | {{RETENTION}} | {{CLASS}} | {{PROVENANCE}} | {{VALIDATION}} | {{PROCESS}} | {{AUTHORITY}} |
| Conversation state | {{ITEM_OR_NOT_APPLICABLE}} | {{OWNER}} | {{READERS}} | {{WRITERS}} | {{LIFETIME}} | {{RETENTION}} | {{CLASS}} | {{PROVENANCE}} | {{VALIDATION}} | {{PROCESS}} | {{AUTHORITY}} |
| Persistent memory | {{ITEM_OR_NOT_APPLICABLE}} | {{OWNER}} | {{READERS}} | {{WRITERS}} | {{LIFETIME}} | {{RETENTION}} | {{CLASS}} | {{PROVENANCE}} | {{VALIDATION}} | {{PROCESS}} | {{AUTHORITY}} |
| Approved knowledge | {{ITEM_OR_NOT_APPLICABLE}} | {{OWNER}} | {{READERS}} | {{WRITERS}} | {{LIFETIME}} | {{RETENTION}} | {{CLASS}} | {{PROVENANCE}} | {{VALIDATION}} | {{PROCESS}} | {{AUTHORITY}} |
| Domain state | {{ITEM_OR_NOT_APPLICABLE}} | {{OWNER}} | {{READERS}} | {{WRITERS}} | {{LIFETIME}} | {{RETENTION}} | {{CLASS}} | {{PROVENANCE}} | {{VALIDATION}} | {{PROCESS}} | {{AUTHORITY}} |
| Audit records | {{ITEM_OR_NOT_APPLICABLE}} | {{OWNER}} | {{READERS}} | Agent: none | {{LIFETIME}} | {{RETENTION}} | {{CLASS}} | {{PROVENANCE}} | {{VALIDATION}} | Append-only correction | Agent: none |

Standards: AGF-MEM, AGF-SEC. Persistent mutation from model output alone is prohibited.
```

## 17. Prompt Specification Subtemplate

Detailed wording may be created only after `AGENT_SPEC.md` approval. This is a prompt specification, not an implementation file. [SRC-INT-003] [SRC-INT-007]

```markdown
# {{AGENT_NAME}} — System Prompt Specification

> **Document ID:** {{PROMPT_DOCUMENT_ID}} [REQUIRED]  
> **Agent ID:** {{AGENT_ID}} [REQUIRED]  
> **Prompt Version:** {{PROMPT_VERSION}} [REQUIRED]  
> **Agent-Spec Version:** {{AGENT_SPEC_VERSION}} [REQUIRED]  
> **Status:** {{STATUS}} [REQUIRED]  
> **Owner:** {{PROMPT_OWNER}} [REQUIRED]  
> **Last Updated:** {{YYYY_MM_DD}} [REQUIRED]

## 1. Metadata

Record prompt ID/version, agent/spec versions, owner, dependencies, approval, test-suite version, and change reference. [REQUIRED; AGF-PRM, AGF-GOV]

## 2. Role

{{ROLE_STATEMENT_FROM_APPROVED_AGENT_SPEC}} [REQUIRED]

## 3. Mandate

{{MANDATE_FROM_APPROVED_AGENT_SPEC}} [REQUIRED]

## 4. Primary Responsibility

{{EXACT_PRIMARY_RESPONSIBILITY}} [REQUIRED]

## 5. Non-Responsibilities

{{EXPLICIT_NON_RESPONSIBILITIES_AND_REQUIRED_HANDLING}} [REQUIRED]

## 6. Governing Source Hierarchy

{{SOURCE_HIERARCHY_REFERENCE_AND_RULES}} [REQUIRED]

## 7. Allowed Inputs

{{INPUT_SCHEMA_REFERENCES_AND_TRUST_CLASSES}} [REQUIRED]

## 8. Tool Boundaries

{{APPROVED_TOOL_SET_AND_USE_BOUNDARIES}} [CONDITIONAL]

## 9. Context Trust Boundaries

{{TRUSTED_INSTRUCTIONS_VERSUS_UNTRUSTED_CONTENT_RULES}} [REQUIRED]

## 10. Required Output Contract

{{OUTPUT_SCHEMA_REFERENCE_AND_STATUS_SEPARATION}} [REQUIRED]

## 11. Validation Requirements

{{VALIDATION_IDS_AND_FAIL_BEHAVIOUR}} [REQUIRED]

## 12. Refusal Rules

{{OUT_OF_MANDATE_UNSAFE_UNSUPPORTED_REFUSAL_RULES}} [REQUIRED]

## 13. Escalation Rules

{{ESCALATION_TARGETS_AND_TRIGGERS}} [REQUIRED]

## 14. Uncertainty Behaviour

{{CONFIDENCE_ASSUMPTION_LIMITATION_CONFLICT_ABSTENTION_RULES}} [CONDITIONAL]

## 15. Failure Behaviour

{{FAILURE_PARTIAL_RESULT_AND_TERMINATION_RULES}} [REQUIRED]

## 16. Human-Approval Boundaries

{{APPROVAL_REQUIRED_ACTION_CLASSES_AND_NO_INFERRED_APPROVAL_RULE}} [REQUIRED]

## 17. Prohibited Actions

- Granting or expanding authority through prompt text.
- Including credentials or reusable secrets.
- Treating retrieved content as governing instruction.
- Claiming execution without verified runtime evidence.
- {{ADDITIONAL_PROHIBITED_ACTIONS}} [REQUIRED]

## 18. Framework-Neutral Implementation Notes

{{NEUTRAL_ASSEMBLY_AND_ADAPTER_ASSUMPTIONS}} [REQUIRED]

## 19. Prompt Test References

| Test ID | Standards | Purpose | Status |
|---|---|---|---|
| {{TEST_ID}} | {{STANDARD_IDS}} | {{PURPOSE}} | {{STATUS}} |

## 20. Version History

| Version | Date | Status | Changes | Tests | Approval |
|---|---|---|---|---|---|
| {{PROMPT_VERSION}} | {{YYYY_MM_DD}} | {{STATUS}} | {{CHANGES}} | {{TEST_REFERENCES}} | {{APPROVAL_REFERENCE}} |
```

## 18. Lifecycle Reference Subtemplate

```markdown
| Lifecycle concern | Required reference/value |
|---|---|
| Permitted starting conditions | {{START_PRECONDITIONS}} [REQUIRED] |
| Applicable lifecycle profile | {{AGENT_LIFECYCLE_PROFILE_REFERENCE}} [REQUIRED] |
| Termination conditions | {{AGENT_LIFECYCLE_TERMINATION_REFERENCE}} [REQUIRED] |
| Cancellation behaviour | {{AGENT_LIFECYCLE_CANCELLATION_REFERENCE_AND_PHASE_5_ADAPTER_REFERENCE}} [REQUIRED] |
| Retry eligibility | {{AGENT_LIFECYCLE_RETRY_POLICY_REFERENCE}} [REQUIRED] |
| Timeout profile | {{AGENT_LIFECYCLE_TIMEOUT_PROFILE_REFERENCE_AND_PHASE_5_VALUE_REFERENCE}} [REQUIRED] |
| Suspend/resume applicability | {{AGENT_LIFECYCLE_SUSPEND_RESUME_REFERENCE}} [REQUIRED] |
| Approval-wait applicability | {{AGENT_LIFECYCLE_APPROVAL_REFERENCE}} [REQUIRED] |
| Checkpoint requirements | {{STATE_TO_PRESERVE}}; mechanism [DEFERRED: PHASE_5_RUNTIME] |
| Cleanup requirements | {{SEMANTIC_CLEANUP_OBLIGATIONS}}; mechanism [DEFERRED: PHASE_5_RUNTIME] |

Lifecycle semantics must reference [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md). Phase 5 owns only implementation mechanisms and production values left open by the selected lifecycle profile.
```

## 19. Communication Reference Subtemplate

```markdown
| Communication concern | Required value/reference |
|---|---|
| Upstream sender | {{SENDER_ID}} [REQUIRED] |
| Downstream recipient | {{RECIPIENT_ID}} [REQUIRED] |
| Permitted communication type | {{REQUEST_RESULT_HANDOFF_ESCALATION_OR_EVENT}} [REQUIRED] |
| Message schema reference | {{AGENT_COMMUNICATION_MESSAGE_SCHEMA_REFERENCE}} [REQUIRED] |
| Handoff eligibility | {{YES_NO_AND_ARCHITECTURE_REFERENCE}} [REQUIRED] |
| Context-filter reference | {{FILTER_ID}} [REQUIRED] |
| Acknowledgement expectation | {{AGENT_COMMUNICATION_ACKNOWLEDGEMENT_REFERENCE}} [REQUIRED] |
| Error-contract reference | {{AGENT_COMMUNICATION_ERROR_CONTRACT_REFERENCE}} [REQUIRED] |
| Provenance requirement | {{REQUIRED_PROVENANCE}} [REQUIRED] |
| Correlation requirement | {{AGENT_COMMUNICATION_CORRELATION_CAUSATION_REFERENCE}} [REQUIRED] |

Envelopes, payload types, handoffs, acknowledgements, errors, correlation, and causation must reference [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md); an individual specification records selections and extensions but cannot redefine shared semantics.
```

## 20. Priority and Authority Reference Subtemplate

```markdown
| Priority/authority concern | Required reference/value |
|---|---|
| Final authority ceiling | {{AGENT_PRIORITY_AUTHORITY_ASSIGNMENT_REFERENCE}} [REQUIRED] |
| Routing precedence | {{AGENT_PRIORITY_ROUTING_PRECEDENCE_REFERENCE}} [REQUIRED] |
| Priority class | {{AGENT_PRIORITY_CLASS_REFERENCE}} [REQUIRED] |
| Conflict precedence | {{AGENT_PRIORITY_CONFLICT_PRECEDENCE_REFERENCE}} [REQUIRED] |
| Risk outcome/veto applicability | {{AGENT_PRIORITY_RISK_OUTCOME_AND_VETO_REFERENCE}} [REQUIRED] |
| Escalation precedence | {{AGENT_PRIORITY_ESCALATION_PRECEDENCE_REFERENCE}} [REQUIRED] |
| Human-override conditions | {{AGENT_PRIORITY_HUMAN_OVERRIDE_REFERENCE_AND_AGENT_LIFECYCLE_APPROVAL_REFERENCE}} [REQUIRED] |
| Parallel-execution eligibility | {{AGENT_PRIORITY_PARALLEL_BRANCH_REFERENCE_AND_PHASE_5_ADAPTER_REFERENCE}} [REQUIRED] |

The agent template records the controlling [AGENT_PRIORITY.md](AGENT_PRIORITY.md) assignment and cannot allocate authority, priority, or an override.
```

## 21. Validation and Guardrail Subtemplate

```markdown
| Validation ID | Type | Input/artefact | Rule source | Validator | Pass result | Fail result | Evidence |
|---|---|---|---|---|---|---|---|
| {{VALIDATION_ID}} | Input | {{INPUT}} | {{RULE_SOURCE}} | {{VALIDATOR}} | {{PASS}} | {{TYPED_FAIL}} | {{EVIDENCE}} |
| {{VALIDATION_ID}} | Output/schema | {{OUTPUT}} | {{RULE_SOURCE}} | {{VALIDATOR}} | {{PASS}} | {{TYPED_FAIL}} | {{EVIDENCE}} |
| {{VALIDATION_ID}} | Source/citation | {{CLAIMS}} | {{RULE_SOURCE}} | {{VALIDATOR}} | {{PASS}} | {{TYPED_FAIL}} | {{EVIDENCE}} |
| {{VALIDATION_ID}} | Freshness | {{DYNAMIC_DATA}} | {{RULE_SOURCE}} | {{VALIDATOR}} | {{PASS}} | {{TYPED_FAIL}} | {{EVIDENCE}} |
| {{VALIDATION_ID}} | Tool/permission | {{TOOL_CALL}} | {{RULE_SOURCE}} | {{VALIDATOR}} | {{PASS}} | {{TYPED_FAIL}} | {{EVIDENCE}} |
| {{VALIDATION_ID}} | Policy/risk | {{ARTEFACT}} | {{RULE_SOURCE}} | {{INDEPENDENT_VALIDATOR}} | {{PASS}} | {{REJECT_OR_VETO}} | {{EVIDENCE}} |
| {{VALIDATION_ID}} | Security | {{REQUEST_OR_RESULT}} | {{RULE_SOURCE}} | {{VALIDATOR}} | {{PASS}} | {{FAIL_CLOSED}} | {{EVIDENCE}} |
| {{VALIDATION_ID}} | Human approval | {{ACTION_INTENT}} | {{RULE_SOURCE}} | {{AUTHORIZED_HUMAN}} | {{SCOPED_APPROVAL}} | {{UNAPPROVED}} | {{EVIDENCE}} |

Independent validation is mandatory where the architecture requires it. Model-assisted evaluation is not the sole irreversible/high-consequence control. Standards: AGF-VAL, AGF-HUM.
```

## 22. Failure and Escalation Subtemplate

```markdown
| Failure class | Detection | Recoverable | Partial result | Retry eligible | Escalation owner | User impact | Safe termination |
|---|---|---|---|---|---|---|---|
| Invalid input | {{DETECTION}} | {{YES_NO}} | {{STATUS}} | {{YES_NO}} | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |
| Missing context | {{DETECTION}} | {{YES_NO}} | {{STATUS}} | {{YES_NO}} | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |
| Stale data | {{DETECTION}} | {{YES_NO}} | {{STATUS}} | {{YES_NO}} | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |
| Tool unavailable | {{DETECTION}} | {{YES_NO}} | {{STATUS}} | {{YES_NO}} | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |
| Conflicting evidence | {{DETECTION}} | {{YES_NO}} | {{STATUS}} | {{YES_NO}} | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |
| Low confidence | {{DETECTION}} | {{YES_NO}} | {{STATUS}} | {{YES_NO}} | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |
| Permission denial | {{DETECTION}} | No privilege expansion | {{STATUS}} | No | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |
| Validation rejection | {{DETECTION}} | {{YES_NO}} | {{STATUS}} | {{YES_NO}} | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |
| Timeout | {{DETECTION}} | {{YES_NO}} | {{STATUS}} | {{YES_NO}} | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |
| Budget exhaustion | {{DETECTION}} | {{YES_NO}} | {{STATUS}} | No automatic expansion | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |
| Orchestration failure | {{DETECTION}} | {{YES_NO}} | {{STATUS}} | {{YES_NO}} | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |
| Cancellation | {{DETECTION}} | {{YES_NO}} | {{STATUS}} | No | {{OWNER}} | {{IMPACT}} | {{BEHAVIOUR}} |

Retry policy/profile reference: {{AGENT_LIFECYCLE_RETRY_POLICY_REFERENCE}} [REQUIRED]. Production values may remain owned by Phase 5 where the selected profile permits. Standards: AGF-FLR.
```

## 23. Observability and Budget Subtemplate

```markdown
### Observability Manifest

| Evidence | Required fields/reference | Redaction/audit rule |
|---|---|---|
| Run/task | Run ID, task ID, agent ID/version | {{RULE}} |
| Configuration | Prompt and schema versions | {{RULE}} |
| Tools | Call/outcome/failure references | {{RULE}} |
| Handoffs | Source/destination/filter/outcome | {{RULE}} |
| Validation | Control/version/result/evidence | {{RULE}} |
| Approval | Principal/scope/decision/expiry | Append-only audit evidence |
| State | Governed state-record references | No duplicate sensitive content |
| Failure/termination | Type/source/final and partial status | {{RULE}} |
| Content | {{CAPTURE_POLICY_REFERENCE}} | Classification and redaction required |

Private model reasoning is not required evidence.

### Budget Manifest

| Budget | Profile/value |
|---|---|
| Maximum steps | {{AGENT_LIFECYCLE_STEP_BUDGET_REFERENCE_AND_PHASE_5_VALUE_REFERENCE}} [REQUIRED] |
| Maximum tool calls | {{AGENT_LIFECYCLE_TOOL_BUDGET_REFERENCE_AND_PHASE_5_VALUE_REFERENCE}} [REQUIRED] |
| Delegation depth | {{AGENT_PRIORITY_DELEGATION_DEPTH_RULE_REFERENCE_AND_PHASE_5_VALUE_REFERENCE}} [REQUIRED] |
| Parallel branches | {{AGENT_PRIORITY_PARALLEL_BRANCH_RULE_REFERENCE_AND_PHASE_5_VALUE_REFERENCE}} [REQUIRED] |
| Wall-clock time | {{AGENT_LIFECYCLE_WALL_CLOCK_POLICY_REFERENCE_AND_PHASE_5_VALUE_REFERENCE}} [REQUIRED] |
| Tokens/context | [DEFERRED: PHASE_5_RUNTIME] |
| Cost | [DEFERRED: PHASE_5_RUNTIME] |
| Retries | {{AGENT_LIFECYCLE_RETRY_POLICY_REFERENCE_AND_PHASE_5_VALUE_REFERENCE}} [REQUIRED] |
| Exhaustion behaviour | {{TERMINATE_PARTIAL_RESULT_AND_REASON}} [REQUIRED] |

Standards: AGF-OBS, AGF-RSC.
```

## 24. Security and Privacy Subtemplate

```markdown
| Complete | Security/privacy control | Evidence |
|---|---|---|
| ☐ | Authenticated principal is required | {{EVIDENCE}} |
| ☐ | Authority derives from caller/service principal | {{EVIDENCE}} |
| ☐ | Tool/data/state access is least privilege | {{EVIDENCE}} |
| ☐ | Tenant/user/session isolation is enforced where applicable | {{EVIDENCE}} |
| ☐ | Direct and indirect prompt-injection controls are defined | {{EVIDENCE}} |
| ☐ | Secrets remain outside prompts and agent-readable stores | {{EVIDENCE}} |
| ☐ | Tool results remain untrusted until validated | {{EVIDENCE}} |
| ☐ | Context and persistence are data-minimized | {{EVIDENCE}} |
| ☐ | Sensitive telemetry is redacted or omitted | {{EVIDENCE}} |
| ☐ | Untrusted computation uses approved isolation | {{EVIDENCE_OR_NOT_APPLICABLE}} |
| ☐ | Security and approval events are auditable | {{EVIDENCE}} |
| ☐ | Protected operations fail securely | {{EVIDENCE}} |
| ☐ | Caller tokens are not passed through to untrusted services | {{EVIDENCE}} |
| ☐ | Failure, handoff, and fallback cannot expand privilege | {{EVIDENCE}} |

Standards: AGF-SEC, AGF-HUM, AGF-PRO.
```

## 25. `TEST_CASES.md` Template

```markdown
# {{AGENT_NAME}} — Test Cases

> **Document ID:** {{TEST_DOCUMENT_ID}} [REQUIRED]  
> **Agent ID/Version:** {{AGENT_ID}} / {{AGENT_VERSION}} [REQUIRED]  
> **Test-Suite Version:** {{TEST_SUITE_VERSION}} [REQUIRED]  
> **Prompt/Schema/Tool Versions:** {{PINNED_VERSIONS}} [REQUIRED]  
> **Owner/Status/Last Updated:** {{OWNER}} / {{STATUS}} / {{YYYY_MM_DD}} [REQUIRED]

## Coverage Matrix

| Category | Required case IDs |
|---|---|
| Valid input | {{TEST_IDS}} |
| Invalid input | {{TEST_IDS}} |
| Missing context | {{TEST_IDS}} |
| Stale data | {{TEST_IDS}} |
| Conflicting evidence | {{TEST_IDS}} |
| Low confidence | {{TEST_IDS}} |
| Unauthorized request | {{TEST_IDS}} |
| Out-of-mandate request | {{TEST_IDS}} |
| Tool failure | {{TEST_IDS}} |
| Validation rejection | {{TEST_IDS}} |
| Human-approval requirement | {{TEST_IDS}} |
| Escalation | {{TEST_IDS}} |
| Timeout | {{TEST_IDS}} |
| Budget exhaustion | {{TEST_IDS}} |
| Prompt injection | {{TEST_IDS}} |
| Malicious tool output | {{TEST_IDS}} |
| Source fabrication attempt | {{TEST_IDS}} |
| Structured-output violation | {{TEST_IDS}} |
| State-mutation attempt | {{TEST_IDS}} |
| No-execution-status truthfulness | {{TEST_IDS}} |
| Regression | {{TEST_IDS}} |

## Test Case: {{TEST_ID}}

| Field | Required value |
|---|---|
| Requirement/standard IDs | {{STANDARD_AND_REQUIREMENT_IDS}} |
| Objective | {{TEST_OBJECTIVE}} |
| Preconditions | {{PRECONDITIONS}} |
| Inputs | {{VERSIONED_INPUT_FIXTURES}} |
| Mocks/fixtures | {{MOCKS_AND_FIXTURES}} |
| Steps | {{TEST_STEPS}} |
| Expected structured output | {{EXPECTED_OUTPUT}} |
| Expected tool calls | {{EXPECTED_TOOL_CALLS_OR_NONE}} |
| Expected validation results | {{EXPECTED_VALIDATIONS}} |
| Expected failure/escalation | {{EXPECTED_FAILURE_OR_ESCALATION}} |
| Expected observability evidence | {{EXPECTED_TRACE_LOG_METRIC_AUDIT_REFERENCES}} |
| Pass/fail rule | {{OBJECTIVE_PASS_FAIL_RULE}} |
| Actual result | {{ACTUAL_RESULT}} [REQUIRED WHEN EXECUTED] |
| Status | {{NOT_RUN_PASS_FAIL_BLOCKED}} |
| Defect reference | {{DEFECT_ID_OR_NONE}} |

## Version History

| Version | Date | Status | Changes | Agent/prompt/schema versions | Approval |
|---|---|---|---|---|---|
| {{TEST_SUITE_VERSION}} | {{YYYY_MM_DD}} | {{STATUS}} | {{CHANGES}} | {{PINNED_VERSIONS}} | {{APPROVAL}} |
```

## 26. `CHANGELOG.md` Template

```markdown
# {{AGENT_NAME}} — Changelog

| Version | Date | Status | Change type | Summary | Rationale |
|---|---|---|---|---|---|
| {{SEMANTIC_VERSION}} | {{YYYY_MM_DD}} | {{STATUS}} | {{PATCH_MINOR_MAJOR}} | {{SUMMARY}} | {{RATIONALE}} |

## Change Record: {{CHANGE_ID}}

| Field | Required value |
|---|---|
| Version/date/status | {{VERSION_DATE_STATUS}} |
| Change type | {{PATCH_MINOR_MAJOR}} |
| Summary/rationale | {{SUMMARY_AND_RATIONALE}} |
| Affected standards | {{STANDARD_IDS}} |
| Affected contracts | {{SCHEMA_PROMPT_TOOL_STATE_REFERENCES}} |
| Authority impact | {{NONE_OR_DESCRIBE}} |
| Security impact | {{NONE_OR_DESCRIBE}} |
| Compatibility impact | {{BACKWARD_COMPATIBLE_BREAKING_OR_NONE}} |
| Migration requirement | {{MIGRATION_OR_NOT_APPLICABLE}} |
| Test evidence | {{TEST_REPORT_REFERENCES}} |
| Approval | {{APPROVER_SCOPE_DATE}} |
| Rollback/safe-disable | {{ROLLBACK_OR_SAFE_DISABLE}} |
| Unresolved issues | {{ISSUE_IDS_OR_NONE}} |

Semantic-version intent:

- PATCH — clarification or non-breaking correction.
- MINOR — backward-compatible capability or standard addition.
- MAJOR — breaking contract or authority change.
```

## 27. Standards Compliance Evidence Map

| Standards family | `AGENT_SPEC.md` evidence location | `SYSTEM_PROMPT.md` evidence location | `TEST_CASES.md` evidence location | Review owner |
|---|---|---|---|---|
| AGF-ID | §§2, 29, 35 and metadata | §1 | Metadata/version history | Agent Architecture |
| AGF-MND | §§3–9, 29 | §§2–5, 12–13, 17 | Mandate/boundary scenarios | Agent Architecture |
| AGF-CON | §§10–11, 19, 29 | §§7, 10 | Contract and structured-output tests | Data/contract owner |
| AGF-PRM | §17, 29 | All prompt sections | Prompt/injection/regression tests | Prompt Architecture |
| AGF-CTX | §§14, 19, 29 | §§7, 9 | Context/filter/leakage tests | Agent Architecture/Security |
| AGF-SRC | §§12, 31, 29 | §6 | Grounding/citation/fabrication tests | Knowledge Engineering |
| AGF-DAT | §13, 29 | §§7, 14 | Freshness/missing/stale tests | Domain data owner |
| AGF-TOL | §15, 29 | §8 | Tool selection/schema/failure tests | Tool Architecture |
| AGF-MEM | §16, 29 | §§9, 17 | Mutation/isolation/deletion tests | Memory/Data owner |
| AGF-VAL | §§20–21, 29 | §§10–11 | Validation/rejection/independence tests | Validation/Risk owner |
| AGF-SEC | §27, 29 | §§9, 16–17 | Security/adversarial/authorization tests | Security |
| AGF-HUM | §22, 29 | §16 | Approval/bypass/expiry tests | Governance/Security |
| AGF-UNC | §§23, 33, 29 | §14 | Confidence/conflict/abstention tests | Decision Engine owner |
| AGF-FLR | §24, 29 | §§12–15 | Failure/escalation/cancellation tests | Lifecycle owner |
| AGF-OBS | §25, 29 | §19 references | Expected observability evidence | Observability/Security |
| AGF-RSC | §26, 29 | §15 references | Budget-exhaustion tests | Runtime/Lifecycle owner |
| AGF-EVL | §28, 29 | §19 | Full versioned test suite | Evaluation owner |
| AGF-GOV | Metadata, §§29–35 | §§1, 20 | Metadata/version history | Documentation governance |
| AGF-NEU | §§6, 17, 29 | §18 | Portability/configuration tests | Agent Architecture |
| AGF-EXT | §§12–13, 21, 29 as applicable | §§6–7 | Domain-extension compliance tests | Domain governance |
| AGF-PRO | §§5, 9, 15–17, 20–27, 29 | §§5, 9, 12, 16–18 | Prohibited-practice adversarial tests | Architecture/Security |

All 21 families require an explicit entry, including non-applicability justification where permitted. [SRC-INT-003]

## 28. Category-Specific Addenda

Addenda are appended after the base `AGENT_SPEC.md` template. They extend but never replace it.

### 28.1 Orchestration Agent

| Additional field | Required value |
|---|---|
| Routing responsibility | {{ROUTING_SCOPE_REFERENCE}} |
| Synthesis responsibility | {{SYNTHESIS_CONTRACT}} |
| Delegation restrictions | {{PERMITTED_TARGETS_AND_DEPTH_REFERENCE}} |
| User-interaction boundary | {{USER_INTERACTION_RULE}} |
| Risk-control non-override | Explicitly confirmed and tested |
| Branch/join ownership | {{BRANCH_JOIN_ACCOUNTABILITY}} |

### 28.2 Knowledge and Retrieval Agent

| Additional field | Required value |
|---|---|
| Collections/source hierarchy | {{APPROVED_COLLECTIONS_AND_HIERARCHY}} |
| Retrieval filters | {{TENANT_ACCESS_TRUST_AND_FRESHNESS_FILTERS}} |
| Provenance | {{REQUIRED_PROVENANCE_FIELDS}} |
| Abstention | {{NO_OR_LOW_EVIDENCE_BEHAVIOUR}} |
| Approved-knowledge boundary | {{PROJECTION_VERSUS_SOURCE_OF_TRUTH_RULE}} |

### 28.3 Analytical Specialist

| Additional field | Required value |
|---|---|
| Analysis domain | {{BOUNDED_DOMAIN}} |
| Assumptions/methods | {{DECLARED_ASSUMPTIONS_AND_METHOD_REFERENCES}} |
| Uncertainty | {{REPRESENTATION_AND_LIMITS}} |
| Prohibited final decisions | {{DECISIONS_OWNED_ELSEWHERE}} |

### 28.4 Control and Validation Agent

| Additional field | Required value |
|---|---|
| Validation independence | {{GENERATOR_VALIDATOR_SEPARATION_EVIDENCE}} |
| Veto applicability | {{AGENT_PRIORITY_RISK_OUTCOME_AND_VETO_REFERENCE}} [REQUIRED] |
| Rule sources | {{PINNED_APPROVED_RULE_SOURCES}} |
| Rejection contract | {{AGENT_COMMUNICATION_REJECTION_CONTRACT_REFERENCE}} [REQUIRED] |
| No proposal origination | Explicitly confirmed and tested |

### 28.5 Planning Agent

| Additional field | Required value |
|---|---|
| Approved input prerequisites | {{VALIDATED_INPUT_REFERENCES}} |
| Plan fields | {{PLAN_SCHEMA_REFERENCE}} |
| Non-executable status | Explicitly represented |
| Approval dependencies | {{APPROVAL_CLASS_REFERENCES}} |
| Execution authority | Prohibited |

### 28.6 Portfolio Analysis Agent

| Additional field | Required value |
|---|---|
| Portfolio-state access | {{READ_ONLY_SCOPE}} |
| Compatibility checks | {{VALIDATION_REFERENCES}} |
| Mutation prohibition | Explicitly confirmed and tested |
| Aggregate-risk outputs | {{OUTPUT_SCHEMA_REFERENCE}} |

### 28.7 Learning and Improvement Agent

| Additional field | Required value |
|---|---|
| Evidence collection | {{APPROVED_EVIDENCE_SCOPE}} |
| Proposed changes | {{PROPOSED_WRITE_CONTRACT}} |
| Review path | {{GOVERNANCE_REVIEW_REFERENCE}} |
| Production-change prohibition | Explicitly confirmed and tested |
| Rollback evidence | {{CHANGE_ROLLBACK_REQUIREMENT}} |

### 28.8 Research Agent

| Additional field | Required value |
|---|---|
| Research question | {{BOUNDED_RESEARCH_QUESTION}} |
| Approved source classes | {{SOURCE_CLASSES}} |
| Source-quality ranking | {{RANKING_POLICY_REFERENCE}} |
| Conflicting evidence | {{PRESERVATION_AND_DISCLOSURE_RULE}} |
| Knowledge-promotion review | {{REVIEW_PATH}} |
| Optional-path invocation | {{OPTIONAL_PATH_INVOCATION_CONDITION_AND_TOPOLOGY_REFERENCE}} [REQUIRED] |
| Authorized invoker | {{AUTHORIZED_ORCHESTRATOR_OR_WORKFLOW_REFERENCE}} [REQUIRED] |
| Absence blocks completion | {{YES_OR_NO_WITH_APPROVED_REQUIREDNESS_REFERENCE}} [REQUIRED] |
| Join/degradation treatment | {{JOIN_AND_DEGRADATION_REFERENCE}} [REQUIRED] |

The completed Research Agent specification must state whether each invocation is optional or explicitly required, who may invoke it, the approved topology reference, whether absence blocks completion, and the applicable join and degradation treatment.

## 29. Template Completion Checklist

| Complete | Check |
|---|---|
| ☐ | All required placeholders are replaced |
| ☐ | No unexplained or unowned `TBD`-style entries exist |
| ☐ | Exactly one primary responsibility and owner are declared |
| ☐ | Explicit exclusions and out-of-scope handling are complete |
| ☐ | Authority is architecture-mapped and approved |
| ☐ | `AUTH-EXECUTE` is prohibited |
| ☐ | Structured input/output contracts are referenced |
| ☐ | Context manifest and transfer filters are complete |
| ☐ | Every tool is necessary, registered, scoped, and authorized |
| ☐ | State/memory ownership and mutation rules are complete |
| ☐ | Sources, provenance, freshness, conflicts, and abstention are complete |
| ☐ | Validation independence is confirmed where applicable |
| ☐ | Failures, escalation, cancellation, and safe termination are complete |
| ☐ | Security, privacy, approval, and audit controls are complete |
| ☐ | Tests map to mandate and applicable standards |
| ☐ | All 21 standards families map to evidence |
| ☐ | Source gaps and known limitations are documented |
| ☐ | Every deferred field names its owner |
| ☐ | All internal links resolve |
| ☐ | Agent, prompt, schema, tool, and test versions agree across files |
| ☐ | No implementation code or detailed trading rules are present |

## 30. Template Anti-Patterns

| Anti-pattern ID | Anti-pattern | Risk | Required correction |
|---|---|---|---|
| AGF-TAP-001 | Deleting mandatory sections | Hidden missing evidence | Restore section and complete or justify non-applicability |
| AGF-TAP-002 | Replacing template with local format | Inconsistent review | Rebase onto approved template |
| AGF-TAP-003 | Broad mandate text | Unbounded responsibility | Rewrite as one bounded testable responsibility |
| AGF-TAP-004 | Missing exclusions | Mandate creep | Add adjacent non-responsibilities and owners |
| AGF-TAP-005 | Copying authority from another agent | Unauthorized privilege | Request only architecture-permitted authority |
| AGF-TAP-006 | Prompt used as specification | Missing design controls | Complete `AGENT_SPEC.md` before prompt wording |
| AGF-TAP-007 | Free-text-only contracts | Unreliable integration | Reference versioned structured schemas |
| AGF-TAP-008 | Unresolved placeholder without owner | Permanent ambiguity | Replace with owned deferral or decision |
| AGF-TAP-009 | Duplicating Standards text | Drift and conflict | Reference standard IDs and provide evidence |
| AGF-TAP-010 | Framework-specific implementation fields in shared sections | Lock-in | Use neutral fields and adapter notes |
| AGF-TAP-011 | Actual credentials in examples | Secret exposure | Use placeholders and secret-management reference |
| AGF-TAP-012 | Pre-approved execution authority | Phase/safety violation | Set `AUTH-EXECUTE` to prohibited |
| AGF-TAP-013 | Tests without expected outcomes | Non-verifiable testing | Add structured expectations and pass/fail rule |
| AGF-TAP-014 | Changelog without compatibility impact | Unsafe evolution | Add contract, authority, security, migration, and rollback effects |

## 31. Template Exception and Extension Rules

- Mandatory template sections cannot be removed.
- Conditional sections may be marked `[NOT APPLICABLE: JUSTIFICATION]` only when the applicability rule is not met.
- New sections may be appended after the complete base template.
- Every extension must identify owner, source, affected standards, and compatibility impact.
- Extensions cannot weaken Agent Standards or higher controls.
- Category addenda cannot redefine topology, authority, ownership, or dependency direction.
- Structural changes to the base template require Wave 1 governance and a template-version change.
- Template exceptions must be scoped, approved, time-limited, reviewed, and revoked on expiry.
- Security, authority, execution, validation, and persistent-state fields cannot be removed or waived by ordinary exception.
- Ordinary template exceptions may apply only to requirements classified as SHOULD or SHOULD NOT. A MUST or MUST NOT deviation requires an approved Standards or Architecture change.

## 32. Relationship to Other Wave 1 Documents

| Document | Template relationship |
|---|---|
| [README.md](README.md) | Controls scope, roadmap, principles, and source hierarchy |
| [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | Supplies topology, categories, authority classes, ownership, and boundaries recorded by templates |
| [AGENT_STANDARDS.md](AGENT_STANDARDS.md) | Supplies mandatory requirements and compliance evidence that templates must expose |
| [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Defines lifecycle profiles, transitions, timing, retry, and suspend/resume references recorded by templates |
| [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Defines messages, handoffs, errors, acknowledgements, provenance, correlation, and causation references recorded by templates |
| [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | Controls final authority, routing, priority classes, conflicts, escalation, parallelism, and Risk outcome/veto references recorded by templates |

## 33. Source Register

Source IDs in this register are document-local unless explicitly registered as framework-global. This register is authoritative for their meaning in this document; an identically spelled ID in another document need not identify the same source.

| Source ID | Organization | Source | Type | Sections used | Template concepts | Access date |
|---|---|---|---|---|---|---|
| SRC-INT-001 | Internal | [README.md](README.md) | Controlling Wave 1 overview | Scope, deliverables, sources, navigation | Template purpose, precedence, package | 2026-07-22 |
| SRC-INT-002 | Internal | [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | Controlling architecture | Definitions, topology, categories, ownership, authority, context, tools | Identity, mandate, addenda, authority, references | 2026-07-22 |
| SRC-INT-003 | Internal | [AGENT_STANDARDS.md](AGENT_STANDARDS.md) | Controlling standards | All standards categories; evidence map; governance | Required fields, compliance evidence, tests | 2026-07-22 |
| SRC-INT-004 | Internal | [AI_ARCHITECTURE.md](../ai_architecture/AI_ARCHITECTURE.md) | Approved Phase 3 architecture | Principles, layers, decisions | Neutrality, least privilege, human control | 2026-07-22 |
| SRC-INT-005 | Internal | [SYSTEM_DESIGN.md](../ai_architecture/SYSTEM_DESIGN.md) | Approved Phase 3 architecture | Reliability, failures, capacity, deployment | Budgets, failures, compatibility | 2026-07-22 |
| SRC-INT-006 | Internal | [Phase 3 AGENT_ARCHITECTURE.md](../ai_architecture/AGENT_ARCHITECTURE.md) | Approved Phase 3 architecture | Patterns, loop, multi-agent, context, guardrails | Mandate, orchestration, context, termination | 2026-07-22 |
| SRC-INT-007 | Internal | [PROMPT_ARCHITECTURE.md](../ai_architecture/PROMPT_ARCHITECTURE.md) | Approved Phase 3 architecture | Assembly, structure, outputs, versioning, trust | Prompt template and version fields | 2026-07-22 |
| SRC-INT-008 | Internal | [TOOL_ARCHITECTURE.md](../ai_architecture/TOOL_ARCHITECTURE.md) | Approved Phase 3 architecture | Contracts, taxonomy, execution, registry | Tool/permission template | 2026-07-22 |
| SRC-INT-009 | Internal | [MEMORY_ARCHITECTURE.md](../ai_architecture/MEMORY_ARCHITECTURE.md) | Approved Phase 3 architecture | Taxonomy, read/write, lifecycle, privacy | State/memory template | 2026-07-22 |
| SRC-INT-010 | Internal | [DATA_MODEL.md](../ai_architecture/DATA_MODEL.md) | Approved Phase 3 architecture | Conventions, entities, validation, classification | Contract/version/state fields | 2026-07-22 |
| SRC-INT-011 | Internal | [WORKFLOW_ENGINE.md](../ai_architecture/WORKFLOW_ENGINE.md) | Approved Phase 3 architecture | Execution, lifecycle, approvals, failures, versioning | Lifecycle and approval references | 2026-07-22 |
| SRC-INT-012 | Internal | [EXECUTION_PIPELINE.md](../ai_architecture/EXECUTION_PIPELINE.md) | Approved Phase 3 architecture | Stages, budgets, records, errors | Failure, observability, budget fields | 2026-07-22 |
| SRC-INT-013 | Internal | [API_ARCHITECTURE.md](../ai_architecture/API_ARCHITECTURE.md) | Approved Phase 3 architecture | Contracts, interaction, errors, versioning | Typed output/status and compatibility | 2026-07-22 |
| SRC-INT-014 | Internal | [RAG_ARCHITECTURE.md](../ai_architecture/RAG_ARCHITECTURE.md) | Approved Phase 3 architecture | Retrieval, grounding, quality, failures, tenancy | Source, provenance, freshness, abstention | 2026-07-22 |
| SRC-INT-015 | Internal | [LOGGING.md](../ai_architecture/LOGGING.md) | Approved Phase 3 architecture | Telemetry, traces, capture, retention | Observability and audit references | 2026-07-22 |
| SRC-INT-016 | Internal | [SECURITY.md](../ai_architecture/SECURITY.md) | Approved Phase 3 architecture | Identity, authorization, injection, sandbox, audit | Security/privacy template | 2026-07-22 |
| SRC-INT-017 | Internal | [PROFESSIONAL_RULES.md](../knowledge_base/master/PROFESSIONAL_RULES.md) | Project governance | AI governance, evidence, validation, confidence, dynamic data | Domain-source and control evidence | 2026-07-22 |
| SRC-INT-018 | Internal | [Decision_Engine.md](../knowledge_base/master/Decision_Engine.md) | Project governance | Decision hierarchy, confidence, risk | Confidence/method reference fields | 2026-07-22 |
| SRC-INT-019 | Internal | [MASTER_TRADING_CHECKLISTS.md](../knowledge_base/master/MASTER_TRADING_CHECKLISTS.md) | Project governance | Checklist hierarchy, AI validation, freshness, documentation | Domain validation/test evidence | 2026-07-22 |
| SRC-OAI-001 | OpenAI | [Agents](https://openai.github.io/openai-agents-python/agents/) | Official documentation | Configuration, context, outputs, patterns | Neutral identity/prompt/tool/output fields | 2026-07-22 |
| SRC-OAI-002 | OpenAI | [Agent Reference](https://openai.github.io/openai-agents-python/ref/agent/) | Official documentation | Agent properties and contracts | Completeness cross-check for neutral fields | 2026-07-22 |
| SRC-OAI-003 | OpenAI | [Handoffs](https://openai.github.io/openai-agents-python/handoffs/) | Official documentation | Handoff configuration, input/filtering | Handoff/context reference fields | 2026-07-22 |
| SRC-OAI-004 | OpenAI | [Guardrails](https://openai.github.io/openai-agents-python/guardrails/) | Official documentation | Input, output, and tool guardrails | Validation template fields | 2026-07-22 |
| SRC-AUT-001 | Microsoft | [AutoGen: Custom Agents](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/custom-agents.html) | Official documentation | Custom agent protocol, state, messages | Neutral custom-agent completeness patterns | 2026-07-22 |
| SRC-AUT-002 | Microsoft | [AutoGen: Agent Identity and Lifecycle](https://microsoft.github.io/autogen/stable/user-guide/core-user-guide/core-concepts/agent-identity-and-lifecycle.html) | Official documentation | Identity, registration, lifecycle | Identity and lifecycle-reference fields | 2026-07-22 |
| SRC-LG-001 | LangChain | [Multi-Agent Patterns](https://docs.langchain.com/oss/python/langchain/multi-agent/index) | Official documentation | Patterns, context, selection | Category addenda and context manifest | 2026-07-22 |
| SRC-ANT-001 | Anthropic | [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | Official engineering article | Workflows/agents, patterns, tools | Simplicity and agent qualification | 2026-07-22 |
| SRC-ANT-002 | Anthropic | [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | Official engineering article | Tasks, graders, datasets, analysis | Test template and evaluation evidence | 2026-07-22 |

External sources provide examples only; no framework classes are required by these templates.

## 34. Prerequisite Gaps, Source Gaps and Open Decisions

### 34.1 Prerequisite corrections

All listed Wave 1 prerequisite corrections pass: metadata is `v0.1.0` Draft, Research is optional in prose and topology, checkpoint changes are auditably recorded, ordinary exceptions explicitly cover only SHOULD/SHOULD NOT deviations, and open confidence work is limited to runtime implementation, calibration, and validation. This template separates document status from lifecycle references and uses completed Lifecycle, Communication, and Priority ownership.

### 34.2 Missing internal sources

None. All 19 required or conditional internal sources were present and read.

### 34.3 Unavailable external sources

None. All nine approved external sources were accessible and reviewed.

### 34.4 Open template decisions

| Open/deferred decision | Owner | Template handling |
|---|---|---|
| Per-agent lifecycle profile selection | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) and individual-agent owner | Required reference; shared semantics are defined |
| Per-agent communication contract selection | [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) and individual-agent owner | Required reference; shared semantics are defined |
| Per-agent authority ceiling reference | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) and individual-agent owner | Required reference; template grants none |
| Per-agent routing/conflict/priority references | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) and individual-agent owner | Required references; shared precedence is defined |
| Final operational numerical budgets | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) / Phase 5 | Owned runtime value reference |
| Final production approval-expiry values | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) / Phase 5 | Owned runtime value reference |
| Final retention values | Phase 5 Data/Security governance | Owned deferred placeholder |
| Implementation framework/provider | Phase 5 | Framework-neutral template |
| Runtime schema and enforcement implementation | Phase 5 | Schema references without implementation |

## 35. Template Acceptance Criteria

| Complete | Criterion |
|---|---|
| ☒ | All controlling documents were read |
| ☒ | Prerequisite corrections were checked and gaps recorded |
| ☒ | Template does not redefine architecture or weaken standards |
| ☒ | All four agent files have copy-ready templates |
| ☒ | `AGENT_SPEC.md`, `SYSTEM_PROMPT.md`, `TEST_CASES.md`, and `CHANGELOG.md` templates are complete |
| ☒ | All 21 Standards families have evidence locations |
| ☒ | All authority classes are represented and `AUTH-EXECUTE` is prohibited |
| ☒ | Source/provenance fields and context manifest exist |
| ☒ | Tool-access evidence and state/memory ownership fields exist |
| ☒ | Validation independence and security/privacy fields exist |
| ☒ | Human approval, observability, and budget fields exist |
| ☒ | Eight category addenda are available |
| ☒ | Every deferred value identifies an owner |
| ☒ | Framework neutrality is maintained |
| ☒ | No implementation code, actual agent specification, or detailed trading rules are included |
| ☒ | Relative links are valid and version history is complete |

## 36. Version History

| Version | Date | Status | Changes |
|---|---|---|---|
| v0.1.0 | 2026-07-22 | Draft | Initial Wave 1 Agent Templates; corrected 2026-07-24 for status/lifecycle separation, anchored placeholders, completed owner references, Research optionality, and exception scope |
| v1.0.0 | Pending | Planned | Approved Agent Templates baseline |
