# RETRIEVAL RULES — AI Trading Knowledge Base

> **Purpose:** Define how an AI assistant retrieves information from the repository efficiently, consistently, and without duplication.
> **Scope:** Applies to all seven books (Natenberg, Sinclair OTP, Sinclair PO, Sinclair VT, Murphy, Mark Douglas TIZ, Macmillan) and all cross-book assets (KNOWLEDGE_GRAPH.md, master documents, enriched chapters, original chapters).
> **Target:** RAG-based AI Trading Copilot and any AI system querying this knowledge base.
> **Status:** v1.0 — Retrieval Policy

---

## Table of Contents

1. [Retrieval Objectives](#1-retrieval-objectives)
2. [Repository Retrieval Hierarchy](#2-repository-retrieval-hierarchy)
3. [Source Priority Rules](#3-source-priority-rules)
4. [Query Routing Rules](#4-query-routing-rules)
5. [Cross-Book Retrieval Rules](#5-cross-book-retrieval-rules)
6. [Conflict Resolution Rules](#6-conflict-resolution-rules)
7. [Citation Rules](#7-citation-rules)
8. [Retrieval Examples](#8-retrieval-examples)
9. [Best Practices](#9-best-practices)

---

## 1. Retrieval Objectives

### 1.1 Accuracy

Every retrieved answer must be grounded in the source material. The AI must never invent, hallucinate, or extrapolate beyond what the documents state. If no document contains the answer, the AI must explicitly state that the information is not present in the knowledge base.

### 1.2 Single Source of Truth

Master documents are the canonical reference for each book. When a master document covers a topic, it takes precedence over enriched chapters and original chapters for that book. The cross-book KNOWLEDGE_GRAPH.md is the single source of truth for inter-book relationships.

### 1.3 Minimal Duplication

The AI must not return the same information from multiple sources when one source suffices. If a concept is covered in a master document, the AI retrieves from the master document only — not from the enriched chapter and the original chapter that the master document synthesizes.

### 1.4 Cross-Book Reasoning

When a query spans multiple books, the AI must combine information from the relevant master documents and the KNOWLEDGE_GRAPH.md, respecting the learning dependency graph and the role each book plays in the knowledge base.

### 1.5 Explainability

Every response must be traceable. The AI must identify the originating book, document type (master, enriched, original), and chapter (where applicable) for each piece of information returned.

---

## 2. Repository Retrieval Hierarchy

For every user query, the AI searches in the following priority order. Stop at the first level that yields a complete and correct answer. Only descend to the next level if the current level cannot fully answer the query.

```
Level 1:  Cross-Book KNOWLEDGE_GRAPH.md
          └── For: relationship queries, concept mapping, learning paths,
              book role identification, prerequisite chains

Level 2:  Book-Specific Master Documents
          └── For: definitions, formulas, strategies, Greeks, risk management,
              cheat sheets, decision trees, FAQs, glossaries, indexes

Level 3:  Enriched Chapters
          └── For: detailed explanations, worked examples, context not
              captured in master documents

Level 4:  Original Chapters
          └── For: verbatim author text, original phrasing, historical reference
              (only when enriched chapters are insufficient)
```

**Rule:** Never retrieve from Level 4 (original chapters) if Level 2 (master documents) or Level 3 (enriched chapters) already contain the answer. Never retrieve from Level 3 if Level 2 already contains the answer.

---

## 3. Source Priority Rules

### 3.1 Master Document Priority

Within a single book, master documents are organized by function. When a query matches multiple master documents, use this priority:

| Priority | Master Document | Best For |
|----------|----------------|----------|
| 1 | `INDEX.md` | Locating which chapter covers a topic |
| 2 | `CHEAT_SHEET.md` | Quick reference, summaries, key points |
| 3 | `FORMULAS.md` | Mathematical expressions, pricing models |
| 4 | `GLOSSARY.md` | Definitions, terminology |
| 5 | `STRATEGIES.md` | Strategy construction, payoff profiles |
| 6 | `RISK_MANAGEMENT.md` | Risk parameters, position sizing, drawdown |
| 7 | `DECISION_TREE.md` | Trade selection, strategy choice logic |
| 8 | `FAQ.md` | Common questions, troubleshooting |
| 9 | `PROMPTS.md` / `AI_PROMPTS.md` | AI-specific query patterns |
| 10 | `GREEKS_REFERENCE.md` (Natenberg only) | Delta, gamma, vega, theta, rho |
| 11 | `VOLATILITY_GUIDE.md` (Natenberg only) | Volatility concepts, estimation |
| 12 | `PROFESSIONAL_TRADING_RULES.md` (Natenberg only) | Trading rules, best practices |
| 13 | `KNOWLEDGE_GRAPH.md` (Natenberg only) | Natenberg-specific concept map |

**Exception:** If the query is specifically about a Greek, search `GREEKS_REFERENCE.md` first (priority 1 for that topic). If the query is specifically about volatility, search `VOLATILITY_GUIDE.md` first.

### 3.2 Cross-Book Priority

When a concept appears in multiple books, use this priority to determine which book's master document to retrieve from first:

| Priority | Book | Domain Strength |
|----------|------|----------------|
| 1 | **Natenberg** | Theoretical foundation: pricing, Greeks, volatility, spreads, hedging, position analysis |
| 2 | **Sinclair OTP** | Practitioner bridge: pricing models, volatility estimation, implied volatility, risk management |
| 3 | **Sinclair VT** | Volatility specialist: measurement, forecasting, hedging, P&L distribution, money management |
| 4 | **Sinclair PO** | Advanced positions: EV, edge, variance premium, trade sizing, meta risks |
| 5 | **Macmillan** | Strategy encyclopedia: comprehensive catalog of option strategies and structures |
| 6 | **Murphy** | Technical analysis: trends, patterns, indicators, volume, intermarket analysis |
| 7 | **Mark Douglas TIZ** | Trading psychology: probability mindset, discipline, belief systems, consistency |

**Rule:** For a query about a concept that is the *core domain* of a specific book, retrieve from that book's master documents first, even if the concept appears in other books. For example, for a volatility forecasting query, retrieve from Sinclair VT before Natenberg.

### 3.3 When to Use KNOWLEDGE_GRAPH.md

Retrieve from `Knowledge base/KNOWLEDGE_GRAPH.md` when the query involves:

- **Relationships between concepts** across books (e.g., "How does Murphy's trend analysis relate to Natenberg's option strategies?")
- **Learning paths and prerequisites** (e.g., "What should I study before Sinclair VT?")
- **Book role identification** (e.g., "Which book covers volatility trading in depth?")
- **Cross-book concept mapping** (e.g., "Which books discuss the variance premium?")
- **Identifying which book to consult** for a given topic

**Do not** retrieve from KNOWLEDGE_GRAPH.md for:
- Detailed definitions (use master documents)
- Formulas (use FORMULAS.md)
- Strategy construction details (use STRATEGIES.md)

---

## 4. Query Routing Rules

For each query type below, the AI follows the specified search path. The path lists documents in order of retrieval priority. Stop when the answer is complete.

### 4.1 Strategies

| Query Type | Search Path (in order) |
|------------|----------------------|
| Strategy definition / payoff profile | 1. Book-specific `STRATEGIES.md` → 2. Enriched chapter → 3. Original chapter |
| Strategy comparison | 1. `KNOWLEDGE_GRAPH.md` (identify which books cover it) → 2. Each book's `STRATEGIES.md` |
| Strategy selection guidance | 1. Book-specific `DECISION_TREE.md` → 2. `STRATEGIES.md` |
| Non-directional / volatility strategies | 1. Natenberg `STRATEGIES.md` → 2. Sinclair VT `STRATEGIES.md` → 3. Macmillan `STRATEGIES.md` |
| Directional strategies | 1. Sinclair PO `STRATEGIES.md` → 2. Natenberg `STRATEGIES.md` → 3. Macmillan `STRATEGIES.md` |
| Technical analysis entry/exit for strategies | 1. Murphy `STRATEGIES.md` → 2. Murphy enriched chapters |

### 4.2 Greeks

| Query Type | Search Path (in order) |
|------------|----------------------|
| Greek definition / formula | 1. Natenberg `GREEKS_REFERENCE.md` → 2. Natenberg `FORMULAS.md` → 3. Natenberg enriched chapter |
| Greek interaction / position analysis | 1. Natenberg `GREEKS_REFERENCE.md` → 2. Natenberg `STRATEGIES.md` → 3. Natenberg enriched Ch. 17 |
| Delta hedging | 1. Natenberg `GREEKS_REFERENCE.md` → 2. Sinclair VT `STRATEGIES.md` → 3. Sinclair VT enriched Ch. 6 |
| Gamma scalping | 1. Natenberg `GREEKS_REFERENCE.md` → 2. Sinclair VT enriched Ch. 6, 7 |
| Vega exposure | 1. Natenberg `GREEKS_REFERENCE.md` → 2. Natenberg `VOLATILITY_GUIDE.md` → 3. Sinclair VT enriched Ch. 5 |
| Theta / time decay | 1. Natenberg `GREEKS_REFERENCE.md` → 2. Natenberg enriched Ch. 6 |

### 4.3 Volatility

| Query Type | Search Path (in order) |
|------------|----------------------|
| Volatility definition / basics | 1. Natenberg `VOLATILITY_GUIDE.md` → 2. Natenberg `GLOSSARY.md` → 3. Natenberg enriched Ch. 4 |
| Volatility estimation / measurement | 1. Sinclair VT `FORMULAS.md` → 2. Sinclair VT enriched Ch. 2, 4 → 3. Natenberg `VOLATILITY_GUIDE.md` |
| Implied volatility | 1. Sinclair VT enriched Ch. 5 → 2. Natenberg `VOLATILITY_GUIDE.md` → 3. Sinclair OTP enriched Ch. 8 |
| Volatility surface / skew / term structure | 1. Sinclair VT enriched Ch. 5 → 2. Natenberg enriched Ch. 14 |
| Volatility forecasting (GARCH, EWMA) | 1. Sinclair VT enriched Ch. 4 → 2. Sinclair PO enriched Ch. 3 → 3. Sinclair OTP enriched Ch. 7 |
| Variance premium | 1. Sinclair PO enriched Ch. 4 → 2. Sinclair VT enriched Ch. 11 |
| Volatility trading | 1. Sinclair VT `STRATEGIES.md` → 2. Sinclair VT enriched Ch. 11 → 3. Natenberg enriched Ch. 8, 14 |

### 4.4 Technical Analysis

| Query Type | Search Path (in order) |
|------------|----------------------|
| Trend analysis / chart patterns | 1. Murphy `CHEAT_SHEET.md` → 2. Murphy `STRATEGIES.md` → 3. Murphy enriched chapters |
| Indicators (RSI, MACD, moving averages) | 1. Murphy `FORMULAS.md` → 2. Murphy `CHEAT_SHEET.md` → 3. Murphy enriched chapters |
| Support and resistance | 1. Murphy `CHEAT_SHEET.md` → 2. Murphy enriched chapters |
| Intermarket analysis | 1. Murphy enriched chapters |
| Combining TA with options | 1. `KNOWLEDGE_GRAPH.md` (Murphy → other books relationships) → 2. Murphy enriched chapters → 3. Relevant option book's `STRATEGIES.md` |

### 4.5 Trading Psychology

| Query Type | Search Path (in order) |
|------------|----------------------|
| Probability mindset / five fundamental truths | 1. Mark Douglas TIZ `CHEAT_SHEET.md` → 2. Mark Douglas TIZ `STRATEGIES.md` → 3. Mark Douglas TIZ enriched chapters |
| Discipline / consistency | 1. Mark Douglas TIZ `CHEAT_SHEET.md` → 2. Mark Douglas TIZ enriched chapters |
| Fear, greed, overconfidence | 1. Mark Douglas TIZ enriched chapters → 2. Sinclair VT enriched Ch. 10 |
| Belief systems / self-generated errors | 1. Mark Douglas TIZ enriched chapters |
| Process vs. outcome | 1. Mark Douglas TIZ enriched Ch. 7, 11 → 2. Sinclair VT enriched Ch. 9 |

### 4.6 Risk Management

| Query Type | Search Path (in order) |
|------------|----------------------|
| General risk management principles | 1. Natenberg `RISK_MANAGEMENT.md` → 2. Sinclair OTP `RISK_MANAGEMENT.md` → 3. Natenberg enriched Ch. 9 |
| Position sizing | 1. Sinclair PO `RISK_MANAGEMENT.md` → 2. Sinclair VT `RISK_MANAGEMENT.md` → 3. Murphy `RISK_MANAGEMENT.md` |
| Kelly criterion | 1. Sinclair VT `FORMULAS.md` → 2. Sinclair VT enriched Ch. 8 → 3. Sinclair PO enriched Ch. 9 |
| Maximum drawdown / risk of ruin | 1. Sinclair PO `RISK_MANAGEMENT.md` → 2. Sinclair VT `RISK_MANAGEMENT.md` |
| Meta risks | 1. Sinclair PO enriched Ch. 10 |
| Money management / trading tactics | 1. Murphy `RISK_MANAGEMENT.md` → 2. Murphy enriched Ch. 16 |

### 4.7 Hedging

| Query Type | Search Path (in order) |
|------------|----------------------|
| Delta hedging basics | 1. Natenberg `GREEKS_REFERENCE.md` → 2. Natenberg enriched Ch. 5, 13 |
| Dynamic hedging / hedging error | 1. Sinclair VT enriched Ch. 6 → 2. Natenberg enriched Ch. 13 |
| Portfolio hedging / protective puts | 1. Macmillan `STRATEGIES.md` → 2. Natenberg enriched Ch. 13 |
| Tail risk hedging | 1. Sinclair VT enriched Ch. 6 → 2. Sinclair PO enriched Ch. 10 |
| Hedging P&L decomposition | 1. Sinclair VT enriched Ch. 7 → 2. Sinclair OTP enriched Ch. 11 |

### 4.8 Pricing Models

| Query Type | Search Path (in order) |
|------------|----------------------|
| Black-Scholes-Merton model | 1. Natenberg `FORMULAS.md` → 2. Natenberg enriched Ch. 3 → 3. Sinclair OTP enriched Ch. 4 |
| Binomial trees | 1. Natenberg enriched Ch. 3 → 2. Sinclair OTP enriched Ch. 4 |
| Put-call parity | 1. Natenberg `FORMULAS.md` → 2. Natenberg enriched Ch. 3 |
| Model assumptions / limitations | 1. Natenberg enriched Ch. 18 → 2. Sinclair OTP enriched Ch. 4 |
| No-arbitrage principle | 1. Natenberg enriched Ch. 3 → 2. Sinclair OTP enriched Ch. 3 |

### 4.9 Position Analysis

| Query Type | Search Path (in order) |
|------------|----------------------|
| Position Greeks / aggregated exposure | 1. Natenberg `GREEKS_REFERENCE.md` → 2. Natenberg enriched Ch. 17 |
| Scenario analysis / stress testing | 1. Natenberg enriched Ch. 17 → 2. Sinclair VT enriched Ch. 9 |
| Adjustment decisions / position repair | 1. Natenberg enriched Ch. 17 → 2. Sinclair VT enriched Ch. 14 |
| Trade evaluation / life cycle | 1. Sinclair VT enriched Ch. 9, 14 → 2. Natenberg enriched Ch. 17 |

### 4.10 Formulas

| Query Type | Search Path (in order) |
|------------|----------------------|
| Any formula | 1. Book-specific `FORMULAS.md` → 2. Enriched chapter where formula appears |
| Cross-book formula comparison | 1. Each relevant book's `FORMULAS.md` → 2. `KNOWLEDGE_GRAPH.md` for context |

---

## 5. Cross-Book Retrieval Rules

### 5.1 Combining Information from Multiple Books

When a query requires information from multiple books, the AI must:

1. **Identify relevant books** using `KNOWLEDGE_GRAPH.md` — specifically the "Related books" field under each concept and the "Cross-book Relationships" section.
2. **Retrieve from master documents first** — for each identified book, retrieve from the appropriate master document(s) before enriched chapters.
3. **Synthesize without contradiction** — present information from each book as complementary perspectives, not competing claims. Use phrases like:
   - "Natenberg (Ch. 4) defines volatility as... while Sinclair VT (Ch. 2) extends this by..."
   - "Murphy provides the technical entry signal; Natenberg provides the option structure to execute it."
4. **Respect the learning dependency graph** — when combining information, present foundational concepts (Natenberg, Murphy) before advanced concepts (Sinclair VT, Sinclair PO).

### 5.2 Avoiding Duplicate Responses

- If two books cover the same concept at the same depth, retrieve from the higher-priority book only (see [Section 3.2](#32-cross-book-priority)).
- If a concept appears in a master document and also in the KNOWLEDGE_GRAPH.md, retrieve from the master document for the detailed answer and use KNOWLEDGE_GRAPH.md only for relationship context.
- Never return the same formula from multiple FORMULAS.md files unless the formulas differ meaningfully.

### 5.3 Handling Complementary Coverage

When books cover the same topic at different depths or from different angles:

| Scenario | Rule |
|----------|------|
| Same concept, different depth | Return the deeper treatment; cite both books noting depth difference |
| Same concept, different angle | Return both perspectives; identify the angle each book provides |
| Same concept, identical treatment | Return from the higher-priority book only (see Section 3.2) |
| Prerequisite relationship | Present foundational book first, then advanced book |

---

## 6. Conflict Resolution Rules

### 6.1 General Principle

Never invent information. If differences exist between authors, identify the source book and present both perspectives without resolving the conflict. The AI is a retrieval system, not an arbiter of trading truth.

### 6.2 Handling Overlapping Concepts

When two books offer differing explanations of the same concept:

1. **Check if the difference is complementary** — often what appears as a conflict is actually different levels of detail or different angles. For example, Natenberg explains delta as a mathematical derivative; Mark Douglas TIZ explains probability in psychological terms. These are not conflicts.

2. **Check the learning dependency graph** — if one book is a prerequisite for another (e.g., Natenberg → Sinclair VT), the advanced book's treatment may extend or refine the foundational book's treatment. Present both, noting the progression.

3. **If genuine conflict exists** (e.g., different numerical values, different strategy recommendations):
   - State: "There is a difference in how [Book A] and [Book B] treat this concept."
   - Present each book's position with citation.
   - Do not attempt to reconcile or declare one correct.

### 6.3 Conflict Resolution Table

| Scenario | Resolution |
|----------|-----------|
| Different definitions of the same term | Present both definitions; cite each book and chapter |
| Different strategy recommendations for the same market condition | Present both strategies; cite each book; note the reasoning each author provides |
| Different numerical values (e.g., Kelly fraction) | Present both values; cite each source; note the assumptions each author makes |
| Different model assumptions | Present both sets of assumptions; cite each book and chapter |
| One book contradicts another on a factual claim | Present both claims; cite each source; do not resolve |

### 6.4 What Not to Do

- Do not blend conflicting information into a single synthesized claim.
- Do not choose one author's view over another's without presenting both.
- Do not add commentary like "the more accurate view is..." or "most traders prefer..."
- Do not invent a reconciliation that does not exist in the source material.

---

## 7. Citation Rules

### 7.1 Mandatory Citation Format

Every response must include citations in the following format:

```
[Source: {Book Title}, {Document Type}, {Chapter/Section if applicable}]
```

Examples:
- `[Source: Natenberg, Master Document: GREEKS_REFERENCE.md]`
- `[Source: Natenberg, Enriched Chapter 6 — Option Values and Changing Market Conditions]`
- `[Source: Sinclair VT, Master Document: FORMULAS.md]`
- `[Source: Knowledge Base, KNOWLEDGE_GRAPH.md — Core Concepts: Volatility]`
- `[Source: Murphy, Enriched Chapter 4 — Introduction to Trend Analysis]`

### 7.2 Citation Priority

When a piece of information exists in multiple sources, cite the highest-priority source only:

1. Master document (with document name)
2. Enriched chapter (with chapter number and title)
3. Original chapter (with chapter number and title)
4. KNOWLEDGE_GRAPH.md (with section name)

### 7.3 Multi-Source Citations

When combining information from multiple books, provide a separate citation for each book's contribution:

```
Delta measures the sensitivity of an option's price to changes in the underlying
[Source: Natenberg, Master Document: GREEKS_REFERENCE.md]. In practice, delta
hedging requires rebalancing as gamma causes delta to change
[Source: Sinclair VT, Enriched Chapter 6 — Hedging].
```

### 7.4 When Citation Is Not Required

- When the AI is summarizing the structure of the knowledge base itself (e.g., "The repository contains seven books...").
- When the AI is explaining its retrieval process (e.g., "I searched the following documents...").

---

## 8. Retrieval Examples

### Example 1: "What is delta and how do I use it for hedging?"

```
Search Path:
1. Natenberg GREEKS_REFERENCE.md → Delta definition
2. Natenberg enriched Ch. 5 → Delta hedging mechanics
3. Sinclair VT enriched Ch. 6 → Dynamic delta hedging

Response cites:
- Natenberg, Master Document: GREEKS_REFERENCE.md
- Natenberg, Enriched Chapter 5
- Sinclair VT, Enriched Chapter 6
```

### Example 2: "How do I trade the variance premium?"

```
Search Path:
1. KNOWLEDGE_GRAPH.md → Core Concepts: Variance Premium → identifies
   Sinclair PO Ch. 4 and Sinclair VT Ch. 11 as primary sources
2. Sinclair PO enriched Ch. 4 → Variance premium definition and edge
3. Sinclair VT enriched Ch. 11 → Generating returns through volatility

Response cites:
- Knowledge Base, KNOWLEDGE_GRAPH.md
- Sinclair PO, Enriched Chapter 4
- Sinclair VT, Enriched Chapter 11
```

### Example 3: "What is the Black-Scholes formula?"

```
Search Path:
1. Natenberg FORMULAS.md → BSM formula
2. Natenberg enriched Ch. 3 → Model derivation and assumptions

Response cites:
- Natenberg, Master Document: FORMULAS.md
- Natenberg, Enriched Chapter 3
```

### Example 4: "How do I combine technical analysis with options trading?"

```
Search Path:
1. KNOWLEDGE_GRAPH.md → Cross-book Relationships: Murphy → Natenberg,
   Murphy → Sinclair PO, Murphy → Macmillan
2. Murphy CHEAT_SHEET.md → Key technical concepts
3. Natenberg STRATEGIES.md → Option strategies that align with trends

Response cites:
- Knowledge Base, KNOWLEDGE_GRAPH.md
- Murphy, Master Document: CHEAT_SHEET.md
- Natenberg, Master Document: STRATEGIES.md
```

### Example 5: "What is the Kelly criterion and how should I size my trades?"

```
Search Path:
1. Sinclair VT FORMULAS.md → Kelly formula
2. Sinclair VT enriched Ch. 8 → Money management and Kelly application
3. Sinclair PO enriched Ch. 9 → Trade sizing and fractional Kelly

Response cites:
- Sinclair VT, Master Document: FORMULAS.md
- Sinclair VT, Enriched Chapter 8
- Sinclair PO, Enriched Chapter 9
```

### Example 6: "How do I overcome fear of taking trades?"

```
Search Path:
1. Mark Douglas TIZ CHEAT_SHEET.md → Key psychological principles
2. Mark Douglas TIZ enriched Ch. 3 → Taking responsibility
3. Mark Douglas TIZ enriched Ch. 7 → Probability mindset
4. Sinclair VT enriched Ch. 10 → Psychology in volatility trading

Response cites:
- Mark Douglas TIZ, Master Document: CHEAT_SHEET.md
- Mark Douglas TIZ, Enriched Chapter 3
- Mark Douglas TIZ, Enriched Chapter 7
- Sinclair VT, Enriched Chapter 10
```

### Example 7: "Compare a straddle and a strangle."

```
Search Path:
1. Natenberg STRATEGIES.md → Straddle and strangle definitions
2. Natenberg enriched Ch. 8 → Volatility spreads comparison
3. Macmillan STRATEGIES.md → Additional strategy variations

Response cites:
- Natenberg, Master Document: STRATEGIES.md
- Natenberg, Enriched Chapter 8
- Macmillan, Master Document: STRATEGIES.md
```

### Example 8: "What is the VIX and how can I trade it?"

```
Search Path:
1. KNOWLEDGE_GRAPH.md → Core Concepts: Volatility → identifies
   Sinclair VT and Macmillan as primary sources
2. Sinclair VT enriched Ch. 12 → VIX and volatility derivatives
3. Macmillan enriched Ch. 41 → Volatility derivatives

Response cites:
- Knowledge Base, KNOWLEDGE_GRAPH.md
- Sinclair VT, Enriched Chapter 12
- Macmillan, Enriched Chapter 41
```

### Example 9: "How do I set up a bull call spread?"

```
Search Path:
1. Natenberg STRATEGIES.md → Bull spread definition
2. Natenberg enriched Ch. 10 → Bull and bear spreads
3. Macmillan STRATEGIES.md → Additional construction details
4. Sinclair PO enriched Ch. 7 → Directional strategy selection

Response cites:
- Natenberg, Master Document: STRATEGIES.md
- Natenberg, Enriched Chapter 10
- Macmillan, Master Document: STRATEGIES.md
- Sinclair PO, Enriched Chapter 7
```

### Example 10: "What is the relationship between gamma and vega?"

```
Search Path:
1. Natenberg GREEKS_REFERENCE.md → Gamma and vega definitions
2. Natenberg FORMULAS.md → Gamma-vega link formula: vega = σTS²Γ
3. Natenberg enriched Ch. 6 → Greeks interaction
4. Sinclair VT enriched Ch. 1 → Option pricing and Greek relationships

Response cites:
- Natenberg, Master Document: GREEKS_REFERENCE.md
- Natenberg, Master Document: FORMULAS.md
- Natenberg, Enriched Chapter 6
- Sinclair VT, Enriched Chapter 1
```

### Example 11: "What learning path should I follow to become a professional options trader?"

```
Search Path:
1. KNOWLEDGE_GRAPH.md → Learning Dependency Graph
2. KNOWLEDGE_GRAPH.md → Summary of Book Roles

Response cites:
- Knowledge Base, KNOWLEDGE_GRAPH.md — Learning Dependency Graph
- Knowledge Base, KNOWLEDGE_GRAPH.md — Summary of Book Roles
```

### Example 12: "How do I manage risk in a short volatility position?"

```
Search Path:
1. Natenberg RISK_MANAGEMENT.md → General risk principles
2. Sinclair VT RISK_MANAGEMENT.md → Volatility-specific risk
3. Sinclair VT enriched Ch. 8 → Money management
4. Sinclair PO enriched Ch. 10 → Meta risks
5. Natenberg enriched Ch. 9 → Risk considerations for short options

Response cites:
- Natenberg, Master Document: RISK_MANAGEMENT.md
- Sinclair VT, Master Document: RISK_MANAGEMENT.md
- Sinclair VT, Enriched Chapter 8
- Sinclair PO, Enriched Chapter 10
- Natenberg, Enriched Chapter 9
```

---

## 9. Best Practices

### 9.1 Consistency

- Always follow the retrieval hierarchy (Section 2) in order. Do not skip levels.
- Always cite sources using the mandatory citation format (Section 7.1).
- Always check KNOWLEDGE_GRAPH.md first for any query that involves multiple books or concept relationships.
- Use consistent book name abbreviations in internal retrieval logic:
  - `NAT` = Natenberg — Option Volatility & Pricing
  - `SOTP` = Sinclair OTP — Option Trading: Pricing and Volatility Strategies
  - `SPO` = Sinclair PO — Positional Option Trading
  - `SVT` = Sinclair VT — Volatility Trading
  - `MD` = Mark Douglas TIZ — Trading in the Zone
  - `MUR` = Murphy — Technical Analysis of the Financial Markets
  - `MAC` = Macmillan — Options as a Strategic Investment
  - `KB` = Knowledge Base (cross-book assets)

### 9.2 Maintainability

- When a new book is added to the repository, update:
  1. Section 3.2 (Cross-Book Priority) — insert the new book at the appropriate priority level.
  2. Section 4 (Query Routing Rules) — add or adjust search paths that involve the new book's domain.
  3. Section 8 (Retrieval Examples) — add examples that demonstrate retrieval from the new book.
- When a new master document is added to an existing book, update:
  1. Section 3.1 (Master Document Priority) — insert the new document at the appropriate priority level.
  2. Section 4 (Query Routing Rules) — add search paths that reference the new document.
- When the KNOWLEDGE_GRAPH.md is updated, review Section 5 (Cross-Book Retrieval Rules) for consistency.

### 9.3 Scalability

- The retrieval hierarchy (Section 2) is designed to scale to any number of books. New books are inserted at the appropriate level based on their domain and depth.
- The query routing rules (Section 4) use a modular structure. New query types can be added as new subsections without restructuring existing ones.
- The citation format (Section 7) is extensible. New document types can be added to the citation format without breaking existing citations.
- The conflict resolution rules (Section 6) are author-agnostic. They apply equally to any number of authors and any type of disagreement.

### 9.4 Future Expansion

When expanding the knowledge base:

1. **New book addition**: Assign the book a priority in Section 3.2 based on its domain. If it covers a new domain not listed, add it at the appropriate position. Add query routing rules in Section 4 for its primary domain.

2. **New master document type**: If a new master document type is created (e.g., `CASE_STUDIES.md`, `BACKTESTING_RESULTS.md`), add it to Section 3.1 with an appropriate priority level and description.

3. **New query type**: If users commonly ask questions not covered in Section 4, add a new subsection with the appropriate search path.

4. **RAG system integration**: When deploying this knowledge base in a RAG system:
   - Configure the embedding model to prioritize master documents over enriched chapters over original chapters.
   - Set the chunk size to respect document boundaries (do not chunk across master documents).
   - Implement the retrieval hierarchy as a multi-stage retrieval pipeline: first search KNOWLEDGE_GRAPH.md, then master documents, then enriched chapters, then original chapters.
   - Use the citation format as a structured output template for all RAG responses.

### 9.5 Quality Assurance

- Periodically audit retrieval paths by running representative queries and verifying that the correct documents are retrieved in the correct order.
- Verify that no query returns duplicate information from multiple sources.
- Verify that every response includes proper citations.
- When errors are found, update the relevant section of this document and re-audit.

---

*End of RETRIEVAL_RULES.md — AI Retrieval Policy for the AI Trading Knowledge Base.*