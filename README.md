# AI Trading Copilot

## 1. Executive Overview

The AI Trading Copilot is a knowledge-driven trading intelligence system that transforms authoritative options and technical analysis literature into an actionable, retrieval-augmented AI agent. It bridges the gap between static trading knowledge and dynamic market decision-making by building a structured knowledge pipeline from curated books through chapter enrichment, knowledge graphs, and master knowledge bases to a RAG-backed trading copilot.

**What the system is:** A multi-layered knowledge engineering platform that ingests financial literature, structures it through enrichment and validation, links concepts across sources via a knowledge graph, and serves it through a retrieval-augmented AI agent.

**Why it exists:** Trading decisions require synthesizing knowledge from multiple domains—options pricing, volatility, technical analysis, risk management, and psychology. No single source contains all answers. This system creates a unified, traceable, source-grounded knowledge layer that an AI agent can query without hallucination.

**Target users:** Options traders, quantitative analysts, and AI engineers who need source-grounded trading intelligence grounded in canonical texts.

**Long-term vision:** A self-improving AI trading copilot that can reason across the entire corpus of curated trading knowledge, provide auditable decision support, and adapt to new market data while maintaining strict adherence to its knowledge sources.

### Current implementation status

The executable source of truth is runtime version `0.3.0`. It contains all 11
governed agent implementations, deterministic historical replay, Risk and
Portfolio gates, and paper simulation. The LangGraph entry point is configured
for LangSmith deployment, but the project remains simulation-only and is not
approved for live trading. See the [repository-aligned project map](docs/PROJECT_MAP.md)
and [Phase 7 validation report](docs/phase7/PHASE7_VALIDATION_REPORT.md).

---

## 2. Project Vision

Knowledge-driven trading intelligence, built on the principle that human expertise augmented by AI produces better outcomes than either alone.

- **Source-grounded decision making:** Every AI response traces to a specific chapter, formula, or concept from the knowledge base. No unsupported claims are generated.
- **RAG-based retrieval architecture:** The system retrieves relevant knowledge chunks from a structured repository rather than relying on parametric memory, ensuring accuracy and explainability.
- **Cross-domain synthesis:** The system connects concepts across options pricing, volatility, technical analysis, risk management, and trading psychology—domains that are typically siloed.
- **Market adaptation:** The Indian market knowledge layer adapts global trading concepts to NSE-specific instruments, regulations, and market microstructure.

---

## 3. Core Design Principles

### Single Source of Truth

The repository enforces strict data ownership and traceability:

- **Enriched chapters** are the primary knowledge assets. Every claim in a master document must trace back to an enriched chapter.
- **Master documents** contain validated synthesis. They are the canonical reference for each book and take precedence over enriched chapters for retrieval.
- **Knowledge Graph** manages relationships between concepts across all seven books. It is the single source of truth for inter-book relationships.
- **AI responses must be traceable.** Every piece of information returned by the AI must include a citation identifying the originating book, document type, and chapter.
- **Unsupported concepts must not be introduced.** If the knowledge base does not contain an answer, the AI must explicitly state that the information is not present.

---

## 4. System Architecture

```
Source Books
      |
      ↓
Extraction Layer
      |
      ↓
Chapter Enrichment Layer
      |
      ↓
Quality Validation Layer
      |
      ↓
Knowledge Graph Layer
      |
      ↓
Master Knowledge Base
      |
      ↓
RAG Retrieval Engine
      |
      ↓
Decision Engine
      |
      ↓
AI Trading Copilot
```

### 4.1 Source Books

**Input:** Seven authoritative trading texts spanning options pricing, volatility, technical analysis, and trading psychology.

| Book | Author | Domain |
|------|--------|--------|
| Option Volatility & Pricing | Natenberg | Theoretical foundation |
| Option Trading: Pricing and Volatility Strategies | Sinclair OTP | Practitioner bridge |
| Volatility Trading | Sinclair VT | Volatility specialist |
| Positional Option Trading | Sinclair PO | Advanced positions |
| Options as a Strategic Investment | Macmillan | Strategy encyclopedia |
| Technical Analysis of the Financial Markets | Murphy | Technical analysis |
| Trading in the Zone | Mark Douglas | Trading psychology |

