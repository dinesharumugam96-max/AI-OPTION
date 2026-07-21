# System Design — Non-Functional Architecture

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Sibling of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

[AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) defines *what* the platform is — its
components, layers, and dependency rules. This document defines *how it behaves*
under load, growth, and failure: scalability, reliability, availability,
consistency, capacity, and failure handling. It does not re-describe components;
where one is named here, it is a reference into the parent doc.

The system is built to a **99.9% monthly availability** target for the platform
control path (gateway + orchestration), a streaming **time-to-first-token (TTFT)
p95 ≤ 2 s**, and a **relational RPO ≤ 5 min / RTO ≤ 1 h**. These are the load-
bearing SLOs; §2 states the full set. Design choices trace back to the
Well-Architected reliability and performance-efficiency pillars (Azure, AWS) and
to standard data-system concepts — replication, partitioning, consistency models
(Kleppmann).

## 2. Quality Attribute Requirements

Two latency facts drive everything downstream: LLM responses **stream**, so
latency is two metrics — **TTFT** (responsiveness) and **total completion**
(throughput at ≥ N tokens/s) — and **capacity is token-based**, not
request-based, and bounded by an **external provider rate limit**.

| Attribute | Target | Measured by | Owner |
|---|---|---|---|
| Platform availability | 99.9% / month (excludes provider outages, tracked separately) | Synthetic probes + gateway success rate | Platform SRE |
| TTFT (streaming) | p50 ≤ 800 ms · p95 ≤ 2 s · p99 ≤ 4 s | Span: request-accept → first token | Orchestration |
| Total completion (streaming) | p50 ≤ 6 s · p95 ≤ 15 s · p99 ≤ 25 s at ≥ 25 tokens/s output | End-to-end trace | Orchestration |
| Non-streaming latency | p50 ≤ 3 s · p95 ≤ 8 s · p99 ≤ 15 s | Gateway trace | Orchestration |
| Request throughput | ≥ 150 req/s sustained, 300 burst | Load-balancer metrics | Platform SRE |
| Token throughput | ≤ 70% of aggregate provider TPM quota | Provider usage metering | Capacity |
| Durability (relational, source of truth) | Managed-DB automated backups + point-in-time restore; zero data loss within RPO | Quarterly restore tests + backup success rate | Data |
| RTO / RPO (relational) | RTO ≤ 1 h · RPO ≤ 5 min | Quarterly DR drills | Platform SRE |
| RTO / RPO (vector) | RTO ≤ 4 h (rebuild) · RPO n/a | DR drills | Data |
| Error budget | 0.1% / month, multi-window burn-rate alerts | SLO dashboards | Platform SRE |

> **Decision needed:** the total-completion target is task-dependent (a 4K-token
> answer cannot meet the same bound as a 200-token one). Set per task class
> before GA.

> **Decision needed:** whether prod pursues availability beyond the provider's
> own SLA ceiling via cross-provider fallback (§8), or accepts the provider as
> the availability ceiling.

## 3. Scalability Design

Each tier scales independently along its own bottleneck.

- **Gateway & orchestration** are **stateless** — request state lives in the
  cache/relational store, so any instance serves any request. Scale
  horizontally behind a load balancer.
- **Autoscaling signal is not CPU.** LLM calls are I/O-bound: a worker spends
  most of a request *waiting* on the provider, so CPU stays low while concurrency
  is high. Scale on **queue depth**, **in-flight token throughput**, and
  **provider rate-limit headroom** (custom metrics), not CPU utilization.
- **Queue-based load leveling** (Azure design pattern) decouples ingest from
  provider throughput. Long-running agent runs are enqueued on a durable queue
  and drained by async workers; spikes buffer instead of shedding, and the queue
  is the primary scale signal.
- **Connection pooling** everywhere: bounded DB pools (e.g., pgbouncer), HTTP
  keep-alive to provider endpoints, and a **per-provider concurrency semaphore**
  that caps in-flight requests to stay under RPM/TPM — the pool *is* the rate
  limiter, applying the bulkhead pattern so one provider's saturation can't
  starve the others.

```mermaid
flowchart LR
    LB["Load balancer"] --> GW["Gateway pool<br/>(stateless, HPA)"]
    GW --> ORCH["Orchestration pool<br/>(stateless, HPA)"]
    ORCH -->|long runs| Q[["Durable queue"]]
    Q --> WRK["Agent workers<br/>(scale on queue depth<br/>+ token throughput)"]
    WRK --> LIM["Per-provider<br/>concurrency limiter"]
    LIM --> PROV["LLM providers"]
    GW --> POOL[("Connection pools")]
    WRK --> POOL
    POOL --> STORES[("Data stores")]
```

