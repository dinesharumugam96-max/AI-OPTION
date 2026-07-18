# John J. Murphy Technical Analysis Knowledge Base

## Project overview

This repository is a structured Markdown knowledge base built from *Technical Analysis of the Financial Markets: A Comprehensive Guide to Trading Methods and Applications* by John J. Murphy (New York Institute of Finance, 1999).

It preserves the chapter-level source material, provides enriched study companions, and consolidates the material into master reference documents for research, review, and AI-assisted retrieval.

## Purpose

The project is designed to make the repository's documented material easy to:

- navigate by chapter, topic, or workflow;
- review in its original and enriched forms;
- reference through consolidated formulas, terminology, risk guidance, and decision support; and
- provide as bounded context to AI assistants for source-grounded explanations and analysis.

The repository is a documentation and learning resource. It does not provide investment advice or live-market recommendations.

## Repository structure

```text
.
├── Originals/                         # Chapter-level source Markdown
├── enriched/                          # Structured, enriched chapter companions
│   └── 00-INDEX.md                    # Chapter index and suggested learning path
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
└── [book source].md                   # Full-book Markdown source
```

## Folder guide

| Folder | Description | Best use |
| --- | --- | --- |
| `Originals/` | Original chapter-level Markdown extracted for this repository. | Verify wording, chapter order, and source-level context. |
| `enriched/` | Structured study companions for the 19 chapters, including summaries, concepts, methods, risks, calculations, examples, and revision material. | Learn a chapter or locate a concept with its surrounding explanation. |
| `masters/` | Consolidated reference documents derived from the enriched chapters. | Fast retrieval, planning, review, formulas, glossary lookup, and AI prompts. |

## How to navigate

1. Start with [`enriched/00-INDEX.md`](enriched/00-INDEX.md) for the chapter sequence and suggested learning path.
2. Read a relevant enriched chapter for complete context.
3. Use `masters/INDEX.md` to identify the related chapter group.
4. Use the master documents for targeted reference:

   | Need | Document |
   | --- | --- |
   | Chapter map | [`masters/INDEX.md`](masters/INDEX.md) |
   | Definitions | [`masters/GLOSSARY.md`](masters/GLOSSARY.md) |
   | Equations and measurement rules | [`masters/FORMULAS.md`](masters/FORMULAS.md) |
   | Setup comparison | [`masters/STRATEGIES.md`](masters/STRATEGIES.md) |
   | Setup-selection workflow | [`masters/DECISION_TREE.md`](masters/DECISION_TREE.md) |
   | Risk and trade-plan controls | [`masters/RISK_MANAGEMENT.md`](masters/RISK_MANAGEMENT.md) |
   | Quick review | [`masters/CHEAT_SHEET.md`](masters/CHEAT_SHEET.md) |
   | Common questions | [`masters/FAQ.md`](masters/FAQ.md) |
   | AI-ready instructions | [`masters/PROMPTS.md`](masters/PROMPTS.md) |

5. Follow links back to `enriched/` whenever you need full context or to verify a consolidated statement.

## Using the knowledge base with AI assistants

This repository can be supplied to AI assistants, including Claude, as a source-bounded reference set.

Recommended workflow:

1. Provide the relevant enriched chapter(s) and the applicable master document(s).
2. State the desired task clearly—for example, explain a formula, compare documented setups, or review a written trade plan.
3. Require the assistant to cite the supplied chapter links or filenames.
4. Require the assistant to say **“Not covered in the source chapters”** when the material does not answer a request.
5. Use [`masters/PROMPTS.md`](masters/PROMPTS.md) as reusable prompt templates.

Example instruction:

```text
Use only the supplied John J. Murphy enriched chapters and master documents.
Explain the requested concept, cite the relevant files, and do not add unsupported
market claims, live recommendations, or options-specific assumptions.
```

## Maintenance best practices

- Preserve `Originals/` as the reference layer; avoid altering source text without documenting the reason.
- Keep enriched content clearly separated from source text and label illustrative additions as illustrative.
- Update master documents when an enriched chapter changes, and retain links to the supporting chapter(s).
- Remove duplication by consolidating shared definitions and formulas in `masters/`.
- Use relative Markdown links so the repository remains portable.
- Validate Markdown rendering and internal links before committing changes.
- Keep AI prompts source-bounded; do not silently fill gaps with outside information.
- Record substantial editorial changes in version notes or commit messages.

## Future roadmap

- Add automated validation for Markdown links and chapter-reference consistency.
- Add a repository changelog and release tags.
- Add a contribution template for enriched and master-document updates.
- Add searchable metadata or an index-generation workflow.
- Add documented quality checks for source attribution and unsupported-content flags.

## Version information

| Item | Value |
| --- | --- |
| Knowledge-base version | `1.0.0` |
| Book source | John J. Murphy, *Technical Analysis of the Financial Markets* (1999) |
| Source chapter set | 19 chapter-level Markdown files |
| Repository format | Markdown |
| Versioning approach | Update this section and repository history when material or structure changes. |

## Contribution guidelines

Contributions should improve structure, retrieval, clarity, or source traceability without introducing unsupported book content.

1. Work in the appropriate layer: `Originals/`, `enriched/`, or `masters/`.
2. Keep claims traceable to the relevant chapter(s).
3. Clearly label any illustrative examples or repository-level editorial additions.
4. Update affected master documents and links when enriched content changes.
5. Verify Markdown, tables, and relative links locally.
6. In the change description, state the files changed, the reason, and any source chapters affected.

By contributing, you agree to preserve the repository's source-bounded documentation standard.
