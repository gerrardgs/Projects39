---
name: studio-and-media-production-pipeline
description: "Architects and runs end-to-end creative, content, video, podcast, editorial, and agency production studios: 11-folder project structure, stage gates, asset/license tracking, variation registries, headless CLI rendering (FFmpeg, Blender, Inkscape, LibreOffice), and multi-channel delivery packages. Use when organizing or executing multi-asset production pipelines."
---

# Creative & Media Studio Production Pipeline

Turns chaotic creative folders (`final_v7_REAL_FINAL_2.mp4`) into a deterministic, auditable production studio capable of shipping zero-defect media, design, and content series at scale (adapted directly from **Projects 29** and **Projects 24** creative-tool automation). Pair with rule [`14-production-pipelines-and-delivery`](../../rules/14-production-pipelines-and-delivery.md).

## 1. The 11-Folder Self-Contained Production Unit (Projects 29 Blueprint)

Give every episode, campaign, client engagement, or release its own self-contained folder `projects/NNN_slug/`:

```text
projects/NNN_slug/
├── 00_brief/          # BRIEF.md: objective, audience, specs, exact duration/size, deadline
├── 01_rules/          # Tokens, house constraints, and variation.json (registered in studio ledger)
├── 02_script/         # Locked script, copy deck, or structured data payload (script.json / .md)
├── 03_storyboard/     # Shot list, wireframe, animatic beats, or layout proof
├── 04_audio_inputs/   # Raw & mastered VO, music stems, SFX, timed .srt/.vtt captions, raw data
├── 05_engine_build/   # Render scripts, project timelines, templates, or build configs
├── 06_assets/         # Fonts, vectors, footage + mandatory LICENSES.md provenance ledger
├── 07_exports/        # Final master deliverables + multi-ratio derivatives + contact sheet
├── 08_audit/          # Automated QC logs (loudness, ffprobe, preflight, contrast, link checks)
├── 09_distribution/   # Channel-native titles, descriptions, chapters, thumbnails, schedule copy
└── 10_research/       # Primary sources, fact-check ledger, citations, and interview notes
```

## 2. Seven-Gate Production Workflow (Never Skip Upstream Locks)

1. **Gate 1 — Brief & Research (`10_research` -> `00_brief`)**: Verify every fact, quote, and platform spec at primary sources before scripting.
2. **Gate 2 — Rules & Variation Lock (`01_rules`)**: Register palette, typography, hook archetype, and sonic/visual signature against prior projects so consecutive releases never look or sound cloned.
3. **Gate 3 — Script / Copy Lock (`02_script`)**: Freeze words and timing before recording voiceover or animating scenes (changing copy after VO/animation requires explicit re-sync).
4. **Gate 4 — Storyboard / Proof (`03_storyboard`)**: Approve low-cost layout/animatic or 1-item pilot slice first.
5. **Gate 5 — Audio & Asset Assembly (`04_audio_inputs`, `06_assets`)**: Verify `LICENSES.md` completeness and measure audio loudness (`-16` / `-14` / `-23` LUFS, `<= -1 dBTP`).
6. **Gate 6 — Headless Build & Multi-Format Export (`05_engine_build` -> `07_exports`)**: Run deterministic CLI builds (`ffmpeg`, `blender -b`, `inkscape`, `sharp`, `libreoffice --headless`), exporting `16:9`, `9:16`, and `1:1` variants from structured tokens rather than manual cropping accidents.
7. **Gate 7 — Objective QC Audit & Distribution Pack (`08_audit` -> `09_distribution`)**: Generate machine-verified `AUDIT.md` + platform-tailored metadata/captions.

## 3. Headless Creative CLI Contract

When driving creative tools via scripts or Antigravity commands:
- Pass explicit arguments arrays (no unescaped shell interpolation on user filenames), pin color spaces/sample rates explicitly, write to temporary output paths then atomic-rename on exit `0`, and verify output existence, byte size `> 0`, page/frame count, and stream integrity right after render.

- **Practitioner Trap & Fix (`Case 37`)**: Ad-hoc `final_v9.mp4` folders ship draft audio and unlicensed fonts—freeze `02_script` and `06_assets/LICENSES.md` before `05_engine_build` and drill `#59` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 4. Verification Checklist

- [ ] Project isolated cleanly with zero missing links, untracked temp clutter, or unlabeled `"final_v3"` files
- [ ] `06_assets/LICENSES.md` and `10_research/fact-check.md` complete before Gate 6 render
- [ ] `08_audit/` records measured technical QC pass across every exported master and derivative