### 4.2 Extraction Layer

**Purpose:** Convert physical/digital books into structured Markdown chapter files.

**Process:**
- Parse source text into chapter-level Markdown files
- Maintain chapter order and metadata
- Preserve original wording in `Originals/` folder
- Output: One Markdown file per chapter in `books/<source>/Originals/`

**Validation:** Source text must be accurately transcribed. Corrections are documented in `REVIEW_CHECKLIST.md`.

### 4.3 Chapter Enrichment Layer

**Purpose:** Transform raw chapter text into structured, AI-readable knowledge with annotations, cross-references, and metadata.

**Process:**
- Add structured annotations to each chapter
- Highlight definitions, formulas, strategies, and decision rules
- Add cross-references to related concepts in other books
- Maintain fidelity to original text; label all additions clearly
- Output: Enriched chapter files in `books/<source>/enriched/`

**Validation:** Enrichment must not alter original meaning. All additions are clearly labeled as editorial content.

### 4.4 Quality Validation Layer

**Purpose:** Ensure accuracy, completeness, and consistency across all extracted and enriched content.

**Components:**
- `REVIEW_CHECKLIST.md` per source: quality review checklist
- Cross-source validation: ensure concepts are consistently defined across books
- Link validation: verify internal Markdown links render correctly
- Source attribution: verify all claims trace to source material

**Output:** Validated enriched chapters and master documents.

### 4.5 Knowledge Graph Layer

**Purpose:** Map relationships between concepts across all seven books, enabling cross-domain reasoning.

**Components:** `Knowledge_graph/KNOWLEDGE_GRAPH.md`, `CONCEPT_SCHEMA.md`, `CROSS_REFERENCE.md`, `RETRIEVAL_RULES.md`

**Output:** Structured concept maps with nodes (concepts, strategies, Greeks, formulas) and edges (relationships, prerequisites, cross-references).

### 4.6 Master Knowledge Base

**Purpose:** Synthesize enriched chapters into consolidated reference documents optimized for retrieval.

**Components:** Per-book `masters/` folder containing standardized master documents.

**Output:** Canonical reference documents (see Section 8).

### 4.7 RAG Retrieval Engine

**Purpose:** Retrieve relevant knowledge chunks from the master knowledge base in response to user queries.

**Process:**
1. Parse user query
2. Route to appropriate source(s) using `RETRIEVAL_RULES.md`
3. Retrieve from master documents first, enriched chapters second, original chapters last
4. Synthesize answer with mandatory citations
5. Return source-grounded response

**Governance:** `RETRIEVAL_RULES.md` defines query routing, source priority, conflict resolution, and citation standards.

### 4.8 Decision Engine

**Purpose:** Transform retrieved knowledge into actionable trading decisions or recommendations.

**Components:**
- Per-source `DECISION_TREE.md` files
- Consolidated decision framework (pending)
- Validation layer ensuring decisions are grounded in retrieved knowledge

### 4.9 AI Trading Copilot

**Purpose:** The user-facing agent that orchestrates retrieval, reasoning, and decision support.

**Capabilities:**
- Natural language query interface
- Multi-source knowledge synthesis
- Source-grounded explanations with citations
- Strategy analysis and comparison
- Risk assessment and position analysis
- Psychology and discipline guidance

---

## 5. Repository Architecture

