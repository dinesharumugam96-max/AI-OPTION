# Logging & Telemetry

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

This document owns **telemetry**: the trace/metric/log schema the platform
emits, the GenAI-specific conventions it follows, content-capture policy,
alerting derived from committed SLOs, and retention. Parent **Principle 5**
("observability by default — you cannot debug what you did not record") is
implemented here.

**Telemetry-shaped debts it discharges:**

- **[EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md) §6** defined *where* telemetry
  is emitted (one trace per turn, spans per stage, usage from provider fields,
  versions stamped, `stop_reason` verbatim). This doc defines the **schema** those
  emissions follow: span names, attribute keys, metric instruments (§3, §5).
- **[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §2**'s NFR table names a "Measured by"
  column (synthetic probes, spans, SLO dashboards, burn-rate alerts). This doc
  specifies those measurements and the alert rules on them (§5, §6).
- **Cost as a first-class metric** (AI_ARCHITECTURE §7, SYSTEM_DESIGN §6). This
  doc defines the token/cost instruments and their dimensions (§5).
- Quantities siblings marked "monitored" (RAG §3 staleness lag, RAG §8
  ACL-propagation lag, VECTOR_DATABASE §7 revisit triggers, WORKFLOW §7 poison
  runs, MEMORY §8 quarantine) each get a home: metric name, type, alert (§5, §6).

**Boundaries:** what each budget/SLO *is* → the owning docs (SYSTEM_DESIGN §2/§6,
AGENT §4/§7) — **this doc measures and alerts; it sets no targets**. The run
record as a replay artifact → [EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md) §6
owns it; this doc owns the **trace** and its correlation to the record (via
`request_id`, not duplicated). **Audit logging** (who did what, tamper-evidence)
→ [SECURITY.md](SECURITY.md) *(planned — not yet authored; the audit/enforcement
half of every boundary below is a forward dependency on it)*; the
telemetry-vs-audit line is drawn in §4/§7. Eval
metrics (recall@k, faithfulness) → [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) §6
owns their definition; this doc only transports and dashboards them.

## 2. Telemetry Model

Three signals, each with one job:

- **Traces** — per-request causality; the **debugging** surface. One trace per
  turn ([EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md) §6).
- **Metrics** — pre-aggregated aggregates; the **SLO/alerting** surface. Never
  sampled, so cost and latency stay complete even when traces are sampled (§7) —
  **derive cost from metrics, never from sampled spans**.
- **Logs** — discrete structured events; the **narrative** surface.

**Correlation rules:** every log line emitted in a request context carries
`trace_id`; `request_id` joins the trace to the run record (EXECUTION §6). Logs
are **structured JSON only**. **OpenTelemetry (OTel)** is the vendor-neutral
emission layer — emit once, route anywhere via the **Collector**, so the backend
is swappable.

```mermaid
flowchart LR
    SVC["Platform services<br/>gateway · orchestration · workers"] --> SDK["OTel SDK<br/>(head sampling)"]
    SDK -->|OTLP| COL["OTel Collector<br/>tail sampling · batching · redaction"]
    COL --> TR[("Traces backend")]
    COL --> ME[("Metrics backend")]
    COL --> LO[("Logs backend")]
    COL --> EV[("Eval store<br/>RAG §6 metrics")]
```

Ecosystem LLM-trace UIs like **(LangSmith)** / **(Langfuse)** are cited as
reference patterns for span-tree UX; adoption is not mandated — the OTel-native
Collector is the contract.

## 3. Trace Schema — the GenAI Conventions

> **Honesty rule.** The OTel **GenAI semantic conventions are in *Development*
> (experimental) status — not Stable** — and were moved (2026) to the
> `open-telemetry/semantic-conventions-genai` repo. The platform **pins an
> explicit `semantic-conventions-genai` release** and expects breaking renames;
> attribute names below are current-as-pinned, not frozen.
>
> **Decision needed:** the concrete pinned release (baseline ~semconv v1.37) —
> re-verify the §3 attribute table against it on every bump.

**Sync turn** — the span tree mirrors [EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md) §3:

```
turn (root)                        platform.request_id, platform.tenant_id
├─ admission                       quota check
├─ context.load                    memory + session read
├─ prompt.assembly                 platform.prompt_version
├─ chat {model}                    (OTel GenAI) gen_ai.* — the model call
│   └─ execute_tool {tool}         one child per tool call (parallel = siblings)
├─ post_process                    schema/citation checks
└─ (emission is best-effort, never blocks the response)
```

**Async run** — WORKFLOW steps are spans under a run-root trace. A **durable wait
(HITL approval, a 3-day timer) cannot be one open span** — spans are not held
across process restarts. The pattern: **close the pre-wait span, emit a span
link + a resume event, and open a new span on resume**, joined by `request_id`.
The trace is a linked chain across the gap, not a single long span.

**Attribute conventions** — `gen_ai.*` where the convention covers it,
`platform.*` where it does not (committed field names kept as the leaf):

| Attribute | On which spans | Source of truth |
|---|---|---|
| `gen_ai.provider.name` | `chat` | (OTel GenAI) — `gen_ai.system` is **deprecated**; accept both |
| `gen_ai.operation.name` | `chat`, `execute_tool` | (OTel GenAI) |
| `gen_ai.request.model` / `gen_ai.response.model` | `chat` | (OTel GenAI); model id per EXECUTION §6 |
| `gen_ai.usage.input_tokens` / `gen_ai.usage.output_tokens` | `chat` | (OTel GenAI) — from provider usage (EXECUTION §6); *not* legacy `prompt/completion_tokens` |
| `gen_ai.response.finish_reasons` | `chat` | (OTel GenAI) |
| `platform.stop_reason` | `chat`, root | **verbatim** provider value, never normalized (EXECUTION §6 / DATA_MODEL §4) |
| `platform.termination_reason` | root | DATA_MODEL §4 (enum) / AGENT §4 (exit reasons) — `success\|max_iterations\|budget\|aborted` (distinct from `stop_reason`) |
| `platform.tenant_id` | all | DATA_MODEL §2 |
| `platform.prompt_version` | assembly, root | PROMPT §6 |
| `platform.tool_versions` | `execute_tool`, root | TOOL §8 |
| `platform.request_id` | all (trace ↔ run-record join) | EXECUTION §6 |
| `platform.budget.tokens_consumed` | root, at termination | AGENT §4 |

`platform.stop_reason` and `platform.termination_reason` are **different
quantities** — the raw provider reason vs. the platform's loop-exit reason — and
are never merged.

## 4. Content Capture Policy

Full prompt/completion capture is the **single most useful debugging signal** and
a **tenant-data liability** — it directly conflicts with the
[DATA_MODEL.md](DATA_MODEL.md) §8 classification/never-persist rules and the
[MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md) §8 sensitive-attribute denylist.
The policy resolves the tension by tier:

- **Metadata always.** Token counts, versions, latencies, `stop_reason`,
  finish reasons — never sensitive, always on.
- **Content OFF by default in production.** Enabled **per-tenant / per-incident**
  only, with consent and a short TTL, and **always through the DATA_MODEL §8
  redaction/classification pass** — the never-persist denylist (credentials,
  payment data, special-category personal data) is scrubbed before any span or
  event is exported. Captured content inherits the same `classification` tags and
  **RTBF obligations** as any stored data (DATA_MODEL §8, MEMORY §7).
- **Dev/stage** against **synthetic data**: unrestricted capture.

**(OTel GenAI)** content capture is opt-in via
`OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` (modes `NO_CONTENT`
[default], `SPAN_ONLY`, `EVENT_ONLY`, `SPAN_AND_EVENT`); content rides the
consolidated event `gen_ai.client.inference.operation.details` or the
`gen_ai.input.messages` / `gen_ai.output.messages` span attributes. The platform default
is `NO_CONTENT` in production.

**Record vs. trace division:** the **run record** (EXECUTION §6) holds what
*replay* needs under DATA_MODEL governance; **traces hold pointers
(`request_id`), not copies** of prompt/completion content. Quarantined
(MEMORY §8) or `trust=untrusted` content is never laundered into a trusted signal
by being logged.

## 5. Metrics & Instruments

Every quantity a sibling marked "monitored" is homed here **once**, with its
target owner cited. **This doc owns no targets.** Config knobs (chunk size, HNSW
`M`) *drive* these metrics but are inputs, not instruments.

| Metric | Type | Dimensions | Feeds / owner of target |
|---|---|---|---|
| `platform.turn.ttft` | histogram (s) | model, tenant_id, mode | TTFT SLO — SYSTEM_DESIGN §2 (span: accept→first token) |
| `platform.turn.duration` | histogram (s) | model, tenant_id | total-completion SLO — SD §2 (task-dependent target) |
| `platform.request.duration` | histogram (s) | route | non-streaming latency — SD §2 |
| `gen_ai.client.operation.duration` | histogram (s) | provider, model | model-call latency — (OTel GenAI) |
| `platform.request.count` | counter | tenant_id, status | request throughput — SD §2 |
| `platform.tokens.usage` | counter ({token}) | tenant_id, model, prompt_version, token_type | **cost** + TPM budget — SD §6 (recorded **even on failed turns**; from provider usage, not re-counted) |
| `gen_ai.client.token.usage` | histogram ({token}) | provider, model, gen_ai.token.type | (OTel GenAI) token distribution |
| `platform.provider.tpm_headroom` | gauge (ratio) | provider | ≤ 70% TPM budget — SD §6 |
| `platform.queue.depth` | gauge | queue | **autoscale signal** — SD §3 (not CPU) |
| `platform.tokens.inflight_throughput` | gauge | — | autoscale signal — SD §3 |
| `platform.cache.hit_ratio` | gauge | model | cost — AI §7 |
| `platform.run.termination.count` | counter | termination_reason, mode | AGENT §4 — **`budget` is a qualified success, not an error** |
| `platform.loop.detected.count` | counter | — | AGENT §8 (3 identical calls) |
| `platform.tool.errors.count` | counter | tool, error_class | TOOL §6 (`retryable\|terminal\|needs-human`) |
| `platform.tool.duration` | histogram (s) | tool | TOOL §5 (30 s timeout) |
| `platform.sandbox.breach.count` | counter | breach_type | TOOL §7 |
| `platform.provider.errors.count` | counter | provider, code | SD §4 (429/5xx) |
| `platform.provider.fallback.count` | counter | from, to | AI §5 |
| `platform.retrieval.staleness_lag` | gauge (s) | source_type | RAG §3 (≤ 15 min / ≤ 24 h placeholders) |
| `platform.acl.propagation_lag` | gauge (s) | source | RAG §8 — **security metric** (≤ 24 h) |
| `platform.vector.query.duration` | histogram (s) | index | VECTOR_DATABASE §7 (~150 ms sub-budget placeholder) |
| `platform.vector.recall_under_filter` | gauge | index | VECTOR_DATABASE §4/§7 (vs RAG §6 target) |
| `platform.vector.index.footprint_ratio` | gauge (ratio) | index, instance | VECTOR_DATABASE §7 (index footprint vs instance RAM — revisit trigger) |
| `platform.vector.partition.count` | gauge | instance | VECTOR_DATABASE §7 (tenant/partition count — revisit trigger) |
| `platform.workflow.poison_quarantine.count` | counter | worker | WORKFLOW §7 (3 failures) |
| `platform.workflow.approval.pending` | gauge | — | WORKFLOW §5 (24 h wait) |
| `platform.memory.quarantine.count` | counter | reason | MEMORY §8 |
| `platform.rtbf.cascade.pending` | gauge | store | MEMORY §7 (deletion incomplete until cascade confirms) |

RAG §6 eval metrics (recall@k, faithfulness) are **transported and dashboarded**
here, defined and owned there.

**High-cardinality discipline.** `tenant_id` is a **bounded** dimension (finite
tenants). **`user_id` is NEVER a metric dimension** — unbounded cardinality would
explode the metric store, and per-user aggregates are a privacy exposure.
`user_id` belongs on **traces** (debuggable, sampled, access-controlled), not
metrics. `model`, `prompt_version`, `termination_reason`, `error_class` are
low-cardinality and safe.

## 6. Alerting & SLO Mechanics

Alerts derive **only** from committed SLOs (SYSTEM_DESIGN §2) and the §5 catalog —
**no orphan alert without an owning target.** Symptom-based (SLO burn) → **page**;
cause-based (a lag, a quarantine) → **ticket**.

**Burn-rate alerting** implements SYSTEM_DESIGN §2's multi-window rule (error
budget 0.1%/month, owned there): a **fast-burn** condition pages; a **slow-burn**
condition tickets. The windows below are the one legitimate new-number class
(alerting *mechanics*), flagged as placeholders — the *budget* is not ours.

