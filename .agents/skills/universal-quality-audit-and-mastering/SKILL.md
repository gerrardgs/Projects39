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
- **Accessibility & Inclusivity**: WCAG 2.2 AA contrast (`4.5:1` text, `3:1` UI), keyboard/screen-reader usability, synced captions on video, flash safety (`<= 3` flashes/sec), plain readable typography.
- **Licensing & Disclosures**: Fonts, images, audio samples, code libraries, and AI/endorsement disclosures verified and recorded.

- **Practitioner Failure Cross-Check (`Cases 01–40`)**: Before issuing `PASS`, match the deliverable against its domain's classic real-world failure cases (`12x` annual/monthly LTV mismatch, `BOLA` tenant leak, `100% K` poster QR, two-pass `-ar 48000` `ebur128`, train/test leakage) in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 5. Pass 5: Adversarial Pre-Mortem & Readiness Scorecard

Adopt the mindset of the toughest critic (skeptical customer, hostile attacker, strict editor, senior staff engineer) and try to break the work. Output a crisp **Mastering Verdict**:

```text
Verdict:            PASS | PASS WITH MINOR FIXES | HOLD (BLOCKERS FOUND)
Critical Blockers:  <must-fix errors in truth, math, safety, or broken functionality>
High-Leverage Polish: <specific cuts or tightenings that raise quality most>
Verified Checks:    <exact tests, meters, formulas, or sources confirmed>
Human Sign-Offs:    <items needing human judgement or licensed legal/CPA/PE/medical review>
```
