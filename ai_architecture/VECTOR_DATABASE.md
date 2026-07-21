# Vector Database — The Index Layer

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

This document owns the **vector index layer**: the engine behind the search API
that [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) treats as a service — approximate
nearest-neighbor (ANN) indexing, filtered search mechanics, multi-tenant
partitioning, scaling, rebuild, and store selection.

**Contracts it implements** (stated, honored below):

- **[RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) §4** defined the service contract
  `search(embedding, k, filter)` with tenant/ACL filters applied **inside** the
  call; **post-filtering is forbidden** (RAG §8). This doc owns what "inside the
  call" *requires of an ANN index* — an engineering constraint on index choice
  (§4), not a config flag.
- **[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §5** declared the vector store
  **derived/rebuildable** (no backup, RPO n/a, **RTO ≤ 4 h** rebuild). This doc
  owns the rebuild pipeline that makes 4 h honest and the blue/green reindex RAG
  §7 assumed (§6).
- The **"Start with pgvector"** ADR — in **[AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)
  §6** (not SYSTEM_DESIGN §8, which owns only the derived-role decision) — is
  deepened here: what pgvector gives, where it runs out, and the **measurable
  triggers** that force the revisit (§7). We operationalize the exit, not
  relitigate the choice.
- **[DATA_MODEL.md](DATA_MODEL.md) §5**'s `EmbeddingRecord` (keyed to its source —
  chunk or memory — + `model_version`) is *what* gets indexed; this doc owns the
  index built over it.

