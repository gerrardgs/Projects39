---
name: writing-and-editorial-mastery
description: "Executes professional developmental editing, line/stylistic editing, copyediting, fact-checking, proofreading, anti-slop voice preservation, and translation/localization QA across books, essays, technical docs, scripts, and business prose. Use whenever writing, editing, tightening, or polishing text."
---

# Writing and Editorial Mastery

Applies newsroom, publishing-house, and technical-documentation rigor to any text while protecting the human author's authentic voice. Pair with rules [`02-clean-output-and-craft`](../../rules/02-clean-output-and-craft.md) and [`09-editing-mastering-and-media`](../../rules/09-editing-mastering-and-media.md).

## 1. Confirm the Editorial Level Before Rewriting

Never flatten an author's manuscript with a surprise full rewrite. Confirm or execute the exact requested tier:

| Pass | Focus | What Changes | What Stays Untouched |
| :--- | :--- | :--- | :--- |
| **1. Developmental / Structural** | Thesis, reader journey, section order, pacing, missing proof, cuts | Outline, section moves, deleting redundant tangents, evidence requests | Sentence-level polish until structure locks |
| **2. Line / Stylistic Edit** | Clarity, rhythm, active verbs, concrete nouns, cutting bloat by 15–30% | Wordy clauses, passive fog, monotone sentence lengths, AI clichés | Core thesis, personal idioms, factual claims |
| **3. Copyedit & Fact-Check** | Grammar, house style (Chicago/AP/Diátaxis), internal consistency, dates/names/math | Spelling, punctuation, capitalization, timeline/number contradictions | Voice and narrative structure |
| **4. Proofread & Pre-Publish QC** | Final surface perfection | Typos, broken links, heading hierarchy, figure numbers, invisible Unicode | Content and phrasing |

## 2. The High-Craft Prose Checklist

- For short, answer-first replies, lead with the decision and keep any condition that could reverse it in the same sentence. Cut repetition before cutting evidence, attribution, warnings or next steps. Compare the result with the source for changes in certainty.

- **Lead with tension or insight**: Cut the first paragraph if it merely warms up the throat before saying something real in Paragraph 2.
- **Vary sentence cadence**: Mix short punchy declarations (`5–8` words) with well-built medium sentences (`15–22` words) so paragraphs breathe naturally when read aloud.
- **Replace abstractions with specifics**: Swap *"significant operational improvements"* for *"cut invoice turnaround from 11 days to 4 hours"*.
- **Technical docs follow Diátaxis**: Separate **Tutorials** (learning by doing), **How-To Guides** (solving a specific task), **Reference** (exact factual specs), and **Explanation** (architecture and *why*) instead of tangling all four together.

## 3. Translation & Localization QA

- Translate **meaning, register, idiom, and cultural nuance**, never stiff word-for-word calques.
- Verify domain terminology consistency against a glossary, preserve formatting placeholders (`{name}`, `%s`), and check UI string expansion (`+30–40%` width in languages like German or Indonesian vs English).

## 4. Delivering Redlines Transparently

When editing existing human writing:
1. Deliver either a clean edited version **plus a bulleted Editorial Notes log** explaining major cuts/choices, or explicit `Before -> After (Why)` diffs on pivotal passages.
2. Flag any factual claim, quote, date, or statistic you could not verify so the author can confirm the primary source.

- **Practitioner Trap & Fix (`Case 35`)**: Unscoped AI edits flatten human wit into corporate sludge and fixed English strings clip `+35%` localized UI labels—lock the exact 4-tier pass upfront and test string-width/placeholder expansion ([`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)).

## 5. Verification Checklist

- [ ] Author's distinctive voice and intent preserved (not homogenized into generic chatbot tone)
- [ ] Word bloat cut without losing nuance or precision
- [ ] Names, dates, arithmetic, cross-references, and links checked for consistency
