# API Architecture — The Public Contract

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

This document owns the platform's **public contract** — the northbound API
clients program against: resources, endpoints, interaction styles, versioning,
pagination, edge idempotency, and the error contract. It defines **what the
client sees**; the execution behind it belongs to its siblings.

**Contract-shaped debts it discharges:**

- **[EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md) §7** committed to typed,
  machine-readable errors and left prose to the client — this doc defines the
  **error envelope, code taxonomy, and HTTP mapping** (§7).
- **[EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md) §2**'s sync/async split implies
  two client interaction styles — this doc defines **both wire contracts** and
  how a client discovers which it got (§4).
- **[DATA_MODEL.md](DATA_MODEL.md) §7** generates JSON Schema for API payloads —
  this doc is the **consumer**: payloads *reference* DATA_MODEL entities, never
  redefine them.
- **[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §6**'s per-tenant quotas need an HTTP
  face — this doc defines the **429 contract** (§7).

**Boundaries:** request execution (stages, budgets, streaming mechanics) →
[EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md); entity shapes →
[DATA_MODEL.md](DATA_MODEL.md); authN/authZ *mechanisms* (token formats, scopes)
→ [SECURITY.md](SECURITY.md) (this doc defines only *where* credentials go and
*what* a 401/403 looks like); gateway infra (rate-limit implementation, WAF, TLS)
→ [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7; provider-facing (southbound) wire
formats → [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) §5 — this is the **northbound**
surface, and it mirrors providers only where deliberate (SSE, §4), not
reflexively. This doc **adds no execution behavior**: every behavioral statement
cites the sibling that owns it.

## 2. API Design Principles

1. **Resource-oriented.** The surface is nouns (sessions, runs, documents,
   memories) with standard HTTP verbs. *Rationale:* predictable, cacheable,
   maps to the DATA_MODEL aggregates (§3).
2. **Contract-first, generated.** The OpenAPI spec is **generated from code** —
   **(FastAPI)** from the **(Pydantic)** models that [DATA_MODEL.md](DATA_MODEL.md)
   §7 already generates JSON Schema from, **one direction only**. *Rationale:*
   the published contract cannot drift from the validated types.
3. **Tenant context comes from credentials, never from the payload.** A client
   cannot claim a `tenant_id` in a body or query — it is derived from the
   authenticated principal. *Rationale:* the field-level tenancy of
   [DATA_MODEL.md](DATA_MODEL.md) §2 is only safe if the scope is unforgeable;
   the derivation mechanism is [SECURITY.md](SECURITY.md), enforced per
   MEMORY §6/§8, RAG §8, SYSTEM_DESIGN §5.
4. **Idempotent unsafe writes.** Every state-creating POST accepts an
   `Idempotency-Key` (§5). *Rationale:* clients retry; a retry must not create
   two runs.
5. **Explicit versioning.** The major version is in the URI (`/v1/`); changes
   within it are additive-only (§6). *Rationale:* a client pins a major and is
   never surprised.
6. **Errors are contract.** Error `type` codes are typed, stable, and
   machine-readable (§7); prose is the client's job. *Rationale:* clients branch
   on codes, not on message strings.
7. **Tenant-safe by default.** The API never confirms the existence of another
   tenant's resource — an unauthorized reference is `404`, not `403` (§7).
   *Rationale:* extends the "foreign data is never in scope" posture of RAG §8 to
   the response surface.

## 3. Resource Model & Surface

The resource tree is derived from the [DATA_MODEL.md](DATA_MODEL.md) aggregates.

| Resource | Backing entity (DATA_MODEL §) | Operations | Notes |
|---|---|---|---|
| `sessions` | Session §3 | create, get, list, close | `status` = `active`\|`closed` (§3, MEMORY §4 owns boundaries) |
| `sessions/{id}/turns` | Turn/Message §3 | create (streams), list | create is a **sync** entry point (§4); immutable/append-only |
| `runs` | Run §4 | create (async), get, list, cancel | create returns **202 + run resource** (§4) |
| `runs/{id}/steps` | Step/ActionRecord §4 | list (**read-only**) | recorded results; not client-writable |
| `runs/{id}/approvals` | ApprovalRequest §4 | list, approve, reject | the HITL gate's API face (WORKFLOW §5) |
| `documents` | SourceDocument §5 | create (ingest), get, list, delete | ingestion; chunking policy is RAG §3 |
| `documents/{id}/chunks` | Chunk §5 | list (**read-only**) | derived; listing may lag ingestion (§8) |
| `memories` | MemoryEntry §5 | create, get, list, update, delete | **user-visible CRUD** — MEMORY §8 legibility requirement |

**The two entry points** match [EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md) §2's
dispatch:

```
POST /v1/sessions/{id}/turns     # sync — streams SSE (§4)
POST /v1/runs                    # async — 202 + run resource (§4)
```

`POST /turns` is the interactive path. But EXECUTION §2's dispatch rule —
irreversibility, duration, or durability forces async — means a turn the client
sent expecting a stream may need the async path. The API **upgrades** it:
instead of a stream it returns **`202 Accepted` + a run resource**, and the
client follows the async contract (§4). The client must therefore be prepared
for either response to `POST /turns`.

> **Decision needed:** the 202-upgrade is this doc's API face of EXECUTION §2's
> enqueue-and-handoff (§2 itself specifies no status code). Confirm 202 + `Location:
> /v1/runs/{id}` as the upgrade shape.

## 4. Interaction Styles

**Request/response** — standard JSON for all CRUD (sessions, documents,
memories). Nothing special: `200`/`201`, the entity as body, errors per §7.

**Streaming turn (SSE).** Aligning with the provider ecosystem and consuming the
normalized stream of [EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md) §4. Event
types on the wire:

```
event: delta        # message/token deltas (pass-through, EXECUTION §4)
event: tool_stage   # notice: a tool is running (client shows activity)
: keep-alive        # SSE comment heartbeat during a tool stage (EXECUTION §4)
event: done         # terminal: { stop_reason, usage } (EXECUTION §6)
event: error        # terminal: the §7 error envelope, in-band
```

**In-stream errors.** A stream opens with HTTP `200`, so any failure after the
first byte can only reach the client **as an event**. A terminal failure
(`provider_unavailable` after retries, an aborted turn) closes the stream with
`event: error` carrying the **same §7 envelope** a non-streaming call would get
as a body — one error shape everywhere, only the carrier differs. A
**budget stop is not an `error` event**: it terminates via `event: done` with
`termination_reason: budget` and the partial output already streamed, because a
degraded-but-usable answer is a *qualified success*, not a failure
([AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §4 degradation; §7 note).

```mermaid
sequenceDiagram
    participant C as Client
    participant API as API /v1
    participant EX as Execution pipeline
    C->>API: POST /v1/sessions/{id}/turns (Accept: text/event-stream)
    API->>EX: dispatch sync (EXECUTION §2)
    API-->>C: 200 text/event-stream
    EX-->>C: event: delta (tokens)
    EX-->>C: event: tool_stage  + ": keep-alive"
    EX-->>C: event: delta (tokens)
    EX-->>C: event: done (stop_reason, usage)
```

**Resumability:** sync streams **do not resume**. EXECUTION §7's default on a
mid-stream drop is **restart**, so the API makes **no `Last-Event-ID` promise** —
a dropped stream is re-requested from the start.

**Async run** — the long-running-operation pattern (Microsoft LRO guidance):

```mermaid
sequenceDiagram
    participant C as Client
    participant API as API /v1
    participant WF as Queue / WORKFLOW
    C->>API: POST /v1/runs { session_id, input }
    API-->>C: 202 Accepted + run { status: "queued" }
    API->>WF: enqueue (EXECUTION §2 handoff)
    loop poll
        C->>API: GET /v1/runs/{id}
        API-->>C: 200 run { status: "running" | "waiting" | ... }
    end
    Note over C,API: status "waiting" -> a pending ApprovalRequest
    C->>API: POST /v1/runs/{id}/approvals/{aid} { decision: "approved" }
    WF-->>API: terminal (completed | failed | ...)
    API-->>C: webhook callback (optional) / next poll shows terminal
```

`GET /runs/{id}` returns `status` — the **`Run.status` enum verbatim from
[DATA_MODEL.md](DATA_MODEL.md) §4: `queued` | `running` | `waiting` |
`completed` | `failed` | `compensating` | `cancelled`.** A run in `waiting`
carries a pending **ApprovalRequest** (DATA_MODEL §4); the client acts via
`POST .../approvals/{aid}` with `decision` = `approved`\|`rejected` — the API
face of the WORKFLOW §5 HITL gate, which **never auto-approves**. A terminal
`failed` run carries `termination_reason` (`success`\|`max_iterations`\|`budget`\|
`aborted`, DATA_MODEL §4) and the verbatim provider `stop_reason` (EXECUTION §6).

## 5. Idempotency at the Edge

Unsafe POSTs accept a client-supplied header:

```
Idempotency-Key: <ULID>     # default retention 24 h (see Decision needed)
```

A retried `POST /v1/runs` with the same key returns the **same** run rather than
creating a second — the key dedupes the **request**.

**This is a different layer from the internal idempotency machinery, and the
distinction matters:**

- **Edge key (this doc)** — dedupes the **HTTP request**. One retried POST → one
  run, not two.
- **Internal keys** — [TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md) §3 idempotency
  keys and [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md) §4 recorded intents dedupe
  **side effects *within* a run**, so a resumed run does not re-send an email.

They are related (both dedupe) but not the same: the edge key protects run
*creation*; internal keys protect run *execution*. A run created once can still
perform many guarded side effects internally.

> **Decision needed:** the edge-key retention window — **24 h default** here is a
> new API value, deliberately **not** to be conflated with the WORKFLOW §5 HITL
> 24 h timeout or any session/cache TTL. Validate against replay-attack and
> client-retry windows.

## 6. Versioning & Compatibility

- **URI major version** (`/v1/`). A breaking change is a new major.
- **Additive-only within a major**, following the expand-then-contract discipline
  inherited from [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7 and
  [DATA_MODEL.md](DATA_MODEL.md) §2.
- **Breaking** = removing a field, renaming one, or **narrowing an enum**.
  **Widening an enum is additive and therefore allowed within a major** — and this
  is load-bearing: `Run.status` mirrors the [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md)
  §3 state machine, so if WORKFLOW adds a state it **surfaces as a new API enum
  value without a major bump**.

> **Client obligation (hard requirement):** clients **must tolerate unknown enum
> values** — an unrecognized `Run.status` must be handled gracefully (treat as
> non-terminal and keep polling), never rejected. A client that hard-fails on an
> unknown status will break when WORKFLOW's state machine grows.

- **Deprecation** uses the `Sunset` HTTP header (Microsoft guidance) on responses
  from a deprecated version, with a minimum notice window before removal.

> **Decision needed:** the minimum deprecation notice window (e.g., 6–12 months)
> before a major is retired.

## 7. Error Contract

One envelope for every error, discharging EXECUTION §7's debt:

```json
{
  "error": {
    "type": "quota_exceeded",
    "message": "human-readable, for logs — not for end-user display",
    "request_id": "req_...",
    "retryable": true,
    "partial_output": { }
  }
}
```

`request_id` correlates to the trace ([EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md)
§6). `partial_output` is present only on a graceful-degradation stop
([AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §4).

| Code | HTTP | Retryable | Set by (owning doc) |
|---|---|---|---|
| `validation_error` | 400 | no | Pydantic strict validation, DATA_MODEL §2 |
| `unauthorized` | 401 | no | shape here; semantics SECURITY.md |
| `forbidden` | 403 | no | shape here; semantics SECURITY.md |
| `not_found` | 404 | no | this doc — **tenant-safe** (never confirm another tenant's resource; motivated by RAG §8) |
| `idempotency_conflict` | 409 | no | this doc — edge idempotency (§5) |
| `unprocessable` | 422 | no | this doc — schema-valid but not actionable |
| `quota_exceeded` | 429 | yes | SYSTEM_DESIGN §6 per-tenant quota |
| `budget_exceeded` | 200 (in-band) | no | AGENT §4 — via `event: done` + `termination_reason: budget` (streaming) or a 200 body with `partial_output` (non-streaming); see note below |
| `provider_unavailable` | 503 / `event: error` | yes | EXECUTION §7 (after SYSTEM_DESIGN §4 retries exhausted); in-band via `event: error` if the stream already opened (§4) |
| `internal_error` | 500 | yes | — |

- **429** carries `Retry-After`. The underlying quota (per-tenant, ≤ 70% of
  aggregate provider TPM) is [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §6; a hint that
  the request may succeed on the **async path** accompanies it (the shed-to-async
  option, EXECUTION §3).

**Why `budget_exceeded` is `200`, not an error status.**
[EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md) §7 types it as an error *code*;
this doc deliberately maps it to a success *status*. Two reasons: on a stream,
the `200` status line has already been sent before the budget can be hit, so an
error status is not even possible; and a budget stop delivers a **partial,
usable answer** (AGENT §4 degradation) — a client should render it, not discard
it as failed. The typed code + `termination_reason: budget` preserves
machine-branchability without misclassifying a qualified success as a failure.
Same code, deliberate carrier: this is a contract decision this doc owns.

> **Decision needed:** `Retry-After` (and any `RateLimit-*` headers) are a **new
> API decision** — SYSTEM_DESIGN §6 commits to quotas and shed-to-async but names
> no response headers. Confirm header names/values here.

> **Client obligation:** honor `Retry-After`; do not hammer a `429`. Retries use
> the platform's backoff posture (exponential backoff + full jitter, SYSTEM_DESIGN §4).

## 8. Pagination, Filtering & Consistency

- **Cursor-based, opaque cursors. No offset pagination.** Stable ordering comes
  free from the **sortable, type-prefixed IDs** chosen in
  [DATA_MODEL.md](DATA_MODEL.md) §2 (the ADR's payoff: a sortable ID *is* a stable
  cursor). Offset pagination drifts as rows are inserted; cursors do not.

```
GET /v1/sessions/{id}/turns?limit=50&cursor=<opaque>
-> { data: [...], next_cursor: "<opaque>" | null }
```

> **Client obligation:** treat cursors **and** resource IDs as **opaque
> strings** — do not parse, construct, or order by them client-side.

- **Consistency is stated per endpoint**, because the platform's stores have
  different consistency roles ([SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §5):
  - **Read-your-writes** for turns within a session and for run status — these
    are relational **source of truth**. (A caveat inherited from SYSTEM_DESIGN §5:
    read replicas are asynchronous, so read-your-writes holds against the
    leader/sync standby; the API routes read-after-write to it.)
  - **Eventually consistent** where a **derived** store is involved — a
    just-ingested document's `chunks` may lag, bounded by the RAG §3 staleness
    budget (default ≤ 15 min event-driven / ≤ 24 h scheduled-crawl). The
    `chunks` listing documents this explicitly so clients poll rather than assume
    immediate availability.

## 9. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Streaming transport | WebSocket · SSE | **SSE** | Aligns with provider ecosystem + EXECUTION §4 normalized stream; simple, unidirectional, proxy-friendly | No client→server mid-stream channel (fine — steering is a new request) |
| Versioning | Header · URI (`/v1/`) | **URI major** | Visible, cache/routing-friendly, unambiguous when pinning | Coarser than header negotiation |
| Pagination | Offset · cursor | **Cursor (opaque)** | Stable under inserts; exploits DATA_MODEL §2 sortable IDs | No random-page access |
| Edge idempotency | Optional · required on unsafe POST | **Accepted on all unsafe POSTs; required on `runs`** | Prevents duplicate runs on retry | Clients must generate/store keys |
| Async handoff | 200-then-poll · **202 + run resource** | **202 + run resource** | Standard LRO shape; clean upgrade path from a sync turn | A second contract for clients to implement |
| Tenant not-found | 403 · **404 tenant-safe** | **404** | Never reveals another tenant's resource exists (extends RAG §8) | Ambiguous to a legitimately-forbidden same-tenant case |
| Error surface | Prose · **typed envelope** | **Typed `error.type` + `request_id`** | Machine-branchable; correlates to trace | Clients localize messages themselves |

## 10. Non-Goals

- **Not request execution** — stages, budgets, streaming mechanics are
  [EXECUTION_PIPELINE.md](EXECUTION_PIPELINE.md); this doc is what the client sees.
- **Not entity definition** — payloads reference [DATA_MODEL.md](DATA_MODEL.md);
  no shape is re-specified here.
- **Not auth mechanisms** — token formats, key management, and scope design are
  [SECURITY.md](SECURITY.md); this doc gives only header placement and 401/403
  shape.
- **Not gateway infrastructure** — rate-limit implementation, WAF, TLS are
  [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7.
- **Not the southbound (provider) API** — [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)
  §5; northbound alignment with providers is deliberate, not reflexive.
- **Not a GraphQL/gRPC surface** — the contract is REST + SSE; alternative
  transports are out of scope.

## 11. References

**Primary (official)**

- FastAPI — Pydantic integration, OpenAPI generation, SSE/streaming responses,
  dependency injection for auth/tenancy — https://fastapi.tiangolo.com
- Microsoft — REST API Guidelines / Azure API design (resource design,
  versioning, long-running operations, pagination) —
  https://learn.microsoft.com/azure/architecture/best-practices/api-design

**Secondary (design rationale)**

- microservices.io — API gateway / BFF patterns (cited as patterns) —
  https://microservices.io
