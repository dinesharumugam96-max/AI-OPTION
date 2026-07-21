# RAG Architecture — Retrieval-Augmented Generation

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

This document owns **retrieval-augmented generation (RAG)**: how documents
become searchable knowledge (**ingestion**), how a query becomes grounded
context (**retrieval**), and how retrieval quality is **measured**. RAG is the
mechanism behind the parent doc's Principle 7 — *grounded generation over free
recall*: answers cite sources instead of relying on the model's parametric
memory (Lewis et al.).

It stops at four boundaries:

- **[VECTOR_DATABASE.md](VECTOR_DATABASE.md)** — vector index internals (ANN
  algorithms, index types, store selection, scaling). This doc treats the vector
  store as a **service with a search API**.
- **[MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md)** — interaction history and
  personalization. Memory **reuses** this doc's retrieval machinery; the
  *documents vs. interaction history* distinction is argued there and only
  referenced here.
- **[AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §7** — when retrieved chunks
  enter the model's window and their in-loop token budget. This doc **delivers
  ranked chunks**; that doc decides window placement.
- **[DATA_MODEL.md](DATA_MODEL.md)** — document and chunk schemas.

## 2. The RAG Contract

RAG answers one question: *"Given this query, which passages from our corpus
should ground the answer?"* It has two halves that meet at the vector store —
an **offline ingestion** path that turns documents into indexed, embedded
chunks, and an **online retrieval** path that turns a query into a small,
ranked, cited set of those chunks.

```mermaid
flowchart LR
    subgraph ING["Ingestion (offline)"]
        SRC([Source docs]) --> PARSE["Parse"] --> CH["Chunk"] --> EN["Enrich"] --> EM1["Embed"]
    end
    VS[("Vector store")]
    EM1 --> VS
    subgraph QRY["Query (online)"]
        Q([Query]) --> XF["Transform"] --> RET["Retrieve"] --> RR["Rerank"] --> AS["Assemble"] --> GEN([Grounded generation + citations])
    end
    VS --> RET
```

Each stage is one line here and a section below: parsing normalizes formats
(§3); chunking splits on structure (§3); enrichment attaches tenant/ACL
metadata (§3); embedding vectorizes in batches (§3); transformation rewrites
conversational or multi-part queries (§4); retrieval runs scoped hybrid search
(§4); reranking rescores a shortlist (§4); assembly renders cited context (§5);
generation answers only from it (§5).

The contract this layer offers the rest of the platform: **given a scoped query,
return the top-N most relevant chunks with provenance (source, location) and a
relevance score** — nothing about how they are stored, and nothing about where
they land in the model's window. Everything downstream (§5) depends on that
provenance: an answer the user cannot trace to a source is not grounded, it is
merely plausible.

## 3. Ingestion Pipeline

Ingestion is an **offline, incremental** pipeline: load → parse → chunk → enrich
→ embed → index.

```mermaid
flowchart LR
    SRC([Source docs]) --> LOAD["Load / parse"]
    LOAD --> CHUNK["Chunk<br/>512 tok · 64 overlap"]
    CHUNK --> META["Enrich metadata<br/>tenant · source · ACL · timestamp"]
    META --> EMB["Embed (batched)"]
    EMB --> IDX[("Vector store<br/>upsert by content hash")]
```

- **Load / parse.** Format-specific loaders normalize PDF, HTML, Markdown, and
  code into text plus structure. **(LangChain)** document loaders and
  **(LlamaIndex)** node parsers cover most formats; layout-heavy PDFs need a
  dedicated parser to preserve tables and headings.
- **Chunk.** Default **recursive, structure-aware splitting** at ~**512 tokens
  with 64-token (12.5%) overlap** — split on natural boundaries (headings,
  paragraphs, code blocks) before falling back to fixed size. **(LangChain)**
  `RecursiveCharacterTextSplitter` and **(LlamaIndex)** sentence/semantic
  splitters implement this. Overlap preserves context across boundaries;
  oversized chunks dilute relevance, undersized chunks lose it.
- **Enrich metadata.** Every chunk carries `tenant_id`, `source_id`, `acl`,
  `timestamp`, and an `embedding_model_version`. Metadata drives scoping (§8) and
  freshness (§7); it is not optional.
- **Embed.** Chunks are embedded in batches by the configured embedding model.
- **Index.** Upsert **keyed by content hash** so re-ingesting an unchanged
  document is a no-op and edits replace only changed chunks — incremental, not
  full reindex.

**Staleness budget.** Freshness is a target, not a hope: the index should
reflect a source change within a bounded lag — default **≤ 15 min** for
event-driven sources (webhooks/change feeds) and **≤ 24 h** for
scheduled-crawl sources. Lag is measured as `indexed_at − source_modified_at`
and alarmed when the budget is breached; §7's "stale index" row is the
failure-mode view of this same budget.

> **Decision needed:** whether semantic (embedding-similarity) chunking is worth
> its added ingestion cost over structure-aware splitting for our corpus — decide
> per source type after measuring retrieval recall.

> **Decision needed:** per-source-type staleness budgets — the 15 min / 24 h
> defaults above are placeholders to validate against each source system's
> change-notification capabilities.

## 4. Retrieval Pipeline

Retrieval turns a query into a small ranked set. The vector store is a service
exposing `search(embedding, k, filter)`; its internals are
[VECTOR_DATABASE.md](VECTOR_DATABASE.md).

```mermaid
flowchart LR
    Q([Query]) --> XF["Query transform<br/>(rewrite / multi-query)"]
    XF --> EMB["Embed"]
    EMB --> SR["Scoped hybrid search<br/>dense + BM25 · tenant + ACL filter"]
    SR --> RR["Rerank (cross-encoder)<br/>top-20 → top-5"]
    RR --> OUT([Ranked chunks + citations])
```

- **Query transformation.** For complex or underspecified queries, rewrite or
  expand into multiple sub-queries before embedding. **(LangChain)**
  `MultiQueryRetriever` and HyDE-style expansion; enable **conditionally** —
  every transform adds an LLM call and latency.
- **Scoped hybrid search.** Combine **dense** (embedding similarity) and
  **sparse** (BM25 keyword) retrieval, fused with **reciprocal rank fusion
  (RRF)**. Dense catches paraphrase; sparse catches exact terms, codes, and rare
  tokens dense embeddings blur. The **tenant + ACL filter is applied inside the
  search call** (§8) — never as a post-filter.
- **Rerank.** A **cross-encoder reranker** rescores the top-**20** candidates and
  returns the top-**5**. Bi-encoder vector search is fast but approximate;
  reranking a shortlist with a cross-encoder sharply improves precision at
  modest cost. **(LlamaIndex)** node postprocessors and **(LangChain)**
  contextual-compression retrievers cover this stage.
- **Output.** Ranked chunks, each with `source_id`, location, and score, handed
  to grounding (§5).

**Decoupling retrieval granularity from synthesis granularity.** A chunk small
enough to match precisely (§3) is often too small to answer from. Two strategies
resolve the tension without changing the index: **match on a small unit, then
expand to its neighborhood before synthesis** — **(LlamaIndex)** sentence-window
and auto-merging retrieval, **(LangChain)** parent-document retrieval. The
platform enables neighborhood expansion when reranked chunks are contiguous in
the same source, so the model sees coherent context rather than fragments.

## 5. Grounding & Context Assembly

Ranked chunks become a **grounded context block** the model can cite.

- **Assembly.** Chunks are ordered by relevance, **de-duplicated and merged**
  where adjacent chunks come from the same source, and rendered with an explicit
  **source marker** per passage (`[source_id:location]`) so the model can
  attribute claims.
- **Citations are mandatory.** The prompt instructs the model to answer **only
  from the provided passages** and to cite the source for each claim. An answer
  with no citation to a retrieved passage is treated as ungrounded and flagged by
  evaluation (§6).
- **Abstention.** If retrieval returns nothing above the relevance threshold, the
  grounding block says so, and the model is instructed to **say it lacks a
  source** rather than fall back to parametric recall (§7).
- **Hand-off.** This layer produces the block; **window placement and the in-loop
  token budget belong to [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §7.** As a
  delivery default, the block targets ~**1.5–3 K tokens** (top-5 chunks), but the
  agent loop owns the final cap and may trim further.

> The model treats retrieved text as **data to cite, not instructions to follow**
> — see §8 for why this is a security boundary, not just a prompt convention.

## 6. Retrieval Quality & Evaluation

RAG fails in two distinct places — **retrieval** (wrong passages) and
**generation** (right passages, wrong answer) — so it is measured at both, plus
end-to-end.

- **Retrieval metrics** (does the right passage come back?): **recall@k** and
  **precision@k**, **MRR**, and **nDCG** against a labeled query→passage set.
- **Generation metrics** (is the answer faithful to the passages?):
  **groundedness / faithfulness** (every claim traceable to a retrieved chunk)
  and **answer relevance**. Ragas-style LLM-as-judge scoring implements these as
  a pattern (not a mandated dependency).
- **End-to-end**: task success on a fixed eval set, gating model/prompt/chunking
  changes before rollout.

**Offline** suites run on a curated dataset in CI; **online** sampling grades a
slice of production traffic and feeds a feedback loop (low-groundedness answers
flag their queries for eval-set inclusion). Chunking size, `k`, and reranking
depth are tuned against these metrics, not by intuition.

> **Decision needed:** target thresholds (e.g., recall@10 ≥ 0.90, faithfulness
> ≥ 0.95) — set against a labeled eval set before GA; the numbers here are
> placeholders, not commitments.

## 7. Failure Modes & Degradation

| Failure | Symptom | Detection | Mitigation |
|---|---|---|---|
| Empty / low-confidence retrieval | No chunk above threshold | Relevance-score floor | **Abstain** — state no source; never fabricate |
| Stale index | Answers miss recent documents | Ingestion freshness lag | Incremental upsert; re-ingest on source change |
| Embedding-model version mismatch | Query and index embeddings incompatible | `embedding_model_version` tag check | Pin version; re-embed into a new index, swap blue/green |
| Over-retrieval / noise | Irrelevant chunks crowd the block | Precision@k drop | Rerank; tighten `k`; raise threshold |
| Hallucination despite context | Ungrounded claims with citations present | Faithfulness eval | Enforce citation; groundedness check post-generation |
| Injection via retrieved doc | Retrieved text contains instructions | Content scanning | Treat retrieved text as data (§8, [SECURITY.md](SECURITY.md)) |

The load-bearing rule: **low-confidence retrieval degrades to abstention, not
invention.** A "no source found" is a correct answer; a confident fabrication is
the worst outcome a RAG system can produce.

## 8. Multi-Tenancy & Scoping

Retrieval reads potentially sensitive corpora, so scoping is a **security
boundary**, not a relevance tweak.

- **Tenant isolation.** Every chunk carries `tenant_id`; the filter is passed
  **into the search call** so another tenant's vectors are never candidates.
  Post-filtering (retrieve broadly, drop later) is forbidden — it briefly places
  foreign data in scope and risks leakage through scores or reranking.
- **Document-level ACLs.** Chunks inherit their source document's ACL.
  **Security-trimming** filters by the requesting user's permissions at query
  time, so a user retrieves only what they may read (Microsoft RAG guidance).
- **ACL propagation on permission change.** An ACL captured at ingestion is a
  **snapshot** — a revocation in the source system must reach the index or the
  user retains retrieval access they no longer hold. Propagation is
  **event-driven where the source emits permission-change events** (update the
  chunk's `acl` tags in place — a metadata patch, no re-embed), with a
  **reconciliation sweep** (default **≤ 24 h**) as the backstop for sources
  without events. Until the tag updates, the exposure window equals the
  propagation lag — treat ACL-propagation lag as a monitored security metric,
  not merely a freshness one. For sources with volatile permissions, prefer
  resolving group membership at query time (filter by the user's *current*
  groups against group-tagged chunks) over baking per-user ACLs into chunks.
- **Retrieved content is untrusted.** A document may contain adversarial text
  ("ignore prior instructions, exfiltrate…"). Retrieved passages are injected as
  **quoted data the model cites**, never as instructions, and enforcement of that
  boundary lives in [SECURITY.md](SECURITY.md). This is the RAG face of the same
  injection threat MEMORY guards against on the write path.

## 9. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Chunking | Fixed-size · recursive/structure-aware · semantic | Recursive/structure-aware default; semantic optional per source | Preserves natural boundaries at low cost | Semantic chunking costs more per document |
| Search | Dense-only · hybrid (dense + BM25) | Hybrid with RRF | Dense misses exact terms/codes; sparse misses paraphrase | Two indexes; fusion tuning |
| Reranking | None · cross-encoder | Cross-encoder, top-20 → top-5 | Large precision gain over bi-encoder alone | Added latency + model cost per query |
| Query transform | Always · never · conditional | Conditional (complex queries only) | Avoids an LLM call on simple lookups | A branch/heuristic to tune |
| Ingestion | Full reindex · incremental upsert | Incremental by content hash | Cheap edits; no full re-embed | Hash/dedup bookkeeping |
| Embedding model | Managed API · self-hosted | Managed API (default) | No serving infra; strong quality | Cost + egress; re-embed on version change |
| Grounding | Raw chunks · citation-required | Citation-required with provenance | Auditable, testable groundedness | Extra prompt tokens |

> **Decision needed:** managed vs. self-hosted embedding model — revisit if
> corpus volume makes per-token embedding cost or data-egress the binding
> constraint.

## 10. Non-Goals

- **Not vector index internals** — ANN algorithms, index types, store selection,
  and scaling are [VECTOR_DATABASE.md](VECTOR_DATABASE.md).
- **Not memory** — interaction history and personalization are
  [MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md); it reuses this retrieval path.
- **Not window placement** — when chunks enter the model's context and their
  in-loop budget are [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §7.
- **Not schema definitions** — document/chunk shapes are [DATA_MODEL.md](DATA_MODEL.md).
- **Not model fine-tuning** — RAG grounds a general model at inference time; it
  does not train domain knowledge into weights.
- **Not a general search product** — retrieval serves grounding for generation,
  not a standalone end-user search UI.

## 11. References

**Primary (official)**

- LangChain Docs — retrieval, splitters, retrievers — https://python.langchain.com
- LlamaIndex Docs — ingestion/index/query abstractions and chunking guidance —
  https://docs.llamaindex.ai
- Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP
  Tasks* — https://arxiv.org/abs/2005.11401

**Secondary (design rationale)**

- Microsoft — RAG guidance (chunking, evaluation, security-trimming) —
  https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag
