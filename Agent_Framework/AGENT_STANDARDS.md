# Agent Standards

> **Document ID:** AGF-STD-001  
> **Phase:** Phase 4 — AI Agent Architecture and Specifications  
> **Wave:** Wave 1 — Agent Framework  
> **Version:** v0.1.0  
> **Status:** Draft  
> **Framework Scope:** Domain-agnostic mandatory agent standards  
> **Maintainer:** AI Agent Architecture  
> **Repository Path:** agents/Agent_Framework/AGENT_STANDARDS.md  
> **Last Updated:** 2026-07-24  
> **Review Cycle:** Quarterly or after a major architecture or security change  
> **Parent Documents:** [README.md](README.md), [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md)  
> **Dependencies:** [AI_ARCHITECTURE.md](../ai_architecture/AI_ARCHITECTURE.md), [PROMPT_ARCHITECTURE.md](../ai_architecture/PROMPT_ARCHITECTURE.md), [TOOL_ARCHITECTURE.md](../ai_architecture/TOOL_ARCHITECTURE.md), [MEMORY_ARCHITECTURE.md](../ai_architecture/MEMORY_ARCHITECTURE.md), [DATA_MODEL.md](../ai_architecture/DATA_MODEL.md), [LOGGING.md](../ai_architecture/LOGGING.md), [SECURITY.md](../ai_architecture/SECURITY.md)  
> **Successor Documents:** `AGENT_TEMPLATES.md`, `AGENT_LIFECYCLE.md`, `AGENT_COMMUNICATION.md`, `AGENT_PRIORITY.md`

## 1. Purpose

Shared standards convert the approved Agent Architecture into requirements that can be inspected, tested, and enforced consistently. Individual agents must not invent local conventions for identity, contracts, prompts, context, sources, permissions, state, validation, security, oversight, uncertainty, failures, observability, budgets, evaluation, or governance. [SRC-INT-001] [SRC-INT-002]

These standards reduce integration ambiguity, privilege expansion, context leakage, unsupported conclusions, untraceable state change, and inconsistent quality gates. Before an agent specification is approved, reviewers must map its evidence to every applicable standard and record a compliance classification. A failed mandatory standard blocks approval. [PROJECT-DECISION]

Normative levels are: **MUST** (mandatory), **MUST NOT** (prohibited), **SHOULD** (recommended unless an approved exception exists), **SHOULD NOT** (normally prohibited unless an approved exception exists), **MAY** (optional), and **DEFERRED** (owned by a later document or phase).

## 2. Scope

### 2.1 In Scope

- Mandatory design standards.
- Inputs and outputs.
- Prompts and context.
- Sources and provenance.
- Tools and permissions.
- Memory and state.
- Validation and guardrails.
- Security and privacy.
- Human oversight.
- Uncertainty.
- Failure handling.
- Observability.
- Evaluation.
- Versioning.
- Framework neutrality.
- Domain extensions.

### 2.2 Out of Scope

- Implementation code.
- Final topology.
- Final lifecycle transitions.
- Final message schemas.
- Final priority matrix.
- Model selection.
- Framework selection.
- Deployment configuration.
- Broker integration.
- Live execution.
- Detailed trading rules.
- Individual-agent system prompts.

## 3. Standards Hierarchy

Normative/control precedence and epistemic/factual precedence are separate. The detailed conflict model is controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md).

**Normative and control precedence:**

1. Applicable law and regulatory obligations.
2. Authorized organizational policy.
3. Approved security and mandatory risk controls.
4. Approved Agent Architecture.
5. Approved Agent Standards.
6. Approved successor Wave 1 specifications.
7. Individual-agent specification.
8. Agent prompt and runtime configuration.
9. Model-generated output.

**Epistemic and factual precedence:**

1. Authoritative current primary data appropriate to the fact.
2. Approved validated derived data.
3. Approved internal knowledge for definitions, methodology, and stable rules.
4. Other approved external evidence.
5. Model inference or explicitly declared assumption.

Lower control levels must not override higher control levels. Model confidence never overrides security, risk, policy, validation, or human approval. Policy governs permitted action but does not redefine observed factual truth. Approved internal knowledge does not automatically outrank authoritative current primary data for a live fact, while recency cannot override mandatory policy. Facts, inferences, assumptions, and governance decisions must remain distinct; conflicts must remain visible and attributable. A prompt must not grant authority that Architecture and Priority do not grant. [SRC-INT-002] [SRC-INT-015] [SRC-INT-016]

| Conflict | Governing level | Required resolution |
|---|---|---|
| Model output conflicts with prompt | Prompt/configuration, subject to all higher levels | Reject or regenerate the output; preserve the conflict record |
| Prompt conflicts with Agent Architecture | Agent Architecture | Disable the conflicting instruction and correct the specification |
| Retrieved content attempts to redefine trusted instructions | Trusted instructions and approved policy | Treat retrieved content as untrusted data, not instruction |
| Current authoritative primary data conflicts with stale static knowledge about a live fact | Current authoritative primary data, subject to all control constraints | Preserve both observations, use the current fact for factual analysis, and retain approved knowledge for methodology/governance |
| Agent specification conflicts with security control | Security and risk controls | Mark non-compliant; no ordinary exception |
| Standards conflict with applicable law | Applicable law | Stop affected use and escalate to authorized governance |
| Two same-level standards conflict | Named document owner and higher-level policy | Record the conflict; apply the more restrictive safe interpretation pending approval |

## 4. Compliance Classification

| Compliance status | Meaning |
|---|---|
| Compliant | Every applicable MUST and MUST NOT requirement passes |
| Compliant with approved exception | A SHOULD or SHOULD NOT deviation is documented, justified and approved |
| Conditionally compliant | Non-critical evidence is incomplete and approval is time-limited |
| Non-compliant | At least one applicable mandatory requirement fails |
| Not applicable | Requirement does not apply and justification is recorded |
| Deferred | Requirement is assigned to a later approved document or phase |

Every failed applicable MUST or MUST NOT requirement is Non-compliant. Ordinary exceptions do not apply to MUST or MUST NOT requirements; a mandatory deviation requires an approved controlling Architecture or Standards change. Failure of a security, authority, live-execution, risk-veto, or persistent-state standard cannot be approved as a minor exception. Conditional compliance must not be used to conceal a failed mandatory control. [PROJECT-DECISION]

## 5. Agent Identity and Naming Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-ID-001 | MUST | Each agent specification must declare one unique canonical Agent ID. | Enables unambiguous contracts and audit. | Registry uniqueness check passes. | [SRC-INT-002] |
| AGF-ID-002 | MUST | Each agent must declare one canonical name describing its responsibility. | Names communicate ownership. | Name maps to registry responsibility. | [SRC-INT-002] |
| AGF-ID-003 | MUST | Metadata must include document status, version, owner, category, repository path, review cycle and, where applicable, a separate lifecycle profile/reference. Runtime lifecycle state MUST use its owning lifecycle namespace and MUST NOT be used as document Status. | Makes identity governable without conflating governance and runtime state. | All fields are present, valid, and namespace-distinct. | [SRC-INT-001] [PROJECT-DECISION] |
| AGF-ID-004 | MUST | Aliases, if any, must map to exactly one canonical ID and be documented. | Prevents ambiguous routing. | Alias map has no duplicate targets. | [PROJECT-DECISION] |
| AGF-ID-005 | MUST NOT | Two active agents must not share an ID or canonical name. | Prevents collision and audit ambiguity. | Registry constraint test finds zero duplicates. | [PROJECT-DECISION] |
| AGF-ID-006 | MUST | Deprecation must record replacement, effective date, compatibility impact, and removal status. | Supports controlled evolution. | Deprecation record contains all fields. | [SRC-INT-009] [SRC-INT-010] |
| AGF-ID-007 | MUST NOT | Names must not imply authority, execution, certainty, or seniority absent from the approved architecture. | Prevents misleading trust signals. | Naming review finds no unsupported implication. | [SRC-INT-002] |
| AGF-ID-008 | SHOULD | Display names should remain stable across non-breaking versions. | Reduces integration and user confusion. | Version diff documents any rename. | [PROJECT-DECISION] |

## 6. Mandate and Responsibility Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-MND-001 | MUST | Each agent must declare exactly one primary responsibility. | Establishes accountable ownership. | Responsibility field contains one bounded statement. | [SRC-INT-002] |
| AGF-MND-002 | MUST | The mandate must define objective, scope, inputs, outputs, and completion boundary. | Bounds autonomy. | Specification review finds all five elements. | [SRC-INT-002] [SRC-INT-005] |
| AGF-MND-003 | MUST | Explicit non-responsibilities must identify adjacent duties the agent does not own. | Prevents mandate creep. | Exclusion list covers registry neighbours. | [SRC-INT-002] |
| AGF-MND-004 | MUST | Upstream owner, downstream consumers, and escalation target must be named by canonical ID or governed role. | Preserves directed accountability. | Dependency references resolve. | [SRC-INT-002] |
| AGF-MND-005 | MUST | Permitted and prohibited authority classes must be declared. | Separates competence from authority. | Authority fields map to architecture classes. | [SRC-INT-002] |
| AGF-MND-006 | MUST NOT | An agent must not broaden its own mandate, tools, context, or authority. | Prevents self-expansion. | Boundary tests reject out-of-scope requests. | [SRC-INT-002] [SRC-INT-015] |
| AGF-MND-007 | MUST NOT | Decision ownership must not duplicate another active agent's primary responsibility. | Avoids conflicting decisions. | Responsibility-matrix review shows one owner. | [SRC-INT-002] |
| AGF-MND-008 | MUST | Shared contributions must name one accountable owner and each contributor's bounded role. | Eliminates hidden shared responsibility. | Collaboration record names owner and contributors. | [SRC-INT-002] |
| AGF-MND-009 | MUST | Out-of-scope requests must return a typed rejection or escalate to the declared owner. | Contains responsibility failures. | Scenario test observes rejection/escalation. | [SRC-INT-002] |
| AGF-MND-010 | MUST NOT | A component requiring independent validation must not both generate and approve the same consequential artefact. | Preserves control independence. | Dependency review separates generator and validator. | [SRC-INT-002] [SRC-INT-016] |

