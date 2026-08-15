# Knowledge Engineering Architecture

**Status:** Implemented baseline · **Owner:** Knowledge Engineering · **Consumer:** Knowledge Agent

## Purpose and boundary

Knowledge Engineering converts reviewed source material into a versioned retrieval snapshot. The
Knowledge Agent only queries the active snapshot and returns evidence. It cannot ingest, edit,
approve, index, promote, or roll back knowledge.

```mermaid
flowchart TD
    B["Books and source material"] --> E["Reviewed enrichment"]
    E --> M["Approved masters and Knowledge Graph"]
    M --> A["Source manifest and canonical hashes"]
    A --> C["Candidate snapshot"]
    C --> V{"Validation passes?"}
    V -->|Yes| P["Atomic active-snapshot promotion"]
    V -->|No| R["Retain last valid snapshot"]
    P --> K["Read-only Knowledge Agent"]
```

## Admitted source lanes

| Lane | Current role | Indexed |
|---|---|---|
| Raw books and originals | Immutable source evidence | No |
| Enriched chapters | Reviewed derivation workspace | No |
| `books/*/masters/*.md` | Book-specific approved knowledge | Yes |
| `knowledge_base/master/*.md` | Cross-book normalized knowledge | Yes |
| `knowledge_base/Knowledge_graph/*.md` | Concepts, relations, and retrieval rules | Yes |

The manifest records the tenant, approval state, ACL, source version, expected file count, canonical
tree hash, and embedding-model version for every source group. Canonical hashes normalize line
endings so Windows and Linux validate the same reviewed content.

## Synchronization sequence

1. Detect an approved source or manifest change.
2. Validate the manifest schema, tenant, group approval, safe paths, ACLs, file counts, model
   version, and tree hashes.
3. Compare per-file hashes with the active snapshot.
4. Reuse embeddings for unchanged sources and rebuild changed sources.
5. Build a candidate index without modifying the active index.
6. Reject empty sources, duplicate-path conflicts, missing records, or a failed retrieval smoke test.
7. Require explicit promotion approval.
8. Swap the candidate atomically and expose its snapshot version through the live retrieval adapter.
9. Retain the previous valid snapshot on every failure.

## Trigger policy

| Trigger | Action | Promotion authority |
|---|---|---|
| Approved master or graph change | Immediate candidate validation | Explicit governed graph request |
| Manifest change | Immediate integrity and candidate validation | Explicit governed graph request |
| Nightly schedule | Hash, count, index-build, and smoke-test health check | None |
| Friday schedule | Focused retrieval and fail-closed regression | None |
| Embedding/chunking change | Full candidate rebuild | Explicit review and graph request |
| ACL/tenant change | Security review plus full validation | Explicit review and graph request |

Repository automation proves that the checked-in candidate is reproducible. It does not contact a
live LangGraph deployment and does not promote production state. Runtime promotion occurs only
inside `knowledge_engineering_sync`.

## Snapshot identity and retrieval

The snapshot identity combines the approved manifest version, source hashes, and embedding-model
version. The stable retrieval adapter resolves the active snapshot for every query, allowing a
validated promotion to become visible without restarting LangGraph. Knowledge Agent outputs expose
`knowledge_snapshot_version` and `knowledge_snapshot_hash` for audit correlation.

## Failure posture

- Treat an unapproved manifest or group as ineligible.
- Treat any tree-hash or expected-count mismatch as tampering or incomplete approval.
- Require a manifest-version advance for changed content.
- Reject repository path traversal and cross-tenant manifests.
- Withhold a valid candidate when explicit promotion approval is absent.
- Preserve the last valid snapshot and prohibit execution on every failure.

The Knowledge Agent remains available on the last valid snapshot unless no valid snapshot has ever
been admitted; in that case retrieval fails closed.