```
D:\AI Trading/
├── .git/
├── ai_architecture/
│   └── Agent design documents (pending)
├── books/
│   ├── Euan_sinclair_OTP/
│   │   ├── Originals/           # Raw extracted chapters (13 chapters)
│   │   ├── enriched/            # AI-enriched chapters (13 chapters)
│   │   ├── masters/             # 9 master documents
│   │   ├── README.md            # Source metadata
│   │   └── REVIEW_CHECKLIST.md  # Quality checklist
│   ├── Euan_sinclair_PO/
│   │   ├── Originals/           # Raw extracted chapters (10 chapters)
│   │   ├── enriched/            # AI-enriched chapters (10 chapters)
│   │   ├── masters/             # 9 master documents
│   │   ├── README.md
│   │   └── REVIEW_CHECKLIST.md
│   ├── Euan_sinclair_VT/
│   │   ├── Originals/           # Raw extracted chapters (15 chapters)
│   │   ├── enriched/            # AI-enriched chapters (15 chapters)
│   │   ├── masters/             # 9 master documents
│   │   ├── README.md
│   │   └── REVIEW_CHECKLIST.md
│   ├── Mark_douglas_TIZ/
│   │   ├── Originals/           # Raw extracted chapters (11 chapters)
│   │   ├── enriched/            # AI-enriched chapters (11 chapters)
│   │   ├── masters/             # 9 master documents
│   │   ├── README.md
│   │   └── REVIEW_CHECKLIST.md
│   ├── Murphy/
│   │   ├── Originals/           # Raw extracted chapters (19 chapters)
│   │   ├── enriched/            # AI-enriched chapters (19 chapters)
│   │   ├── masters/             # 9 master documents
│   │   ├── README.md
│   │   └── REVIEW_CHECKLIST.md
│   ├── natenberg/
│   │   ├── originals/           # Raw extracted chapters (18 chapters)
│   │   ├── enriched/            # AI-enriched chapters (18 chapters)
│   │   ├── masters/             # 13 master documents
│   │   ├── README.md
│   │   └── REVIEW_CHECKLIST.md
│   └── options macmillan/
│       ├── original/            # Raw extracted chapters (43 chapters + SUMMARY)
│       ├── enriched options/    # AI-enriched chapters (43 chapters + SUMMARY)
│       ├── masters/             # 9 master documents
│       ├── README.md
│       └── REVIEW_CHECKLIST.md
├── knowledge_base/
│   └── indian_market/           # NSE-specific market knowledge (15 modules)
└── Knowledge_graph/             # Cross-book concept mapping (4 documents)
```

### 5.1 Folder Ownership

| Folder | Purpose | Input | Output | Owner |
|--------|---------|-------|--------|-------|
| `books/*/Originals/` | Source text preservation | Physical/digital books | Raw Markdown chapters | Knowledge Engineer |
| `books/*/enriched/` | Structured annotations | Originals | Enriched chapters | AI Enrichment Pipeline |
| `books/*/masters/` | Validated synthesis | Enriched chapters | Master reference docs | Knowledge Architect |
| `books/*/README.md` | Source metadata | Book metadata | Source documentation | Knowledge Engineer |
| `books/*/REVIEW_CHECKLIST.md` | Quality validation | All layers | Quality gate | QA Engineer |
| `knowledge_base/indian_market/` | Market adaptation | NSE regulations/data | Market-specific modules | Domain Expert |
| `Knowledge_graph/` | Concept relationships | All books | Graph schema + mappings | Knowledge Architect |
| `ai_architecture/` | Agent design | System requirements | Agent specifications | AI Architect |

---

## 6. Knowledge Engineering Pipeline

```
Book
 ↓
Extraction
 ↓
Enrichment
 ↓
Review
 ↓
Master Documents
 ↓
Graph Linking
 ↓
Retrieval
 ↓
AI Response
```

### 6.1 Extraction

**What happens:** Physical or digital books are converted to chapter-level Markdown files.

**Validation criteria:**
- Chapter boundaries are correctly identified
- Text is accurately transcribed
- Original formatting (headings, lists, tables) is preserved
- Source metadata (title, author, edition) is captured

**Output artifacts:** `Originals/` folder with one Markdown file per chapter.

### 6.2 Enrichment