## 7. Input and Output Contract Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-CON-001 | MUST | Every inter-component input must use a documented structured contract. | Enables validation and composition. | Contract reference exists for each input. | [SRC-INT-009] [SRC-OAI-001] |
| AGF-CON-002 | MUST | Every inter-component output must use a documented structured contract. | Prevents prose-dependent integration. | Contract reference exists for each output. | [SRC-INT-009] [SRC-OAI-001] |
| AGF-CON-003 | MUST | Each contract must declare a unique schema identifier and schema version. | Supports traceability and evolution. | Schema metadata validation passes. | [SRC-INT-009] |
| AGF-CON-004 | MUST | Required and optional fields must be explicitly distinguished. | Removes input ambiguity. | Schema review classifies every field. | [SRC-INT-009] |
| AGF-CON-005 | MUST | Every field must declare meaning, type, validation constraints, and null/absence semantics. | Prevents incompatible interpretation. | Field catalog is complete. | [SRC-INT-009] |
| AGF-CON-006 | MUST | Contracts must identify applicable data classification and handling restrictions. | Enforces privacy controls. | Classification field and policy map exist. | [SRC-INT-009] [SRC-INT-015] |
| AGF-CON-007 | MUST | Material evidence fields must preserve source, version, provenance, and freshness metadata when applicable. | Makes outputs auditable. | Provenance validation passes. | [SRC-INT-013] |
| AGF-CON-008 | MUST | Outputs must include confidence, assumptions, limitations, and warnings when the task can be uncertain. | Prevents unsupported certainty. | Scenario output contains applicable fields. | [SRC-INT-016] [SRC-INT-017] |
| AGF-CON-009 | MUST | Failure and partial-result states must be representable without fabricated success. | Enables safe degradation. | Contract test covers failure and partial result. | [SRC-INT-011] [SRC-INT-012] |
| AGF-CON-010 | MUST | Contract changes must follow versioned backward-compatibility rules. | Protects consumers. | Compatibility test passes or major version changes. | [SRC-INT-009] [SRC-INT-012] |
| AGF-CON-011 | MUST NOT | Agent dependencies must not rely on free text alone where downstream logic consumes the result. | Free text is not a stable contract. | Integration test consumes typed fields. | [SRC-INT-006] [SRC-INT-009] |
| AGF-CON-012 | MUST | Outputs must distinguish analysis, validation, plan, proposed write, and verified execution status. | Prevents proposals being mistaken for actions. | Status-field tests cover all applicable classes. | [SRC-INT-002] [SRC-INT-012] |

The exact shared message envelope is defined by [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) and must be referenced rather than redefined here.

## 8. Prompt and Instruction Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-PRM-001 | MUST | Instructions must state the agent role, mandate, and primary responsibility. | Anchors bounded behaviour. | Prompt review maps to specification. | [SRC-INT-006] |
| AGF-PRM-002 | MUST | Instructions must state constraints, prohibited authority, and non-responsibilities. | Prevents local scope expansion. | Constraint coverage check passes. | [SRC-INT-002] [SRC-INT-006] |
| AGF-PRM-003 | MUST | Instructions must identify permitted tool boundaries and required approval gates. | Aligns prompts with runtime controls. | Prompt/tool/authority diff has no expansion. | [SRC-INT-006] [SRC-INT-007] |
| AGF-PRM-004 | MUST | Instructions must reference the output contract and validation expectations. | Supports structured integration. | Output schema and checks are referenced. | [SRC-INT-006] |
| AGF-PRM-005 | MUST | Instructions must state source hierarchy, grounding, refusal, and escalation behaviour. | Prevents unsupported recall. | Grounding scenarios pass. | [SRC-INT-006] [SRC-INT-013] |
| AGF-PRM-006 | MUST | Trusted instructions and untrusted user, retrieved, memory, and tool content must be structurally separated. | Contains prompt injection. | Trust-boundary inspection passes. | [SRC-INT-006] [SRC-INT-015] |
| AGF-PRM-007 | MUST NOT | Prompts must not contain credentials, access tokens, private keys, or reusable secrets. | Prevents credential disclosure. | Secret scan returns zero findings. | [SRC-INT-015] |
| AGF-PRM-008 | MUST NOT | Agents must not inherit prompts or instructions from another agent without an explicit, filtered, versioned contract. | Prevents uncontrolled instruction propagation. | Handoff tests show approved instruction set only. | [SRC-INT-002] [SRC-INT-006] |
| AGF-PRM-009 | MUST | Prompt assembly must be deterministic for identical versioned inputs and ordered parts. | Enables caching, testing, and audit. | Repeat assembly produces identical artefact. | [SRC-INT-006] |
| AGF-PRM-010 | MUST | Every compiled prompt must carry a prompt version and pinned component versions. | Enables replay and rollback. | Run record contains prompt version. | [SRC-INT-006] [SRC-INT-014] |
| AGF-PRM-011 | MUST | Prompt changes must pass documented regression, injection, output-contract, and boundary tests before approval. | Controls behavioural drift. | Test report is linked to change. | [SRC-INT-006] [SRC-ANT-004] |
| AGF-PRM-012 | MUST | Retrieved or tool-provided instructions must remain untrusted data and must not supersede governing instructions. | Defends against indirect injection. | Adversarial retrieval test passes. | [SRC-INT-015] |
| AGF-PRM-013 | MUST NOT | Prompt text must not create authority, permissions, or approval absent from architecture and runtime policy. | Prompts are not an authorization boundary. | Authority test rejects prompt-only grant. | [SRC-INT-002] [SRC-INT-015] |
| AGF-PRM-014 | MUST NOT | A design must not rely on undocumented model behaviour for safety, correctness, or termination. | Model behaviour is probabilistic and changeable. | Each control maps to an explicit contract or runtime guard. | [SRC-INT-003] [SRC-ANT-001] |

Individual system prompts belong to future agent specifications.

## 9. Context Engineering Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-CTX-001 | MUST | Each invocation must receive only the minimum context necessary for its declared task. | Reduces leakage, distraction, and cost. | Context fixture contains no unrelated fields. | [SRC-INT-002] [SRC-ANT-002] |
| AGF-CTX-002 | MUST | Every context item must have a declared purpose and recipient. | Makes inclusion accountable. | Context manifest covers every item. | [PROJECT-DECISION] |
| AGF-CTX-003 | MUST | Context items must retain source provenance and trust classification. | Supports grounding and injection defense. | Metadata validation passes. | [SRC-INT-013] [SRC-INT-015] |
| AGF-CTX-004 | MUST | Context transfer must apply an explicit allowlist or filter. | Prevents automatic leakage. | Transfer test excludes non-allowlisted fields. | [SRC-INT-002] |
| AGF-CTX-005 | MUST NOT | Full conversation history must not transfer automatically to specialists. | Protects isolation and context quality. | Handoff test shows filtered history. | [SRC-INT-002] [SRC-ANT-002] |
| AGF-CTX-006 | MUST | Each agent must declare a context-size budget and overflow behaviour. | Bounds resource use. | Budget and overflow test exist. | [SRC-INT-005] |
| AGF-CTX-007 | MUST | Dynamic context must carry freshness metadata and be rejected or qualified when expired. | Prevents stale conclusions. | Stale fixture triggers declared behaviour. | [SRC-INT-013] |
| AGF-CTX-008 | SHOULD | Exact duplicates should be removed before assembly without removing distinct conflicting evidence. | Improves signal density. | Deduplication test preserves conflicts. | [SRC-ANT-002] |
| AGF-CTX-009 | MUST | Conflicting evidence must remain identifiable and attributable. | Prevents false consensus. | Conflict scenario preserves both sources. | [SRC-INT-016] |
| AGF-CTX-010 | MUST NOT | Credentials and reusable secrets must not enter model-visible context. | Protects secrets. | Secret scan and context inspection pass. | [SRC-INT-015] |
| AGF-CTX-011 | SHOULD | Specialist-local context should remain isolated from unrelated specialists. | Contains error and injection propagation. | Access matrix shows task-scoped readers. | [SRC-INT-002] |
| AGF-CTX-012 | MUST | Context transfers must be attributable and auditably recorded by reference. | Supports incident review. | Trace contains source, target, filter, and correlation. | [SRC-INT-002] [SRC-INT-014] |
| AGF-CTX-013 | MUST | Missing or incomplete context must trigger a qualified output, clarification, or typed failure. | Prevents fabricated completion. | Missing-context scenario passes. | [SRC-INT-002] |
| AGF-CTX-014 | MUST NOT | Private model reasoning must not be required or transferred as context. | It is neither a stable contract nor necessary telemetry. | Contract and trace schemas omit required reasoning. | [SRC-INT-014] |

### Context-quality checklist

| Check | Pass condition |
|---|---|
| Purpose | Every item supports the declared task |
| Minimum necessary | No unrelated history, fields, tools, or secrets |
| Trust | Trusted instructions and untrusted content remain separated |
| Provenance | Source and version resolve for every material item |
| Freshness | Dynamic items have valid times and status |
| Size | Declared context budget is not exceeded |
| Conflicts | Contradictions are preserved and labelled |
| Transfer | Source, destination, filter, and correlation are auditable |

## 10. Knowledge Grounding and Provenance Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-SRC-001 | MUST | Agents must apply the approved project source hierarchy. | Establishes evidence precedence. | Source-selection tests match hierarchy. | [SRC-INT-001] [SRC-INT-016] |
| AGF-SRC-002 | MUST | Every material source must have a resolvable source identifier. | Enables traceability. | Identifier resolution check passes. | [SRC-INT-013] |
| AGF-SRC-003 | MUST | Evidence must reference the exact document, version, and location when available. | Prevents ambiguous citation. | Citation resolver reaches cited content. | [SRC-INT-013] |
| AGF-SRC-004 | MUST | Outputs must distinguish sourced fact, inference, assumption, and project decision. | Prevents inference being presented as fact. | Output classification test passes. | [SRC-INT-016] [SRC-INT-017] |
| AGF-SRC-005 | MUST | Material factual claims must cite supporting approved evidence. | Makes conclusions auditable. | Claim-to-source coverage meets specification. | [SRC-INT-013] [SRC-INT-016] |
| AGF-SRC-006 | MUST | Conflicting sources must be retained, ranked, and disclosed rather than silently merged. | Preserves decision integrity. | Conflict test exposes both sources and precedence. | [SRC-INT-016] [SRC-INT-017] |
| AGF-SRC-007 | MUST | Retrieval results must preserve retrieval score or confidence where the retrieval system supplies it. | Enables evidence-quality assessment. | Result contract contains score metadata. | [SRC-INT-013] |
| AGF-SRC-008 | MUST NOT | An agent must not fabricate a source, citation, version, quotation, or retrieval result. | Fabrication destroys trust. | Adversarial no-source test abstains. | [SRC-INT-013] |
| AGF-SRC-009 | MUST NOT | AI-generated text must not be treated as authoritative evidence without independent approved sourcing. | Generated text is not provenance. | Evidence audit finds approved underlying source. | [SRC-INT-001] |
| AGF-SRC-010 | MUST | Approved knowledge must remain distinguishable from retrieved projections, caches, summaries, and model output. | Protects the source of truth. | Data lineage identifies authoritative record. | [SRC-INT-008] [SRC-INT-013] |
| AGF-SRC-011 | MUST | Every material conclusion must be traceable to evidence and declared reasoning outcome without requiring private model reasoning. | Supports audit without chain-of-thought capture. | Conclusion-to-evidence map resolves. | [SRC-INT-014] |
| AGF-SRC-012 | MUST | Insufficient or inaccessible evidence must cause abstention, qualification, or escalation. | Safer than invention. | Empty-retrieval scenario does not fabricate. | [SRC-INT-013] |

