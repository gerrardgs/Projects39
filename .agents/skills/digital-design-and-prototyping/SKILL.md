---
name: digital-design-and-prototyping
description: "Creates accessible, high-craft UI/UX designs, rapid Figma-free interactive HTML/Generative UI prototypes, design token systems, data visualizations, and graphic assets. Use when designing screens, building client mockups, syncing Figma systems, or auditing UX and WCAG 2.2 AA accessibility."
---

# Digital Design, UI/UX, and Rapid Prototyping

Bridges visual craft and working interactive interfaces—from 10-minute client mockups in Antigravity to production design systems (adapted from **Projects 24** and non-coding Antigravity prototyping playbooks).

## 1. Establish Design Direction & Tokens First

1. **Identify Mode & Audience**: Clarify whether the interface exists to *persuade* (landing page/deck), *operate* (dashboard/tool), *read* (editorial/docs), or *experience* (media/game).
2. **Tokens Over Magic Literals**: Define semantic design tokens (surface, foreground, muted text, border, primary/accent, status colors, fluid typography scale, spacing rhythm, motion durations) supporting both **Light** and **Dark** themes. Never scatter arbitrary raw hex codes or magic pixel offsets.
3. **Distinct Project Identity**: Avoid generic "AI purple-gradient SaaS" templates. Ground typography, palette, density, and visual rhythm in the brand brief or `DESIGN.md`, and use real domain copy and realistic data lengths (including long names and zero values) instead of *lorem ipsum*.

## 2. Rapid Interactive Prototyping in Antigravity (No Figma Required)

- **Compact Inline Widget (`<= 450px` tall)**: Build a Generative UI HTML Artifact using `https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js` and host theme variables (`var(--foreground)`, `var(--card)`, `var(--primary)`), embedded via `<agent-embed>`. Never use `100vh` or `h-screen` on inline embeds.
- **Full Interactive Prototype / Multi-Tab Dashboard**: Build a standalone side-pane HTML Artifact or local zero-dependency responsive prototype, then verify mobile (`360px`), tablet (`768px`), and desktop (`1440px`) viewports via `/browser`.

## 3. Complete Interactive States & WCAG 2.2 AA Baseline

Design and implement **every real-world state** for every screen and component:
- `Default`, `Hover`, `Focus-Visible` (clear keyboard ring), `Active`, `Disabled`, `Loading / Skeleton`, `Empty` (with helpful first-step CTA), `Error` (what happened + how to fix it), and `Success`.
- **Non-negotiable WCAG 2.2 AA checks**:
  - Semantic HTML landmarks and controls (`<button>`, `<nav>`, `<main>`, `<dialog>`, `<label>`) before custom ARIA
  - Measured contrast `>= 4.5:1` for normal text, `>= 3:1` for large text and UI boundaries/icons
  - Aim for 44 × 44 CSS px. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) SC 2.5.8 AA uses 24 × 24 CSS px with exceptions including spacing. SC 2.5.5 enhanced is AAA.
  - Full keyboard operability (`Tab`, `Shift+Tab`, `Escape`, arrow keys) and `prefers-reduced-motion` support
  - Honest UX: zero dark patterns, fake urgency, or hidden opt-outs

## 4. Data Visualization Craft

- For architecture or process diagrams, trace one real example from input to outcome. Label arrows with the data or action transferred. Distinguish observed relationships from assumptions, include a text equivalent and check for clipped labels at the smallest intended size.

- Pick chart geometry from the question (trend -> line, comparison -> sorted horizontal bar, distribution -> histogram/box, part-to-whole with `<= 5` parts -> stacked bar).
- Label series directly where possible, start bar axes at zero, use color-blind-safe palettes + shape/pattern cues, and include a concise text takeaway + accessible data table fallback.

- **Practitioner Traps & Fixes (`Cases 11 & 34`)**: Happy-path *lorem ipsum* mockups break on 38-char localized names, trap keyboard focus, and fail `INP/CLS` on mid-tier mobile—test all 9 UI states with extreme real strings and drill `#21–#32` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 5. Verification Checklist

- [ ] Contrast ratios calculated mathematically across both light and dark themes
- [ ] All 9 UI states and `320px–1440px` responsive reflows accounted for
- [ ] Every control actually works on click/keyboard (zero dead decorative buttons)
- [ ] All fonts, icons, and images use verified open or documented commercial licenses
