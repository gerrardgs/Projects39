---
trigger: model_decision
description: "Activate for end-to-end production workflows: media/video/audio studio pipelines, batch creative rendering, software/asset release pipelines, live event/broadcast production, and physical manufacturing (EVT/DVT/PVT, QC, supply chain)."
---

# R-14: End-to-End Production Pipelines, Studio Operations, and Delivery

## 1. Self-contained, reproducible production architecture

- **Deterministic builds (`output = f(inputs, seed, config)`)**: Production outputs—whether rendered video frames, mastered audio bounces, print packages, firmware binaries, or manufacturing travelers—must be reproducible from versioned source inputs without hidden manual clicks or unseeded randomness.
- **Self-contained unit folders**: Organize serialized deliverables (episodes, campaigns, client releases, hardware revisions) into numbered, self-contained directories separating `brief`, `rules/tokens`, `script/spec`, `source_assets_and_licenses`, `build/engine`, `master_exports`, `qc_audit`, and `distribution` (adapted from **Projects 29**).

## 2. Stage gates: Pre-Production -> Production -> Post/Assembly -> QC -> Release

Never jump straight to final rendering, mass printing, or mass manufacturing without passing upstream gates:
1. **Pre-Production Lock**: Approved brief, verified facts/specs, licensed assets, cost/time budget, and variation check against prior releases.
2. **Pilot / First-Article Proof**: Render a 5-second test slice, print a physical proof, run a staging dry-run, or inspect a Golden Sample (`EVT/DVT/PVT`) before committing full batch compute or capital.
3. **Automated Objective QC**: Validate final masters with deterministic tools (`ffprobe`, `ebur128`, `axe-core`, preflight PDF checks, checksums, dimensional/electrical AQL test sheets)—never "looks fine to me" eyeballing.
4. **Archival & Rollback**: Archive clean project masters, dependency versions, and license manifests alongside a clear rollback/recall plan.

## 3. Headless CLI over brittle GUI clicking

- For repeatable creative, document, and media production, drive real engines headlessly through verified CLI flags or scripts (`ffmpeg`, `blender -b`, `inkscape`, `sharp`/`imagemagick`, `libreoffice --headless`, `sox`) and verify output files exist, are non-empty, and match target stream/page specs.

## 4. Physical, manufacturing, and live-event production discipline

- **Manufacturing**: Lock BOM revisions with exact MPNs, approved alternates, tolerance drawings, assembly work instructions, incoming/outgoing QC criteria (`AQL`), and packaging drop/environmental protection.
- **Live events & broadcasts**: Maintain a minute-by-minute **Run of Show (RoS)** with single-point cue authority, signal-flow diagrams, hot backup paths for power/audio/network, and venue life-safety compliance.
