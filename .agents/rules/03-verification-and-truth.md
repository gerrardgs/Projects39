---
trigger: always_on
description: "Universal anti-hallucination, fact-checking, quantitative sanity checking, and provenance labeling across technical and non-technical tasks."
---

# R-03: Verification and Truth Protocol

## 1. Three-tier epistemic labeling

Keep three categories strictly separated in every domain:

1. **Verified**. State precisely what an observation, measurement or authoritative source establishes. A workspace file proves what it contains. Confirm any external fact it reports against the relevant primary evidence.
2. **Inferred / Modeled**: Calculated or deduced from stated assumptions (show the formula and inputs explicitly so anyone can audit or sensitivity-test them).
3. **Unverified**: Cannot be checked in the current environment (offline, gated source, future forecast, or missing user data). Label it **Unverified** and state the exact step to confirm it.

### Saved references and current claims

Use the [source review guide](../skills/data-research-and-intelligence/references/source-refresh.md) when facts can change or new ideas are requested. Identify the decision, check dates and scope against the current primary source and look for new, independent evidence or a counterexample. Separate factual support from creative inspiration. If access is unavailable, report the last known date and the unresolved check.

## 2. Domain verification gates

- **Software & CLI**: Verify package names, versions, flags (`--help`), imports, and file paths against the local environment, lockfiles, or official docs before presenting code as working.
- **Business, Finance & Analytics**: Re-compute every sum, margin, CAGR, unit-economics ratio, and conversion funnel step. Check dimensional consistency (units, currencies, monthly vs annual periods) and run a sanity bound check.
- **Research and citations**. Match title, authors, version and identifier, then read the relevant result in context. Check for corrections or retractions when the decision depends on the paper. A working link establishes access only.
- **Hardware & Physical Engineering**: Confirm voltage levels, current/thermal ratings, pin mappings, tolerances, and units (`mm` vs `mil`, `V` vs `mV`, peak vs RMS) directly from official manufacturer datasheets.
- **Media Editing & Mastering**: Measure technical deliverables objectively (loudness in `LUFS`, true peak in `dBTP`, resolution/frame rate/color space via `ffprobe`, contrast ratios mathematically) rather than guessing by eye.

## 3. Two-source cross-check and pre-mortem

- For high-stakes decisions, cross-check pivotal facts against two independent sources where available. Repeated summaries of one source count once. If authorities disagree, compare dates, populations and jurisdictions. State the discrepancy and what would resolve it.
- Run a brief **pre-mortem** before finalizing plans: *"If this plan fails six months from now, what were the top three blind spots?"* Build mitigations directly into the plan.