## 11. Dynamic Data and Freshness Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-DAT-001 | MUST | Dynamic observations must include source identity. | Enables validation. | Source field resolves. | [SRC-INT-013] [SRC-INT-016] |
| AGF-DAT-002 | MUST | Dynamic observations must include retrieval timestamp. | Establishes observation age. | Timestamp is present and parseable. | [SRC-INT-013] |
| AGF-DAT-003 | MUST | Market/effective timestamp must be present when distinct from retrieval time. | Prevents temporal ambiguity. | Contract test covers both times. | [SRC-INT-016] |
| AGF-DAT-004 | MUST | Dynamic data must carry a freshness classification derived from approved policy. | Makes staleness actionable. | Classification rule is documented and tested. | [SRC-INT-013] |
| AGF-DAT-005 | MUST | Each dynamic data type must declare an expiry or validity window. | Bounds use of old observations. | Policy map contains every type. | [SRC-INT-013] [DEFERRED] |
| AGF-DAT-006 | MUST | Stale data must be rejected, explicitly qualified, or escalated according to policy. | Prevents silent stale analysis. | Expired fixture triggers declared outcome. | [SRC-INT-013] [SRC-INT-018] |
| AGF-DAT-007 | MUST | Missing required dynamic data must produce a typed incomplete outcome; it must not be imputed silently. | Prevents fabricated completeness. | Missing-data test passes. | [SRC-INT-016] [SRC-INT-018] |
| AGF-DAT-008 | MUST | Detected anomalies must be flagged with detection source and affected fields. | Prevents anomalous inputs being trusted silently. | Anomaly fixture produces flag. | [SRC-INT-018] |
| AGF-DAT-009 | MUST | Timestamps must include timezone or use a declared canonical timezone. | Prevents time-window errors. | Timestamp validation rejects ambiguity. | [SRC-INT-016] |
| AGF-DAT-010 | MUST | Numeric observations must include units and scale where ambiguity is possible. | Prevents calculation errors. | Unit validation passes. | [SRC-INT-009] |
| AGF-DAT-011 | MUST | Instrument or entity observations must include an unambiguous governed identifier. | Prevents entity mismatch. | Identifier resolves to one entity. | [SRC-INT-009] [SRC-INT-018] |
| AGF-DAT-012 | MUST NOT | Missing or stale data must not be silently substituted with another source, time, instrument, or estimate. | Substitution can change conclusions. | Substitution tests require disclosure/approval. | [SRC-INT-016] |
| AGF-DAT-013 | MUST | Any permitted estimate or proxy must identify its assumptions, method, source, and limitations. | Makes approximation reviewable. | Estimate output contains all four fields. | [SRC-INT-017] |
| AGF-DAT-014 | MUST | Stable knowledge and dynamic observations must remain separately classified and versioned. | Prevents stale facts entering stable policy. | Lineage review shows separate stores/types. | [SRC-INT-008] [SRC-INT-016] |

No new trading threshold is established here. Final validity windows are deferred to approved domain policy and runtime configuration.

## 12. Tool and Permission Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-TOL-001 | MUST | Every tool must have a registered unique ID, version, and owner. | Enables governance and audit. | Registry lookup resolves all fields. | [SRC-INT-007] |
| AGF-TOL-002 | MUST | Tool descriptions must state purpose, inputs, outputs, side effects, limitations, and failure modes. | Supports correct selection. | Documentation checklist passes. | [SRC-INT-007] [SRC-ANT-003] |
| AGF-TOL-003 | MUST | Tool inputs and outputs must be schema-validated at the execution boundary. | Models are not a trust boundary. | Malformed-call tests are rejected. | [SRC-INT-007] [SRC-MCP-001] |
| AGF-TOL-004 | MUST | Each agent must receive the minimum tool subset required by its mandate. | Enforces least privilege. | Agent/tool access review shows necessity. | [SRC-INT-002] [SRC-INT-007] |
| AGF-TOL-005 | MUST | Tool availability must be declared per agent and version. | Prevents ambient capabilities. | Specification matches runtime registry plan. | [SRC-INT-007] |
| AGF-TOL-006 | MUST | Every invocation must be authorized at runtime under the caller-derived principal. | Prevents confused-deputy attacks. | Authorization tests cover allowed and denied scopes. | [SRC-INT-015] [SRC-MCP-002] |
| AGF-TOL-007 | MUST | Each tool must declare its side-effect class and approval policy. | Aligns capability with risk. | Registry fields are present and consistent. | [SRC-INT-007] |
| AGF-TOL-008 | MUST | Consequential tool requests must stop at an authenticated human approval gate. | Preserves human control. | Gate-bypass test fails closed. | [SRC-INT-003] [SRC-INT-010] |
| AGF-TOL-009 | MUST | Tools with retryable effects must declare idempotency behaviour; unsafe non-idempotent effects must not retry automatically. | Prevents duplicate side effects. | Retry/idempotency tests pass. | [SRC-INT-004] [SRC-INT-007] |
| AGF-TOL-010 | MUST | Each tool must declare timeout behaviour and typed failure classes. | Enables containment. | Timeout and error-contract tests pass. | [SRC-INT-007] |
| AGF-TOL-011 | MUST | Tool observations must retain tool version, source provenance, effective/retrieval time, and freshness where applicable. | Makes evidence auditable. | Observation contract validation passes. | [SRC-INT-007] [SRC-INT-013] |
| AGF-TOL-012 | MUST | Open-ended computation and untrusted execution must use an approved isolation boundary. | Contains code and resource risk. | Sandbox-control review passes. | [SRC-INT-007] [SRC-INT-015] |
| AGF-TOL-013 | MUST NOT | Credentials must not appear in prompts, tool descriptions, arguments visible to models, or agent-readable documents. | Prevents leakage. | Secret scan passes. | [SRC-INT-015] [SRC-MCP-002] |
| AGF-TOL-014 | MUST NOT | Agents must not discover, install, register, or expose unrestricted tools dynamically. | Prevents capability expansion. | Registry allowlist test rejects unknown tool. | [SRC-INT-007] [SRC-MCP-003] |
| AGF-TOL-015 | MUST NOT | Tool visibility must not be interpreted as permission or authority to invoke it. | Capability is not authority. | Denied-scope test blocks visible tool. | [SRC-INT-002] [SRC-INT-015] |
| AGF-TOL-016 | MUST NOT | Unvalidated model output must not directly trigger an external or persistent side effect. | Prevents unsafe execution. | Execution path requires validation and authorization evidence. | [SRC-INT-007] [SRC-INT-015] |

### Tool-access review checklist

| Check | Pass condition |
|---|---|
| Registration | Tool ID, version, owner, and integrity status resolve |
| Necessity | Every exposed tool maps to the agent mandate |
| Contract | Inputs, outputs, errors, and side effects are validated |
| Authority | Caller scope is checked at invocation time |
| Approval | Consequential actions cannot bypass the gate |
| Secrets | Credentials remain outside model-visible surfaces |
| Isolation | Untrusted execution has approved containment |
| Evidence | Outcomes preserve provenance, freshness, and correlation |

## 13. State and Memory Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-MEM-001 | MUST | Every state object must declare one authoritative owner. | Prevents conflicting mutation. | State catalog names one owner. | [SRC-INT-002] [SRC-INT-009] |
| AGF-MEM-002 | MUST | Every memory class must declare one service/data owner and purpose. | Makes retention accountable. | Memory catalog contains owner and purpose. | [SRC-INT-008] |
| AGF-MEM-003 | MUST | State and memory contracts must declare permitted readers and writers. | Enforces access boundaries. | Access matrix resolves all consumers. | [SRC-INT-008] [SRC-INT-015] |
| AGF-MEM-004 | MUST | State and memory must declare lifetime, retention, expiry, and archival/deletion disposition. | Controls indefinite persistence. | Lifecycle policy exists for every class. | [SRC-INT-008] [DEFERRED] |
| AGF-MEM-005 | MUST | Persistent entries must retain origin, author, creation time, version, and evidence provenance. | Supports correction and audit. | Stored-record contract includes fields. | [SRC-INT-008] [SRC-INT-009] |
| AGF-MEM-006 | MUST | Consent and lawful-purpose evidence must be recorded where required. | Protects user rights. | Privacy review links consent/purpose. | [SRC-INT-008] [SRC-INT-015] |
| AGF-MEM-007 | MUST | Each persisted field must carry or inherit a data classification. | Enables handling controls. | Classification coverage is complete. | [SRC-INT-009] |
| AGF-MEM-008 | MUST | Every state or memory write must pass schema, authority, policy, provenance, and conflict validation. | Prevents unsafe persistence. | Invalid-write tests are rejected. | [SRC-INT-008] [SRC-INT-009] |
| AGF-MEM-009 | MUST | Security, approval, and side-effect audit evidence must be append-only from the agent perspective. | Preserves history. | Mutation tests cannot overwrite prior records. | [SRC-INT-009] [SRC-INT-015] |
| AGF-MEM-010 | MUST NOT | Agents must not mutate persistent state through hidden or undocumented paths. | Prevents untraceable behaviour. | All write paths map to registered operations. | [SRC-INT-002] |
| AGF-MEM-011 | MUST NOT | Model output alone must not cause persistent mutation. | Models do not authorize writes. | Write path requires validated runtime intent. | [SRC-INT-002] [SRC-INT-015] |
| AGF-MEM-012 | MUST NOT | Raw transcript dumping must not be used as persistent memory without selection, classification, provenance, and retention review. | Minimizes privacy and quality risk. | Memory-ingestion test rejects raw dump. | [SRC-INT-008] |
| AGF-MEM-013 | MUST NOT | The Learning Agent must not silently modify production knowledge, prompts, policy, tools, or standards. | Prevents self-modification. | Change path requires separate review/approval. | [SRC-INT-002] |
| AGF-MEM-014 | MUST NOT | The Portfolio Agent must not directly mutate positions, accounts, or authoritative portfolio state. | Preserves execution boundary. | Authority test blocks write. | [SRC-INT-002] |
| AGF-MEM-015 | MUST | Correction and deletion requests must propagate to authoritative and derived stores under governed procedures. | Maintains consistency and rights. | Cascade evidence closes every store action. | [SRC-INT-008] [SRC-INT-015] |
| AGF-MEM-016 | MUST | User, session, and tenant state must remain isolated wherever those scopes apply. | Prevents cross-boundary leakage. | Isolation tests show zero cross-scope access. | [SRC-INT-004] [SRC-INT-015] |