| Alert | Condition | Severity | Runbook owner |
|---|---|---|---|
| SLO fast-burn | error budget burned fast over short **and** long window (placeholder 5 min + 1 h) | page | SYSTEM_DESIGN §2 |
| SLO slow-burn | budget burned steadily (placeholder 6 h + 24 h) | ticket | SYSTEM_DESIGN §2 |
| TPM headroom breach | `tpm_headroom` > 70% sustained | ticket → page | SYSTEM_DESIGN §6 |
| Retrieval staleness breach | `staleness_lag` > budget | ticket | RAG §3 |
| ACL-propagation breach | `acl_propagation_lag` > 24 h | page (**security**) | RAG §8 / SECURITY.md |
| Vector p95 over sub-budget | sustained over the §7 sub-budget | ticket (**revisit trigger**) | VECTOR_DATABASE §7 |
| Vector recall under target | `recall_under_filter` < RAG §6 target | ticket (**revisit trigger**) | VECTOR_DATABASE §7 |
| Vector count / memory | footprint > threshold | ticket (**revisit trigger**) | VECTOR_DATABASE §7 |
| Tenant/partition count | > threshold | ticket (**revisit trigger**) | VECTOR_DATABASE §7 |
| Poison-run spike | `poison_quarantine.count` rising | page | WORKFLOW §7 |
| Memory quarantine spike | `memory.quarantine.count` rising | ticket (**security**) | MEMORY §8 |
| Tool error rate | `tool.errors.count` by class over baseline | ticket | TOOL §6 |
| Provider errors/fallback | `provider.errors`/`fallback.count` spike | ticket | SYSTEM_DESIGN §4 / AI §5 |

