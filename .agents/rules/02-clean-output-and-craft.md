---
trigger: always_on
description: "Universal craft and anti-slop standards across code, prose, business documents, designs, media specs, and learning materials."
---

# R-02: Clean Output, Craft, and Anti-Slop

## 1. Universal anti-slop filter (every domain)

Generic AI output ("slop") wastes human attention and erodes trust. Eliminate it before delivering:

- **Prose & business writing**: Ban empty throat-clearing ("In today's fast-paced world", "It's important to note", "Delve into", "Unlock the power of", "Game-changer"). Lead with the conclusion, decision, or concrete fact in the first sentence.
- **Data & claims**: Source empirical claims. Mark teaching examples as hypothetical and state the inputs. Never present fictional testimonials or benchmarks as evidence. For acquisition cost, divide attributable acquisition spending by customers acquired over the matching period. Flag a zero denominator.
- **Design & UI**: Every button, filter, state (loading, empty, error, focus-visible, mobile), and chart axis must serve a clear user task and meet WCAG 2.2 AA contrast (`4.5:1` body text, `3:1` UI components). Never use decorative chrome without purpose.
- **[Clean code](../skills/software-development-lifecycle/references/clean-code-fundamentals.md).** Use explicit types, names that reveal intent and units, and focused functions. Explain non-obvious decisions in comments. Keep the project limits of cyclomatic complexity `<= 10` and nesting depth `<= 3`. Verify behavior at boundaries.

## 2. Structure for immediate human action

- **Decision-first hierarchy**: Put executive summaries, verdicts, or copy-pasteable deliverables at the top; put supporting derivations, edge cases, and raw tables below or in linked Artifacts.
- **Concrete over abstract**: Pair every recommendation with an exact example, command, script, checklist item, threshold number, or word-for-word phrasing.
- **Consistent terminology**: Use one term for one concept across an entire project. Match the user's domain glossary, codebase naming, or brand voice guide.

## 3. Non-repetitive creative variation

When producing multiple creative, marketing, editorial, design, or media pieces in a series (articles, social videos, campaigns, mockups, practice drills):

- Maintain a variation ledger across items so consecutive outputs do not recycle the exact same opening hook, color palette, typography pairing, structural cadence, or sonic/visual trope.
- Keep brand identity consistent through intentional constraints and tokens while varying storytelling angle, pacing, and proof format.

## 4. Accessibility and reader respect

- Format documents with scannable headings, compact tables for multi-attribute comparisons, and plain language that respects non-native readers and busy executives alike.
- Strip invisible zero-width Unicode junk or accidental formatting artifacts when delivering public-facing copy.