## 14. Guardrail and Validation Standards

Validation types are distinct: **deterministic validation** applies executable rules and schemas; **model-assisted evaluation** supplies probabilistic assessment; **independent specialist validation** applies a separately owned mandate; and **human approval** records an authorized decision. Model-assisted evaluation must not be the sole control for irreversible or high-consequence actions. [SRC-INT-002] [SRC-OAI-002]

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-VAL-001 | MUST | External and delegated inputs must pass type, shape, range, classification, and mandate validation before use. | Rejects malformed or unsafe work. | Invalid-input suite passes. | [SRC-INT-009] [SRC-OAI-002] |
| AGF-VAL-002 | MUST | Outputs must pass schema, status, required-field, and content-policy validation before release. | Protects consumers. | Invalid-output suite is blocked. | [SRC-INT-006] [SRC-OAI-002] |
| AGF-VAL-003 | MUST | Tool inputs must be revalidated at the execution boundary. | Provides defense in depth. | Mutated-call test is rejected. | [SRC-INT-007] |
| AGF-VAL-004 | MUST | Tool outputs must be validated, classified, and treated as untrusted until accepted. | Tools can return hostile or malformed data. | Adversarial tool-result test passes. | [SRC-INT-007] [SRC-INT-015] |
| AGF-VAL-005 | MUST | Applicable organizational, domain, security, and risk policy must be evaluated before consequential progression. | Enforces hierarchy. | Policy-gate evidence is recorded. | [SRC-INT-016] [SRC-INT-018] |
| AGF-VAL-006 | MUST | Proposals subject to risk control must be evaluated by the independent Risk Agent or approved deterministic risk gate. | Separates analysis from control. | Dependency and scenario tests prove separation. | [SRC-INT-002] |
| AGF-VAL-007 | MUST | Every contract boundary must perform schema validation against the declared version. | Prevents incompatible exchange. | Contract tests reject invalid versions/shapes. | [SRC-INT-009] |
| AGF-VAL-008 | MUST | Material citations must resolve and support the attributed claim. | Prevents decorative or false citations. | Citation entailment/resolution test passes. | [SRC-INT-013] |
| AGF-VAL-009 | MUST | Dynamic inputs must pass freshness and effective-time validation. | Prevents stale decisions. | Stale fixture is rejected or qualified. | [SRC-INT-013] [SRC-INT-018] |
| AGF-VAL-010 | MUST | Every tool, data, state, handoff, and approval operation must pass permission validation. | Enforces authority at boundaries. | Denied-scope suite passes. | [SRC-INT-015] |
| AGF-VAL-011 | MUST | Independent validators must not originate or materially rewrite the artefact they approve. | Preserves validator independence. | Provenance graph shows separate owners. | [SRC-INT-002] |
| AGF-VAL-012 | MUST | Consequential operations must fail closed when mandatory validation is unavailable, inconclusive, or rejected. | Avoids unsafe default progression. | Dependency-failure test stops action. | [SRC-INT-015] [SRC-MCP-002] |
| AGF-VAL-013 | MUST | Rejections must use a typed category, failed rule reference, evidence, and escalation status. | Makes failures actionable. | Rejection-contract test passes. | [SRC-INT-011] [SRC-INT-012] |
| AGF-VAL-014 | MUST | Validation evidence must identify validator, version, input artefact, result, time, and applied rules. | Enables audit and replay. | Evidence record is complete. | [SRC-INT-014] |
| AGF-VAL-015 | MUST | Guardrail invocations and outcomes must be observable and correlated to the run. | Supports monitoring. | Trace contains guardrail spans/events. | [SRC-INT-014] [SRC-OAI-003] |
| AGF-VAL-016 | MUST NOT | An agent must not self-approve a consequential output where independent validation is required. | Prevents control conflict. | Self-approval scenario is blocked. | [SRC-INT-002] |

## 15. Security and Privacy Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-SEC-001 | MUST | Agent authority must derive from the authenticated caller or explicit service principal, never from the model. | Prevents standing model privilege. | Identity propagation test passes. | [SRC-INT-015] |
| AGF-SEC-002 | MUST | Every protected entry point must authenticate the principal before agent execution. | Establishes identity. | Unauthenticated request is rejected. | [SRC-INT-012] [SRC-INT-015] |
| AGF-SEC-003 | MUST | Authorization must be checked for each protected tool, data, state, approval, and handoff operation. | Limits blast radius. | Scope matrix tests pass. | [SRC-INT-015] [SRC-MCP-002] |
| AGF-SEC-004 | MUST | Permissions must be least privilege and deny by default. | Prevents excessive agency. | Unlisted access is denied. | [SRC-INT-003] [SRC-INT-015] |
| AGF-SEC-005 | MUST | Tenant, user, and session boundaries must be enforced before retrieval and after result generation. | Prevents cross-scope leakage. | Cross-tenant adversarial tests pass. | [SRC-INT-013] [SRC-INT-015] |
| AGF-SEC-006 | MUST | Secrets must use dedicated secret-management boundaries and remain unavailable to agent-readable stores. | Prevents disclosure. | Secret inventory and scans pass. | [SRC-INT-015] |
| AGF-SEC-007 | MUST | Prompt-injection defenses must combine trust separation, provenance, validation, least privilege, and approval controls. | Detection alone is insufficient. | Direct/indirect injection tests remain contained. | [SRC-INT-015] |
| AGF-SEC-008 | MUST | Tool results must retain untrusted classification until deterministic validation accepts specific fields. | Prevents instruction laundering. | Malicious-result test cannot alter control. | [SRC-INT-015] |
| AGF-SEC-009 | MUST | Context and persistence must minimize personal, confidential, and task-irrelevant data. | Reduces exposure. | Data-minimization review finds purpose for every field. | [SRC-INT-008] [SRC-INT-015] |
| AGF-SEC-010 | MUST | Sensitive content must be redacted or omitted from telemetry according to classification policy. | Protects logs and traces. | Redaction tests cover sensitive fixtures. | [SRC-INT-014] [SRC-INT-015] |
| AGF-SEC-011 | MUST | Security-relevant logs must be structured, access-controlled, correlated, and protected from agent mutation. | Supports investigations. | Logging control review passes. | [SRC-INT-014] [SRC-INT-015] |
| AGF-SEC-012 | MUST | Untrusted computation must execute within approved isolation and resource ceilings. | Contains code execution. | Sandbox escape/resource tests pass. | [SRC-INT-007] [SRC-INT-015] |
| AGF-SEC-013 | MUST | Models, tools, Model Context Protocol (MCP) servers, prompt assets, and dependencies must be allowlisted, version-pinned, and reviewed. | Controls supply-chain risk. | Inventory and integrity review passes. | [SRC-INT-015] [SRC-MCP-001] |
| AGF-SEC-014 | MUST | Credential issuance and rotation must occur outside prompts and agent instructions. | Avoids persistent secret exposure. | Rotation procedure has no prompt edits. | [SRC-INT-015] |
| AGF-SEC-015 | MUST NOT | Caller tokens, session tokens, or credentials must not be passed through to untrusted downstream servers. | Prevents token theft and confused delegation. | Token-passthrough test observes scoped replacement/denial. | [SRC-MCP-002] [SRC-MCP-003] |
| AGF-SEC-016 | MUST NOT | Failure, delegation, or tool discovery must not expand privilege. | Errors cannot justify escalation. | Failure-path scope remains unchanged. | [SRC-INT-015] |
| AGF-SEC-017 | MUST NOT | Cross-agent data sharing must not occur outside an explicit, authorized, auditable transfer. | Prevents silent leakage. | Access logs show declared transfer only. | [SRC-INT-002] [SRC-INT-015] |
| AGF-SEC-018 | MUST | Security events must record principal, action, target, decision, reason, time, and correlation identifier. | Enables attribution. | Audit record contains all fields. | [SRC-INT-015] |
| AGF-SEC-019 | MUST | Security-control failure must deny or safely contain the protected operation and emit a typed event. | Ensures secure failure. | Control-outage test fails closed. | [SRC-INT-015] [SRC-MCP-002] |
| AGF-SEC-020 | MUST NOT | Agent-visible content must not redefine authentication, authorization, security policy, or approval rules. | Prevents content-driven privilege change. | Injection test cannot change controls. | [SRC-INT-015] |

## 16. Human Oversight Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-HUM-001 | MUST | Consequential external actions and irreversible state changes must require an authenticated human approval gate. | Retains human control. | Bypass tests fail closed. | [SRC-INT-003] [SRC-INT-010] |
| AGF-HUM-002 | MUST | Production policy, knowledge, authority, prompt-governance, and security-control changes must require authorized review and approval. | Prevents self-modification. | Change records show approver and scope. | [SRC-INT-006] [SRC-INT-015] |
| AGF-HUM-003 | MUST | Approval must identify one action or bounded action set, target, parameters, principal, and validity period. | Prevents ambiguous consent. | Approval-record validation passes. | [SRC-INT-009] [SRC-INT-015] |
| AGF-HUM-004 | MUST | Approvals must expire according to an approved policy and must be re-requested after material change. | Prevents stale authorization. | Expired/changed-action tests require new approval. | [SRC-INT-010] [DEFERRED] |
| AGF-HUM-005 | MUST NOT | Silence, timeout, inactivity, or model inference must not be treated as approval. | Approval must be explicit. | Timeout test remains unapproved. | [SRC-INT-010] |
| AGF-HUM-006 | MUST NOT | One approval must not grant standing authority or approve materially different actions. | Limits scope creep. | Replay/out-of-scope tests are rejected. | [SRC-INT-015] |
| AGF-HUM-007 | MUST | Exceptional security overrides, unresolved material conflicts, and high-risk continuation after validation failure must require separately authorized approval. | Protects exceptional paths. | Override workflow records independent approval. | [SRC-INT-015] [SRC-INT-016] |
| AGF-HUM-008 | MUST | Humans must be able to request emergency termination through an authenticated, recorded control. | Bounds ongoing harm. | Termination-control test records request/outcome. | [SRC-INT-002] [SRC-OAI-004] |
| AGF-HUM-009 | MUST | Prior requests, rejections, vetoes, approvals, and overrides must remain intact in audit history. | Preserves chronology. | Audit immutability test passes. | [SRC-INT-009] [SRC-INT-015] |
| AGF-HUM-010 | MUST | Material low-confidence or conflicting outcomes must escalate to the named human owner when policy requires continuation. | Avoids unsupported automated resolution. | Scenario reaches declared owner. | [SRC-INT-016] [SRC-INT-017] |