## 4. Reliability & Failure Modes

**Retry policy.** Exponential backoff with **full jitter**, **max 3 attempts**,
overall deadline enforced. A **circuit breaker** (closed → open → half-open) trips
per dependency on sustained errors to shed load and let it recover.
**Idempotency keys** make safe retries safe. **Retries are forbidden on
non-idempotent tool calls** (send-email, payment, delete) — these run
**at-most-once** and surface the error to a human instead.

| Failure | Blast radius | Detection | Mitigation | Recovery |
|---|---|---|---|---|
| Provider outage / 429 throttling | All requests routed to that provider | 429/5xx rate, latency spike | Backoff + jitter; circuit breaker; route to fallback model/provider | Auto-recover on half-open probe |
| Vector DB degradation | Retrieval-grounded requests | Query p95, error rate | Serve without retrieval (degraded, flagged); read replica | Replica promotion / reindex |
| Tool / MCP server failure | Requests using that tool | Health probe, tool error rate | Bulkhead isolation; return tool error to model, not crash | Restart; disable tool via config |
| Sandbox escape / hang | One code-exec run | Timeout, resource ceiling, isolation alert | Hard CPU/mem/wall-clock limits; no ambient credentials; kill on breach | Recycle sandbox; quarantine + alert (see [SECURITY.md](SECURITY.md)) |
| Cache loss / eviction | Latency + cost (not correctness) | Hit-rate drop | Treat cache as disposable; rebuild on miss from source of truth | Warm on demand |
| Region failure | All traffic in region | Multi-AZ health, regional probes | Multi-AZ within region; DR failover (§7) | Promote DR per RTO/RPO |

Non-idempotent tool retries forbidden; idempotent operations (reads, retrieval,
model calls with an idempotency key) retry under the policy above.

## 5. Data Design

Consistency is assigned **per store by role**, not uniformly.

- **Relational DB — source of truth (strong consistency).** Conversations,
  users, audit records. **Single-leader replication**: synchronous to a standby
  in another availability zone (bounds RPO), asynchronous to read replicas for
  scale-out reads. Partition by **tenant ID** as volume grows.
- **Vector DB — derived, rebuildable (eventual consistency).** Embeddings are a
  *projection* of source content, not authoritative. Partition by tenant/
  namespace. If lost or corrupted, **rebuild by re-embedding** from the
  relational source — so it needs no independent backup, only the rebuild
  pipeline. A stale index degrades relevance, never correctness.
- **Cache — disposable (no durability).** Session state, prompt/response cache,
  hot config. TTL-bounded; a cold cache costs latency and tokens, never data.

**Lifecycle.** Conversation retention 90 days (configurable per tenant); audit
records retained per compliance (≥ 1 year); session cache TTL 30 min; prompt
cache TTL 5 min–1 h; embeddings re-generated on embedding-model change.

**Backup / DR per store.**

| Store | Backup | RPO | RTO |
|---|---|---|---|
| Relational | Automated backups + point-in-time restore (Azure/AWS/GCP managed) | ≤ 5 min | ≤ 1 h |
| Vector | None — rebuild from relational | n/a | ≤ 4 h |
| Cache | None — rebuild on demand | n/a | minutes |

> **Decision needed:** tenant-specific retention overrides for regulated
> customers (GDPR erasure, data residency) — confirm with legal before GA.

## 6. Capacity & Cost Model

**Sizing drivers** (all token-denominated):

- **Tokens per request** = input (system prompt + retrieved context + history)
  + output. Retrieved context and multi-turn history dominate and **grow over a
  conversation** — the fastest-rising cost.
- **Requests per user per day** × active users → aggregate request rate.
- Cost ≈ Σ over models of `input_tokens × input_price + output_tokens ×
  output_price`, plus fixed infra.

**Provider rate limits are a first-class capacity constraint.** Each provider/
deployment caps **requests-per-minute (RPM)** and **tokens-per-minute (TPM)**.
Aggregate TPM across providers is the true throughput ceiling — budget to **≤ 70%**
to leave burst headroom. (Azure) **Provisioned Throughput Units (PTUs)** reserve
a guaranteed floor versus pay-as-you-go TPM; (AWS Bedrock) offers analogous
provisioned throughput. Treat headroom as a monitored SLO, not a static number.

**Levers when a limit is hit,** in order of preference:

1. **Prompt caching** — cache stable prefixes to cut input tokens (largest lever
   on multi-turn conversations).
2. **Context reduction** — retrieval and compaction shrink the prompt before it
   is sent.
3. **Model routing** — send simple tasks to cheaper/faster tiers; reserve top
   models for hard tasks.
