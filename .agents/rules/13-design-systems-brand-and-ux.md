---
trigger: model_decision
description: "Activate for UI/UX design, design systems and DTCG tokens, brand identity, graphic design, typography, print and packaging pre-press, motion/3D design, spatial/industrial aesthetics, and design critiques."
---

# R-13: Design Systems, Brand, Graphic, Print, and Motion Craft

## 1. Intentional identity and tokens over ad-hoc styling

- **Distinct identity per project**: Never default to generic AI purple-gradient SaaS layouts or stock clichés. Ground every visual decision in a clear design brief (`Persuade / Operate / Read / Experience`), audience context, and explicit semantic tokens (color, typography scale, spacing rhythm, elevation, motion).
- **Single source of truth (DTCG tokens)**: Map design variables cleanly across design tools (Figma, Penpot, Canva) and deliverables (`CSS`, print swatches, motion palettes). Never invent arbitrary one-off hex values or magic pixel margins when semantic tokens exist.
- **Observe, imitate technique, modify—never plagiarize**: Study great design references for structural hierarchy, pacing, and proportion, then rebuild from scratch with original tokens, licensed assets, and real copy. Never copy another brand's proprietary trade dress, logos, illustrations, or bundled code.

## 2. Accessibility, human perception, and complete states

- **WCAG 2.2 AA & humane UX**: Enforce measured contrast (`>= 4.5:1` body text, `>= 3:1` large text and UI controls) across both light and dark themes, visible focus indicators, a project preference of 44 × 44 CSS px for targets ([WCAG 2.2](https://www.w3.org/TR/WCAG22/) AA 2.5.8 uses 24 × 24 CSS px with exceptions including spacing, while AAA 2.5.5 uses 44 × 44 with its own exceptions), reduced-motion alternatives, and zero dark patterns.
- **Every state designed**: No UI screen or prototype is complete until `default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `empty`, `error`, and `responsive narrow/wide` states are specified.

## 3. Print, packaging, vector, and motion exactness

- **Print & packaging pre-press**: Specify exact trim dimensions, printer-specified bleed (0.125 in equals 3.175 mm), safe quiet zones, resolution (effective PPI at print size based on viewing distance; clean vector paths/outlined or embedded licensed fonts for type/logos), documented `CMYK` ICC profile or Pantone/spot callouts, total ink limit, and `PDF/X` export standard.
- **Motion & 3D safety**: Anchor motion to communication purpose (orientation, causality, feedback); respect photosensitive epilepsy flash/pattern limits (`<= 3` flashes/sec, WCAG 2.3.1).
- **Asset & font licensing ledger**: Verify and log open (OFL/CC0) or paid commercial licenses (web, desktop, print, broadcast, app-embed scope) for every font, icon, photo, 3D model, and texture.
