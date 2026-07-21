# Data Model — Entities & Contracts

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

This is the **vocabulary document.** When a sibling says "run record," "chunk,"
or "session," this doc defines what that word denotes — its shape, identity,
relationships, and validation contract. In DDD terms (cited as concept only) it
is the platform's **ubiquitous language**, written down as entities.

**Collected debts** it is the owner of:

- **[MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md)** deferred memory *schemas*
  here (types, scope fields, supersession pointers); its *behavior* (write/read
  paths, TTLs) stays there.
- **[RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md)** deferred document/chunk *shapes*
  here (metadata, ACL tags, embedding-version fields); *chunking policy* stays
  there.
- Shared identifiers and records referenced across docs — `session_id`,
  `tenant_id`, `prompt_version`, idempotency keys, recorded intents, run records
  — get **one canonical definition** each here.

**Boundaries:** storage infra (replication, consistency, backup) →
[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §5 (this doc says *what* is stored, not *how*
it is kept safe); vector index mechanics → [VECTOR_DATABASE.md](VECTOR_DATABASE.md)
(this doc defines the embedding *record*, not the index); store-per-entity is
**inherited** from SYSTEM_DESIGN §5's role assignment (relational = truth,
vector = derived, cache = disposable) and restated per entity, not re-argued;
lifecycle *durations* (TTLs, deletion triggers) belong to the owning docs — this
doc defines only the *fields* lifecycle needs (timestamps, status enums,
supersession pointers). If a section states a TTL or a write path, it has leaked
scope.

## 2. Modeling Conventions

Every entity obeys these rules:

- **Identity.** IDs are **sortable, type-prefixed** (ULID / UUIDv7-style):
  `run_…`, `msg_…`, `chk_…`. Sortability gives index locality and time-ordering;
  the prefix makes an ID self-describing in a log or trace. **Natural keys
  (emails, external refs) are never identity** — they are ordinary, mutable
  fields.