4. **Queue + shed** — on 429, back off and buffer on the queue rather than fail;
   apply per-tenant quotas at the gateway to protect shared capacity.

> **Decision needed:** PTU/provisioned commitment for prod (fixed cost, guaranteed
> floor) vs. pure pay-as-you-go (elastic, throttling risk) — size against measured
> peak TPM.

## 7. Deployment Topology

**Environments:** `dev` (ephemeral, mock provider allowed) → `stage` (prod-like,
real providers at reduced quota) → `prod`. Config and secrets are per-
environment; no shared state crosses the boundary.

**Region strategy:** **single primary region with multi-AZ**, plus a **warm
standby DR region**. Active-active multi-region is deferred (§9) — it demands
multi-leader or cross-region-consistent data, which our strong-consistency
relational source of truth does not cheaply support (Kleppmann: multi-leader
conflict resolution). Warm standby meets the RTO ≤ 1 h / RPO ≤ 5 min targets at
far lower complexity.

**Network boundaries:** public edge (global load balancer / (Azure) Front Door /
(AWS) CloudFront + ALB) terminates TLS and hosts WAF; gateway and orchestration
run in **private subnets**; data stores and the sandbox are isolated with no
inbound public route. Provider egress is outbound-only.

**Zero-downtime deploys:** **rolling** updates for stateless orchestration
(surge + health-gated), **blue-green** at the gateway with a canary slice and
automated rollback on SLO/error-budget burn. Schema changes are
backward-compatible (expand-then-contract) so a rollback never faces an
incompatible database.

```mermaid
flowchart TD
    GLB["Global LB / edge<br/>TLS · WAF"]
    subgraph PRIMARY["Primary region"]
        direction TB
        AZ1["AZ-1: gateway + orchestration"]
        AZ2["AZ-2: gateway + orchestration"]
        DBP[("Relational leader<br/>+ sync standby")]
        AZ1 --- DBP
        AZ2 --- DBP
    end
    subgraph DR["DR region (warm standby)"]
        DBR[("Relational replica<br/>async")]
    end
    GLB --> PRIMARY
    DBP -. async replicate .-> DBR
    GLB -. failover .-> DR
```

## 8. Key Design Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Availability target | 99.9% · 99.95% · 99.99% | 99.9% platform, provider tracked separately | Provider SLA is the practical ceiling | Higher tiers need cross-provider fallback + cost |
| Region model | Single + DR · multi-region active-active | Single primary + warm DR | Meets RTO/RPO without multi-leader complexity | DR failover measured in minutes, not zero |
| Long-run execution | Sync request · async queue | Queue-based async for agent runs | Load leveling; decouples from provider TPM | Added latency + status/polling for short tasks |
| Autoscale signal | CPU · queue depth + token throughput | Custom metrics (queue + tokens) | LLM work is I/O-bound; CPU misleads | Custom-metric plumbing to maintain |
| Retry ownership | Client-side · platform-side | Platform-side with idempotency keys | Consistent policy; forbids unsafe retries | Must track idempotency per operation |
| Provider throughput | Pay-as-you-go TPM · provisioned (PTU) | PAYG + provisioned floor for prod | Guaranteed floor under load, elastic above | Reservation is committed spend |
| Vector store role | Source of truth · derived index | Derived / rebuildable | No independent backup; simplifies DR | Rebuild time on total loss |
| Deploy strategy | Rolling · blue-green | Rolling (orchestration) + blue-green (gateway) | Zero downtime with fast rollback | Two mechanisms to operate |

## 9. Non-Goals

- **No active-active multi-region at launch** — warm DR only (§7).
- **No exactly-once tool side effects** — at-least-once delivery plus
  idempotency keys; non-idempotent actions are at-most-once (§4).
- **No provider SLA guarantee** — provider availability is an external
  dependency we budget and fail over against, not something we promise.
- **No self-hosted model serving** — inherited from [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) non-goals.
- **Not a billing/cost-attribution product** — we meter tokens for capacity and
  chargeback inputs, not invoice generation.
- **No bit-for-bit output determinism** — outputs are probabilistic; we bound and
  observe, not fix.

## 10. References

**Primary (official)**

- Microsoft Azure Architecture Center & Well-Architected Framework —
  https://learn.microsoft.com/azure/architecture/
- AWS Architecture Center & AWS Well-Architected Framework —
  https://aws.amazon.com/architecture/

**Secondary (design rationale)**

- Martin Kleppmann, *Designing Data-Intensive Applications* — replication,
  partitioning, and consistency-model concepts (cited, not reproduced) —
  https://dataintensive.net/
- Google Cloud Architecture Framework —
  https://cloud.google.com/architecture/framework
