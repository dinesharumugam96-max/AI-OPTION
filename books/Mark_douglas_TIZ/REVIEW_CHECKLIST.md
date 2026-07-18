# Enriched Chapter Review Checklist

Use this checklist to review each enriched chapter before it is treated as a reliable source for master documents or AI-assisted retrieval.

**Chapter:** `______________________________`  
**Reviewer:** `_____________________________`  
**Review date:** `____________________________`  
**Source chapter checked:** `Yes / No`  
**Status:** `Draft / Needs revision / Approved`

---

## 1. Markdown formatting

- [ ] The file has one clear H1 title that identifies the chapter.
- [ ] Heading levels follow a logical hierarchy and do not skip unnecessarily.
- [ ] Headings use consistent wording and numbering relative to other enriched chapters.
- [ ] Markdown tables render correctly and have clear column headers.
- [ ] Task lists, numbered lists, bullets, blockquotes, and code blocks render correctly.
- [ ] Inline code is used consistently for formulas, variables, filenames, and commands.
- [ ] Code fences specify a language where doing so improves readability.
- [ ] No malformed links, broken anchors, unclosed code fences, or stray formatting characters remain.
- [ ] Emoji, callouts, and other visual markers are consistent with the repository style.

## 2. Technical accuracy

- [ ] Every substantive claim is supported by the corresponding source chapter.
- [ ] Definitions preserve the source meaning and do not overstate certainty.
- [ ] Market terminology is used correctly and consistently.
- [ ] Directional statements, conditions, and exceptions are preserved accurately.
- [ ] Numerical values, thresholds, defaults, and rule-of-thumb ranges match the source.
- [ ] No external concepts, modern interpretations, or unsupported advice are presented as source material.
- [ ] Any editorial clarification is clearly distinguishable from source-derived content.
- [ ] Any uncertainty, ambiguity, or missing coverage is stated rather than guessed.

## 3. Completeness

- [ ] The chapter includes a concise summary of the main purpose and conclusions.
- [ ] All important concepts from the source chapter are represented.
- [ ] Definitions, assumptions, conditions, and limitations are included where relevant.
- [ ] Important warnings, exceptions, and failure modes are retained.
- [ ] The chapter explains both what to do and when not to use the method or concept.
- [ ] The quick-revision section reflects the complete chapter rather than only one topic.
- [ ] No important source material is omitted solely because it is difficult or technical.

## 4. Strategy explanation

- [ ] Each documented strategy, setup, or method has a clear name.
- [ ] Market bias or directional context is stated when supported by the source.
- [ ] Entry trigger or setup conditions are explained precisely.
- [ ] Confirmation requirements are identified.
- [ ] Invalidation, stop, or exit logic is included where the source provides it.
- [ ] Profit objective or management method is included where the source provides it.
- [ ] Suitable and unsuitable market conditions are stated.
- [ ] Benefits, limitations, and common failure modes are explained.
- [ ] Unsupported payoff, volatility, or time-decay characteristics are marked as not covered rather than inferred.

## 5. Examples

- [ ] Examples clearly illustrate the relevant concept, rule, or workflow.
- [ ] Every illustrative example is explicitly labeled as illustrative when it is not source text.
- [ ] Hypothetical names, prices, quantities, and market references are not attributed to the book.
- [ ] Example calculations are correct and reproducible.
- [ ] The example includes relevant assumptions, entry/exit conditions, and risk limits.
- [ ] The example does not imply a live recommendation or guaranteed outcome.
- [ ] Examples use terminology consistently with the chapter and glossary.
- [ ] Examples add understanding without replacing the source explanation.

## 6. Formulas and calculations

- [ ] Every formula is transcribed correctly from the source or labeled as an editorial/practical addition.
- [ ] Variables and symbols are defined adjacent to the formula or in a table.
- [ ] Units, sign conventions, and calculation direction are unambiguous.
- [ ] Worked examples reproduce the stated result.
- [ ] Formula assumptions and limits are stated.
- [ ] Formula formatting is readable in Markdown and copyable by an AI assistant.
- [ ] Formula references link to the relevant master formula document where available.
- [ ] Concepts with no formula are explicitly described as qualitative or conceptual when appropriate.

## 7. Risk management

