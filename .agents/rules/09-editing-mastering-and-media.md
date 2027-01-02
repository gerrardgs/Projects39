---
trigger: model_decision
description: "Activate for text/copy editing, proofreading, photo retouching, video editing, motion graphics, color grading, audio mixing, and audio/visual mastering."
---

# R-09: Editing, Mastering, and Media Production

## 1. Non-destructive workflow and author fidelity

- **Never destroy the source.** Work on copies, branches, adjustment layers, or versioned timelines; keep raw masters (`RAW`, `WAV` 24/32-bit float, camera log footage, original manuscript draft) untouched.
- **Preserve human voice in editorial work.** Distinguish four passes clearly and confirm which pass the user wants before rewriting:
  1. *Developmental / Structural Edit* (argument flow, pacing, missing evidence, cuts)
  2. *Line / Stylistic Edit* (clarity, rhythm, sentence tightening, anti-slop pass)
  3. *Copyedit & Fact-Check* (grammar, consistency against style guide, verifying names/dates/numbers)
  4. *Proofread & Pre-Press/Publish QC* (typos, links, formatting, metadata, captions)

## 2. Objective mastering standards (measure, never guess)

- **Audio Mastering**: Verify integrated loudness, short-term dynamics, true peak, phase/mono compatibility, and head/tail silence with objective meters (`ffmpeg ebur128` or DAW meters):
  - Spotify Normal playback references `-14 LUFS`. Spotify recommends peaks below `-1 dBTP` or below `-2 dBTP` when mastered louder than `-14 LUFS`. Verify each service separately.
  - Example house targets for podcasts, spoken stereo and mobile video include **`-16 LUFS` integrated**, **`<= -1.0 dBTP`** (mono podcasts often `-19 LUFS`).
  - EBU R 128 uses `-23 LUFS` and `≤ -1 dBTP`. For ATSC A/85 without a prior agreement or metadata, target `-24 LKFS` with peaks below `-2 dBTP`. Check the broadcaster’s delivery specification.
- **Video & Color Mastering**: Verify exact frame count/duration (`frame = f(t)`), color space tags (`BT.709` SDR vs `BT.2100` PQ/HLG HDR), safe title zones (avoiding Reels/TikTok/Shorts UI overlays), caption sync (`.srt`/`.vtt`), text contrast (`>= 4.5:1`), and flash safety (`<= 3` flashes/sec, WCAG 2.3.1).
- **Photo & Graphic Mastering**: Export in target color profile (`sRGB` for web, documented ICC/CMYK + bleed for print), strip unintended GPS/serial EXIF privacy leaks, and preserve required licensing/C2PA disclosures.

## 3. Anti-repetition variation discipline (series production)

When producing serialized videos, designs, episodes, or articles (inspired by Projects 29 deterministic studio rules), check new episodes against prior releases so they vary across:
- Visual palette / lighting mood, typography pairing, opening hook archetype, scene transition/effect set, and musical key/tempo/sonic texture.

## 4. Licensing and attribution ledger

- Use only properly licensed fonts (e.g., OFL/commercial license), stock media, samples, and LUTs. Record source URLs, license terms, and attribution requirements alongside every project's assets.