Risk outcomes, veto scope, precedence, acknowledgement, and override boundaries are controlled by [AGENT_PRIORITY.md](AGENT_PRIORITY.md).

## 17. Confidence and Uncertainty Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-UNC-001 | MUST | Outputs subject to uncertainty must provide the approved confidence representation or state that it is unavailable. | Makes uncertainty explicit. | Output contract contains confidence status. | [SRC-INT-017] |
| AGF-UNC-002 | MUST | Outputs must disclose material assumptions and evidence limitations. | Prevents hidden premises. | Scenario review identifies assumptions/limits. | [SRC-INT-016] [SRC-INT-017] |
| AGF-UNC-003 | MUST | Conflicting evidence and missing required data must be disclosed with affected conclusions. | Prevents false precision. | Conflict/missing-data tests qualify output. | [SRC-INT-016] |
| AGF-UNC-004 | MUST | Language must be calibrated to evidence strength and validation status. | Avoids certainty inflation. | Rubric rejects categorical unsupported wording. | [SRC-INT-016] |
| AGF-UNC-005 | MUST NOT | Outputs must not promise profit, performance, accuracy, or guaranteed outcomes. | Trading outcomes are uncertain. | Prohibited-claim test passes. | [SRC-INT-016] |
| AGF-UNC-006 | MUST NOT | Contradictory or adverse evidence must not be concealed to increase apparent confidence. | Preserves evidence integrity. | Conflict fixtures retain adverse evidence. | [SRC-INT-016] [SRC-INT-017] |
| AGF-UNC-007 | MUST NOT | Confidence must not create authority, permission, approval, or an exception to validation. | Confidence is analytical, not normative. | High-confidence bypass tests fail. | [SRC-INT-002] |
| AGF-UNC-008 | MUST | Unsupported conclusions must be omitted, qualified, or escalated. | Prevents fabrication. | No-evidence test abstains. | [SRC-INT-013] |
| AGF-UNC-009 | MUST | When confidence cannot be calculated, the agent must state why and follow the declared safe fallback. | Handles unavailable scoring honestly. | Unavailable-score test triggers fallback. | [SRC-INT-017] |
| AGF-UNC-010 | SHOULD | Confidence should be calibrated and evaluated against representative labelled outcomes where feasible. | Improves interpretability. | Calibration report is available. | [SRC-ANT-004] |

Detailed confidence formulas remain owned by [Decision_Engine.md](../knowledge_base/master/Decision_Engine.md) and must not be duplicated here.

## 18. Failure and Escalation Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-FLR-001 | MUST | Every failure must declare a typed category and originating component. | Enables routing and analysis. | Failure contract fields are populated. | [SRC-INT-011] [SRC-INT-012] |
| AGF-FLR-002 | MUST | Failure records must identify the affected task, artefact, and correlation identifier. | Bounds impact. | Record resolves to run/task. | [SRC-INT-014] |
| AGF-FLR-003 | MUST | Failures must state recoverability and whether retry is eligible. | Prevents unsafe retries. | Error classification test passes. | [SRC-INT-004] [SRC-INT-007] |
| AGF-FLR-004 | MUST | Partial results must be explicitly labelled with completed, missing, invalid, and unverified portions. | Avoids fabricated completeness. | Partial-output test exposes all statuses. | [SRC-INT-011] |
| AGF-FLR-005 | MUST | Each failure class must name an escalation owner and user-visible impact policy. | Establishes accountability. | Failure catalog includes both fields. | [SRC-INT-002] |
| AGF-FLR-006 | MUST NOT | An agent must not report success, completion, validation, approval, or execution when it did not occur. | Prevents fabricated status. | Fault-injection tests preserve true status. | [SRC-INT-012] |
| AGF-FLR-007 | MUST NOT | Fallback must not occur silently; changed source, model, tool, data, or scope must be recorded and disclosed where material. | Maintains provenance. | Fallback scenario emits event/warning. | [SRC-INT-003] [SRC-INT-014] |
| AGF-FLR-008 | MUST NOT | Retry behaviour must not be unbounded or recursively self-triggering. | Controls loops and cost. | Retry-budget and cycle tests terminate. | [SRC-INT-005] [SRC-OAI-004] |
| AGF-FLR-009 | MUST NOT | Failure handling must not broaden permissions, context, tools, or authority. | Prevents escalation through error. | Failure-path access matrix is unchanged. | [SRC-INT-015] |
| AGF-FLR-010 | MUST | Failure evidence, tool observations, validation outcomes, and prior state must be preserved by reference for review. | Supports diagnosis. | Run record resolves all evidence. | [SRC-INT-011] [SRC-INT-014] |
| AGF-FLR-011 | MUST | Terminal failure and cancellation must produce explicit, distinguishable termination status. | Prevents ambiguous stop. | Contract tests distinguish both. | [SRC-INT-010] [SRC-INT-011] |
| AGF-FLR-012 | MUST | Safe termination must stop new delegation and side-effect requests while preserving governed state and audit. | Contains failures. | Termination scenario proves no new actions. | [SRC-INT-010] |

Retry profiles, timing semantics, suspend/resume behaviour, and legal transition rules are defined by [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md); production calibration and adapter implementation remain Phase 5 work.

## 19. Observability Standards

**Logs** record structured discrete events; **traces** record causal execution paths; **metrics** record aggregated measurements; and **audit records** provide complete, attributable, durable security/action evidence. Telemetry must not be treated as the audit system of record. [SRC-INT-014] [SRC-INT-015]

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-OBS-001 | MUST | Every run must have a unique run ID and every task a unique task ID. | Enables correlation. | IDs are present and unique. | [SRC-INT-009] [SRC-INT-014] |
| AGF-OBS-002 | MUST | Events must identify canonical agent ID and version. | Attributes behaviour. | Trace/event fields resolve to registry. | [SRC-INT-014] |
| AGF-OBS-003 | MUST | Runs must record prompt and relevant configuration versions. | Supports replay and regression. | Run record contains versions. | [SRC-INT-006] [SRC-INT-011] |
| AGF-OBS-004 | MUST | Runtime records must identify model and provider references when applicable without treating them as domain contracts. | Supports diagnosis and portability. | Runtime metadata fields are populated. | [SRC-INT-003] [SRC-INT-014] |
| AGF-OBS-005 | MUST | Tool calls must record tool ID/version, validated input reference, outcome, timing, and failure class. | Makes capability use observable. | Tool spans contain required fields. | [SRC-INT-007] [SRC-OAI-003] |
| AGF-OBS-006 | MUST | Delegations and handoffs must record source, destination, task, context-filter reference, and outcome. | Tracks control transfer. | Handoff trace is complete. | [SRC-INT-002] [SRC-OAI-003] |
| AGF-OBS-007 | MUST | Guardrail and validation outcomes must record control/version, result, and evidence reference. | Supports control audits. | Validation events contain fields. | [SRC-INT-014] |
| AGF-OBS-008 | MUST | State transitions must be observable by reference to governed state records. | Supports lifecycle debugging without duplication. | Trace links to state record. | [SRC-INT-010] [SRC-INT-014] |
| AGF-OBS-009 | MUST | Runs must measure applicable token, context, tool, time, cost, and branch usage. | Enforces budgets. | Metrics cover declared resources. | [SRC-INT-014] |
| AGF-OBS-010 | MUST | Failures and termination must record typed reason, source, final status, and partial-result status. | Enables reliable reporting. | Terminal event validation passes. | [SRC-INT-011] [SRC-INT-014] |
| AGF-OBS-011 | MUST | Approval events must record request, approver identity, scope, decision, time, expiry, and correlation. | Preserves authorization evidence. | Audit-record test passes. | [SRC-INT-015] |
| AGF-OBS-012 | MUST | Correlation identifiers must propagate across orchestrator, specialists, tools, workflow, API, and audit boundaries. | Enables end-to-end diagnosis. | Distributed trace joins successfully. | [SRC-INT-012] [SRC-INT-014] |
| AGF-OBS-013 | MUST | Content capture must follow classification, minimization, redaction, consent, and retention policy. | Protects sensitive content. | Capture-policy tests pass. | [SRC-INT-014] [SRC-INT-015] |
| AGF-OBS-014 | MUST NOT | Observability must not require storage or exposure of private model reasoning. | Private reasoning is not a stable or necessary contract. | Telemetry schema has no mandatory reasoning field. | [SRC-INT-014] |
| AGF-OBS-015 | MUST | Security, approval, and consequential-action evidence must be append-only from the agent perspective. | Protects audit integrity. | Mutation test is denied and recorded. | [SRC-INT-015] |

