# Tool Architecture

**Status:** Living document · **Audience:** Engineers joining the platform · **Level:** Child of [AI_ARCHITECTURE.md](AI_ARCHITECTURE.md)

## 1. Purpose & Scope

This document owns **tools**: how capabilities are defined, described,
discovered, executed, and contained — everything between *"the model proposed a
tool call"* and *"an observation returned to the loop."*

The trust stance is inherited from the parent doc and is absolute: **the model
PROPOSES a tool call; the harness VALIDATES its schema, AUTHORIZES it against the
caller's identity, and EXECUTES it.** The model is never a trust boundary — a
proposed call is an untrusted request until the execution path has checked it,
and a tool's own output is untrusted content on the way back (§6).

It stops at five boundaries:

- **[AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §4/§8** — *when/why* a tool is
  invoked, loop-level validation/repair, iteration budgets, loop detection. This
  doc **receives a validated, authorized call and owns everything from there.**
- **[PROMPT_ARCHITECTURE.md](PROMPT_ARCHITECTURE.md) §3** reserves the
  tool-description *slot*; the **design of those descriptions is owned here**
  (§2). That is the explicit handoff: they place the slot, we fill it.
- **[SECURITY.md](SECURITY.md)** — authorization *policy* (who may call what) and
  sandbox *hardening*. This doc defines the enforcement **points** in the
  execution path; that doc defines the **mechanisms**.
- **[WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md)** — durable execution of
  long-running tool calls (crash recovery, retries across restarts).
- **[RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md)** — retrieval as a capability may
  be *exposed* as a tool, but its internals stay there.

## 2. Anatomy of a Tool

The platform's internal tool contract is provider-neutral: **`name`,
`description`, `input_schema` (JSON Schema), `output` shape, and `side_effect`
class** (§3). Adapters map this contract onto **(OpenAI)** function definitions
and **(MCP)** tool definitions; the contract itself is not any vendor's shape.

Two fields do the heavy lifting, in opposite directions:

**(a) The description is prompt surface — description quality *is* selection
accuracy.** The model picks a tool by reading its description (it renders into
[PROMPT_ARCHITECTURE.md](PROMPT_ARCHITECTURE.md)'s reserved slot), so a vague
description causes wrong-tool and missed-tool errors that no downstream check can
fix. Convention for every description: **what it does**, **when to use it**,
**when NOT to** (the boundary against the neighbouring tool), and the
**semantics of each argument** (units, formats, effects) — not just its type.

**(b) The schema is the validation contract — it rejects malformed calls before
execution.** Strict schemas (all required fields listed, `enum` for closed sets,
`additionalProperties: false`) catch bad arguments at the door.
**(OpenAI)** strict mode / Structured Outputs enforces exactly this, but with
constraints worth stating: every property must be in `required` (model an
optional field as a nullable union, not an omission), every object needs
`additionalProperties: false`, and only a subset of JSON Schema is supported.
**Strict mode guarantees the argument's *shape*, not its *correctness*** — a
well-formed call can still be semantically wrong, which is why authorization and
side-effect rules (§3) still apply. **(OpenAI)** also returns arguments as a
**JSON string** the executor must parse, never a pre-parsed object.

## 3. Tool Taxonomy

Tools are classified on three axes. The first is load-bearing: **every "no
retry / requires approval / at-most-once" rule in this document traces back to
the side-effect class here**, and is not re-derived per section.

**Side-effect class** — drives HITL gating (parent **Principle 6**) and retry
permission ([SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §4):

| Side-effect class | Examples | Retry policy | Approval (HITL) |
|---|---|---|---|
| **Read-only** | search, get, list, retrieval-as-a-tool | Auto-retry (backoff + full jitter, SYSTEM_DESIGN §4) | None |
| **Reversible-write** | create draft, write scratch file, set a revertible flag | Retry **only** with an idempotency key | Policy-configurable; off by default |
| **Irreversible-write** | send email, payment, delete record, external POST | **No auto-retry — at-most-once** | **Required** (Principle 6) |

**Execution locality** — where the call runs, which selects the dispatch path
(§5): **native** (in-process function), **external MCP server** (§4), or
**sandboxed code-exec** (§7). Locality is orthogonal to side-effect class: a
native tool and an MCP tool can both be irreversible-writes and inherit the same
no-retry/approval rules above.

**Idempotency** — whether repeating the call is safe. Read-only tools are
idempotent by nature; reversible-writes become retry-safe **only** when they
accept an idempotency key; irreversible-writes are treated as non-idempotent
regardless, which is *why* the table forbids auto-retrying them.

> **Decision needed:** whether reversible-write tools default to HITL-off (as
> above) is a per-tenant risk posture — some deployments may want approval on
> any write. Set with the SECURITY.md policy owners.

## 4. MCP Integration

**MCP (Model Context Protocol) is the platform's standard for *external* tool
servers — not for tools in general.** Native tools (§2) and sandboxed code-exec
(§7) are not MCP; MCP is the wire standard for third-party capability servers.

**Roles (MCP).** A **host** (our platform) creates and manages one or more
**clients**; each **client holds a strict 1:1 connection to one server**. To
integrate N servers, the host runs N clients — a client never fans out to
multiple servers.

```mermaid
flowchart LR
    subgraph HOST["Host — our platform"]
        ORCH["Orchestrator / LLM app"]
        C1["MCP client 1"]
        C2["MCP client 2"]
    end
    S1["MCP server A<br/>stdio subprocess"]
    S2["MCP server B<br/>Streamable HTTP"]
    ORCH --> C1
    ORCH --> C2
    C1 -->|1:1| S1
    C2 -->|1:1| S2
```

**Primitives (MCP).** Servers expose three: **tools** (model-controlled — the
model decides when to call), **resources** (application-driven — the host
decides how to include them as context), and **prompts** (user-controlled —
explicitly selected, e.g. slash commands). The platform primarily consumes
**tools**; resources may feed context, and prompts are out of scope here.

**Transports (MCP).** **stdio** (client launches the server as a local
subprocess) and **Streamable HTTP** (a single HTTP endpoint, optionally using
SSE for streaming) for networked servers. *Streamable HTTP is current; the older
"HTTP+SSE" transport is deprecated* and appears only in a compatibility note.

**Discovery & versioning (MCP).** At session start the client sends `initialize`
(protocol version + capabilities), the server replies with its capabilities,
and the client confirms with `notifications/initialized`; tools are then listed
via `tools/list`, with `notifications/tools/list_changed` for dynamic updates.
The protocol version is a **calendar date** (e.g. `2025-11-25`), negotiated at
`initialize` — the platform **pins** a version rather than floating.

**Trust model.** MCP does **not** enforce security at the protocol level. A
malicious or compromised server is **untrusted input**: its tool descriptions
and results are **data, not instructions** (§6). Enforcement — consent,
allowlisting, result validation — lives in [SECURITY.md](SECURITY.md).

> **Decision needed:** which MCP protocol version the platform pins, and the
> review bar for adding a third-party server to the allowlist.

## 5. Execution Path

From validated call to observation. The call already passed loop-level
validation and HITL gating ([AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md)
§4/§8); the executor **re-validates and re-authorizes as defense in depth** —
the model is never trusted to have pre-cleared itself.

```mermaid
sequenceDiagram
    participant L as Agent loop
    participant TX as Tool executor
    participant AZ as Authorizer
    participant D as Dispatcher
    participant R as Runtime (native / MCP / sandbox)
    L->>TX: validated call (from AGENT §4/§8)
    TX->>TX: re-validate vs schema (defense in depth)
    TX->>AZ: authorize(identity, tool, args)
    AZ-->>TX: allow / deny  (policy → SECURITY.md)
    TX->>D: dispatch by locality (§3)
    D->>R: execute — timeout 30s, resource caps, per-dependency bulkhead
    R-->>D: result | error | timeout
    D-->>TX: raw result
    TX->>TX: shape · truncate (§6) · tag provenance
    TX-->>L: observation (success OR error-as-observation)
```

- **Schema re-validation** — the same schema the loop checked, re-checked here so
  a bug or a bypass upstream cannot reach a runtime.
- **Authorization** is the **enforcement point**: the binding allow/deny against
  the caller's identity happens here; the *policy* is [SECURITY.md](SECURITY.md).
- **Dispatch by locality** routes to the native function, the MCP client, or the
  sandbox (§7).
- **Bounded execution** — a **30 s default timeout**, per-tool resource caps, and
  a **per-dependency concurrency bulkhead** ([SYSTEM_DESIGN.md](SYSTEM_DESIGN.md)
  §3/§4) so one slow tool or server cannot exhaust shared capacity.
- **Errors return as observations, never as exceptions that crash the loop**
  (AGENT §4). A timeout, a denied authorization, or a tool failure becomes a
  structured error observation the model can read and route around.

> **Decision needed:** per-tool timeout overrides — 30 s is a default to
> validate; a report-generation tool and a key-lookup tool should not share one.

## 6. Result Handling

A tool's return value enters the model's context, so it is both a **budget
risk** and an **untrusted input**.

- **Size limits & truncation.** A tool returning 500 KB of JSON would blow the
  context budget. Results over a **10 KB default threshold** are truncated,
  summarized, or paginated — and **the strategy is per tool**: truncate a log
  tail, summarize prose, paginate a record set. The tool declares which.
- **Large-payload pattern.** For genuinely large outputs, return a **reference /
  handle** (an ID, path, or URI the model can pass to a follow-up tool), **not
  the blob**. The bytes stay out of the window until a later step needs a slice.
- **Error taxonomy the model can act on.** Every error observation is tagged
  **retryable** (transient — the model may try again, subject to §3 retry rules),
  **terminal** (will not succeed as-called — change the arguments), or
  **needs-human** (escalate — e.g. an irreversible-write awaiting approval). This
  lets the loop respond instead of guessing.
- **Provenance tagging.** Tool results are **untrusted content entering the
  window**, so each is wrapped and labelled as tool output — the tool-side form
  of the trust labels in [PROMPT_ARCHITECTURE.md](PROMPT_ARCHITECTURE.md) §9.
  Text from a tool (especially an MCP server, §4) is **data to observe, never
  instructions to follow**; detection/response is [SECURITY.md](SECURITY.md).

## 7. Sandboxed Code Execution

The highest-risk tool. It exists because some tasks need **open-ended
computation** — data manipulation, ad-hoc scripts, format conversions — that no
fixed tool schema can enumerate.

- **Isolation requirements.** The sandbox runs with **no ambient credentials**
  (it cannot read the platform's secrets or the caller's tokens), **no network
  by default**, and hard **CPU / memory / wall-clock caps** (default **128 MB
  memory**, plus the §5 timeout) — consistent with the sandbox row of the
  [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) §4 failure table.
- **What crosses the boundary.** **In:** only the explicitly marshaled inputs.
  **Out:** produced artifacts (as references, §6) plus captured stdout/stderr —
  **nothing else.** No implicit filesystem or environment leakage in either
  direction.
- **Lifecycle.** A sandbox is **ephemeral per run** and **recycled on any breach
  or resource-limit hit** — never reused across callers, so state cannot leak
  between runs.

Its side-effect class depends on what it's permitted to do: default-deny network
makes it effectively read-only over the outside world, but a sandbox granted an
egress or write capability inherits the §3 rules for that class. Hardening
specifics (seccomp, namespaces, egress filtering) are [SECURITY.md](SECURITY.md).

> **Decision needed:** whether any workload may grant the sandbox scoped network
> egress, and through what allowlist — the default is none.

## 8. Tool Registry & Lifecycle

Tools are **versioned artifacts**, exactly like prompts.

- **Registry.** Each tool has versioned `schema` + `description`. A change to
  either is tracked; the running platform references tools by name + version.
- **Deprecation.** The model builds **cached habits** around tool names, so a
  tool is not removed abruptly. Its description is first amended to **steer the
  model off it** ("deprecated — use `X` instead"), traffic is watched to zero,
  then it is removed. Removal-before-redirect strands the model calling a tool
  that no longer exists.
- **Per-agent tool subsets.** Which agent sees which tools is a first-class
  control, tied to [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §6 sub-agent
  scoping. It is also a quality lever: **selection accuracy degrades past ~15–20
  tools** in one set, so sub-agents get focused subsets rather than the union.
- **Change gating.** A **description change is a behavior change** (it alters
  selection), so tool changes are **eval-gated like prompts** — a description
  reword is a MINOR, a schema/semantics change a MAJOR, run through the
  regression + eval gates of [PROMPT_ARCHITECTURE.md](PROMPT_ARCHITECTURE.md)
  §6–§7 before rollout.

> **Decision needed:** whether the tool registry is the same artifact store as
> the prompt registry or a sibling — they share versioning and gating mechanics.

## 9. Key Architectural Decisions

| Decision | Options considered | Choice | Rationale | Trade-offs |
|---|---|---|---|---|
| External tool integration | Bespoke per-server adapters · MCP | **MCP** for all external servers | One negotiated protocol, discovery, and trust model instead of N adapters; reuses the ecosystem (deepens parent ADR) | MCP is young; version-pinning + server vetting overhead |
| Schema strictness | Permissive · strict | **Strict** (required-complete, `additionalProperties:false`, enums) | Rejects malformed calls before execution; **(OpenAI)** strict mode enforces it | Optional args need nullable-union modeling; JSON-Schema subset |
| Failure handling | Fail-fast (exception) · error-as-observation | **Error-as-observation** | Loop can recover/route around; never crashes on a tool fault (AGENT §4) | Model may loop on a persistent error — bounded by AGENT §8 loop detection |
| Result size | Return raw · truncate/summarize/paginate + reference | **Bounded per-tool + reference handles** | Protects context budget; keeps large payloads out of the window | Per-tool strategy config; follow-up call to dereference |
| Authorization point | Trust loop-level check · re-authorize in executor | **Re-authorize in executor** | Defense in depth; model never trusted to pre-clear | Duplicated check cost |
| Sandbox network | Egress allowed · default-deny | **Default-deny, no ambient creds** | Smallest blast radius for open-ended code | Some legitimate tasks need an explicit egress grant |
| Tool internal shape | Adopt MCP/OpenAI shape internally · neutral contract | **Neutral contract, adapters at edges** | Not coupled to one vendor; MCP is integration standard, not internal model | An adapter layer to maintain |

## 10. Non-Goals

- **Not when/why a tool is chosen** — selection, loop-level validation/repair,
  iteration budgets, and loop detection are [AGENT_ARCHITECTURE.md](AGENT_ARCHITECTURE.md) §4/§8.
- **Not authorization policy or sandbox hardening mechanisms** — this doc marks
  the enforcement points; [SECURITY.md](SECURITY.md) owns policy and hardening.
- **Not durable/long-running execution** — crash recovery and retries across
  restarts are [WORKFLOW_ENGINE.md](WORKFLOW_ENGINE.md).
- **Not retrieval internals** — [RAG_ARCHITECTURE.md](RAG_ARCHITECTURE.md); RAG
  may be *exposed* as a read-only tool, nothing more.
- **Not a general MCP server SDK** — the platform is an MCP **host/client**
  consuming external servers, not a framework for authoring them.
- **Not building tools into model weights** — tools are external capabilities
  invoked at inference time.

## 11. References

**Primary (official)**

- Model Context Protocol specification (roles, primitives, transports, capability
  negotiation, trust model) — https://modelcontextprotocol.io
- OpenAI — function calling / tools & strict mode (Structured Outputs) —
  https://platform.openai.com/docs
- LangChain — Tools (labeled reference; `python.langchain.com` now redirects to
  the v1 OSS docs) — https://python.langchain.com

**Secondary (design rationale)**

- OpenAI Cookbook — worked tool-use patterns (cited as patterns, not mandates) —
  https://github.com/openai/openai-cookbook