**Boundaries:** chunking, embedding-model choice, query transformation, reranking
→ [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) §3/§4 (this doc *receives* vectors);
record shapes → [DATA_MODEL.md](DATA_MODEL.md) §5; replication/consistency roles
and DR posture → [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §5 (this doc adds only
vector-specific mechanics); ACL semantics and enforcement policy → RAG §8 /
[SECURITY.md](SECURITY.md) (this doc owns the index-level *mechanism* that makes
filter-in-call possible).

## 2. The Contract, Restated as Requirements

RAG §4/§8 translate into concrete demands on the index:

| Requirement | Source | What it demands of the index |
|---|---|---|
| `search(embedding, k, filter)` | RAG §4 | A top-k ANN query that accepts a filter **at call time** |
| Filter **inside** the call | RAG §8 | Filtered traversal or partition selection — never retrieve-broadly-then-drop |
| Scoped top-k within latency budget | RAG §8 + SYSTEM_DESIGN §2 | Meet recall **and** the retrieval slice of TTFT (p95 ≤ 2 s) *under* the filter |
| Hybrid dense + sparse | RAG §4 (RRF over dense + BM25) | A keyword/BM25 path alongside the vector index; fusion (RRF) stays in RAG §4 |
| Per-tenant isolation | RAG §8 / SYSTEM_DESIGN §5 | Another tenant's vectors are **never candidates** |
| Incremental upsert by content hash | RAG §3 | Upsert/delete by key; no full reindex per edit |
| Embedding-version pinning | DATA_MODEL §5 / RAG §7 | One index ↔ one `model_version`; a mismatch forces a blue/green rebuild |
| Derived / rebuildable | SYSTEM_DESIGN §5 | Reconstructable from relational truth within **RTO ≤ 4 h**; no independent backup |

These are consumed, not re-decided; the numbers (TTFT p95 ≤ 2 s, RTO ≤ 4 h) are
[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md)'s.

## 3. ANN Fundamentals for This Platform

**Exact kNN vs. ANN.** Exact k-nearest-neighbor search compares the query to
*every* vector — correct, but linear in corpus size. **Approximate** NN trades a
guarantee for speed: it returns *most* of the true neighbors, quantified as
**recall@k** = (true neighbors returned) / k, **measured empirically** against a
brute-force ground truth on a sample. Recall < 1.0 is the deal you accept for
sub-linear search — so recall is a **number we measure, not a feature we claim**,
and it is tied to the [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) §6 eval harness.
**Any index change (type, parameters, quantization) changes recall and is
therefore eval-gated exactly like a chunking change.**

**HNSW — the working default.** Hierarchical Navigable Small World is a
*graph-based* index: a multi-layer proximity graph with roughly logarithmic
search (empirical, per arXiv:1603.09320 — it degrades on highly clustered or
adversarial data, not a hard bound). Its knobs are the recall surface:

- **`M`** — links per node; higher = better recall, more memory. Default to
  validate: **16**.
- **`ef_construction`** — build-time candidate breadth; **sets a ceiling on
  achievable recall** — `ef_search` cannot recover what a low `ef_construction`
  never built. Default to validate: **200**.
- **`ef_search`** — query-time breadth; the pure recall-vs-latency dial. Default
  to validate: **100** (note **(pgvector)**'s out-of-box default is **40**, §4).

**IVF-family** (partition-based) is the alternative: k-means clusters the space
into `nlist` partitions; `nprobe` sets how many are scanned (recall/latency dial).
It needs **training on representative data** and its centroids **drift** as data
changes, requiring re-clustering. HNSW is the platform default — no training step
— with IVF reserved for memory-constrained cases, where it trades **lower
recall-at-latency than HNSW (and recall drift as centroids age)** for reduced
memory, validated against the RAG §6 evals.

**Distance metric follows the embedding model.** For L2-normalized vectors,
cosine, dot product, and L2 rank *identically* (cosine = dot of unit vectors;
L2 is monotonic with cosine). The platform normalizes embeddings and uses
**cosine** ( **(pgvector)** `<=>` ). The real failure mode is a metric/model
mismatch — dot or L2 over *un-normalized* vectors the model trained for cosine —
which silently corrupts ranking. **Dimensionality** is fixed by the model and
drives memory (§6).

## 4. Filtered Search — the Load-Bearing Section

RAG §8's "filter inside the call" rule is not a config flag; it dictates the
index topology. The derivation:

**Post-filtering is out — twice over.** Retrieve-broadly-then-drop violates RAG
§8 (foreign vectors are briefly in scope and can leak through scores/reranking)
**and** it collapses result counts. **(pgvector)** makes the second failure
concrete: with an approximate HNSW index and a `WHERE` clause, the filter is
applied *after* the index returns its fixed candidate set (sized by
`hnsw.ef_search`, default 40) — so a predicate matching 10% of rows returns
**~4 of the requested rows on average**, sometimes zero. Its mitigation,
**iterative index scans** (pgvector 0.8.0), re-scans for more candidates but is
**disabled by default** and **bounded** (`hnsw.max_scan_tuples`, default 20 000):
it mitigates, it does not guarantee.

**So the filter must act during traversal — and now selectivity decides the
design.** A filter matching a *large* fraction of the index costs little: most
neighbors the graph visits pass it. A filter matching a *tiny* fraction is
brutal: the graph is mostly non-matching nodes, so traversal spends nearly all
its steps on candidates that will be discarded, recall drops, and iterative
scans hit their bounds. **In-traversal metadata filtering scales with
selectivity — cheap when broad, degrading as it narrows.**

**The tenant axis is maximally selective.** Exactly one tenant matches per query,
out of arbitrarily many. Filtering one tenant out of thousands over a *shared*
graph is the worst case above. **The ACL axis is different** — within a tenant it
matches a larger, variable fraction and changes often. A partition also needs a
**stable, single-valued routing key**: tenant is one, but ACL is multi-valued and
per-user, so even a *selective* ACL cannot be a partition — it must be an
in-traversal filter, and selectivity decides only whether that filter is
affordable.

**Therefore split the axes by selectivity:**

- **Tenant = physical partition.** Give each tenant its **own** graph
  (namespace / shard / separate index). The query routes to that partition and
  **never sees another tenant's nodes** — there is nothing to filter, so the
  selectivity penalty vanishes and RAG §8 isolation is structural, not
  best-effort.
- **ACL = in-traversal metadata filter**, applied *within* the tenant's
  partition, where selectivity is moderate and the set genuinely varies per user.

Mechanisms this maps onto: **(Qdrant)** filterable HNSW (payload-index edges keep
filtered traversal connected) for the ACL filter; **(Pinecone)** namespaces,
**(Weaviate)** per-tenant shards, **(Azure AI Search)** index-per-tenant or a
partition key, **(pgvector)** a partition/table per tenant plus a `WHERE` ACL
clause with iterative scans enabled. "In-traversal" is the *requirement*, met
differently per store: **(Qdrant)** in the graph walk itself; **(pgvector)** only
*approximated* via post-filter + iterative scans — which is exactly why
recall-under-filters is a §7 revisit trigger. **Platform rule: tenant = physical
partition; ACL = in-traversal metadata filter.**

## 5. Multi-Tenancy Topology

```mermaid
flowchart TD
    Q["search(embedding, k, filter)<br/>filter carries tenant_id + acl"] --> R{Route by tenant_id}
    R --> P1["Tenant A partition<br/>own HNSW graph"]
    R --> P2["Tenant B partition<br/>own HNSW graph"]
    R --> P3["Tenant N partition<br/>own HNSW graph"]
    P1 --> F["in-traversal ACL filter<br/>(within the routed partition)"]
    P2 --> F
    P3 --> F
    F --> K["scoped top-k"]
```

Partition-per-tenant has concrete costs and payoffs:

- **Per-partition overhead.** Each namespace/shard/index carries fixed metadata
  and (for graph indexes) its own graph structure. **Many small tenants** stress
  partition *count*; **few large tenants** stress per-partition *size*. The
  binding constraint differs by store (§7).
- **Noisy-neighbor isolation.** A hot tenant's queries and rebuilds touch only
  its partition, so they do not degrade others' recall or latency.
- **RTBF made cheap.** Per-tenant deletion is a **partition drop**, not a filtered
  mass-delete — the [MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md) §7 /
  [DATA_MODEL.md](DATA_MODEL.md) §8 right-to-be-forgotten cascade into derived
  vectors reduces to dropping the tenant's index. (A single record's RTBF is a
  keyed delete within the partition; deletion is not complete until the cascade
  confirms — MEMORY §7.)

> **Decision needed:** the partition granularity for very small tenants —
> partition-per-tenant vs. a shared partition with a `tenant_id` metadata filter
> below some size threshold. The pure rule (§4) is partition-per-tenant; a
> hybrid may be justified at extreme tenant counts, validated against the §7
> tenant-count trigger.

## 6. Operations: Sizing, Rebuild & Migration

**Memory sizing.** Raw vectors dominate: `N × dim × bytes_per_component`
(float32 = 4 bytes), **plus** index overhead — HNSW adds ~`M` links per vector;
IVF adds centroids + inverted lists. A 1 M × 1024-dim float32 corpus is ~4 GB raw
before graph overhead. This is a formula to size against the target instance, not
a committed figure.

**Quantization** is the memory-vs-recall lever — **never free compression**:
**(Qdrant)** scalar (~4× smaller, typically < 1% error), product (up to 64×,
notable loss), binary (up to 32×, **severe recall loss — viable only with heavy
oversampling + full-precision rescoring**); **(Azure AI Search)** scalar and binary.
**Recall loss is dataset-dependent and must be measured on the target data
against the RAG §6 evals before adoption**, with oversampling + full-precision
rescoring to recover recall.

**The rebuild pipeline** makes SYSTEM_DESIGN §5's **RTO ≤ 4 h** honest and is the
*same* blue/green swap RAG §7 specified for an embedding-version mismatch — **one
pipeline, two triggers** (total loss *or* a model change):

```mermaid
flowchart LR
    SRC[("Relational truth<br/>chunks + EmbeddingRecord")] --> RE["Re-embed / read vectors"]
    RE --> BUILD["Build new index<br/>(green)"]
    BUILD --> VAL["Validate recall<br/>on RAG §6 eval set"]
    VAL --> SWAP["Blue/green swap"]
    SWAP --> LIVE[("Live index")]
```

The index is never restored from backup — it is **rebuilt from relational
truth** (SYSTEM_DESIGN §5), so a green build that fails recall validation is
never promoted. Steady state uses **incremental upsert by content hash** (RAG §3)
so edits touch only changed vectors; periodic compaction reclaims space **and
rebuilds graph connectivity degraded by sustained churn — recall under churn is
tracked against the RAG §6 evals, and a full rebuild (above) is triggered when it
drifts below target.**

> **Decision needed:** the retrieval sub-budget within TTFT — SYSTEM_DESIGN §2
> commits p95 ≤ 2 s end-to-end; the index's share (a placeholder ~150 ms p95)
> must be apportioned and is the latency trigger in §7.

## 7. Store Selection — Operationalizing the Exit

**What pgvector gives** (why it is the start, [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)
§6): Postgres operations reuse (backup tooling, access control, monitoring);
**transactional co-location** with the relational truth that *is* the rebuild
source; one fewer system to run; HNSW + IVFFlat both available; and the BM25/
full-text path for hybrid search lives in the same database.

**Where it runs out** (its ceilings, verified): single-node Postgres **bounds the
index by instance memory** (builds want the graph in `maintenance_work_mem`);
the **filtered-HNSW post-filter caveat** (§4) needs iterative scans, which are
bounded; and there is **no native sharded/serverless scale-out** — scaling is
vertical + read replicas. Partition-per-tenant becomes many tables in one
instance, so tenant count pressures a single node.

**Measurable revisit triggers** (each a placeholder to validate — crossing one
opens the managed-store question, it does not auto-migrate):

| Trigger | Placeholder threshold |
|---|---|
| Vector count / index memory | Index footprint > ~50% of instance RAM, or corpus > ~10 M vectors |
| Retrieval latency | Index p95 exceeds its TTFT sub-budget (§6) over a sustained window |
| Recall under required filters | Below the RAG §6 recall target *with iterative scans enabled* |
| Tenant count | Partition/table count outgrows what one Postgres manages cleanly |

**Candidates when triggered:** **(Azure AI Search)** for platform alignment
(Azure OpenAI, indexers, integrated vectorization); **(Qdrant)** for filterable
HNSW + quantization; **(Pinecone)** for namespaces + serverless storage/compute
separation; **(Weaviate)** for native per-tenant shards. **(Chroma)** is used for local
dev/prototyping and is not evaluated as a production candidate here. **Migration cost is the §6 rebuild pipeline** — because the
index is derived, moving stores is a **re-embed-and-rebuild into the new store,
then blue/green swap**, not a data export. Derived data turns migration into
reconstruction.

> **Decision needed:** the managed successor is not pre-committed — evaluate
> candidates against measured QPS, recall, and tenant-count at the trigger, per
> AI_ARCHITECTURE §6's open decision.

## 8. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Index family default | HNSW · IVF-family | **HNSW** | Better speed-recall, no training step, builds on empty tables | Higher memory; slower builds than IVFFlat |
| Tenant isolation | Metadata filter on shared index · **physical partition** | **Partition per tenant** | Tenant is maximally selective; a shared-graph filter degrades recall/latency (§4); isolation becomes structural | Per-partition overhead; partition-count pressure at high tenant counts |
| ACL enforcement | Separate index per ACL · **in-traversal metadata filter** | **In-traversal filter within the tenant partition** | ACL selectivity is moderate/variable; filterable traversal fits | Recall sensitivity as ACL narrows; store-specific filter support |
| Quantization | Always-on · off-by-default, measured | **Off until measured** against RAG §6 evals | Recall loss is dataset-dependent, never free | Full-precision memory until a proven need |
| Rebuild source | Backup/restore · **rebuild from relational truth** | **Rebuild from truth** | Index is derived (SYSTEM_DESIGN §5); no backup needed; failed recall gates promotion | Rebuild time bounded by RTO ≤ 4 h |
| Store (start) | Managed · self-hosted | **pgvector** (AI_ARCHITECTURE §6) | Postgres ops reuse; transactional co-location; one system | Single-node ceilings; filtered-HNSW caveat |
| Revisit triggers | Ad-hoc · **measured thresholds** | **Four measured triggers (§7)** | Turns "revisit at scale" into an operational signal | Thresholds are placeholders needing validation |

## 9. Non-Goals

- **Not chunking, embedding, query transformation, or reranking** —
  [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) §3/§4; this doc receives vectors.
- **Not record shapes** — `EmbeddingRecord`/`Chunk` are [DATA_MODEL.md](DATA_MODEL.md) §5.
- **Not RRF fusion or hybrid ranking policy** — the index exposes dense + BM25
  paths; fusion is RAG §4.
- **Not durability policy** — the derived/rebuildable role, RTO/RPO, and
  consistency are [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §5; this doc adds only
  index-rebuild and sizing mechanics.
- **Not ACL semantics or authorization enforcement** — RAG §8 /
  [SECURITY.md](SECURITY.md); this doc owns only the filter-in-call *mechanism*.
- **Not a product comparison** — stores are cited only where a capability is
  load-bearing, never ranked as products.

## 10. References

**Primary (official)**

- pgvector — HNSW/IVFFlat, filtered-search behavior, iterative index scans,
  operators, operational limits — https://github.com/pgvector/pgvector
- Pinecone — namespaces, metadata filtering, serverless architecture —
  https://docs.pinecone.io
- Qdrant — filterable HNSW, payload indexing, quantization —
  https://qdrant.tech/documentation/
- Weaviate — native multi-tenancy, hybrid search —
  https://weaviate.io/developers/weaviate
- Azure AI Search — vector search, pre/post-filtering, Azure integration —
  https://learn.microsoft.com/azure/search/
- Chroma — local/embedded development — https://docs.trychroma.com

**Secondary (design rationale)**

- Malkov & Yashunin, *Efficient and robust approximate nearest neighbor search
  using Hierarchical Navigable Small World graphs* — arXiv:1603.09320 (HNSW
  properties; cited for algorithm behavior, not vendor claims).