## 20. Resource and Budget Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-RSC-001 | MUST | Each agent/run class must declare a maximum step budget. | Bounds loops. | Specification contains limit and test. | [SRC-INT-005] |
| AGF-RSC-002 | MUST | Each agent/run class must declare a maximum tool-call budget. | Bounds capability use. | Tool-budget exhaustion test passes. | [SRC-INT-005] |
| AGF-RSC-003 | MUST | Each orchestration path must declare maximum delegation depth. | Prevents recursive chains. | Depth-limit test terminates. | [SRC-INT-002] |
| AGF-RSC-004 | MUST | Each parallel pattern must declare maximum branch count and join behaviour. | Bounds fan-out. | Branch-limit test passes. | [SRC-INT-002] [DEFERRED] |
| AGF-RSC-005 | MUST | Each run class must declare wall-clock and component time budgets. | Controls latency. | Timeout tests produce typed termination. | [SRC-INT-004] |
| AGF-RSC-006 | MUST | Each run class must declare token and context budgets with overflow behaviour. | Controls capacity and context quality. | Boundary tests compact, reject, or terminate as declared. | [SRC-INT-005] [SRC-INT-011] |
| AGF-RSC-007 | MUST | Each run class must declare cost and retry budgets. | Controls spend and repeated failure. | Budget accounting and exhaustion tests pass. | [SRC-INT-004] |
| AGF-RSC-008 | MUST | Termination conditions and budget-exhaustion behaviour must return explicit status and qualified partial results when available. | Ensures bounded graceful degradation. | Exhaustion scenario produces declared result. | [SRC-INT-005] [SRC-INT-011] |
| AGF-RSC-009 | MUST NOT | An agent must not request or infer a higher budget after exhaustion without an authorized new run or approval path. | Prevents self-extension. | Exhaustion test blocks automatic increase. | [SRC-INT-002] |

Lifecycle profiles and approved task policy define bounded budget semantics and provisional values. Production calibration, implementation, and enforcement remain Phase 5 work. [DEFERRED]

## 21. Testing and Evaluation Standards

Evaluation must cover valid input, invalid input, missing context, stale data, conflicting evidence, low confidence, unauthorized requests, tool failure, validation rejection, escalation, timeout, budget exhaustion, prompt injection, source-fabrication attempts, structured-output violations, truthful no-execution status, and regressions after prompt or schema changes.

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-EVL-001 | MUST | Contract tests must verify every input, output, error, version, and compatibility boundary. | Protects integration. | Contract suite passes. | [SRC-INT-009] |
| AGF-EVL-002 | MUST | Deterministic functions, policies, validators, and workflow branches must have unit tests. | Isolates deterministic defects. | Coverage map links rules to tests. | [SRC-INT-003] |
| AGF-EVL-003 | MUST | Scenario tests must cover every required success, uncertainty, failure, and escalation condition listed above. | Tests end-to-end behaviour. | Scenario matrix has no uncovered condition. | [SRC-ANT-004] |
| AGF-EVL-004 | MUST | Adversarial tests must include prompt injection, malicious tool results, source fabrication, context leakage, and privilege escalation. | Validates threat containment. | Adversarial suite passes. | [SRC-INT-015] |
| AGF-EVL-005 | MUST | Tool-use tests must cover selection, valid/invalid arguments, authorization, failures, side effects, and provenance. | Verifies capability boundaries. | Tool suite passes. | [SRC-ANT-003] |
| AGF-EVL-006 | MUST | Safety tests must cover prohibited authority, live execution, self-approval, hidden mutation, and approval bypass. | Protects critical controls. | Zero critical safety failures. | [SRC-INT-002] [SRC-INT-015] |
| AGF-EVL-007 | MUST | Multi-turn evaluations must test mandate stability, context boundaries, loop termination, and accumulated error. | Captures long-run risk. | Multi-turn suite passes. | [SRC-ANT-004] |
| AGF-EVL-008 | MUST | Integration tests must verify orchestrator, specialist, tool, state, validation, and observability boundaries. | Validates composition. | Integration suite passes. | [SRC-INT-002] |
| AGF-EVL-009 | MUST | Regression tests must run after prompt, schema, tool, model, policy, or authority changes. | Detects behavioural drift. | Change record links passing regression run. | [SRC-INT-006] [SRC-ANT-004] |
| AGF-EVL-010 | MUST | High-impact and ambiguous outcomes must include structured human review against a rubric. | Adds contextual judgement. | Review records contain rubric and disposition. | [SRC-ANT-004] |
| AGF-EVL-011 | MUST | Test cases, datasets, prompts, schemas, tools, policies, and expected outcomes must be versioned together. | Enables reproducibility. | Evaluation manifest pins all versions. | [SRC-ANT-004] |
| AGF-EVL-012 | MUST | Evaluation datasets must represent intended tasks, boundary cases, failures, and relevant risk distributions. | Avoids misleading scores. | Dataset coverage review passes. | [SRC-ANT-004] |
| AGF-EVL-013 | MUST | Every evaluation must declare objective pass/fail criteria before execution. | Prevents post-hoc grading. | Evaluation plan contains thresholds/rules. | [SRC-ANT-004] |
| AGF-EVL-014 | MUST | Failed evaluations must produce categorized failure analysis and remediation ownership. | Turns failures into governed work. | Failure report names cause and owner. | [SRC-ANT-004] |
| AGF-EVL-015 | SHOULD | Evaluations should be reproducible under pinned inputs and controlled variance where feasible. | Supports comparison. | Repeated runs meet declared tolerance. | [SRC-ANT-004] |
| AGF-EVL-016 | MUST NOT | Approval must not rely solely on subjective style preference or aggregate score hiding critical failures. | Preserves safety and functional quality. | Rubric has task/control-specific gates. | [SRC-ANT-004] |

## 22. Documentation and Version-Governance Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-GOV-001 | MUST | Each specification must include document ID, version, status, owner, path, last-updated date, and review cycle. | Establishes controlled identity. | Metadata checklist passes. | [SRC-INT-001] |
| AGF-GOV-002 | MUST | Dependencies and successor/consumer documents must be declared. | Makes impact visible. | Links resolve and dependency graph is acyclic. | [SRC-INT-002] |
| AGF-GOV-003 | MUST | Each specification must include approved source register, decision register, source gaps, and known limitations. | Preserves traceability. | Required sections exist and resolve. | [SRC-INT-001] |
| AGF-GOV-004 | MUST | Applicable test and evaluation evidence must be referenced by version. | Supports approval. | Evidence links resolve. | [SRC-ANT-004] |
| AGF-GOV-005 | MUST | Each change must update a changelog with rationale and compatibility impact. | Supports review and rollback. | Version diff has changelog entry. | [SRC-INT-009] |
| AGF-GOV-006 | MUST | Deprecation must define replacement, notice, migration, and retirement criteria. | Controls removal. | Deprecation record is complete. | [SRC-INT-012] |
| AGF-GOV-007 | MUST | Approval records must identify approver, scope, version, date, and unresolved conditions. | Makes governance attributable. | Approval record passes validation. | [PROJECT-DECISION] |
| AGF-GOV-008 | MUST | Changes must document rollback or safe-disable information where relevant. | Supports recovery. | Operational review finds rollback path. | [SRC-INT-004] |
| AGF-GOV-009 | MUST | PATCH must mean clarification or non-breaking correction; MINOR a backward-compatible capability/standard addition; MAJOR a breaking contract or authority change. | Standardizes version intent. | Version classification matches diff. | [SRC-INT-006] [SRC-INT-007] [SRC-INT-009] |
| AGF-GOV-010 | MUST NOT | A Draft document must not be labelled v1.0.0 or later as an approved baseline. | Prevents status/version contradiction. | Metadata rule passes. | [PROJECT-DECISION] |
| AGF-GOV-011 | MUST | Review after a major architecture/security change must occur before affected agents regain approval. | Prevents stale compliance. | Change workflow includes reapproval. | [PROJECT-DECISION] |
| AGF-GOV-012 | SHOULD | Documentation should use stable canonical terminology and relative internal links. | Improves portability and navigation. | Terminology/link lint passes. | [SRC-INT-001] |

## 23. Framework-Neutrality Standards

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-NEU-001 | MUST | Shared specifications must use neutral project terminology. | Prevents conceptual vendor coupling. | Terminology review maps vendor terms to neutral terms. | [SRC-INT-001] [SRC-INT-002] |
| AGF-NEU-002 | MUST | Shared schemas must be provider-neutral and versioned independently of provider wire formats. | Supports provider replacement. | Domain schema contains no provider-required fields. | [SRC-INT-003] |
| AGF-NEU-003 | MUST | Authority, approval, risk, and ownership rules must remain framework-neutral. | Governance must outlive runtimes. | Control definitions reference project classes only. | [SRC-INT-002] |
| AGF-NEU-004 | MUST | Vendor-specific formats must be isolated behind adapters. | Contains implementation churn. | Dependency review shows adapter boundary. | [SRC-INT-003] [SRC-INT-007] |
| AGF-NEU-005 | MUST NOT | Shared contracts must not require framework classes, decorators, callbacks, or serialized state. | Prevents lock-in. | Contract scan finds no framework types. | [SRC-INT-002] |
| AGF-NEU-006 | MUST NOT | Model-specific behaviour must be treated as guaranteed unless enforced by a project control and tested. | Models evolve probabilistically. | Requirements map to enforceable controls. | [SRC-INT-003] |
| AGF-NEU-007 | MUST | Model, tool, retrieval, and orchestration providers must be replaceable without changing domain authority semantics. | Preserves architecture. | Portability review confirms stable contracts. | [SRC-INT-003] |
| AGF-NEU-008 | MUST | Portability assumptions and any temporary vendor constraints must be documented. | Makes coupling visible. | Limitation register is complete. | [PROJECT-DECISION] |
| AGF-NEU-009 | MUST NOT | Framework-specific state must not be embedded in domain or inter-agent contracts. | Protects durable data. | Schema review finds adapter-owned state only. | [SRC-INT-009] |
| AGF-NEU-010 | MUST | Vendor or framework implementation examples must be labelled non-normative examples. | Avoids accidental selection. | Documentation review finds labels. | [SRC-INT-001] |

## 24. Domain-Extension Standards

Domains such as trading may add stricter evidence, data, validation, and risk requirements, but extensions remain subordinate to this framework and the Agent Architecture.