- **Multi-tenancy.** `tenant_id` is present and **non-optional on every
  persisted entity** — the field-level face of the isolation guarantees in
  [MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md) §6/§8,
  [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) §8, and
  [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §5. No row is unscoped.
- **Timestamps.** `created_at` always; `updated_at` where mutable. Where both a
  real-world time and a persistence time exist, they are separate fields
  (`event_time` vs. `created_at`).
- **Immutability posture: append-preferred.** Events, messages, run records,
  action records, and intents are **immutable once written**. Mutable facts
  (memory) use **supersession pointers** (`superseded_by`), never in-place edits
  — consistent with the MEMORY §5/§7 audit stance.
- **Schema evolution.** Field changes are additive / expand-then-contract
  (inherits [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7, [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md)
  §8); every persisted record carries **`schema_version`**.
- **(Pydantic) is the single validation layer** at every boundary, with the
  strict/lax choice set per boundary: **API-in → strict** (no silent coercion of
  untrusted client input); **tool-results-in → strict** (tool/MCP output is
  untrusted, [TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md) §6); **checkpoint-restore
  → lax coercion, additive-tolerant** (internally produced, must accept older
  `schema_version` records during evolution).

**Canonical shared identifiers:**

| Identifier | Denotes | Canonical entity |
|---|---|---|
| `tenant_id` | Isolation scope | Tenant (§3) |
| `user_id` | A principal (human/service) | User (§3) |
| `session_id` | One conversation | Session (§3) |
| `message_id` | One turn | Turn/Message (§3) |
| `run_id` | One execution of a turn | Run (§4) |
| `prompt_version` | Version of the assembled prompt | stamped on Run; owned by PROMPT §6 |
| `idempotency_key` | Dedup key for one side effect | SideEffectIntent (§4) |
| "recorded intent" | Intent/outcome pair | SideEffectIntent (§4) |
| "run record" | A Run row + its Steps/Intents | Run aggregate (§4) |
| `schema_version` | Record shape version | every entity (§2) |

## 3. Entity Catalog — Conversation Domain

```mermaid
erDiagram
    TENANT ||--o{ USER : has
    TENANT ||--o{ SESSION : scopes
    USER ||--o{ SESSION : owns
    SESSION ||--o{ TURN : contains
    TURN ||--o{ ATTACHMENT : references
```

**Store (SYSTEM_DESIGN §5):** all relational (truth); live Session/Turn state is
also cached (disposable copy).

**Tenant** (`tenant_` )

| Field | Type | Req | Notes |
|---|---|---|---|
| tenant_id | id | ✓ | PK |
| name | str | ✓ | |
| created_at | ts | ✓ | |
| schema_version | int | ✓ | |

**User / Principal** (`usr_`)

| Field | Type | Req | Notes |
|---|---|---|---|
| user_id | id | ✓ | PK |
| tenant_id | id | ✓ | |
| kind | enum | ✓ | `human` \| `service` |
| external_ref | str | ✗ | natural key — never identity |
| created_at, schema_version | — | ✓ | |

**Session** (`sesn_`)

| Field | Type | Req | Notes |
|---|---|---|---|
| session_id | id | ✓ | PK |
| tenant_id, user_id | id | ✓ | |
| title | str | ✗ | |
| status | enum | ✓ | `active` \| `closed` — boundaries/resumption owned by MEMORY §4 |
| last_activity_at | ts | ✓ | drives inactivity boundary (behavior: MEMORY §4) |
| created_at, updated_at, schema_version | — | ✓ | |

**Turn / Message** (`msg_`) — *immutable, append-only*

| Field | Type | Req | Notes |
|---|---|---|---|
| message_id | id | ✓ | PK |
| session_id, tenant_id | id | ✓ | |
| role | enum | ✓ | `system` \| `user` \| `assistant` \| `tool` |
| content | json | ✓ | text or structured blocks |
| trust | enum | ✓ | `trusted` \| `untrusted` — trust tag, PROMPT §9 (user/tool content = untrusted) |
| provenance | str | ✗ | origin: `user`/`model`/`tool:<name>`/`retrieval` (TOOL §6) |
| tool_call_id | str | ✗ | links a `tool`-role result to its call |
| event_time | ts | ✗ | when it occurred, if ≠ record time |
| created_at, schema_version | — | ✓ | record time |

**Attachment** (`att_`) — reference/handle, never the blob (TOOL §6)

| Field | Type | Req | Notes |
|---|---|---|---|
| attachment_id | id | ✓ | PK |
| message_id, tenant_id | id | ✓ | |
| kind | enum | ✓ | `image` \| `file` \| `audio` |
| ref | str | ✓ | URI/handle to the payload (blob lives elsewhere) |
| media_type, size_bytes | — | ✗ | |
| created_at, schema_version | — | ✓ | |

## 4. Entity Catalog — Execution Domain

```mermaid
erDiagram
    SESSION ||--o{ RUN : triggers
    RUN ||--o{ STEP : records
    RUN ||--o{ SIDE_EFFECT_INTENT : logs
    RUN ||--o{ CHECKPOINT : snapshots
    RUN ||--o{ APPROVAL_REQUEST : gates
    STEP ||--o| SIDE_EFFECT_INTENT : produces
```

**Store (SYSTEM_DESIGN §5):** all relational (truth) — this is durable execution
state, not memory.

**Run** (`run_`) — the run record

| Field | Type | Req | Notes |
|---|---|---|---|
| run_id | id | ✓ | PK |
| tenant_id, session_id | id | ✓ | |
| origin_message_id | id | ✗ | the turn that started it |
| mode | enum | ✓ | `sync` \| `async` — EXECUTION §2 verbatim |
| status | enum | ✓ | `queued`\|`running`\|`waiting`\|`completed`\|`failed`\|`compensating`\|`cancelled` — **WORKFLOW §3 states verbatim** |
| termination_reason | enum | ✗ | `success`\|`max_iterations`\|`budget`\|`aborted` — AGENT §4 |
| stop_reason | str | ✗ | provider value recorded **verbatim, not normalized** (EXECUTION §6) |
| model | str | ✗ | model id (stamped, EXECUTION §6) |
| prompt_version | str | ✗ | PROMPT §6 |
| tool_versions | json | ✗ | tool→version map (TOOL §8) |
| usage | json | ✗ | provider token usage (EXECUTION §6) |
| trace_id | str | ✗ | one trace per turn (EXECUTION §6) |
| created_at, updated_at, schema_version | — | ✓ | |

**Step / ActionRecord** (`step_`) — *immutable; recorded results, WORKFLOW §2*

| Field | Type | Req | Notes |
|---|---|---|---|
| step_id | id | ✓ | PK |
| run_id, tenant_id | id | ✓ | |
| seq | int | ✓ | position in the run |
| action_type | enum | ✓ | `model_call` \| `tool_call` \| `retrieval` |
| recorded_result | json | ✗ | reused on resume, never re-executed (WORKFLOW §2) |
| status | enum | ✓ | `ok` \| `error` |
| created_at, schema_version | — | ✓ | |

**SideEffectIntent** (`sei_`) — the recorded-intent pair (WORKFLOW §4)

| Field | Type | Req | Notes |
|---|---|---|---|
| intent_id | id | ✓ | PK |
| run_id, tenant_id | id | ✓ | |
| step_id | id | ✗ | producing step |
| idempotency_key | str | ✓ | dedup key (WORKFLOW §4, SYSTEM_DESIGN §4) |
| args_hash | str | ✓ | integrity of the intended call |
| outcome | json | **nullable** | `null` **= UNKNOWN** (intent written, outcome not) — WORKFLOW §4 |
| outcome_at | ts | ✗ | set when outcome recorded |
| created_at, schema_version | — | ✓ | intent time |

> The **UNKNOWN** state is *derived*, not stored: an intent row whose `outcome IS
> NULL` on resume. Reconciliation behavior is WORKFLOW §4; this doc only shapes the
> row that makes it detectable.

**Checkpoint** (`chk_`) — *append-only; latest `seq` is the resume point*

| Field | Type | Req | Notes |
|---|---|---|---|
| checkpoint_id | id | ✓ | PK |
| run_id, tenant_id | id | ✓ | |
| seq | int | ✓ | |
| payload | json/blob | ✓ | **opaque** — contents owned by WORKFLOW |
| schema_version | int | ✓ | round-trip/compat test target (WORKFLOW §8) |
| created_at | ts | ✓ | |

**ApprovalRequest** (`apr_`) — HITL gate as data (AGENT §8 / WORKFLOW §5)

| Field | Type | Req | Notes |
|---|---|---|---|
| approval_id | id | ✓ | PK |
| run_id, tenant_id | id | ✓ | |
| requested_action | json | ✓ | the irreversible action awaiting approval (TOOL §3) |
| decision | enum | ✓ | `pending`\|`approved`\|`rejected`\|`expired` — never auto-`approved` (WORKFLOW §5) |
| approver, decided_by | str | ✗ | user_id or role |
| expires_at | ts | ✓ | timeout instant (duration owned by WORKFLOW §5) |
| decided_at | ts | ✗ | |
| created_at, schema_version | — | ✓ | |

## 5. Entity Catalog — Knowledge Domain

```mermaid
erDiagram
    SOURCE_DOCUMENT ||--o{ CHUNK : split_into
    CHUNK ||--o{ EMBEDDING_RECORD : embedded_as
    MEMORY_ENTRY ||--o| MEMORY_ENTRY : superseded_by
    MEMORY_ENTRY ||--o| EMBEDDING_RECORD : searchable_via
```

**Store (SYSTEM_DESIGN §5):** SourceDocument = relational truth (+ raw blob by
ref); Chunk = **derived, rebuildable** (re-chunk from source); EmbeddingRecord =
**vector, derived**; MemoryEntry = relational truth (+ derived embedding for
search).

**SourceDocument** (`doc_`)

| Field | Type | Req | Notes |
|---|---|---|---|
| source_id | id | ✓ | PK (RAG §3 `source_id`) |
| tenant_id | id | ✓ | |
| uri | str | ✓ | origin location |
| acl | json | ✓ | access tags (RAG §8) |
| content_hash | str | ✓ | drives incremental upsert (RAG §3) |
| created_at, updated_at, schema_version | — | ✓ | |

**Chunk** (`chnk_`) — *derived/rebuildable; chunking policy owned by RAG §3*

| Field | Type | Req | Notes |
|---|---|---|---|
| chunk_id | id | ✓ | PK |
| source_id, tenant_id | id | ✓ | |
| content | text | ✓ | |
| section_path | str | ✗ | structure-aware position (RAG §3) |
| token_count | int | ✗ | |
| acl | json | ✓ | inherited from source (RAG §8) |
| embedding_model_version | str | ✓ | version tag (RAG §3) |
| content_hash, created_at, schema_version | — | ✓ | |

**EmbeddingRecord** (`emb_`) — the record [VECTOR_DATABASE.md](VECTOR_DATABASE.md) indexes

| Field | Type | Req | Notes |
|---|---|---|---|
| embedding_id | id | ✓ | PK |
| chunk_id | id | ✗ | source for a chunk embedding |
| memory_id | id | ✗ | source for a memory embedding |
| tenant_id | id | ✓ | |
| model_version | str | ✓ | keyed to (source + model version) |
| vector | float[] | ✓ | derived data; index mechanics → VECTOR_DATABASE.md |
| dim | int | ✓ | |
| created_at, schema_version | — | ✓ | |

**MemoryEntry** (`mem_`) — long-term memory; behavior owned by MEMORY §5–§8

| Field | Type | Req | Notes |
|---|---|---|---|
| memory_id | id | ✓ | PK |
| tenant_id, user_id | id | ✓ | scope fields (MEMORY §6) |
| scope | enum | ✓ | `user` \| `tenant` (per-user default; tenant-shared opt-in, MEMORY §6) |
| type | enum | ✓ | `episodic` \| `semantic` \| `procedural` — **MEMORY §3 taxonomy** |
| content | text | ✓ | |
| confidence | float | ✗ | consolidation input (MEMORY §5) |
| status | enum | ✓ | `active` \| `superseded` |
| superseded_by | id | ✗ | pointer, not in-place edit (MEMORY §5/§7) |
| quarantined | bool | ✓ | untrusted-derived; not retrievable until validated (MEMORY §8) |
| last_verified_at | ts | ✗ | staleness field (re-verification behavior: MEMORY §7) |
| created_at, updated_at, schema_version | — | ✓ | |

> MEMORY §3's fourth type, **short-term/working**, is *not* a MemoryEntry — it is
> modeled as Session + Turn (§3). The enum here is the three long-term types only,
> matching where MEMORY §3 maps each type's store.

## 6. Cross-Domain Relationships & Aggregates

```mermaid
erDiagram
    TENANT ||--o{ USER : ""
    TENANT ||--o{ SESSION : ""
    SESSION ||--o{ TURN : ""
    SESSION ||--o{ RUN : ""
    RUN ||--o{ STEP : ""
    RUN ||--o{ SIDE_EFFECT_INTENT : ""
    RUN ||--o{ CHECKPOINT : ""
    RUN ||--o{ APPROVAL_REQUEST : ""
    SOURCE_DOCUMENT ||--o{ CHUNK : ""
    CHUNK ||--o{ EMBEDDING_RECORD : ""
    USER ||--o{ MEMORY_ENTRY : ""
    TURN ||--o| MEMORY_ENTRY : "may cite"
```

**Aggregate boundaries** (DDD, cited as concept) — the unit of consistency and
cascade:

- **Session** owns its **Turns/Attachments**.
- **Run** owns its **Steps, Intents, Checkpoints, ApprovalRequests**.
- **SourceDocument** owns its **Chunks** (and Chunks own their EmbeddingRecords).

**Deletes cascade *within* an aggregate.** Deleting a SourceDocument removes its
Chunks and their embeddings; deleting a Run removes its Steps and Checkpoints.

**References *across* aggregates are by ID only — no cross-aggregate FK
cascade.** A Turn that "cites" a MemoryEntry holds `memory_id`, not a foreign-key
cascade. This means cross-aggregate references **may dangle**: a MemoryEntry can
be deleted (right-to-be-forgotten, MEMORY §7) while a Turn still references it.
**Readers must tolerate a dangling reference** — resolve-or-omit, never assume
the target exists. This is deliberate: RTBF deletion must not be blocked by, or
cascade destructively into, an immutable conversation record.

> **Decision needed:** whether dangling cross-aggregate references are swept by a
> background reconciler or left inert (resolved lazily at read). Both are valid;
> the choice is an ops-cost vs. read-complexity trade.

## 7. Validation & Interchange Contracts

- **(Pydantic) models are the internal source of truth.** Every entity above is a
  Pydantic model; validation happens at each boundary (§2).
- **(JSON Schema) is generated *from* the models**, one direction only. External
  contracts consume the generated schema — API payloads
  ([AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) §5 provider adapters / the API layer),
  tool input schemas ([TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md) §2 strict
  schemas), and structured outputs ([PROMPT_ARCHITECTURE.md](PROMPT_ARCHITECTURE.md)
  §5). **A hand-edited schema drifting from the model is the failure mode this
  rule forbids** — regenerate, never fork.
- **Checkpoint round-trip guarantee.** A Checkpoint `payload` serialized under one
  `schema_version` must deserialize under the next — an automated
  serialize→restore test enforces the expand-then-contract compatibility that
  [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md) §8 depends on for in-flight-run
  survival across deploys.

Because models generate schemas and schemas gate every boundary, an entity change
propagates to the API contract, the tool contract, and the structured-output
contract from **one edit** — the point of a single validation layer.

## 8. Sensitive Data Classification

Classification is **per-field, not per-table** — one table routinely mixes
`public` and `restricted` columns.

- **`classification` enum per field:** `public` \| `internal` \| `confidential`
  \| `restricted`. Applied as field metadata on the Pydantic model.
- **Never-persisted denylist** (MEMORY §8, as field-level constraints):
  credentials/secrets/tokens, payment data, and special-category personal data
  are **rejected or scrubbed at the validation boundary** before a row is
  written. Modeled as a constraint, so an attempt to set such a field fails
  validation rather than persisting.
- **PII tagging** is metadata that **drives RTBF cascades** (MEMORY §7): a field
  tagged `pii` with an owning `user_id` is what a deletion sweep follows across
  derived copies (e.g., a MemoryEntry and its EmbeddingRecord). **The tags are
  defined here; the deletion *behavior* stays in the owning docs.**

Enforcement of all three — scrubbing, access control by classification, RTBF
execution — is [SECURITY.md](SECURITY.md). This doc supplies the field-level
tags those mechanisms read.

> **Decision needed:** whether `restricted`-class fields additionally require
> envelope encryption at rest beyond the store-level encryption in
> [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §5 — a SECURITY.md call.

## 9. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Identity | Auto-increment · UUIDv4 · sortable type-prefixed (ULID/UUIDv7) | **Sortable, type-prefixed** | Index locality + time order; self-describing in logs; no natural keys | 26-char IDs; generated app-side |
| Mutation | Update-in-place · append + supersede | **Append-preferred; supersession pointers** | Immutable audit trail; matches MEMORY §5/§7 + WORKFLOW recorded results | Reads resolve `superseded_by`; storage grows |
| Validation layer | Schema-first (hand-write) · Pydantic-first (generate) | **Pydantic-first, JSON Schema generated** | One source of truth; no drift across API/tool/output contracts | Consumers depend on generation fidelity |
| Aggregate cascade | Global FK cascade · aggregate-bounded (ID refs across) | **Aggregate-bounded** | Contained deletes; RTBF can't be blocked by an immutable record | Readers must tolerate dangling refs |
| Tenancy | Optional / boundary-only · non-optional on every entity | **Non-optional everywhere** | Field-level isolation; no unscoped row | `tenant_id` denormalized onto every child |
| Classification | Per-table · per-field | **Per-field** | Tables mix sensitivities; RTBF/scrub need precision | More metadata to maintain |
| Chunk/embedding role | Chunk as truth · derived/rebuildable | **Derived** (rebuild from SourceDocument) | Matches SYSTEM_DESIGN §5 (vector = derived) | Rebuild cost on total loss |

## 10. Non-Goals

- **Not storage infrastructure** — replication, consistency, backup are
  [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §5; this doc gives shapes.
- **Not the vector index** — [VECTOR_DATABASE.md](VECTOR_DATABASE.md); this doc
  defines the embedding record.
- **Not lifecycle durations** — TTLs, retention, deletion triggers live in
  MEMORY §7 and SYSTEM_DESIGN §5; this doc defines only the fields they act on.
- **Not behavior** — no write path, read path, or state transition is legislated
  here; enums mirror sibling state machines, they do not define them.
- **Not enforcement** — classification tags are defined here; scrubbing, access
  control, and RTBF execution are [SECURITY.md](SECURITY.md).
- **Not a migration guide** — expand-then-contract is the stated posture; concrete
  migration mechanics are an ops concern.

## 11. References

**Primary (official)**

- Pydantic — models, strict vs. lax coercion, discriminated unions, schema
  generation — https://docs.pydantic.dev
- JSON Schema — interchange contract (ties to TOOL §2 strict schemas, PROMPT §5
  structured outputs) — https://json-schema.org

**Secondary (design rationale)**

- Eric Evans, *Domain-Driven Design* — entities vs. value objects, aggregates,
  bounded contexts, ubiquitous language (concepts cited, not reproduced) —
  https://domainlanguage.com/ddd/
