---
name: universal-quality-audit-and-mastering
description: "Performs the final pre-release quality audit, anti-slop pass, fact/math verification, edge-case pre-mortem, and mastering sign-off on any deliverable (code, business memo, contract draft, marketing page, manuscript, audio/video master, hardware BOM, or life plan). Use before shipping, publishing, presenting, or signing off important work."
---

# Universal Quality Audit and Final Mastering Gate

Before any important work leaves your desk—whether it is a production release, board memo, client pitch, edited article, mastered video/audio export, hardware schematic, or major life plan—run this five-pass sign-off audit.

## 1. Pass 1: Fitness & Completeness Audit

- Compare the deliverable line-by-line against the original request, audience, and acceptance criteria.
- Hunt down silent omissions: missing error/empty states, unanswered stakeholder objections, missing mobile layout checks, unaddressed downside scenarios, or leftover `TODO` / placeholder markers.

## 2. Pass 2: Truth, Math & Provenance Audit

- **Every number checked**: Re-sum tables, verify percentages against denominators, confirm unit conversions (`monthly vs annual`, `USD vs local`, `mm vs inch`, `LUFS / dBTP`), and test boundary formulas (`0`, negative, max scale).
- **Every claim grounded**: Confirm URLs, citations, API symbols, datasheet specs, and quotes exist and say what is claimed. Label any remaining estimate or unverified external dependency transparently.

## 3. Pass 3: Anti-Slop & Human Craft Pass

- Strip AI clichés, throat-clearing introductions, repetitive sentence openings, hedge bloat, decorative dead UI controls, and generic stock advice.
- Verify **voice & variation**: Does this sound/look authentically human and distinct from prior releases in the series (hook, palette, rhythm, concrete specificity)?

## 4. Pass 4: Safety, Security, Legal & Accessibility Gate

- **Secrets & Privacy**: Zero API keys, internal URLs, private PII, or unintended EXIF GPS/device serial metadata in public exports.
- **Accessibility.** For [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/), check normal text at `4.5:1`, large text at `3:1` and essential component or graphic details at `3:1` against adjacent colors, subject to the criteria’s exceptions. Check keyboard operation, screen-reader output and captions where applicable. Prefer no flashing. For flashing content, evaluate every one-second window under [SC 2.3.1](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold).
- **Licensing & Disclosures**: Fonts, images, audio samples, code libraries, and AI/endorsement disclosures verified and recorded.

- **Compare a known failure.** Select a relevant [case](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md). For instance, recompute customer value with consistent monthly units, inspect printed codes on the final stock, or remeasure the exported master independently. Record the evidence that would uncover a failure.

## 5. Pass 5: Adversarial Pre-Mortem & Readiness Scorecard

Use the failure most likely to change the decision. Hold release when a required check is missing or failed. Use a conditional pass only for minor issues that do not affect acceptance, safety or correctness. Record each unresolved item and who can resolve it.

```text
Verdict:            PASS | PASS WITH MINOR FIXES | HOLD (BLOCKERS FOUND)
Critical Blockers:  <must-fix errors in truth, math, safety, or broken functionality>
High-Leverage Polish: <specific cuts or tightenings that raise quality most>
Verified Checks:    <exact tests, meters, formulas, or sources confirmed>
Remaining checks:   <what was untested, why and who can resolve it>
Human Sign-Offs:    <items needing human judgment or professional review>
```