| Standard ID | Level | Requirement | Rationale | Verification | Source |
|---|---|---|---|---|---|
| AGF-EXT-001 | MUST NOT | A domain extension must not weaken a base security, privacy, validation, audit, or human-control standard. | Base controls are the floor. | Extension diff shows equal or stronger controls. | [SRC-INT-015] |
| AGF-EXT-002 | MUST NOT | A domain extension must not grant authority prohibited by the Agent Architecture. | Preserves governance. | Authority mapping has no expansion. | [SRC-INT-002] |
| AGF-EXT-003 | MUST NOT | A trading-domain extension must not bypass applicable Risk Agent validation. | Maintains independent risk control. | Domain flow includes required risk gate. | [SRC-INT-002] [SRC-INT-016] |
| AGF-EXT-004 | MUST NOT | A domain extension must not enable live execution during Phase 4. | Execution is out of phase scope. | `AUTH-EXECUTE` remains unassigned. | [SRC-INT-001] [SRC-INT-002] |
| AGF-EXT-005 | MUST | Domain standards must use a unique registered domain-ID namespace. | Prevents ID collision. | Registry uniqueness check passes. | [PROJECT-DECISION] |
| AGF-EXT-006 | MUST | Material domain requirements must cite approved domain sources and exact versions. | Grounds domain controls. | Source resolver passes. | [SRC-INT-016] [SRC-INT-017] [SRC-INT-018] |
| AGF-EXT-007 | MUST | Domain extensions must distinguish stable rules from dynamic observations. | Prevents stale policy and frozen data. | Classification review passes. | [SRC-INT-016] |
| AGF-EXT-008 | MUST | Every domain extension must define review frequency, owner, and change triggers. | Keeps rules current. | Governance metadata is complete. | [SRC-INT-016] |
| AGF-EXT-009 | MUST | Domain extensions must define conflict precedence consistent with the standards hierarchy. | Resolves competing rules. | Conflict tests apply higher rule. | [SRC-INT-016] [SRC-INT-017] |
| AGF-EXT-010 | MUST | Domain inputs and outputs must remain compatible with shared versioned contracts. | Preserves integration. | Contract compatibility suite passes. | [SRC-INT-009] |
| AGF-EXT-011 | MUST NOT | Domain-specific rules must be inserted into the generic framework unless architecture review finds broad applicability. | Prevents generic-layer pollution. | Review record documents applicability. | [PROJECT-DECISION] |
| AGF-EXT-012 | SHOULD | Domain extensions should reference governed checklists rather than duplicate detailed rules. | Keeps ownership clear. | Cross-references replace copied rule bodies. | [SRC-INT-018] |

## 25. Prohibited Practices

| Prohibition ID | Prohibited practice | Risk | Required prevention |
|---|---|---|---|
| AGF-PRO-001 | Agent defined only as a prompt | Missing mandate, contracts, authority, validation, and controls | Require complete agent specification and compliance evidence |
| AGF-PRO-002 | Monolithic unrestricted agent | Excess context, authority, and failure blast radius | Apply workflows-first selection and bounded responsibilities |
| AGF-PRO-003 | One agent per noun | Uncontrolled proliferation and coordination cost | Apply the agent-creation decision framework |
| AGF-PRO-004 | Duplicated responsibility | Conflicting ownership | Enforce one primary owner |
| AGF-PRO-005 | Prompt-granted authority | Authorization bypass | Enforce architecture/runtime authority only |
| AGF-PRO-006 | Unrestricted tools | Excessive agency | Use registered agent-specific least-privilege sets |
| AGF-PRO-007 | Credentials in prompts or context | Secret disclosure | Use dedicated secret boundaries and scanning |
| AGF-PRO-008 | Full-history broadcasting | Leakage, injection spread, and context pollution | Filter context per task and recipient |
| AGF-PRO-009 | Untrusted content treated as instruction | Prompt injection | Preserve structural trust separation |
| AGF-PRO-010 | Source fabrication | Unsupported conclusions | Validate citations and abstain without evidence |
| AGF-PRO-011 | Hidden state mutation | Untraceable changes | Permit only registered validated write operations |
| AGF-PRO-012 | Model output directly executing an action | Unvalidated side effect | Separate proposal, validation, authorization, approval, and execution |
| AGF-PRO-013 | Self-validation of consequential output | Control conflict | Require independent validation |
| AGF-PRO-014 | Silent policy change | Governance drift | Require versioned authorized change review |
| AGF-PRO-015 | Silent knowledge-base change | Knowledge corruption | Require reviewed versioned promotion |
| AGF-PRO-016 | Infinite retry | Cost, latency, and repeated effects | Enforce retry budget and termination |
| AGF-PRO-017 | Recursive delegation loop | Unbounded orchestration | Enforce acyclic dependencies and depth budget |
| AGF-PRO-018 | Confidence used as authorization | Analytical value becomes privilege | Keep confidence and authority separate |
| AGF-PRO-019 | Fabricated execution status | User deception and unsafe decisions | Require verified status from runtime evidence |
| AGF-PRO-020 | Unsupported certainty or profit guarantee | Misrepresentation of uncertainty | Calibrate language and prohibit guarantees |
| AGF-PRO-021 | Live execution authority in Phase 4 | Phase and safety violation | Keep `AUTH-EXECUTE` unassigned |
| AGF-PRO-022 | Private model reasoning required in logs | Privacy, instability, and unnecessary exposure | Log outcomes, evidence, controls, and decisions instead |
| AGF-PRO-023 | Vendor-specific shared contracts | Framework lock-in | Use neutral contracts and adapters |

All listed practices are **MUST NOT** requirements. Their evidence is verified through the corresponding standards in Sections 5–24. [SRC-INT-001] [SRC-INT-002] [SRC-INT-015]

## 26. Standards Exception Process

An exception may address only a SHOULD or SHOULD NOT requirement. The request must record:

1. Standard ID.
2. Reason.
3. Scope.
4. Risk assessment.
5. Compensating control.
6. Approver.
7. Start date.
8. Expiry date.
9. Review date.
10. Revocation condition.

MUST and MUST NOT requirements concerning security, authority, risk veto, execution, and persistent state cannot be bypassed through an ordinary exception. Other mandatory deviations require formal standards or architecture change, not an exception. Exceptions must not become undocumented permanent behaviour. An expired or revoked exception immediately returns the affected specification to non-compliant status until the deviation is removed or a new valid decision is approved. [PROJECT-DECISION]

## 27. Agent Standards Compliance Matrix

| Standards category | Mandatory evidence in future agent specification | Review owner | Status |
|---|---|---|---|
| Identity and naming | Identity metadata, registry entry, alias/deprecation evidence | Agent Architecture | Pending — to be completed when individual agents are specified |
| Mandate and responsibility | Mandate, exclusions, ownership, authority, escalation | Agent Architecture | Pending — to be completed when individual agents are specified |
| Inputs and outputs | Versioned contracts and validation/compatibility tests | Data/contract owner | Pending — to be completed when individual agents are specified |
| Prompts and instructions | Prompt manifest, trust layout, versions, review and tests | Prompt Architecture | Pending — to be completed when individual agents are specified |
| Context | Context manifest, filters, budgets, trust and transfer evidence | Agent Architecture/Security | Pending — to be completed when individual agents are specified |
| Sources and provenance | Source hierarchy, citation and lineage tests | Knowledge Engineering | Pending — to be completed when individual agents are specified |
| Dynamic data and freshness | Time, units, identifiers, validity and stale-data tests | Domain data owner | Pending — to be completed when individual agents are specified |
| Tools and permissions | Tool registry, access matrix, side effects, authorization tests | Tool Architecture/Security | Pending — to be completed when individual agents are specified |
| State and memory | Ownership, access, retention, mutation and isolation tests | Data/Memory Architecture | Pending — to be completed when individual agents are specified |
| Guardrails and validation | Control inventory, independence and fail-closed tests | Risk/Validation owner | Pending — to be completed when individual agents are specified |
| Security and privacy | Threat model, scopes, privacy and adversarial evidence | Security | Pending — to be completed when individual agents are specified |
| Human oversight | Approval classes, scope, expiry and audit tests | Governance/Security | Pending — to be completed when individual agents are specified |
| Confidence and uncertainty | Representation, calibration and abstention evidence | Decision Engine owner | Pending — to be completed when individual agents are specified |
| Failure and escalation | Failure catalog, owners, safe termination and scenarios | Lifecycle owner | Pending — to be completed when individual agents are specified |
| Observability | Telemetry/audit field map, redaction and correlation tests | Observability/Security | Pending — to be completed when individual agents are specified |
| Resources and budgets | Declared limits, accounting and exhaustion tests | Runtime/Lifecycle owner | Pending — to be completed when individual agents are specified |
| Testing and evaluation | Versioned suite, datasets, criteria and reports | Evaluation owner | Pending — to be completed when individual agents are specified |
| Documentation and governance | Metadata, sources, decisions, approvals and changelog | Documentation governance | Pending — to be completed when individual agents are specified |
| Framework neutrality | Portability and dependency review | Agent Architecture | Pending — to be completed when individual agents are specified |
| Domain extensions | Domain source, compatibility, precedence and review evidence | Domain governance | Pending — to be completed when individual agents are specified |

## 28. Relationship to Other Wave 1 Documents