Every VECTOR_DATABASE §7 revisit trigger and every RAG §3 budget is a **named
alarm**, not a dashboard someone must remember to check. **`termination_reason =
budget` must not be counted as an error** — it is a qualified success (200,
partial output) and counting it as failure would inflate burn.

> **Decision needed:** the burn-rate windows and per-alert severities above are
> placeholders — set with Platform SRE against the committed budget.

## 7. Sampling & Retention

**Head vs. tail sampling.** Head sampling (in the SDK) decides early and cheaply
but cannot see a whole trace. **Tail sampling requires the Collector** — a
stateful component that buffers spans by `trace_id` (decision wait — OTel
Collector default ~30 s) and
therefore needs **all spans of a trace routed to the same collector instance**
(trace-ID-aware load balancing). This is a hard architectural requirement for the
next rule:

- **Always sampled (tail):** error traces, budget/max-iteration terminations,
  HITL-gated runs, and quarantine events — the traces worth keeping are decided
  *after* the outcome is known, which only tail sampling can do.
- **Healthy-path traces:** sampled **down** (placeholder 5%).
- **Metrics: never sampled** — §5 aggregates stay complete.

**Retention tiers** (placeholders — the audit trail is exempt):

| Tier | Placeholder retention |
|---|---|
| Traces | short (e.g. 7–30 days) |
| Metrics | aggregated, long (e.g. 13 months) |
| Captured content (§4) | shortest — per-incident TTL |

