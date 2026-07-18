# Euan Sinclair — *Option Trading* Knowledge Base

## Project overview

This repository is a structured Markdown knowledge base built from Euan Sinclair’s *Option Trading: Pricing and Volatility Strategies and Techniques*.

It preserves chapter-level source material, provides enriched study companions, and consolidates the material into master reference documents for research, review, and AI-assisted retrieval.

## Purpose

The knowledge base is designed to make the repository’s documented material easy to:

- navigate by chapter, topic, or workflow;
- compare original and enriched chapter-level material;
- retrieve consolidated terminology, formulas, strategies, and risk guidance; and
- provide as bounded context to AI assistants for source-grounded explanation and analysis.

This repository is a documentation and learning resource. It does not provide investment advice, trade signals, or live-market recommendations.

## Repository structure

```text
.
├── Originals/                         # Chapter-level source Markdown
├── enriched/                          # Structured, enriched chapter companions
│   ├── chapter-01-history.md
│   └── ... chapter-13-risk-management.md
├── masters/                           # Consolidated reference documents
│   ├── INDEX.md
│   ├── GLOSSARY.md
│   ├── FORMULAS.md
│   ├── STRATEGIES.md
│   ├── DECISION_TREE.md
│   ├── RISK_MANAGEMENT.md
│   ├── CHEAT_SHEET.md
│   ├── FAQ.md
│   └── PROMPTS.md
├── .vscode/                           # Editor-specific workspace configuration
└── [book source].md                   # Full-book Markdown source
```

## Folder guide

| Folder | Description | Best use |
| --- | --- | --- |
| `Originals/` | Original chapter-level Markdown extracted for this repository. | Verify source-level context, wording, and chapter order. |
| `enriched/` | Structured study companions for the 13 chapters. | Learn a chapter or locate a concept with its surrounding explanation. |
| `masters/` | Consolidated reference documents derived from the enriched chapters. | Fast retrieval, planning, review, formula lookup, and AI prompt templates. |

## How to navigate

1. Start with [`masters/INDEX.md`](masters/INDEX.md) for the chapter map and logical learning order.
2. Read the relevant enriched chapter for complete context.
3. Use the master documents for targeted reference:

   | Need | Document |
   | --- | --- |
   | Chapter map | [`masters/INDEX.md`](masters/INDEX.md) |
   | Definitions | [`masters/GLOSSARY.md`](masters/GLOSSARY.md) |
   | Equations and calculations | [`masters/FORMULAS.md`](masters/FORMULAS.md) |
   | Strategy comparison | [`masters/STRATEGIES.md`](masters/STRATEGIES.md) |
   | Decision workflow | [`masters/DECISION_TREE.md`](masters/DECISION_TREE.md) |
   | Risk guidance | [`masters/RISK_MANAGEMENT.md`](masters/RISK_MANAGEMENT.md) |
   | Quick review | [`masters/CHEAT_SHEET.md`](masters/CHEAT_SHEET.md) |
   | Common questions | [`masters/FAQ.md`](masters/FAQ.md) |
   | AI-ready instructions | [`masters/PROMPTS.md`](masters/PROMPTS.md) |

4. Follow links from master documents back to `enriched/` whenever you need full context or want to verify a consolidated statement.

## Using the knowledge base with AI assistants

This repository can be supplied to AI assistants, including Claude, as a source-bounded reference set.

Recommended workflow:

1. Provide the relevant enriched chapter(s) and applicable master document(s).
2. State the task clearly—for example, explain a documented concept, compare documented approaches, or review a written trade plan.
3. Require the assistant to cite the supplied chapter links or filenames.
4. Require the assistant to say **“Not covered in the source chapters”** when the supplied material does not answer a request.
5. Use [`masters/PROMPTS.md`](masters/PROMPTS.md) as reusable prompt templates.

Example instruction:

```text
Use only the supplied Euan Sinclair enriched chapters and master documents.
Explain the requested concept, cite the relevant files, and do not add unsupported
market claims, live recommendations, or assumptions from outside this repository.
```

## Maintenance best practices

- Preserve `Originals/` as the reference layer; document any source-text correction.
- Keep enriched additions distinct from source material and label illustrative content clearly.
- Update master documents whenever their supporting enriched chapters change.
- Consolidate repeated definitions and calculations in `masters/` rather than duplicating them.
- Use relative Markdown links so the repository remains portable.
- Validate Markdown rendering and internal links before committing changes.
- Keep AI prompts source-bounded; do not silently fill gaps with outside information.
- Record substantial editorial changes in version notes or commit messages.

## Future roadmap

- Add automated validation for Markdown links and chapter-reference consistency.
- Add a changelog and release tags.
- Add contribution templates for enriched and master-document updates.
- Add searchable metadata or an index-generation workflow.
- Add documented checks for source attribution and unsupported-content flags.

## Version information

| Item | Value |
| --- | --- |
| Knowledge-base version | `1.0.0` |
| Book source | Euan Sinclair, *Option Trading: Pricing and Volatility Strategies and Techniques* |
| Source chapter set | 13 enriched chapter-level Markdown files |
| Repository format | Markdown |
| Versioning approach | Update this section and repository history when material or structure changes. |

## Contribution guidelines

Contributions should improve structure, retrieval, clarity, or source traceability without introducing unsupported book content.

1. Work in the appropriate layer: `Originals/`, `enriched/`, or `masters/`.
2. Keep claims traceable to the relevant chapter(s).
3. Clearly label illustrative examples and repository-level editorial additions.
4. Update affected master documents and links when enriched content changes.
5. Verify Markdown, tables, and relative links locally.
6. In the change description, state the files changed, the reason, and the source chapters affected.

By contributing, you agree to preserve the repository’s source-bounded documentation standard.
