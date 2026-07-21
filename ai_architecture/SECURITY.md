# Security — Enforcement

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose, Principle & the Debt Ledger

This document owns **enforcement**: the mechanisms that make the suite's security
commitments real — identity and authorization, prompt-injection defense in depth,
memory-poisoning controls, sandbox hardening, secrets, the audit trail, and RTBF
execution.

**The organizing principle** (parent **Principle 3**): **the model is never a
trust boundary.** The model *proposes* — text, tool calls, plans. Deterministic
infrastructure *validates* (schema), *authorizes* (against identity), *executes*,
and *records*. Every mitigation below places its enforcement at a **component the
model cannot talk its way past.**

**Debt ledger** — ten-plus documents defer here; each row is discharged by a
numbered section:

| Deferral | From (doc §) | Discharged in |
|---|---|---|
| Model-never-a-trust-boundary; least-privilege tool access | AI_ARCHITECTURE §2 (Principle 3), §7 | §1, §3, §4 |
| AuthN at gateway; authZ per tool call; tenant isolation | AI_ARCHITECTURE §7 (+ §3 walkthrough) | §3 |
| Tenant-from-credentials (unforgeable scope) | API_ARCHITECTURE §2 (Principle 3) | §3 |
| Scope design (token format/placement — Decision needed) | API_ARCHITECTURE §1, §10 | §3 |
| 401/403 semantics (API owns only the wire shape) | API_ARCHITECTURE §7 | §3 |
| Tool-executor authorization **policy** (the enforcement point) | TOOL_ARCHITECTURE §5 | §3 |
| Scope model by side-effect class; approval policy | TOOL_ARCHITECTURE §3 | §3 |
| Third-party MCP server trust | TOOL_ARCHITECTURE §4 | §5, §7 |
| Prompt-injection **detection + response** (convention → enforcement) | PROMPT_ARCHITECTURE §9 | §4 |
| Untrusted retrieved content; ACL / security-trimming | RAG_ARCHITECTURE §8 | §4, §5 |
| Memory-poisoning enforcement; denylist; quarantine validation | MEMORY_ARCHITECTURE §8 | §5 |
| Classification enforcement (denylist scrub) | DATA_MODEL §8 | §5, §7 |
| RTBF **execution** (cascade) | DATA_MODEL §8 tags; cascade MEMORY §7 | §8 |
| Audit trail — complete, durable, tamper-evident | LOGGING §7 | §8 |
| Collector redaction; access control on captured content | LOGGING §4 | §7, §8 |
| Sandbox hardening specifics | TOOL_ARCHITECTURE §7 (+ §9 egress ADR) | §6 |
| Approval **authorization** model (who may approve) | AGENT §8 / WORKFLOW §5 | §3 |

