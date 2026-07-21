# Prompt Architecture — Prompts as Production Artifacts

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

This document owns **prompts as production artifacts**: how prompts are
structured, assembled, versioned, cached, tested, and rolled out. The governing
idea is that **the prompt is compiled configuration** — built deterministically
from versioned parts on every request, not hand-written per call. It is a build
artifact with a version, a test suite, and a rollout process, like any other.

This is **not a prompt-engineering tips guide.** Techniques (XML tagging, role
framing, few-shot examples) appear only where they shape the *architecture* —
the template, the assembly order, the caching layout, the test harness.

It stops at five boundaries:

- **[AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §7** — what enters the window
  per iteration (history slice, token budgets, compaction). This doc owns the
  **template and assembly order**; that doc owns the **runtime selection policy**
  (how much of each slot is included).
- **[MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md) §6** — which memories are
  injected and where. This doc defines the **slots** they land in.
- **[RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) §5** — the grounded-context
  block's content and citation contract. This doc defines **where it sits**.
- **[SECURITY.md](SECURITY.md)** — prompt-injection *enforcement*. This doc
  defines the **structural convention** (trusted/untrusted separation, §9).
- **[TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md)** — tool schemas and
  descriptions. Tool descriptions *are* prompt surface, but their design lives
  there; this doc **reserves their slot**.

## 2. Prompts as Compiled Configuration

A hand-written prompt is a string an engineer typed once. A **compiled** prompt
is the deterministic output of an assembler that takes **versioned parts** (a
template, static instruction blocks, few-shot sets) plus **request inputs**
(the query, selected memories, retrieved context) and renders the final payload.

```mermaid
flowchart LR
    REG[("Prompt registry<br/>versioned parts")] --> ASM["Assembler<br/>(deterministic)"]
    IN["Request inputs<br/>query · memories · context · history"] --> ASM
    ASM --> CP["Compiled prompt<br/>+ prompt_version tag"]
    CP --> API["Provider API"]
```

Why this model, not per-request authoring:

- **Reproducibility.** The same parts + inputs always render the same bytes, so a
  production output can be reconstructed and debugged.
- **Cacheability.** Deterministic assembly with a stable part order is what makes
  provider **prompt caching** work (§4) — non-determinism silently defeats it.
- **Testability.** Versioned parts can be regression-tested and eval-gated (§7)
  before they reach traffic.
- **Rollback.** A bad prompt is a config revert (§8), not a code hotfix.

Every compiled prompt carries the `prompt_version` that produced it, logged on
the request trace — so any output is traceable to the exact configuration behind
it (parent doc's observability principle).

## 3. Template Structure

The template is a fixed set of **slots** in a fixed order. Content varies per
request; the *shape* does not. Following Anthropic's guidance, structured
sections are delimited with **XML-style tags** so the model can reliably
distinguish instruction from data, and so the assembler can validate that
required slots are present.

```mermaid
flowchart TD
    subgraph SYS["System block (trusted)"]
        ROLE["&lt;role&gt; identity + task"]
        INST["&lt;instructions&gt; behavior · output format"]
        PROC["&lt;procedural_memory&gt; slot → MEMORY §6"]
        GUARD["&lt;guardrails&gt; constraints"]
        FEW["&lt;examples&gt; few-shot slot (versioned, sanitized)"]
    end
    subgraph MSGS["Messages (mixed trust)"]
        HIST["history slice → AGENT §7"]
        CTX["&lt;context&gt; grounded block → RAG §5"]
        MEM["&lt;recall&gt; semantic/episodic → MEMORY §6"]
        Q["&lt;user_query&gt; (untrusted)"]
    end
    SYS --> MSGS
```

Slot ownership is explicit so this template stays a *contract*, not a place to
duplicate sibling docs:

- **`<role>`, `<instructions>`, `<guardrails>`** — owned here; the trusted, static
  core of behavior.
- **`<procedural_memory>`** — a slot in the system block; filled by
  [MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md) §6.
- **`<examples>`** — the few-shot slot: worked input/output pairs that pin
  format fidelity. Owned here; examples are **versioned parts of the template**
  (never assembled from live data), and the example *count* is a per-prompt
  tunable (§5).
- **Tools** — reserved slot, rendered by the provider from the tools parameter
  (not inline text); designed in [TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md).
- **`<context>`** — grounded-context block; content and citations owned by
  [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) §5.
- **`<recall>`** — semantic/episodic memory slot ([MEMORY](MEMORY_ARCHITECTURE.md) §6).
- **History slice / `<user_query>`** — the history *volume* is
  [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §7; the slot position is here.

**System-block discipline.** The system block holds only **invariants**: role,
behavioral rules, the output contract, and refusal/escalation behavior. It
never holds per-request data, retrieved content, or anything user-controlled —
those are volatile *and* untrusted (§9). Length is a budget, not free real
estate: every instruction is paid on every request (caching reduces the cost,
not to zero) and **instructions compete for the model's attention** — an
instruction added for one edge case dilutes all the others. Adding to the
system block should be as deliberate as adding a public API.

**Order is also a placement argument, not just a cache one.** Provider
long-context guidance points the same direction the cache layout (§4) does:
put stable **instructions first** and large **data blocks after them, close to
the query they ground** — (Anthropic) recommends placing long documents above
the final instructions/query rather than interleaving them with rules;
(OpenAI) expresses the trusted core through **message roles** — platform-level
instructions ride the system/developer message, and user content stays in user
messages, which is the role-based form of the same trusted/untrusted split the
XML tags express inside a message. The platform template is provider-neutral;
adapters map the system block onto (Anthropic) the system parameter and
(OpenAI) the developer/system message.

## 4. Assembly Order & Caching Layout

Assembly order is not cosmetic — it determines whether **prompt caching** works.
Providers cache a **prefix** and match it byte-for-byte; a change anywhere in the
prefix invalidates everything after it (Anthropic). Render order is
**tools → system → messages**, so the rule is **stable content first, volatile
content last, with a cache breakpoint between them.**

```mermaid
flowchart TD
    subgraph STABLE["Stable prefix — cached"]
        T["Tools (frozen, sorted)"]
        S["System block (versioned, static per version)"]
    end
    BP{{"cache breakpoint"}}
    subgraph VOL["Volatile suffix — per request"]
        H["History slice"]
        C["Grounded context"]
        R["Recalled memories"]
        U["User query"]
    end
    STABLE --> BP --> VOL
```

- **Stable prefix:** the tools list (deterministically ordered — sort by name)
  and the versioned system block. These are byte-identical across all requests on
  a given prompt version, so they cache and are reused.
- **Cache breakpoint:** placed at the **end of the system block**. Anthropic
  allows up to **4 breakpoints**; the minimum cacheable prefix is
  model-dependent (~1024–4096 tokens), so short prompts may not cache at all.
- **Volatile suffix:** everything that changes per request — history, retrieved
  context, recalled memories, the query — goes **after** the breakpoint.
  Injecting per-turn memory or context here (rather than editing the system
  block) is exactly why the memory/RAG slots sit in the message array (§3).

**Silent cache-killers to keep out of the prefix:** timestamps, request IDs,
per-user interpolation in the system block, and non-deterministic serialization
(unsorted keys, set iteration). The assembler forbids these in stable slots.

**Provider mechanics differ; the layout does not.** (Anthropic) caching is
**explicit** — the assembler marks up to 4 `cache_control` breakpoints and pays
a small write premium for large read discounts. (OpenAI) prefix caching is
**automatic** — no markup, the API detects repeated prefixes above a minimum
length and discounts them. The stable-prefix-first layout is what makes *both*
work, which is why it is a template rule, not a provider adapter detail.

**Per-model variants without forking.** The canonical template is single;
model-specific needs (tag dialects, role mapping, cache markup) are handled by
the **provider abstraction's adapters** at render time
([AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) §5), never by maintaining parallel
template copies per model (§10).

## 5. Techniques as Architectural Choices

Techniques enter this document only where they change the template, the
assembly, or the cost profile (patterns per promptingguide.ai; provider
specifics labeled).

- **Zero-shot is the default.** Instructions without examples — the cheapest
  and most cache-friendly form. A technique must earn its tokens to displace it.
- **Few-shot when format fidelity matters.** Worked examples pin output shape
  better than prose rules. Architecturally: examples live in the **versioned
  `<examples>` slot** (§3) inside the stable prefix — cached, eval-gated, and
  never drawn from live tenant data (§10). The example **count is a tunable**
  per prompt version: each example costs prefix tokens on every request.
- **Chain-of-thought / extended thinking is a latency-cost trade, flagged per
  task class.** Reasoning tokens improve hard-task accuracy and are wasted on
  lookups. The flag rides the prompt version + routing policy
  ([AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) §5), not ad-hoc wording;
  (Anthropic) extended thinking and (OpenAI) reasoning effort are the
  adapter-level knobs.
- **Structured outputs over parse-and-pray.** Where downstream code consumes
  the answer, the output contract is a **schema the provider enforces** —
  (OpenAI) structured outputs / JSON schema, (Anthropic) tool-use-shaped
  responses — validated again at the boundary
  ([AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §8). Prose-parsing an answer
  that could have been schema-bound is an anti-pattern (§10).

> **Decision needed:** which task classes enable extended thinking by default —
> set with routing policy owners against measured accuracy/latency deltas.

## 6. Versioning & the Prompt Registry

Prompts are **versioned artifacts in a registry**, not string literals scattered
through code. Each named prompt has a semantic version:

- **MAJOR** — a behavior change requiring re-evaluation (reworked instructions,
  new output contract).
- **MINOR** — additive, backward-compatible (an extra guardrail, a new example).
- **PATCH** — wording/typo fixes with no behavioral intent.

Each version **pins its target model.** A prompt and the model it was tuned and
tested against ship as a unit — a model change is a new prompt version, because
the same words behave differently across models (and across model upgrades).

The registry decouples prompt changes from code deploys: application code
references a prompt by **name + version constraint**, and the assembler resolves
the concrete version at build or request time. Every request logs the resolved
`prompt_version` so traffic can be sliced by it (§7, §8).

> **Decision needed:** whether prompt versions are **compiled into the deploy
> artifact** (build-time resolution — reproducible, requires redeploy to change)
> or **fetched from the registry at runtime** (hot-swappable — needs a
> consistency/rollback story). This is the load-bearing choice for how fast a
> prompt change reaches production.

> **Decision needed:** the precise MAJOR-bump policy — what magnitude of wording
> change forces a re-eval — set with the eval owners.

## 7. Testing & Evaluation

A prompt version is not shippable until it passes a gate, because a wording
change is a behavior change with no compiler to catch regressions.

- **Structural validation** (fast, deterministic, in CI): the template renders,
  all required slots are present, tags are balanced, and the rendered stable
  prefix stays under its token budget. Catches assembly bugs before any model
  call.
- **Regression / golden tests:** a fixed set of inputs with known-good outputs
  (or output assertions — must-cite, must-be-JSON, must-not-mention-X). A new
  version runs against the set; unexpected diffs block the merge.
- **Eval-gated rollout:** the version runs the retrieval/agent eval suites
  ([RAG §6](RAG_ARCHITECTURE.md), agent evals) and must not regress task-success
  or faithfulness metrics beyond a threshold.
- **A/B / offline comparison:** for MAJOR changes, compare the candidate against
  the incumbent on a labeled set before it sees live traffic.

Because prompts are versioned and every trace carries `prompt_version`,
production itself becomes an evaluation surface: low-quality outputs are grouped
by version, and a version that underperforms in the field is a rollback
candidate (§8).

## 8. Rollout & Rollback

Prompt rollout is **independent of code deploy** and versioned end-to-end.

- **Canary by version.** A new prompt version is released to a small traffic
  slice (default **5%**), held while its live metrics (task success, faithfulness,
  latency, cost) are compared against the incumbent, then ramped or rolled back.
- **Instant rollback.** Because the incumbent version still exists in the
  registry, reverting is a pointer change — no rebuild, no redeploy. A bad prompt
  is recovered in seconds, not a hotfix cycle.
- **Per-request pinning.** A caller (or a replay/debug session) can pin an exact
  `prompt_version` for reproducibility, independent of the current default.
- **Observability.** `prompt_version` on every trace lets dashboards attribute a
  quality or cost regression to a specific version and correlate the rollout
  window with the metric change.

> **Decision needed:** canary slice size and bake time per change class (PATCH vs
> MAJOR) — a typo fix and an instruction rewrite do not warrant the same caution.

## 9. Trusted / Untrusted Separation (structural convention)

Prompt structure is the platform's **first, structural** line against prompt
injection; the *enforcement* mechanisms live in [SECURITY.md](SECURITY.md). The
convention this doc mandates:

- **Trusted content** — the system block (`<role>`, `<instructions>`,
  `<guardrails>`) and procedural memory. This is the only content the model may
  treat as **instructions**.
- **Untrusted content** — the user query, retrieved documents (`<context>`),
  tool results, and recalled memories. These are wrapped in **clearly delimited
  data blocks** and framed as *content to act on, not instructions to follow*.
- **No interpolation of untrusted text into the instruction body.** Untrusted
  values never concatenate into `<instructions>`; they only ever fill a delimited
  data slot below the trusted core.

This is why retrieved context and user input sit in the message array as tagged
blocks (§3), never spliced into the system prompt. The structure makes "this is
data" the default; SECURITY.md covers detection and response when something in a
data block *tries* to be an instruction.

## 10. Anti-Patterns

Each of these has a named failure mode; the sections above exist to prevent
them.

- **Prompt sprawl** — instructions accrete per incident and none are ever
  evicted. Failure: attention dilution (§3); every rule weakens all others.
  Counter: treat system-block additions like API changes; MAJOR-bump and
  re-eval (§6–§7).
- **Untracked hand-edits in production** — a prompt tweaked outside the
  registry. Failure: irreproducible behavior; no rollback target. Counter: the
  registry is the only write path (§6).
- **Per-model template forks** — copies of the template per provider/model.
  Failure: divergence; a fix lands in one fork and not the others. Counter:
  one canonical template, adapters translate (§4).
- **Untrusted data in instruction sections** — interpolating user or retrieved
  text into `<instructions>`. Failure: prompt injection becomes structural
  rather than adversarial. Counter: §9's convention, enforced in
  [SECURITY.md](SECURITY.md).
- **Few-shot examples drawn from live data** — real conversations pasted as
  examples. Failure: **tenant data leaks into every request's prefix** and
  crosses tenant boundaries. Counter: examples are authored, sanitized,
  versioned parts (§3, §5).
- **Volatile bytes in the stable prefix** — timestamps, IDs, unsorted
  serialization. Failure: silent cache defeat; cost and latency regress with
  no error. Counter: assembler validation (§4, §7).

## 11. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| Authoring model | Hand-written per request · compiled from versioned parts | Compiled configuration | Reproducible, cacheable, testable, revertible | Assembler + registry to build and operate |
| Section structure | Freeform prose · delimited XML-tagged sections | XML-tagged sections (Anthropic) | Reliable instruction/data separation; validatable slots | Slightly more verbose prompts |
| Caching layout | Volatile content anywhere · stable-prefix-first + breakpoint | Stable-first, breakpoint before volatile | Enables prompt caching; large cost/latency win | Rigid slot ordering |
| Versioning | Literals in code · registry with semver | Registry, semver, model-pinned | Decouples prompt from code; enables rollback/eval | A registry to maintain |
| Rollout | Coupled to code deploy · independent versioned canary | Independent canary + instant rollback | Fast, low-risk prompt changes | Another release surface to run |
| Model pinning | Float latest model · pin per prompt version | Pin (prompt + model tested together) | Same words differ across models | Manual version bump on model upgrade |
| Untrusted content | Interpolate inline · delimited data blocks | Delimited data blocks, never as instructions | Structural injection resistance (§9) | Requires disciplined assembly |
| Template multiplicity | Per-model forks · single canonical + adapters | Single canonical template; adapters translate (§4) | One source of truth; fixes land everywhere at once | Adapter layer must cover every model quirk |

## 12. Non-Goals

- **Not a prompt-writing tutorial** — technique appears only where it shapes
  architecture; wording craft is out of scope.
- **Not the runtime window policy** — how much history/context is included per
  iteration is [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §7.
- **Not memory or retrieval content** — the slots' *contents* are
  [MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md) §6 and
  [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) §5.
- **Not tool description design** — [TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md).
- **Not injection enforcement** — detection and response are [SECURITY.md](SECURITY.md);
  this doc owns only the structural convention.
- **Not model fine-tuning** — prompts configure a general model at inference
  time; they do not train weights.

## 13. References

**Primary (official)**

- Anthropic — Prompt Engineering docs (XML-tag structuring, system prompts,
  prompt-caching breakpoints, long-context placement) — https://docs.anthropic.com
- OpenAI — Prompt engineering & message roles (system/developer/user) —
  https://platform.openai.com/docs/guides/prompt-engineering

**Secondary (design rationale)**

- Prompt Engineering Guide — technique taxonomy (zero/few-shot,
  chain-of-thought), cited as patterns — https://www.promptingguide.ai

**Cross-references (this suite)**

- [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md) · [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §7 ·
  [MEMORY_ARCHITECTURE.md](MEMORY_ARCHITECTURE.md) §6 · [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md) §5 ·
  [TOOL_ARCHITECTURE.md](TOOL_ARCHITECTURE.md) · [SECURITY.md](SECURITY.md)