**What happens:** Raw chapter text is annotated with structured metadata including definitions, formulas, strategies, decision rules, and cross-references.

**Validation criteria:**
- Enrichment does not alter original meaning
- All additions are clearly labeled as editorial content
- Cross-references point to valid files
- Formulas are transcribed accurately

**Output artifacts:** `enriched/` folder with annotated chapter files.

### 6.3 Review

**What happens:** Enriched chapters are validated against the original text and reviewed for quality.

**Validation criteria:**
- `REVIEW_CHECKLIST.md` is completed for each source
- All internal links are valid
- No unsupported concepts are introduced
- Source attribution is complete

**Output artifacts:** Validated enriched chapters and completed review checklists.

### 6.4 Master Documents

**What happens:** Enriched chapters are synthesized into consolidated reference documents.

**Validation criteria:**
- All claims trace to enriched chapters
- No contradictions between master documents and enriched chapters
- Master documents are organized by function (glossary, formulas, strategies, etc.)
- Each master document has a clear purpose and scope

**Output artifacts:** `masters/` folder with standardized master documents.

### 6.5 Graph Linking

**What happens:** Concepts from all books are linked in the knowledge graph, mapping relationships, prerequisites, and cross-references.

**Validation criteria:**
- All relationships are derived from source material
- No external concepts are introduced
- Schema is consistently applied across all books
- Cross-references are bidirectional where applicable

**Output artifacts:** `KNOWLEDGE_GRAPH.md`, `CONCEPT_SCHEMA.md`, `CROSS_REFERENCE.md`

### 6.6 Retrieval

**What happens:** User queries are routed to the appropriate knowledge sources using the retrieval hierarchy.

**Validation criteria:**
- Retrieval follows the hierarchy: Knowledge Graph → Master Documents → Enriched Chapters → Original Chapters
- All responses include mandatory citations
- No duplicate information is returned
- Unsupported queries are explicitly flagged

**Output artifacts:** Source-grounded AI responses with citations.

### 6.7 AI Response

**What happens:** Retrieved knowledge is synthesized into a coherent, actionable response.

**Validation criteria:**
- Response is grounded exclusively in retrieved knowledge
- All claims are cited
- Conflicts between sources are presented, not resolved
- Unsupported gaps are explicitly stated

**Output artifacts:** User-facing AI response.

---

## 7. Knowledge Source Registry

| Source | Domain | Status | Location | Chapters | Documents |
|--------|--------|--------|----------|----------|-----------|
| McMillan | Strategy encyclopedia | Complete | `books/options macmillan/` | 43 + SUMMARY | 9 masters |
| Natenberg | Theoretical foundation | Complete | `books/natenberg/` | 18 | 13 masters |
| Euan Sinclair (OTP) | Practitioner bridge | Complete | `books/Euan_sinclair_OTP/` | 13 | 9 masters |
| Euan Sinclair (PO) | Advanced positions | Complete | `books/Euan_sinclair_PO/` | 10 | 9 masters |
| Euan Sinclair (VT) | Volatility specialist | Complete | `books/Euan_sinclair_VT/` | 15 | 9 masters |
| Murphy | Technical analysis | Complete | `books/Murphy/` | 19 | 9 masters |
| Mark Douglas (TIZ) | Trading psychology | Complete | `books/Mark_douglas_TIZ/` | 11 | 9 masters |

### 7.1 Book Abbreviations

| Abbreviation | Full Title |
|---|---|
| `NAT` | Natenberg — Option Volatility & Pricing |
| `SOTP` | Sinclair OTP — Option Trading: Pricing and Volatility Strategies |
| `SPO` | Sinclair PO — Positional Option Trading |
| `SVT` | Sinclair VT — Volatility Trading |
| `MUR` | Murphy — Technical Analysis of the Financial Markets |
| `MD` | Mark Douglas TIZ — Trading in the Zone |
| `MAC` | Macmillan — Options as a Strategic Investment |
| `KB` | Knowledge Base (cross-book assets) |