- [ ] The chapter identifies relevant financial, execution, and model risks.
- [ ] Position sizing, stop-loss, capital allocation, or exposure limits are included when covered by the source.
- [ ] Risk is separated from profit potential; neither is understated.
- [ ] Conditions that invalidate a trade, setup, or analysis are clear.
- [ ] The chapter addresses common psychological or operational errors when relevant.
- [ ] Risk-management additions are clearly labeled if not source-derived.
- [ ] The chapter does not present risk controls as guarantees against loss.
- [ ] Risk-management guidance aligns with related enriched chapters and master documents.

## 8. Cross-references

- [ ] Related chapters are listed where they materially deepen or qualify the topic.
- [ ] Every cross-reference points to an existing relative Markdown path.
- [ ] Cross-references use the correct chapter title and number.
- [ ] Related master documents are linked where appropriate.
- [ ] Cross-references avoid duplication and point to the best primary explanation.
- [ ] No chapter is referenced solely because it shares a broad keyword.
- [ ] Links have been manually or automatically checked.

## 9. Keywords and tags

- [ ] Keywords accurately reflect the chapter’s principal concepts and methods.
- [ ] Tags use the repository’s established naming style and casing.
- [ ] Synonyms and common search terms are included where useful.
- [ ] Keywords avoid vague, promotional, or unsupported terms.
- [ ] Important instruments, indicators, patterns, risks, or formulas are discoverable by search.
- [ ] Tags do not duplicate each other unnecessarily.
- [ ] Tags are consistent with closely related chapters and master documents.

## 10. Consistency across chapters

- [ ] Shared terms use the same definition across enriched chapters.
- [ ] Shared formulas use the same notation, variables, and calculation conventions.
- [ ] Repeated risk rules and thresholds do not conflict.
- [ ] Chapter templates, section names, and writing style are consistent.
- [ ] Overlapping concepts are cross-referenced rather than re-explained inconsistently.
- [ ] Source material and illustrative additions use consistent attribution labels.
- [ ] Chapter links remain aligned with the master index and master documents.
- [ ] Any intentional difference from another chapter is explained.

## 11. Readability

- [ ] The chapter begins with a clear summary suitable for a first-time reader.
- [ ] Technical language is defined before or when it is first used.
- [ ] Paragraphs are focused and not unnecessarily dense.
- [ ] Lists and tables are used when they improve scanning or comparison.
- [ ] The progression moves from concept to application logically.
- [ ] Caveats are visible and not buried in dense prose.
- [ ] The quick-revision section is concise and faithful to the chapter.
- [ ] Grammar, punctuation, spelling, and capitalization have been reviewed.

## 12. AI retrieval friendliness

- [ ] The title and headings use specific, descriptive terms likely to match user queries.
- [ ] Key definitions are stated explicitly rather than only implied.
- [ ] Important conditions, exceptions, and limitations appear near the relevant claim.
- [ ] Tables use clear headers and complete cell values.
- [ ] Formulas are expressed as plain, copyable text in addition to any prose explanation.
- [ ] The chapter clearly labels source-derived content versus illustrative or editorial material.
- [ ] Cross-references use stable filenames and meaningful link text.
- [ ] The chapter answers likely retrieval questions: what it is, when to use it, when not to use it, risks, and related topics.
- [ ] Unsupported questions can be answered safely with “Not covered in the source chapters.”

## 13. Version control review

- [ ] The change scope is limited to the intended chapter and related master documents.
- [ ] The diff contains no accidental source-text deletion or unrelated formatting churn.
- [ ] New or changed claims have been checked against the source chapter.
- [ ] New links have been validated.
- [ ] New formulas and worked examples have been recalculated.
- [ ] Updates to definitions, formulas, or risk guidance are reflected in affected master documents.
- [ ] Commit message states the chapter, change purpose, and any affected master files.
- [ ] Review status and unresolved issues are documented before merge.

## Final approval

- [ ] All applicable checklist items are complete.
- [ ] Open issues are recorded below or in the relevant issue tracker.
- [ ] The chapter is suitable for inclusion in master reference documents.
- [ ] The chapter is suitable for source-bounded AI retrieval.

### Review notes

```text
Add findings, exceptions, follow-up actions, and source-reference notes here.
```