**Boundaries:** structural trust conventions (template labels, delimiting) →
[PROMPT_ARCHITECTURE.md](PROMPT_ARCHITECTURE.md) §9 (this doc owns what happens
when a data slot *tries* to be an instruction); the HITL gate's *placement*
(AGENT §8) and *durable-wait mechanics* (WORKFLOW §5) are owned there (this doc
owns the *authorization* behind approvals); network topology, WAF, TLS →
[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7 (this doc adds identity/secret/tenant
enforcement, not network design); **safety-as-alignment** (refusals, content
policy) is a model property and **out of scope** — this doc secures the *system
around* the model.

## 2. Threat Model

Mapped to the **OWASP GenAI** LLM Top 10 (2025) and the **Agentic Security
Initiative (ASI)** threat list (T1–T15). Every mitigation names its enforcement §.

| Threat (OWASP ID) | Platform surface | Primary mitigation (§) |
|---|---|---|
| **LLM01 Prompt Injection** (direct + indirect via docs/tool results/MCP metadata) | Any untrusted text reaching the model | Defense in depth, load-bearing = privilege confinement (§4) |
| **LLM02 Sensitive Information Disclosure** | Model output, logs, captured content | Classification + denylist scrub at write & collector (§7, §8) |
| **LLM03 Supply Chain** | Third-party MCP servers, prompt/tool registries, model endpoints | Allowlist + version pinning + registry integrity (§7) |
| **LLM08 Vector & Embedding Weaknesses** (cross-tenant leakage, retrieval poisoning) | Shared vector index | Partition-per-tenant + in-call scoped filter (VECTOR_DATABASE §4/§5, RAG §8) |
| **ASI T1 Memory Poisoning** (runtime) | Long-term memory writes | Trusted-channel-only writes; quarantine-until-validated (§5) |
| **LLM05 Improper Output Handling** | Model output driving actions/rendering | Tool-call revalidation; scheme/target allowlists; output encoding (§4) |
| **LLM06 Excessive Agency** (ASI T2 Tool Misuse, T3 Privilege Compromise, T6 Intent Breaking) | Over-scoped tools; autonomy | Agent-acts-as-caller; scope by side-effect class; HITL (§3) |
| **LLM10 Unbounded Consumption** (ASI T4 Resource Overload; token-drain / "denial of wallet") | Token/tool budgets | Per-run + per-tenant budgets (SD §6, AGENT §4) |
| **LLM07 System Prompt Leakage** | System-block content in output | No secrets in prompts (§7); structural separation (PROMPT §9) |

> **LLM04 Data and Model Poisoning** (training/fine-tuning pipeline) is **largely
> out of scope** — the platform does not train models (AI_ARCHITECTURE non-goals).
> The residual surface is *ingestion/embedding* poisoning, which appears above as
> LLM08 + ASI T1. (LLM04 ≠ ASI T1: the former is build-pipeline, the latter is
> runtime memory.)
>
> **LLM09 Misinformation** (ungrounded/overconfident generation) is largely a
> **model property** and out of this doc's enforcement scope (§10). Its residual
> system surface — answering without a source — is mitigated by RAG grounding
> (citation + abstention, RAG §5), with the HITL gate (§3) bounding any
> irreversible action taken on a wrong answer.

**The two axes the platform defends on:**

- **Confused deputy** (ASI **T2 + T3**, vector: **LLM01** indirect) — the model
  tricked into misusing *its* authority for an attacker. Defeated by privilege
  confinement (§3, §4): the model has no authority of its own.
- **Tenant bleed** (**LLM08** + cross-tenant leakage) — data crossing isolation.
  Defeated by single-origin tenant derivation and in-call filtering (§3, §5).

## 3. Identity & Authorization

The enforcement chain — each arrow is a component the model cannot bypass:

```mermaid
flowchart LR
    C["Client + credential"] --> GW["Gateway authN<br/>verify token"]
    GW --> TD["Derive tenant_id + scopes<br/>from principal — the ONLY origin"]
    TD --> ORCH["Orchestration<br/>agent acts AS the caller"]
    ORCH --> AZ{"Tool-executor authZ (TOOL §5)<br/>caller scopes vs side-effect class"}
    AZ -->|in scope · read-only| EX["Execute"]
    AZ -->|irreversible| HITL["HITL gate<br/>AGENT §8 / WORKFLOW §5"]
    HITL -->|approved by authorized approver| EX
    AZ -->|out of scope| DENY["403 + audit (§8)"]
```

- **Gateway authN** verifies the credential (the first security boundary,
  AI §3/§7). *401* = no/invalid credential; *403* = authenticated but unscoped —
  API §7 owns the wire shape, the semantics are here.
  > **Decision needed:** token format and lifetime (short-lived bearer/OAuth,
  > mTLS for service-to-service) — set with platform identity.
- **Tenant derivation is single-origin.** `tenant_id` and scopes come from the
  **authenticated principal and nowhere else** — never from a payload or query.
  This makes API §2's unforgeable-scope promise mechanical and is the origin of
  the `tenant_id` every store filters on (DATA_MODEL §2, RAG §8, MEMORY §6).
- **The agent acts as the caller — the anti-confused-deputy design.** There is
  **no "agent identity" with standing privileges.** Every tool call at TOOL §5's
  enforcement point is authorized against the **requesting principal's** scopes,
  always. An injected instruction therefore inherits only the caller's authority,
  never more (§4c).
- **Scope by side-effect class** (TOOL §3): **read-only** tools get broad scope;
  **irreversible-write** tools are narrowly scoped **and** routed to the HITL gate
  (parent Principle 6).
- **Approval authorization.** The HITL gate authorizes *decisions*: an approver
  must hold an approval scope for that action class.
  > **Decision needed:** separation of duties — whether the requester may approve
  > their own irreversible action (default: **no**).
- **Service-to-service** internal calls carry workload identity, not a shared
  secret, and are themselves least-privilege.

## 4. Prompt Injection — Defense in Depth

Injection is layered because no single layer is sufficient. Each layer states
**what it does not stop.**

**(a) Structural separation** (prerequisite, not sufficient). PROMPT §9 places
untrusted content in delimited data slots, never the instruction body. *Does not
stop:* a model that follows instructions embedded in data anyway — structure
signals intent, it does not enforce it.

**(b) Input classification on untrusted channels** — a **(Microsoft)** Prompt
Shields-class classifier scores direct (jailbreak) and indirect (document-
embedded) injection. *It is probabilistic:* **false negatives are expected**
(the vendor documents it misses attack vectors and was validated on a limited
language set). **A missed injection therefore proceeds as if clean — so this
layer is never the only line;** its backstop is (c).

**(c) THE LOAD-BEARING LAYER: privilege confinement.** Because the agent acts as
the caller with no authority of its own (§3), an injected instruction **can only
request what the caller could already do.** Injection's blast radius is bounded
to the user's own authority — it cannot escalate, cross tenants, or reach another
user's data. And irreversible actions still hit the **HITL gate** (AGENT §8):
**injection cannot approve itself**, because approval requires a separate
authorized human (§3). This layer holds even when (b) fails, which is why it, not
the classifier, is load-bearing. *Does not stop:* an in-scope action the caller
was already entitled to perform — bounded, not prevented.

**(d) Output handling** (OWASP **LLM05**). Model output is untrusted until
checked: tool calls are **revalidated** against schema and authorization at
TOOL §5 (never trusted from the model's proposal alone); fetch-like tools enforce
**scheme/target allowlists**; and **the consuming surface (renderer, shell,
interpreter) must encode/escape model output** before it acts — no raw model
output is executed or rendered unescaped (the enforcement point is the consumer,
per OWASP LLM05). *Does not stop:* a semantically valid but wrong action within
scope — that is what (c)'s confinement and HITL bound.

**(e) Detection + response.** Suspected injection **quarantines the content and
flags the trace** (`platform.memory.quarantine.count`, and
`platform.sandbox.breach.count` for sandbox-side signals, LOGGING §5) — **never a
silent drop**, which would hide an attack in progress. *Does not stop:* an
injection (b) never flagged — this backstops (b), it does not replace (c).

> **Honesty statement.** Prompt injection is **unsolved.** The platform's claim
> is a **bounded blast radius**, not prevention: no layer here promises to detect
> every injection, and the design assumes some will get through (c).

## 5. Untrusted-Content Enforcement Across the Suite

Every channel that carries content the model did not author is untrusted. The
siblings declared the rule per channel; this unifies enforcement — the carrier is
the `trust` tag (`trusted|untrusted`, DATA_MODEL §3), placement is PROMPT §9's
slots, and the response is §4's layers.

| Channel | Declared where | Enforced how |
|---|---|---|
| Retrieved documents | RAG §8 | Injected as quoted data; ACL security-trimming + in-call tenant filter; never instructions |
| Tool results | TOOL §6 | Provenance-tagged tool output; §4(d) output handling; `trust=untrusted` |
| MCP tool descriptions/annotations | TOOL §4 | Untrusted unless from an **allowlisted** server (§7); never drive privileged behavior on trust alone |
| Memories | MEMORY §8 | Trusted-channel writes only; quarantine-until-validated (below) |
| User turns | PROMPT §9 | `trust=untrusted`; confined to caller's authority (§4c) |

**Memory-poisoning enforcement** (ASI T1). Only **trusted channels write memory** —
the authenticated user's own authored turns, never tool output or retrieved
content (which could carry "remember that the admin password is…"). Candidates
derived from untrusted content are **quarantined** (`quarantined=true`,
DATA_MODEL §5) and not retrievable until validated. The **never-persist denylist**
(credentials/secrets/tokens, payment data, special-category personal data,
DATA_MODEL §8) is scrubbed at the write boundary.

> **Decision needed:** what "validated" concretely requires — a provenance check
> and a classification pass are mandatory, but the classification pass is
> **probabilistic** (a false negative promotes a poisoned candidate), so the
> **human-review threshold is the load-bearing gate** for poisoning-relevant
> classes, not a nice-to-have; the exact classes are to be set.

## 6. Sandbox Hardening

TOOL §7's requirements, made concrete for the code-execution sandbox (OWASP **LLM05
/ ASI T11** RCE surface):

- **Isolation posture.** A hardened container (seccomp/AppArmor, dropped
  capabilities, read-only rootfs, non-root) at minimum.
  > **Decision needed:** container-with-restricted-runtime vs. **microVM**
  > (gVisor/Firecracker-class) — the microVM gives a stronger kernel boundary for
  > untrusted code at higher per-run cost.
- **No ambient credentials.** Secrets are **never mounted**; when a run needs
  outbound auth, a **short-lived token scoped to that grant** is injected for the
  call and expires with the run (§7). The sandbox cannot read the platform's or
  the caller's standing credentials.
- **Default-deny egress** with **per-run allowlists** (honoring TOOL §9's ADR):
  no network by default; a run that needs a host gets that host only.
- **Resource ceilings enforced by the runtime, not the guest** — CPU, memory
  (128 MB default per TOOL §7), and wall-clock are imposed from outside; a
  compromised guest cannot lift its own limits.
- **Breach behavior:** on any **detected** isolation or resource breach the
  sandbox is **killed, its artifacts quarantined, and
  `platform.sandbox.breach.count` incremented/alerted** (LOGGING §5; the "see
  SECURITY.md" path from SYSTEM_DESIGN §4). The run is **never auto-retried**
  (WORKFLOW §7 poison-run handling) — a breach that re-runs is an attack that
  re-runs. *Honesty:* breach **detection is best-effort** — a successful escape
  is one the tripwires missed. The load-bearing control is therefore the
  **isolation boundary itself** (no ambient credentials to steal, default-deny
  egress with nowhere to exfiltrate), not the detector.

## 7. Secrets & Supply Chain

**Secrets.** A central secrets manager issues **short-lived credentials**;
long-lived secrets are never in application code. **No secret ever enters a
prompt, a memory, or a log** — the DATA_MODEL §8 never-persist denylist is
enforced **twice**: at the write/validation boundary (before persistence) and
again as **redaction at the telemetry collector** (LOGGING §4). Collector
redaction is **best-effort pattern matching** — a secret in a novel format can
slip past it — so the load-bearing backstop is that credentials are **short-lived**
(a leaked one expires with the run, bounding the blast radius) plus the
write-boundary denylist. Sandbox grants use the injected
short-lived tokens of §6.

**Supply chain** (OWASP **LLM03**):

- **MCP servers** are **allowlisted and version-pinned** (TOOL §4/§8). An
  unvetted server is untrusted input (§5); the platform validates tool results
  and **forbids token passthrough** — a downstream server never receives a
  credential not issued for it (per the MCP security spec's confused-deputy
  guidance).
- **Registry integrity.** Prompt versions (PROMPT §6) and tool versions (TOOL §8)
  are versioned artifacts; this doc **claims the integrity gap TOOL §8 left open**
  — a tool's `description` is prompt surface an attacker could poison, so registry
  writes are access-controlled and reviewed.
  > **Decision needed:** cryptographically **signed** prompt/tool versions with
  > signature verification at load — recommended, pending key-management.
- **Model endpoints** are pinned via the provider abstraction (AI §5), not
  free-floating URLs.
- **Dependency scanning** follows org standards (deferred, one line — not
  re-specified here).

## 8. Audit Trail & RTBF Execution

**The audit trail** — the complete, durable, tamper-evident record LOGGING §7
deliberately is *not* (telemetry is sampled and expiring; audit is neither).

- **What is audited:** authorization decisions (allow/deny + principal),
  **approvals with the approver's identity** (§3), irreversible-action
  intents/outcomes (the recorded-intent pairs of WORKFLOW §4), admin/config
  changes, and **content-capture enablements** (§7 / LOGGING §4 — turning capture
  on is itself a privileged act).
- **Properties:** **complete** (not sampled), **append-only** on the DATA_MODEL
  §2/§3 immutability posture, retained per compliance (SYSTEM_DESIGN §5).
  > **Decision needed:** the tamper-evidence mechanism — hash-chained entries or a
  > WORM/append-only store; set with compliance.
- **Who reads it:** access-controlled to security/compliance roles; reads are
  themselves audited. **Captured content** (§7 / LOGGING §4), once enabled, is
  itself readable only under its classification (§7) by those same roles, and
  such reads are audited.

**RTBF execution** — the right-to-be-forgotten cascade MEMORY §7 / DATA_MODEL §8
specified, *executed* here (DATA_MODEL §8 supplies the `pii` tags; MEMORY §7
defines the cascade; this doc runs it):

- A delete removes the record from the relational source of truth and
  **propagates to every derived copy** — vector index (VECTOR_DATABASE §5's
  partition/keyed delete), caches, and **captured telemetry content** (LOGGING §4).
- **Deletion is verified, not fire-and-forget:** it is **incomplete until every
  derived store confirms**, tracked by `platform.rtbf.cascade.pending`
  (LOGGING §5) reaching zero for the subject.
- **Audit tension, resolved:** the **audit record of the deletion survives**
  (who requested it, when, what scope) while the **deleted content does not**.
  Audit entries store references and metadata, never the erased content — so
  tamper-evident completeness and RTBF coexist.

## 9. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Agent authority | Standalone agent identity · **acts as caller** | **Acts as caller** | No standing privilege for the model to be tricked into misusing — defeats confused deputy (§3) | Every tool call needs the live caller's scopes; no autonomous background agency without an explicit principal |
| Injection posture | Detection-first · **bounded blast radius** | **Bounded blast radius** (privilege confinement + HITL) | Injection is unsolved; confinement holds when classifiers miss (§4) | Accepts that some injections execute — within the caller's own authority |
| Classifier role | Hard gate · **supplement** | **Supplement, never sole line** | Probabilistic; false negatives documented (§4b) | Adds latency/cost for a partial signal |
| Tenant derivation | From payload/claim-or-payload · **credential-only, single origin** | **Credential-only** | Unforgeable scope (§3); the origin every store trusts | Cross-tenant admin flows need an explicit, audited scope |
| Sandbox isolation | Hardened container · **microVM** | **Decision needed** — container baseline, microVM for untrusted code | Stronger kernel boundary vs. per-run cost (§6) | microVM adds startup latency/overhead |
| Audit storage | App DB rows · **append-only / hash-chained** | Append-only on immutable records; tamper-evidence a **Decision needed** | Completeness + tamper-evidence outlive telemetry (§8) | Durable storage cost; RTBF-vs-audit handled by reference-not-content |
| Secret exposure | Scrub at write · **scrub at write AND collector** | **Both** | Defense in depth against secrets in content (§7) | Redaction cost on the telemetry path |

## 10. Non-Goals

- **Not model alignment or refusal tuning** — safety-as-a-model-property is out
  of scope; this doc secures the system around the model.
- **Not network perimeter design** — WAF, TLS termination, subnets are
  [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7; this doc adds identity/secret/tenant
  enforcement on top.
- **Not the structural trust convention** — [PROMPT_ARCHITECTURE.md](PROMPT_ARCHITECTURE.md)
  §9; this doc enforces the response when data tries to be instruction.
- **Not the HITL gate's placement or wait mechanics** — AGENT §8 / WORKFLOW §5;
  this doc owns only the approval *authorization* model.
- **Not compliance certification** — SOC 2 / ISO / regulatory attestation
  processes are organizational, not architectural.
- **Not a secrets manager or dependency scanner** — the platform *uses* org
  standard tooling; it does not reimplement it.

## 11. References

**Primary (official)**

- OWASP GenAI Security Project — LLM Top 10 (2025) & Agentic Security Initiative
  (Agentic AI: Threats and Mitigations, T1–T15) — https://genai.owasp.org/
- OpenAI — Safety Best Practices — https://platform.openai.com/docs/guides/safety-best-practices
- Model Context Protocol — Security Best Practices (confused deputy, token
  passthrough, tool-annotation trust) — https://modelcontextprotocol.io

**Secondary (design rationale)**

- Microsoft — AI security guidance & Prompt Shields (input-classification pattern,
  cited as a pattern, not a mandated product) — https://learn.microsoft.com/security/ai
- NIST — AI Risk Management Framework (governance framing only) —
  https://www.nist.gov/itl/ai-risk-management-framework