---

## 8. Knowledge Base Architecture

### 8.1 Master Documents

Every book follows a standardized master document structure. The table below documents the purpose, input, and output of each master document type.

| Document | Purpose | Input | Output |
|----------|---------|-------|--------|
| `INDEX.md` | Chapter map and learning order | Enriched chapters | Navigable chapter index |
| `GLOSSARY.md` | Definitions and terminology | Enriched chapters | Alphabetical term definitions |
| `FORMULAS.md` | Mathematical expressions | Enriched chapters | Structured formula reference |
| `STRATEGIES.md` | Strategy construction and comparison | Enriched chapters | Strategy encyclopedia |
| `DECISION_TREE.md` | Trade selection logic | Enriched chapters | Decision flowcharts |
| `RISK_MANAGEMENT.md` | Risk parameters and controls | Enriched chapters | Risk framework |
| `CHEAT_SHEET.md` | Quick reference summaries | Enriched chapters | Condensed key points |
| `FAQ.md` | Common questions and answers | Enriched chapters | Troubleshooting guide |
| `PROMPTS.md` / `AI_PROMPTS.md` | AI query templates | Enriched chapters | Reusable prompt templates |

### 8.2 Book-Specific Extensions

| Book | Additional Master Documents | Purpose |
|------|----------------------------|---------|
| Natenberg | `GREEKS_REFERENCE.md` | Delta, gamma, vega, theta, rho deep-dive |
| Natenberg | `VOLATILITY_GUIDE.md` | Volatility estimation and modeling |
| Natenberg | `PROFESSIONAL_TRADING_RULES.md` | Trading best practices |
| Natenberg | `KNOWLEDGE_GRAPH.md` | Natenberg-specific concept map |
| natenberg | `AI_PROMPTS.md` | AI-specific query patterns |
| natenberg | `KNOWLEDGE_GRAPH.md` | Natenberg-specific concept map |

---

## 9. Indian Market Knowledge Base

`knowledge_base/indian_market/` adapts global trading concepts to the Indian market context. This layer provides NSE-specific knowledge required for trading Indian options.

| Module | Content | Purpose |
|--------|---------|---------|
| `NSE.md` | NSE operational details | Exchange rules and operations |
| `NIFTY.md` | NIFTY index specifics | Index composition and behavior |
| `BANKNIFTY.md` | BANKNIFTY index specifics | Banking sector index details |
| `OPTION_CHAIN.md` | Option chain parsing | Chain structure and data extraction |
| `OPTION_GREEKS.md` | Greeks calculation and interpretation | Indian market Greeks |
| `IMPLIED_VOLATILITY.md` | IV dynamics and models | IV calculation and interpretation |
| `INDIA_VIX.md` | India VIX methodology | Volatility index specifics |
| `OPEN_INTEREST.md` | Open interest analysis | OI as a trading indicator |
| `PUT_CALL_RATIO.md` | PCR analysis | Sentiment indicator |
| `MAX_PAIN.md` | Max pain theory | Theory and application |
| `MARGIN.md` | Margin requirements | Span and exposure margins |
| `SETTLEMENT.md` | Settlement mechanics | Physical vs. cash settlement |
| `CONTRACT_SPECIFICATIONS.md` | Option contract specs | Lot size, expiry, strike intervals |
| `MARKET_MICROSTRUCTURE.md` | Market microstructure rules | Tick size, circuit limits |
| `RISK_MANAGEMENT.md` | Risk management framework | Position limits and risk controls |

### 9.1 Market Adaptation Layer

The Indian market layer serves as the interface between global trading theory and local market reality. It maps concepts from the seven source books to NSE-specific instruments, regulations, and market conventions.

---

## 10. Knowledge Graph Architecture

### 10.1 Components

| File | Purpose |
|------|---------|
| `KNOWLEDGE_GRAPH.md` | Core concept definitions and cross-book relationships |
| `CONCEPT_SCHEMA.md` | Standardized templates for all knowledge objects |
| `CROSS_REFERENCE.md` | Comprehensive cross-reference matrix |
| `RETRIEVAL_RULES.md` | RAG retrieval policies and query routing |

