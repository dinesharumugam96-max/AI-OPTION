# Deployment — Shipping & Release Pipelines

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

This document owns **shipping**: the pipelines, gates, and release mechanics that
move every versioned artifact from merge to production — and back when it goes
wrong. [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7 owns the **topology and deploy
strategies** (environments, regions, rolling vs. blue-green); **this doc owns the
pipelines that execute them.**

**The organizing insight:** the platform has **multiple independent release
surfaces**, each already governed by a sibling — application code; prompt versions
(PROMPT §6–§7); tool/schema versions (TOOL §8); workflow versions (WORKFLOW §8);
vector index builds (VECTOR_DATABASE §6); database schema (DATA_MODEL §2 /
SYSTEM_DESIGN §7); **provider model changes** (a model upgrade is a *release*,
because PROMPT §6 pins prompt versions to models — the platform does not "float
latest"); and configuration/IaC (§7). This doc re-owns none of those policies. It owns the **unified pipeline
view**: how each surface's gate is wired into CI/CD, what deploys together vs.
independently, and the compatibility rules when surfaces move at different speeds.

**Debts discharged:**

- **[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7** rolling + blue-green + canary with
  SLO-burn auto-rollback → wired into pipeline stages with concrete gate
  conditions consuming [LOGGING.md](LOGGING.md) §6 burn alerts (§3, §4).
- **[WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md) §8** drain/pin/patch → executed as a
  hard pre-deploy pipeline step (§4).
- **RAG §6 / PROMPT §7 / VECTOR_DATABASE §6** eval gates → placed in the pipeline
  as merge gates and promotion conditions (§3, §4); definitions stay in owners.
- **[SECURITY.md](SECURITY.md) §7** registry integrity + (Decision-needed) signing
  → this is where signing/verification wire in (§3).

**Boundaries:** environments/regions/topology/strategies →
[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7 (consumed, not re-argued); each surface's
*policy* → its owning doc (this doc owns wiring and sequencing); runtime
scaling → SYSTEM_DESIGN §3; observability content → [LOGGING.md](LOGGING.md)
(consumed as gate/rollback signals; deploy-event markers emitted into it).

## 2. The Release Surface Matrix

The spine: every later section traces to a row here.

| Surface | Versioned where | Gate (owner §) | Deploy mechanism | Rollback mechanism | Blast radius |
|---|---|---|---|---|---|
| **App code** | Container image (immutable tag) | SYSTEM_DESIGN §7/§8 | Rolling (orchestration) + blue-green (gateway) + canary | Redeploy prior image / blue-green swap back | Platform-wide |
| **Prompt versions** | Prompt registry (semver) | PROMPT §6–§8 | Independent of code; eval-gated → **canary 5%** | **Registry pointer flip** (seconds) | Per prompt / task class |
| **Tool/schema versions** | Tool registry (name+version) | TOOL §8 (via PROMPT §6–§7 gates) | Eval-gated (desc=MINOR, schema=MAJOR); deprecation steer-off | Pointer flip (MINOR/desc); MAJOR schema rolls back **jointly with consuming code** (§5) | Per tool |
| **Workflow versions** | Workflow code version | WORKFLOW §8 | **Pin-to-version** (default) / drain / patch | Stop routing **new** runs to new version (old runs stay pinned) | Runs on the new version |
| **Vector index builds** | Index ↔ `embedding_model_version` | VECTOR_DATABASE §6 (recall on RAG §6 set) | **Blue/green reindex** from relational truth | Keep blue; don't promote failed green | Retrieval quality |
| **DB schema** | `schema_version` per record | DATA_MODEL §2/§7 | Additive **expand** deploy; **contract** in a separate later deploy | No-op by construction (expand is backward-compatible) | Data layer |
| **Provider model** | Pinned *inside* a prompt version | PROMPT §6–§8 + RAG §6 | Generation: new prompt version (§6). Embedding: blue/green reindex (VECTOR §6) | Generation: registry flip to prior pair. Embedding: keep blue | Generation *or* retrieval quality |
| **Config & IaC** | IaC repo + config store (versioned) | this doc §7 (secrets → SECURITY §7) | Pipeline apply / reconcile; a config change is an audited deploy | Revert to prior versioned config/IaC (no build) | Per-service / env-wide |

**Coupling rules:**

- **Must ship together:** a **MAJOR prompt pinned to a new model** is one release
  (the pair is eval-gated as a unit, §6); a **tool schema change and the code that
  consumes the new shape** (a caller expecting the new schema cannot precede it).
- **Must never couple:** a **DB expand and its contract** in one deploy —
  expand + backfill + verify ship first; the contract ships only in a *later*
  deploy, after rollback to the pre-expand state is no longer needed
  (SYSTEM_DESIGN §7). Coupling them destroys the rollback guarantee.
- **Default:** independent, **small-batch** releases per surface (DevOps Handbook,
  cited as principle) — the registries (prompt, tool) exist precisely so a prompt
  or tool ships without a code redeploy.

## 3. CI: From Merge to Artifact

```mermaid
flowchart LR
    M["merge to main"] --> B["Build<br/>multi-stage · non-root · digest-pinned base"]
    B --> T["Unit + contract tests<br/>checkpoint round-trip · generated OpenAPI (DATA_MODEL §7)"]
    T --> E["Offline eval gates<br/>prompt golden (PROMPT §7) · retrieval evals (RAG §6) · template validation"]
    E --> S["Version + registry write<br/>immutable tag · integrity (SECURITY §7)"]
    S --> R[("Artifact / prompt / tool registry")]
```

- **Build.** Images are **multi-stage** (build stage separate from a slim runtime
  stage — no compilers/test deps in the final image), run as a **non-root `USER`**,
  and pin the base image **by digest** (`base@sha256:…`) for reproducible builds
  (Docker). SBOM generation and vulnerability scanning follow org standards (one
  line; not re-specified).
- **Unit + contract tests.** Beyond unit tests, two contract checks from
  [DATA_MODEL.md](DATA_MODEL.md) §7 run as CI steps: the **generated-OpenAPI**
  check (the API schema is regenerated from the Pydantic models and must match —
  a hand-edited fork fails the build) and the **checkpoint round-trip** test
  (a payload serialized under one `schema_version` must deserialize under the
  next).
- **Offline eval gates, per surface** (definitions in the owners; placed here):
  prompt changes run **structural template validation + regression/golden sets**
  (PROMPT §7); changes to chunking/embedding config run the **retrieval eval
  suite** (RAG §6, recall@k etc.); a change that regresses a suite beyond its
  threshold **blocks the merge** (andon / stop-the-line, DevOps Handbook).
- **Version + registry write.** Artifacts get **immutable tags** and are written
  to their registry; writes are **access-controlled and reviewed** (SECURITY §7).
  > **Decision needed:** cryptographically **signed** artifacts with signature
  > verification at load (SECURITY §7) — recommended, pending key management.

## 4. CD: Promotion & Progressive Delivery

Promotion follows [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7's environment chain:
**dev** (ephemeral, mock provider allowed) → **stage** (prod-like, **real
providers at reduced quota** — so provider-dependent behavior is validated
*before* prod) → **prod**.

- **Promotion gates:** a **stage soak** with online eval sampling (RAG §6)
  precedes prod.
  > **Decision needed:** stage soak duration, and whether prod promotion requires
  > **manual approval** (recommended for MAJOR/model releases).
- **Progressive delivery in prod.** A **canary slice** (prompt canary default
  **5%**, PROMPT §8) carries the new version while **[LOGGING.md](LOGGING.md) §6
  burn-rate alerts are the automated rollback trigger**: a **fast-burn** during
  the canary bake window **auto-aborts** the rollout (symptom-based, no human in
  the fast path). The error budget (0.1%/month, SYSTEM_DESIGN §2) is the target;
  the burn *windows* are LOGGING §6 placeholders.
  > **Decision needed:** canary bake window (placeholder **30 min**) and slice
  > size per change class — PROMPT §8 leaves both open (5% is the prompt default,
  > not a fixed cross-surface value).
- **Deploy-event markers** are emitted into telemetry (version-stamped:
  `platform.prompt_version`, `platform.tool_versions`, `model`, LOGGING §3/§5) so
  a metric regression correlates to the release that caused it.
- **The WORKFLOW §8 pre-deploy check is a hard pipeline step** for any workflow-
  code change: **count in-flight durable runs per version**, then per change class
  either **pin** (new runs on new code, old runs finish on old — the default),
  **drain** (block new runs on the old version, wait for in-flight to complete
  before removing it — the deploy **blocks** here), or **patch** (version-gate the
  code). The pipeline does not delete an old workflow version while runs are still
  pinned to it.

## 5. Rollback Mechanics per Surface

Each mechanism consumes its matrix row (§2). **Universal rule: every surface must
be rollback-able WITHOUT a new build** — rollback selects a pre-built artifact or
flips a pointer; it never waits on CI.

- **App code** — redeploy the previous immutable image; the rolling update
  reverses, or the gateway blue-green **swaps back** to the still-warm prior
  version (SYSTEM_DESIGN §7). **(K8s)** `kubectl rollout undo` scales the prior
  ReplicaSet back up — no rebuild.
- **Prompt / tool** — **registry pointer flip** to the incumbent version; seconds,
  no rebuild, no redeploy (PROMPT §8). Tool rollback shares the prompt-registry
  mechanics (TOOL §8) for MINOR/description changes; a **MAJOR (schema) tool change
  coupled with consuming code rolls back jointly** — the tool pointer flip *plus* a
  redeploy of the prior code image, mirroring the ship-together coupling (§2).
  > **Decision needed:** TOOL §8 states no *independent* rollback mechanism —
  > pointer rollback is inferred from the shared registry; confirm the tool
  > registry is the same store as the prompt registry.
- **Workflow** — rollback is usually **"stop routing new runs to the new
  version,"** not "revert": pinned in-flight runs keep executing on the code they
  started on (WORKFLOW §8). Expand-then-contract checkpoint state guarantees a
  resumed *or* rolled-back run never meets a snapshot it cannot read.
- **Vector index** — **blue/green swap back**: a green build that fails recall is
  **never promoted**, so blue stays live (VECTOR_DATABASE §6). **(Disaster
  recovery, distinct from rollback):** total loss recovers by rebuild from
  relational truth within RTO ≤ 4 h (SYSTEM_DESIGN §5).
- **DB schema** — **rollback is a no-op by construction.** Because changes are
  expand-then-contract and additive, the prior code reads the expanded schema
  fine. **Never contract while a rollback to the pre-expand state may still be
  needed** — that is the one move that breaks the guarantee.
- **Provider model** — repoint to the **prior model + prompt pair** via the same
  registry flip (the model is pinned inside the prompt version, §6).

## 6. The Provider-Model Release Surface

A model version change — provider deprecation, adopting a new model, or a silent
provider auto-upgrade — is a **release through this pipeline, not a config
tweak**, because prompts pin models (PROMPT §6) and evals gate the *pair*.

- **Mechanism.** **(Azure AI Foundry)** a model is consumed through a **named
  deployment** binding model + version + SKU + capacity, with a per-deployment
  **version-upgrade policy**: *opt out of automatic upgrades* (pin), *upgrade when
  a new default is available*, or *upgrade once the current version is retired*.
- **Prod posture: auto-upgrade DISABLED** (pin the exact version). The platform
  chooses *when* to move — a swap is API-compatible but **not behavior-identical**
  (output quality, format, token usage, latency, tool/prompt handling all shift),
  so a generation-model change is **packaged as a new prompt version** and flows
  through the PROMPT §7 eval gates + §8 canary like any prompt change. An
  **embedding**-model change instead triggers the VECTOR_DATABASE §6 blue/green
  reindex (re-embed, validate recall, swap).
- **Deprecation-forced upgrade.** A provider retires a version on a **published
  date** ((Azure AI Foundry): ≥ 2 weeks' notice before a new default, prior major
  kept until its retirement date). The pipeline treats that date as a **hard
  deadline-driven MAJOR release**: schedule the validated migration *ahead* of it
  and never let the deadline auto-pick a replacement.
  > A retired version stops serving; whether a pinned/opt-out deployment hard-stops
  > or is force-migrated at the deadline varies across the provider's own docs —
  > treat the date as a firm deadline regardless.

## 7. Infrastructure as Code & Config

- **IaC for topology.** The environments, regions, and network boundaries of
  [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7 are declared as code and **consumed**
  here — this doc does not re-argue topology, it version-controls it.
- **Config / secrets separation.** Non-secret config is versioned alongside IaC;
  **secrets never appear in images or IaC state** — they are issued at runtime by
  the [SECURITY.md](SECURITY.md) §7 secrets manager as short-lived credentials.
- **Config changes are deploys.** A config change is **audited, versioned, and
  rollback-able** like any artifact — the "no untracked hand-edits; the registry
  is the only write path" rule PROMPT §6 set for prompts is generalized
  platform-wide. A production value is never hand-edited in place.
- **Drift detection.** IaC is reconciled against live infrastructure on a
  schedule; detected drift (a manual change outside the pipeline) raises a ticket
  and is either codified or reverted — the pipeline, not the console, is the
  source of truth.

## 8. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Pipeline structure | Monorepo single pipeline · **per-surface pipelines** | **Per-surface**, sharing gate libraries | Surfaces version and ship at different speeds (§2); a prompt must ship without a code redeploy | More pipelines to maintain; a shared coupling-rule check needed |
| Canary rollback | Page a human · **auto-rollback on burn** | **Auto-abort on fast-burn** (policy: SYSTEM_DESIGN §7/§8; signal: LOGGING §6) | Fast burn is a symptom needing speed, not deliberation | Requires trustworthy burn alerts; a flapping signal can abort a good release |
| Provider auto-upgrade | Provider auto-updates · **disabled in prod** | **Disabled — platform chooses when** | Prompts pin models and evals gate the pair (§6); a swap isn't behavior-identical | Must track retirement deadlines and migrate proactively |
| DB migration coupling | Expand+contract together · **separate deploys** | **Never same deploy** | Contract before rollback-safety expires breaks the rollback guarantee (§5) | Two deploys + a backfill/verify window per schema change |
| Rollback capability | Rebuild-to-roll-back · **pre-built, no-build rollback** | **No new build to roll back** | Rollback speed can't depend on CI latency (§5) | Every surface must keep the prior artifact/pointer warm |
| Artifact integrity | Access-controlled writes only · **+ signing** | Access-controlled now; **signing a Decision needed** | Registry integrity today; signatures pending key management (SECURITY §7) | Unsigned artifacts until resolved |

## 9. Non-Goals

- **Not topology or deploy-strategy design** — environments, regions, rolling vs.
  blue-green are [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §7; this doc wires the
  pipelines that execute them.
- **Not per-surface gate policy** — what gates a prompt (PROMPT §7), when a
  workflow drains (WORKFLOW §8), the recall bar (RAG §6) live in their owners.
- **Not runtime scaling** — autoscaling is [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §3.
- **Not observability content** — metrics/alerts are [LOGGING.md](LOGGING.md); this
  doc consumes its alerts as signals and emits deploy markers.
- **Not a specific CI/CD product or K8s manifest set** — the contract is
  platform-neutral; (K8s)/(Docker)/(Azure AI Foundry) mechanics are illustrative.
- **Not secret management or dependency scanning** — the pipeline *uses*
  [SECURITY.md](SECURITY.md) §7 and org-standard tooling; it does not reimplement
  them.

## 10. References

**Primary (official)**

- Docker — image build best practices (multi-stage, non-root, digest-pinned bases)
  — https://docs.docker.com
- Kubernetes — Deployments/rollouts, probes, PodDisruptionBudgets (labeled (K8s),
  illustrative) — https://kubernetes.io/docs/
- Azure AI Foundry — model deployments, deployment types, version-upgrade &
  retirement policies — https://learn.microsoft.com/azure/ai-foundry/

**Secondary (design rationale)**

- Azure — LLMOps guidance (eval-gated promotion as a first-class pipeline concern)
  — https://learn.microsoft.com/azure/architecture/
- Gene Kim et al., *The DevOps Handbook* — small batches, the deployment pipeline,
  andon/stop-the-line (principles cited) — https://itrevolution.com/product/the-devops-handbook/