**Telemetry is not the audit trail.** Telemetry is **sampled, expiring,
best-effort, and non-blocking** (EXECUTION §3 marks emission "never blocks the
response"). The **audit trail** is **complete, durable, and tamper-evident**,
resting on the immutable/append-only records of [DATA_MODEL.md](DATA_MODEL.md)
§2/§3 (retained per compliance, SYSTEM_DESIGN §5) and owned by
[SECURITY.md](SECURITY.md). Different consumers, guarantees, and retention — this
doc stays on the telemetry side and never becomes the system of record.

> **Decision needed:** all retention windows and the healthy-path sampling rate
> are placeholders — set with Platform SRE and, for content, legal/compliance.

## 8. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Emission layer | Vendor-native agents · **OTel + Collector** | **OTel + Collector** | Vendor-neutral; emit once, route anywhere; backend swappable | Collector is infra to run |
| Content capture default | On · **off in prod** | **Off (NO_CONTENT), opt-in per incident** | Prompt/completion is a tenant-data liability (DATA_MODEL §8, MEMORY §8) | Less debugging signal by default |
| Sampling | Head only · **head + tail** | **Tail-sample outcomes, head-sample healthy path** | Keep every error/budget/HITL/quarantine trace; shed healthy noise | Requires stateful Collector + trace-ID routing |
| Cost source | Sampled spans · **metrics** | **Metrics (never sampled)** | Cost/quota must be complete even when traces are sampled | Cost not reconstructable from a single sampled trace |
| `user_id` in metrics | Allowed · **excluded** | **Excluded (traces only)** | Cardinality explosion + privacy | No per-user metric aggregates |
| `stop_reason` handling | Normalize to a house enum · **verbatim** | **Verbatim** | EXECUTION §6 / DATA_MODEL §4 require the raw provider value | Two vocabularies (Anthropic/OpenAI) on one attribute |
| Alert provenance | Ad-hoc alerts · **SLO/catalog-derived only** | **No orphan alerts** | Every alert traces to an owning target | New signals need a homed metric first |

## 9. Non-Goals

- **Not target-setting** — SLOs and budgets are SYSTEM_DESIGN §2/§6, AGENT §4/§7;
  this doc measures and alerts, it sets nothing.
- **Not the audit trail** — complete, durable, tamper-evident audit is
  [SECURITY.md](SECURITY.md) on DATA_MODEL §2/§3 immutable records; telemetry is
  sampled and expiring.
- **Not the run record** — replay/debug state is [EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md)
  §6; traces correlate to it via `request_id`, not duplicate it.
- **Not eval definition** — recall@k/faithfulness are [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md)
  §6; this doc only transports/dashboards them.
- **Not enforcement** — scrubbing, access-control-by-classification, and RTBF
  *execution* are [SECURITY.md](SECURITY.md); this doc honors the tags.
- **Not a system of record** — emission is best-effort and never blocks a
  response.

## 10. References

**Primary (official)**

- OpenTelemetry Docs — https://opentelemetry.io/docs/
- OpenTelemetry Specification — https://opentelemetry.io/docs/specs/
- OpenTelemetry GenAI Semantic Conventions (`gen_ai.*` attributes, spans, token
  metrics; **Development/experimental** status; moved to
  `open-telemetry/semantic-conventions-genai`) —
  https://opentelemetry.io/docs/specs/semconv/gen-ai/

**Secondary (design rationale)**

- Microsoft Azure Well-Architected — observability guidance —
  https://learn.microsoft.com/azure/well-architected/operational-excellence/observability
- LangSmith / Langfuse — LLM-native trace UX (patterns cited; adoption not
  mandated) — https://docs.smith.langchain.com · https://langfuse.com/docs