### 10.2 Graph Structure

**Nodes:**
- Concepts (Options, Volatility, Probability, etc.)
- Strategies (Long Call, Straddle, Iron Condor, etc.)
- Greeks (Delta, Gamma, Vega, Theta, Rho)
- Formulas (BSM, Kelly Criterion, etc.)
- Risk Concepts (Position Sizing, Drawdown, etc.)
- Technical Analysis Concepts (Trend, Support/Resistance, etc.)
- Psychology Concepts (Probability Mindset, Discipline, etc.)

**Relationships:**
- Prerequisite: Concept A must be understood before Concept B
- Related: Concept A and Concept B are thematically linked
- Derived: Concept A is derived from Concept B
- Applied In: Concept A is used in Strategy B
- Contrasted With: Concept A is contrasted with Concept B

### 10.3 Concept Linking

Concepts are linked across books using standardized IDs:
- `CPT-{n}` for Concepts
- `STR-{n}` for Strategies
- `GRK-{n}` for Greeks
- `FRM-{n}` for Formulas
- `RSK-{n}` for Risk Concepts
- `VOL-{n}` for Volatility Concepts
- `TA-{n}` for Technical Analysis Concepts
- `PSY-{n}` for Psychology Concepts
- `IND-{n}` for Indicators
- `MC-{n}` for Market Conditions

### 10.4 Retrieval Ranking

Concepts are ranked by retrieval priority (1-5, where 1 is highest):
- **Priority 1:** Core foundational concepts (Options, Greeks, Volatility)
- **Priority 2:** Primary strategies and applications
- **Priority 3:** Secondary concepts and extensions
- **Priority 4:** Supporting details and examples
- **Priority 5:** Edge cases and advanced topics

---

## 11. AI Agent Architecture

| Component | Purpose | Status |
|-----------|---------|--------|
| Data Ingestion | Convert books to structured Markdown | Complete |
| Enrichment Pipeline | Annotate chapters with metadata | Complete |
| Validation Layer | Quality checks and source attribution | Complete |
| Knowledge Graph | Cross-book concept mapping | Complete |
| Master Knowledge Base | Synthesized reference documents | Complete |
| Retrieval Engine | Query routing and document retrieval | Complete |
| Reasoning Layer | Multi-source synthesis and conflict resolution | Complete |
| Decision Engine | Governed advisory and deterministic simulation | Complete for Phase 7 scope |
| Multi-Agent Runtime | Eleven bounded agent implementations | Complete for Phase 7 scope |
| User Interaction Layer | LangGraph chat entry point | Implemented; deployment binding pending |
| Indian Market Adapter | NSE-specific knowledge mapping | Complete |

### 11.1 Data Ingestion

Ingests source books through the extraction layer, producing `Originals/` and `enriched/` chapter files. Each book has a standardized folder structure with source metadata and review checklists.

### 11.2 RAG Pipeline

```
User Query
    ↓
Query Parser
    ↓
Source Router (KNOWLEDGE_GRAPH.md)
    ↓
Document Retriever (Master → Enriched → Original)
    ↓
Context Synthesizer
    ↓
Citation Generator
    ↓
Response Formatter
```

### 11.3 Retrieval Logic

Governed by `RETRIEVAL_RULES.md`. Key principles:
- Single source of truth: master documents take precedence
- Retrieval hierarchy: Knowledge Graph → Master Documents → Enriched Chapters → Original Chapters
- Source priority: Natenberg → Sinclair OTP → Sinclair VT → Sinclair PO → Macmillan → Murphy → Mark Douglas
- Citation mandatory: every response cites originating book, document type, and chapter

### 11.4 Decision Engine

Currently implemented as per-source `DECISION_TREE.md` files. A consolidated decision framework is planned to unify decision logic across all seven books.

