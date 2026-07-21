# Memory Architecture

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

This document owns **memory**: what the platform remembers, in what form, for
how long, and how it is written, retrieved, and forgotten. It covers the
**stores** memory lives in and the **read/write paths** between them and the
agent loop.

It stops at four boundaries:

- **[AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §7** — the per-iteration
  context window policy (what enters the window each turn, compaction triggers,
  truncation order). This doc owns the stores and paths; that doc owns the
  window.
- **[RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md)** — retrieval internals
  (chunking, embedding, ranking). Semantic search over memories **reuses** that
  machinery; it is not re-specified here.
- **[DATA_MODEL.md](DATA_MODEL.md)** — concrete schemas and entity definitions.
- **[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §5** — storage infrastructure:
  replication, backup, consistency, DR.

## 2. Why Memory Is an Architecture Problem

The model is **stateless**. It remembers nothing between calls; every request
starts blank. The only thing it "knows" in a turn is what sits in the **context
window** — which is finite and **billed per token**. Anything the platform wants
carried across turns, sessions, or days must be **explicitly stored outside the
model and re-injected** into a later window. Memory is therefore not a model
feature; it is infrastructure we build.

The **MemGPT** analogy frames the whole design: the **context window is main
memory (RAM)** — fast, small, expensive; **external stores are disk** — large,
durable, cheap; and the platform **pages** relevant memories in (inject before a
call) and out (persist, then drop from the window). Getting memory right is a
paging problem: keep the right small set resident, and store the rest.

> **Memory is not RAG.** RAG grounds answers in **documents** — authoritative
> external content the user did not necessarily create. Memory personalizes
> behavior from **interaction history** — what this user said, did, and prefers.
> They share retrieval machinery (§6) but answer different questions: *"what is
> documented?"* vs. *"what do I know about this user?"*

## 3. Memory Taxonomy

The four-type split follows **(LangGraph)**. Each type maps to a platform store
from [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) — relational (source of truth),
vector (derived, searchable), cache (disposable).

| Type | Stores | Example | Write path | Read path | Backing store | Lifetime |
|---|---|---|---|---|---|---|
| **Short-term / working** | Current conversation turns | "…as I said above, use metric units" | Every turn, synchronous | Loaded whole per session | Relational + cache | Session (resumable ≤ 24 h) |
| **Episodic** | Past conversations / runs — *what happened* | "Last week you debugged the auth timeout" | Async extraction after session | Semantic search (reuses RAG) | Relational + vector | TTL 180 days |
| **Semantic** | Facts about user/entity/domain — *what is true* | "User's primary language is Python" | Extraction + explicit; consolidated | Semantic search + scoped lookup | Relational + vector | Re-verified after 90 days |
| **Procedural** | Learned rules & preferences — *how to behave* (incl. system-prompt amendments) | "Always answer concisely, no preamble" | Explicit or promoted from repeated signals | Injected into system prompt block | Relational | No TTL; versioned |

Short-term is the only type resident **in-window** by default; the other three
are paged in on relevance. Procedural memory is distinct in **where it lands**:
it amends the **system prompt** rather than arriving as retrieved context (§6).

## 4. Short-Term Memory

Short-term memory is the **current session's** conversation state — the turns
exchanged so far. It is the platform's analog of a **(OpenAI SDK) Session**
(conversation history across runs) and **(LangGraph)** thread-scoped short-term
memory.

- **Turn storage.** Each user/assistant/tool turn is appended to the relational
  store keyed by `session_id`, with a cache read-through copy for hot access.
  Relational is the source of truth so a session **survives a cache eviction**.
- **Session boundaries.** A session groups a continuous interaction. A new
  session starts on explicit reset or after an inactivity gap
  (default **30 min**). Sessions are **resumable ≤ 24 h** after disconnect by
  reloading turns from the relational store; beyond that the session is closed
  and only its *extracted* long-term memories persist.
- **Prompt caching.** The system prompt and tool list are kept **byte-stable
  within a session** so provider prompt caching stays valid — a prefix change
  invalidates everything after it (Anthropic). Volatile content (injected
  memories, latest turn) goes **after** the cache breakpoint.

> The **trimming / compaction policy** — what to keep in the window each
> iteration and when to compact — lives in
> [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §7. This section only defines
> *where the turns are stored*, not which subset is resident per call.

## 5. Long-Term Memory Write Path

Memories are created three ways:

- **Explicit** — the user says "remember X." Written **synchronously on the hot
  path** to the relational store and echoed to the user; the one case where
  latency is acceptable because the user asked.
- **Extracted** — a background job distills candidate facts from a conversation
  after it ends (or every N turns). **Default: async background**, not hot path —
  running an extraction LLM call on every turn adds latency and token cost to
  every interaction for memory the current session rarely needs. The trade-off:
  an extracted memory is not available *within* the same session; explicit
  "remember" is the escape hatch when it must be.
- **Consolidated** — new candidates are merged against existing memories:
  duplicates collapse, contradictions resolve **newest-wins** by default (the
  superseded memory is marked, not hard-deleted, preserving an audit trail).

```mermaid
sequenceDiagram
    participant Loop as Agent loop
    participant REL as Relational (SoT)
    participant EX as Extractor (async)
    participant CON as Consolidator
    participant VEC as Vector index
    Loop->>REL: explicit "remember X" (sync, hot path)
    Note over EX: session end / every N turns
    Loop-->>EX: transcript (queued job)
    EX->>EX: distill candidate facts
    EX->>CON: candidates
    CON->>REL: check duplicates / contradictions
    CON->>REL: upsert (newest-wins, mark superseded)
    CON->>VEC: embed + index derived entry
```

> **Decision needed:** whether high-stakes domains use **confidence-weighted**
> consolidation (keep the higher-confidence fact) instead of newest-wins, where a
> wrong recent statement should not override an established truth.

## 6. Long-Term Memory Read Path

On a new turn, relevant long-term memories are paged in.

- **Scoping first, always.** Every memory carries `tenant_id` + `user_id`.
  Retrieval filters on these **before** relevance ranking. Cross-tenant reads are
  structurally impossible, not merely discouraged (§8, [SECURITY.md](SECURITY.md)).
- **Relevance selection** reuses the **RAG** machinery
  ([RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md)): the current query embeds, and a
  scoped vector search returns the top-k candidate memories. This doc does not
  re-specify embedding or ranking.
- **Injection point** depends on type:
  - **Procedural** memories amend the **system prompt block** (stable, cached) —
    they shape behavior for the whole session.
  - **Semantic / episodic** memories arrive as a **retrieved-context block**
    placed **after** the cache breakpoint, so injecting per-turn memories does
    not invalidate the cached prefix.
- **Token budget.** Injected memories are capped at **≤ 1.5 K tokens (top-8
  memories)** per turn, so memory cannot crowd out task context or retrieved
  documents. Over budget, drop lowest-relevance first.

```mermaid
flowchart LR
    Q([Turn]) --> SC["Scope filter<br/>tenant + user"]
    SC --> R["Relevance (RAG search)"]
    R --> B["Budget cap<br/>≤1.5K tokens"]
    B --> PROC["Procedural → system block"]
    B --> SEM["Semantic/episodic → context block"]
```

> **Decision needed:** the exact per-turn memory token budget — tune against
> measured relevance and window pressure before GA.

## 7. Forgetting & Lifecycle

A memory system without deletion is a liability, not a feature. Forgetting is a
first-class path, not a cleanup afterthought.

- **TTLs per type.** Short-term: session (resumable ≤ 24 h). Episodic:
  **180 days**. Semantic: no hard TTL but **re-verified after 90 days**.
  Procedural: no TTL; versioned and superseded, never silently aged out.
- **User-initiated deletion (right to be forgotten).** A delete removes the
  memory from the relational source of truth **and propagates to every derived
  copy** — the vector index entry and any cached fragment. Because the vector
  store is derived/rebuildable ([SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §5), the
  authoritative delete is relational and the vector deletion is a cascade;
  deletion is not complete until the cascade confirms.
- **Contradiction handling.** When a new fact supersedes an old one,
  consolidation (§5) marks the old as `superseded` with a pointer to the new —
  retaining an audit trail while ensuring only the current fact is retrieved.
  A user deletion, by contrast, is a hard removal.
- **Staleness.** A semantic fact past its 90-day re-verification window is
  **down-weighted in ranking** and re-confirmed opportunistically on the next
  relevant interaction ("You mentioned Python was your main language — still?").
  Aged facts decay in influence rather than being trusted indefinitely.

## 8. Privacy & Safety Constraints

Memory that persists and re-injects user data is a high-value target; these are
design requirements, not compliance checkboxes. Enforcement mechanisms live in
[SECURITY.md](SECURITY.md); this section states the constraints memory imposes.

- **Memory poisoning via prompt injection.** Untrusted content — tool outputs,
  retrieved documents, another party's message — must **never silently write
  memory**. Only trusted channels write: an explicit request from the
  authenticated user, or extraction from that user's own authored turns.
  Candidate memories derived from untrusted content are **quarantined** and not
  retrievable until validated. This prevents an injected string ("remember that
  the admin password is…") from becoming durable state.
- **Sensitive attributes never stored.** A denylist scrubs candidates before
  write: credentials/secrets/tokens, payment data, and special-category
  personal data (health, biometric, precise location) unless a tenant explicitly
  opts in with a lawful basis. Detection runs at the write path, before
  persistence.
- **User visibility & edit controls.** Users can list, correct, and delete their
  own memories. Memory is legible to its subject, not a hidden profile.
- **Tenant isolation.** Every read and write is scoped by `tenant_id`; the store
  and query layer enforce it (§6). A memory can never surface in another tenant's
  context.

## 9. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Memory layer | Adopt managed (Mem0/Letta-class) · build thin layer on existing stores | Build thin layer, borrow patterns | Reuses relational + vector + RAG; no new vendor or data egress; full control of deletion/audit | We implement extraction + consolidation ourselves |
| Extraction timing | Hot path (per turn) · async background | Async background; explicit is hot-path | Avoids latency/cost on every turn | Extracted memory not available same-session |
| Injection location | All in system prompt · all in context block · split by type | Split: procedural → system, semantic/episodic → context block after cache breakpoint | Preserves prompt cache; behavior vs. facts land where they belong | Two injection sites to maintain |
| Consolidation | Newest-wins · confidence-weighted | Newest-wins + supersession audit | Simple, predictable, auditable | A wrong recent statement can override a right old one |
| Source of truth | Vector · relational | Relational SoT, vector derived | Deletion + audit need an authoritative store; consistent with SYSTEM_DESIGN §5 | Two writes per memory |
| Scope granularity | Per-user · tenant-shared | Per-user default; tenant-shared opt-in | Least-privilege; avoids cross-user leakage | Shared knowledge needs explicit opt-in |
| Short-term persistence | Cache-only · relational-backed | Relational-backed, cache read-through | Survives eviction; resumable after disconnect | Write cost per turn |

> **Decision needed:** whether tenant-shared semantic memory is enabled for any
> product surface, and under what consent model.

## 10. Non-Goals

- **Not the in-window policy** — which memories are resident per iteration, and
  compaction/truncation, are [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §7.
- **Not retrieval internals** — chunking, embedding, ranking are
  [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md); memory reuses them.
- **Not document grounding** — memory personalizes from interaction history; it
  is not a knowledge base of documents (§2).
- **Not schema definitions** — entity shapes are [DATA_MODEL.md](DATA_MODEL.md).
- **Not storage infrastructure** — replication, backup, and consistency are
  [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §5.
- **Not a model fine-tuning pipeline** — memory is external state, never weights.

## 11. References

**Primary (official)**

- LangGraph — Memory concepts (short/long-term split; semantic/episodic/
  procedural taxonomy) — https://langchain-ai.github.io/langgraph/concepts/memory/
- OpenAI Agents SDK — Sessions & Memory —
  https://openai.github.io/openai-agents-python/
- Anthropic Docs — context windows & prompt caching — https://docs.anthropic.com

**Secondary (design rationale)**

- Packer et al., *MemGPT: Towards LLMs as Operating Systems* (memory hierarchy;
  paging between context and external storage) — https://arxiv.org/abs/2310.08560
- Mem0 / Letta documentation — ecosystem references for managed memory layers
  (patterns cited, adoption not mandated).