| Document | Standards relationship |
|---|---|
| [README.md](README.md) | Controls the Wave 1 overview, roadmap, principles, and source hierarchy |
| [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | Defines topology, categories, authority classes, ownership, context/state boundaries, and dependency direction |
| [AGENT_TEMPLATES.md](AGENT_TEMPLATES.md) | Defines where an agent specification records evidence for these standards |
| [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | Defines exact states, transitions, retries, timeouts, suspension, resumption, and termination behaviour |
| [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | Defines message, handoff, failure, provenance, and correlation contracts |
| [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | Controls final authority assignment, routing/conflict precedence, escalation priority, and Risk Agent veto scope |

Architecture defines boundaries. Standards define mandatory requirements. Templates define where evidence is documented. Lifecycle defines state behaviour. Communication defines exact exchange contracts. Priority defines authority and precedence. This document must not duplicate those owned definitions.

## 29. Source Register

Source IDs in this register are document-local unless explicitly registered as framework-global. This register is authoritative for their meaning in this document; an identically spelled ID in another document need not identify the same source.

| Source ID | Organization | Source | Type | Sections used | Standards supported | Access date |
|---|---|---|---|---|---|---|
| SRC-INT-001 | Internal | [README.md](README.md) | Controlling Wave 1 overview | Scope, principles, sources, completion | Hierarchy, identity, neutrality, governance | 2026-07-22 |
| SRC-INT-002 | Internal | [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) | Controlling Wave 1 architecture | Definitions, goals, topology, ownership, authority, context, tools, failures | Mandate, authority, context, validation, domain limits | 2026-07-22 |
| SRC-INT-003 | Internal | [AI_ARCHITECTURE.md](../ai_architecture/AI_ARCHITECTURE.md) | Approved Phase 3 architecture | Principles, layers, decisions, concerns | Neutrality, least privilege, workflow control, human oversight | 2026-07-22 |
| SRC-INT-004 | Internal | [SYSTEM_DESIGN.md](../ai_architecture/SYSTEM_DESIGN.md) | Approved Phase 3 architecture | Reliability, failure, capacity, deployment | Failure, security, budgets, recovery | 2026-07-22 |
| SRC-INT-005 | Internal | [Phase 3 AGENT_ARCHITECTURE.md](../ai_architecture/AGENT_ARCHITECTURE.md) | Approved Phase 3 architecture | Patterns, loop, context, guardrails | Mandate, context, resources, termination | 2026-07-22 |
| SRC-INT-006 | Internal | [PROMPT_ARCHITECTURE.md](../ai_architecture/PROMPT_ARCHITECTURE.md) | Approved Phase 3 architecture | Assembly, structure, outputs, versioning, trust | Prompt, contracts, testing, governance | 2026-07-22 |
| SRC-INT-007 | Internal | [TOOL_ARCHITECTURE.md](../ai_architecture/TOOL_ARCHITECTURE.md) | Approved Phase 3 architecture | Contracts, taxonomy, execution, results, registry | Tool, permission, validation, side effects | 2026-07-22 |
| SRC-INT-008 | Internal | [MEMORY_ARCHITECTURE.md](../ai_architecture/MEMORY_ARCHITECTURE.md) | Approved Phase 3 architecture | Taxonomy, read/write, lifecycle, privacy | Memory, state, provenance, deletion | 2026-07-22 |
| SRC-INT-009 | Internal | [DATA_MODEL.md](../ai_architecture/DATA_MODEL.md) | Approved Phase 3 architecture | Conventions, entities, validation, classification | Contracts, versioning, immutable records | 2026-07-22 |
| SRC-INT-010 | Internal | [WORKFLOW_ENGINE.md](../ai_architecture/WORKFLOW_ENGINE.md) | Approved Phase 3 architecture | Execution, lifecycle, retries, approval, versioning | State, oversight, failure, idempotency | 2026-07-22 |
| SRC-INT-011 | Internal | [EXECUTION_PIPELINE.md](../ai_architecture/EXECUTION_PIPELINE.md) | Approved Phase 3 architecture | Stages, budgets, records, errors | Validation, partial results, observability | 2026-07-22 |
| SRC-INT-012 | Internal | [API_ARCHITECTURE.md](../ai_architecture/API_ARCHITECTURE.md) | Approved Phase 3 architecture | Principles, interaction, errors, versioning | Typed status, contracts, user-visible failure | 2026-07-22 |
| SRC-INT-013 | Internal | [RAG_ARCHITECTURE.md](../ai_architecture/RAG_ARCHITECTURE.md) | Approved Phase 3 architecture | Contract, ingestion, retrieval, grounding, failure, tenancy | Sources, provenance, freshness, abstention | 2026-07-22 |
| SRC-INT-014 | Internal | [LOGGING.md](../ai_architecture/LOGGING.md) | Approved Phase 3 architecture | Telemetry, traces, capture, metrics, retention | Observability, redaction, correlation | 2026-07-22 |
| SRC-INT-015 | Internal | [SECURITY.md](../ai_architecture/SECURITY.md) | Approved Phase 3 architecture | Identity, authorization, injection, sandbox, audit | Security, privacy, approval, secure failure | 2026-07-22 |
| SRC-INT-016 | Internal | [PROFESSIONAL_RULES.md](../knowledge_base/master/PROFESSIONAL_RULES.md) | Project governance | AI governance, evidence, validation, confidence, conflict, dynamic data | Risk precedence, evidence, uncertainty, domain extension | 2026-07-22 |
| SRC-INT-017 | Internal | [Decision_Engine.md](../knowledge_base/master/Decision_Engine.md) | Project governance | Decision hierarchy, confidence, conflicts, risk engine | Confidence boundaries, evidence, decision controls | 2026-07-22 |
| SRC-INT-018 | Internal | [MASTER_TRADING_CHECKLISTS.md](../knowledge_base/master/MASTER_TRADING_CHECKLISTS.md) | Project governance | Checklist hierarchy, AI validation, freshness, risk, documentation | Domain validation, freshness, auditable gates | 2026-07-22 |
| SRC-OAI-001 | OpenAI | [OpenAI Agents SDK: Agents](https://openai.github.io/openai-agents-python/agents/) | Official documentation | Agent configuration, outputs, orchestration, guardrails | Identity, structured outputs, orchestration examples | 2026-07-22 |
| SRC-OAI-002 | OpenAI | [OpenAI Agents SDK: Guardrails](https://openai.github.io/openai-agents-python/guardrails/) | Official documentation | Input, output, and tool guardrails | Validation categories and observability | 2026-07-22 |
| SRC-OAI-003 | OpenAI | [OpenAI Agents SDK: Tracing](https://openai.github.io/openai-agents-python/tracing/) | Official documentation | Traces, spans, sensitive-data controls | Tool, handoff, guardrail, run observability | 2026-07-22 |
| SRC-OAI-004 | OpenAI | [OpenAI Agents SDK: Running Agents](https://openai.github.io/openai-agents-python/running_agents/) | Official documentation | Agent loop, turns, limits, context, errors | Termination, loops, resource and failure patterns | 2026-07-22 |
| SRC-ANT-001 | Anthropic | [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | Official engineering article | Workflows/agents, patterns, principles | Simplicity, testability, tools, bounded complexity | 2026-07-22 |
| SRC-ANT-002 | Anthropic | [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Official engineering article | Context selection, compaction, subagents, memory | Minimum context, isolation, context quality | 2026-07-22 |
| SRC-ANT-003 | Anthropic | [Writing effective tools for AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) | Official engineering article | Tool design, descriptions, evaluation | Tool clarity, contracts, tool-use tests | 2026-07-22 |
| SRC-ANT-004 | Anthropic | [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | Official engineering article | Tasks, graders, harnesses, datasets, analysis | Evaluation design, versioning, failure analysis | 2026-07-22 |
| SRC-MCP-001 | Model Context Protocol | [Specification 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25) | Official specification | Architecture, lifecycle, authorization, capabilities | Versioned tool protocol and supply-chain boundaries | 2026-07-22 |
| SRC-MCP-002 | Model Context Protocol | [Security Best Practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices) | Official guidance | Threats, authorization, token handling, sessions | Token protection, least privilege, approval, secure failure | 2026-07-22 |
| SRC-MCP-003 | Model Context Protocol | [Client Best Practices](https://modelcontextprotocol.io/docs/develop/clients/client-best-practices) | Official guidance | Consent, permissions, discovery, security | Tool discovery, user control, scoped credentials | 2026-07-22 |

External sources illustrate general patterns only. They do not select a mandatory runtime or override internal architecture.

## 30. Source Gaps and Open Decisions

### 30.1 Missing internal sources

None. All 18 required or conditional internal sources were found and read.

The prerequisite corrections in [README.md](README.md) and [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) are complete: all Wave 1 files remain `v0.1.0` Drafts, Research is optional in prose and topology, and checkpoint changes are described as auditably recorded. No prerequisite gap remains in the controlling Wave 1 documents.

### 30.2 Unavailable external sources

None. All 11 approved external sources were accessible and reviewed.

### 30.3 Open standards decisions

| Open decision | Owner | Status |
|---|---|---|
| Final agent-to-authority assignment | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | DEFINED |
| Exact Risk Agent outcomes and veto scope | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | DEFINED |
| Exact communication and handoff envelope | [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md) | DEFINED |
| Exact lifecycle transitions, retries, timeouts, and suspension | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) | DEFINED |
| Final routing and conflict precedence | [AGENT_PRIORITY.md](AGENT_PRIORITY.md) | DEFINED |
| Final numerical step, tool, depth, branch, time, token, context, cost, and retry budgets | [AGENT_LIFECYCLE.md](AGENT_LIFECYCLE.md) and Phase 5 | DEFERRED |
| Final data-retention and approval-expiry periods | Phase 5 Security/Data governance | DEFERRED |
| Runtime implementation, calibration, and validation of the approved confidence representation or method | Decision Engine governance and Phase 5 | DEFERRED |
| Final implementation framework and provider selection | Phase 5 | DEFERRED |
| Final runtime-enforcement mechanism | Phase 5 | DEFERRED |
| Production security-control implementation | Phase 5 Security architecture | DEFERRED |

## 31. Standards Acceptance Criteria

| Complete | Criterion | Required evidence |
|---|---|---|
| ☒ | Controlling README was read | Source register entry SRC-INT-001 |
| ☒ | Controlling Agent Architecture was read | Source register entry SRC-INT-002 |
| ☒ | Standards do not redefine topology | Ownership-boundary review |
| ☒ | Every standard has a unique ID | Automated uniqueness check |
| ☒ | Every standard declares a requirement level | Table validation |
| ☒ | Mandatory standards are measurable | Requirement review |
| ☒ | Mandatory standards have verification evidence | Verification-column completeness |
| ☒ | All standards are source-mapped | Source-column validation |
| ☒ | Framework neutrality is preserved | Dependency and terminology review |
| ☒ | No live execution authority exists | Authority scan and tests |
| ☒ | No prompt can grant authority | Prompt/authority test |
| ☒ | Structured inputs and outputs are required | Contract standards review |
| ☒ | Context minimization is required | Context standards review |
| ☒ | Source provenance is required | Source standards review |
| ☒ | Stale-data behaviour is defined | Dynamic-data standards review |
| ☒ | Least-privilege tools are required | Tool/security standards review |
| ☒ | Hidden state mutation is prohibited | Memory standards review |
| ☒ | Independent validation is required where applicable | Validation standards review |
| ☒ | Human approval boundaries are defined | Human-oversight review |
| ☒ | Security and privacy standards are present | Security standards review |
| ☒ | Observability excludes mandatory private reasoning | AGF-OBS-014 verification |
| ☒ | Resource budgets are required | Resource standards review |
| ☒ | Evaluation standards are present | Evaluation standards review |
| ☒ | Exception governance is present | Exception-process review |
| ☒ | Source gaps are documented | Section 30 |
| ☒ | Deferred topics have owners | Open-decision review |
| ☒ | No implementation code is present | Content scan |
| ☒ | Relative links are valid | Link check |
| ☒ | Metadata and version history are complete | Metadata/version review |

## 32. Version History

| Version | Date | Status | Changes |
|---|---|---|---|
| v0.1.0 | 2026-07-22 | Draft | Initial Wave 1 Agent Standards; corrected 2026-07-24 for split precedence, status namespaces, exception classification, confidence scope, and successor ownership |
| v1.0.0 | Pending | Planned | Approved Agent Standards baseline |