### 11.5 Validation Layer

- `REVIEW_CHECKLIST.md` per source ensures quality gates
- `RETRIEVAL_RULES.md` ensures retrieval consistency
- Knowledge Graph ensures cross-source accuracy
- All AI responses must include citations and flag unsupported queries

---

## 12. AI Agent Operating Rules

When AI agents modify this repository:

1. **Read README first.** Understand the system architecture before making changes.
2. **Follow existing architecture.** Do not introduce new folder structures without updating this document.
3. **Maintain naming standards.** Use the established abbreviations and ID conventions (CPT-, STR-, GRK-, etc.).
4. **Do not overwrite validated knowledge.** Master documents and knowledge graph are protected layers.
5. **Update documentation after structural changes.** Any new folder, module, or capability must be reflected in README.md.
6. **Commit changes clearly.** Use the prescribed commit message format.

### 12.1 Modification Boundaries

| Layer | Modification Policy |
|-------|---------------------|
| `Originals/` | Read-only after initial extraction. Corrections documented in REVIEW_CHECKLIST.md. |
| `enriched/` | Editable with clear labeling of additions. Must preserve original text integrity. |
| `masters/` | Protected. Changes require cross-validation against enriched chapters. |
| `Knowledge_graph/` | Protected. Changes require schema review and cross-book validation. |
| `knowledge_base/` | Editable by domain experts. Changes require review. |
| `ai_architecture/` | Editable by AI architects. Changes require architecture review. |

---

## 13. Development Roadmap

| Phase | Scope | Current status |
|---:|---|---|
| 1 | Knowledge foundation | Complete |
| 2 | Knowledge engineering and graph | Substantially complete |
| 3 | AI architecture and governance | Complete for current scope |
| 4 | Eleven-agent specifications | Complete; documents remain Draft-governed |
| 5 | Runtime foundation | Implemented |
| 6 | Eleven-agent runtime | Implemented |
| 7 | Deterministic replay and paper simulation | Implemented; CI and LangSmith deployment validation in progress |
| 8 | Live automation or broker integration | Not started and not authorized |

Current release sequence: prompt-registry reconciliation, green CI, LangGraph
deployment, LangSmith trace validation, then independent security and
quantitative review. Live orders, broker transmission, and real portfolio
mutation remain outside the approved roadmap.

---

## 14. Project Versioning

| Version | Name | Description |
|---------|------|-------------|
| v0.1 | Architecture | Repository structure and design principles established |
| v0.2 | McMillan Integration | First source book extracted and enriched |
| v0.3 | Multi-source Knowledge | All 7 books extracted, enriched, and mastered |
| v0.4 | Indian Market Layer | NSE-specific knowledge base added |
| v0.5 | Knowledge Graph | Cross-book concept mapping and retrieval rules |
| Runtime 0.3.0 | Governed Simulation | Eleven agents, replay, validation and paper simulation |
| v1.0 | AI Trading Copilot Prototype | RAG integration and agent deployment |

**Current executable version:** Runtime `0.3.0` — governed simulation only.

---

## 15. Documentation Maintenance Rules

### When to Update README.md

- New folders are added to the repository
- New knowledge modules are created
- Architecture changes (new layers, new pipelines)
- New AI capabilities or agent components are added
- Knowledge source registry changes (new books added)
- Version milestones are reached

### When NOT to Update README.md

- Minor corrections to individual chapters
- Individual chapter additions within existing books
- Typo fixes or formatting changes
- Internal refactoring that does not change the architecture

### Maintenance Responsibility

The Documentation Architect is responsible for README.md updates. All structural changes must be reviewed against this document before implementation.

---

## 16. Update History

| Date | Change | Commit |
|------|--------|--------|
| 2026-07-18 | Initial README creation | — |
| 2026-07-18 | Upgraded to System Blueprint architecture document | — |
| 2026-08-06 | Resolved merge conflict, reconciled runtime status and linked corrected project map | — |
