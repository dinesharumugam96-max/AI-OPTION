# Natenberg Option Volatility Knowledge Base

## Project Overview

This repository contains a structured knowledge base derived from the book *Option Volatility & Pricing: Advanced Trading Strategies and Techniques* by Sheldon Natenberg.

It organizes the book content into three tiers of material:

- **Original** Markdown chapter files representing the split source material.
- **Enriched** chapter files that distill the core ideas into summarized, professional form.
- **Master** reference documents that provide a high-level learning and reference layer for traders and analysts.

## Purpose of the Knowledge Base

The knowledge base is designed to:

- Preserve the logical structure of the original book without reproducing copyrighted text.
- Create accessible, reviewable summaries for study and reference.
- Support structured learning, research, and AI-assisted query workflows.
- Provide a clean repository layout for further enhancement and documentation.

## Folder Structure

The repository is organized as follows:

- `originals/` - Raw chapter splits from the source document.
- `enriched/` - Summarized and reformatted chapter-level content.
- `masters/` - High-level reference documents organized into master topic files.
- `README.md` - This project overview and usage guide.
- `generate_masters.py` - Script used to generate the master reference documents.

## Description of the Folder Contents

| Folder | Purpose | Contents |
|---|---|---|
| `originals/` | Contains the chapter-level Markdown files extracted from the source text. | Chapter files with original headings and structural splits. |
| `enriched/` | Contains enhanced summaries and concept-focused versions of each chapter. | Enriched chapter documents with summaries, concept lists, and notes. |
| `masters/` | Contains consolidated reference documents derived from the enriched chapters. | Reference guides, glossaries, cheat sheets, and AI prompt collections. |

### `originals/`

This folder holds the split Markdown chapters from the source content. Each file corresponds to a specific chapter and preserves the original chapter structure.

### `enriched/`

The `enriched` folder contains material that has been rewritten to emphasize the main concepts, terminology, and practical lessons without reproducing verbatim copyrighted text.

### `masters/`

The `masters` folder contains documents intended for quick reference, review, and structured study. It includes:

- `INDEX.md`
- `GLOSSARY.md`
- `FORMULAS.md`
- `GREEKS_REFERENCE.md`
- `VOLATILITY_GUIDE.md`
- `STRATEGIES.md`
- `RISK_MANAGEMENT.md`
- `DECISION_TREE.md`
- `CHEAT_SHEET.md`
- `FAQ.md`
- `AI_PROMPTS.md`
- `KNOWLEDGE_GRAPH.md`
- `PROFESSIONAL_TRADING_RULES.md`

## How to Navigate the Repository

1. Start in `INDEX.md` to see the organized map of topics and chapter groupings.
2. Open `originals/` when you need the chapter-level source structure.
3. Use `enriched/` to read distilled summaries and concept notes for each chapter.
4. Use `masters/` for quick reference guides, checklists, and AI prompt support.
5. Review `AI_PROMPTS.md` for example prompts that can guide AI assistants.

## How to Use the Knowledge Base with AI Assistants

This repository is well-suited for use with AI assistants such as Claude and ChatGPT.

- Use `AI_PROMPTS.md` as a starting point for prompt ideas.
- Ask the assistant to compare topics, explain key concepts, or summarize a chapter using the enriched content as the source.
- Reference `GLOSSARY.md` and `GREEKS_REFERENCE.md` when querying definitions or Greeks-related questions.
- Use `STRATEGIES.md`, `RISK_MANAGEMENT.md`, and `DECISION_TREE.md` to generate practical trade planning and risk analysis answers.

Example prompt structure:

- "Based on the knowledge base, explain the difference between a bull spread and a bear spread."
- "Summarize the role of implied volatility in option pricing using the repository reference documents."
- "Using the master guides, provide a checklist for managing gamma and theta risk."

## Best Practices for Maintaining the Repository

- Keep chapter-level changes confined to `originals/` and regenerate `enriched/` and `masters/` if the source structure changes.
- Use `generate_masters.py` to rebuild the master reference documents from the enriched chapter summaries.
- Avoid adding copyrighted book excerpts directly to the documentation.
- Keep file naming consistent and use descriptive titles for new material.
- Review and update `AI_PROMPTS.md` as new use cases emerge.

## Future Roadmap

Potential future enhancements include:

- Adding a search index or tagging system for faster concept lookup.
- Extending the master documents with additional diagrams, tables, or decision matrices.
- Creating a versioned changelog for updates to chapter enrichment and master summaries.
- Adding a `scripts/` folder for automation utilities beyond `generate_masters.py`.
- Building a small browser-friendly documentation site from the repository content.

## Version Information

- Repository version: `1.0.0`
- Last updated: July 2026
- Status: Structured knowledge base with original chapter splits, enriched summaries, and master reference documents.

## Contribution Guidelines

Contributions are welcome under the following guidelines:

- Submit changes as pull requests with clear descriptions of the updates.
- Keep improvements focused on repository structure, summaries, or reference quality.
- Maintain the distinction between original source structure, enriched content, and master documents.
- Do not add copyrighted text from the source book.
- Update the `masters/` documents and `AI_PROMPTS.md` when adding new concepts or workflow enhancements.
- Review changes for accuracy and consistency before merging.
