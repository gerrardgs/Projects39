---
name: brand-graphic-and-print-design
description: "Designs cohesive brand identities, typography and color systems, vector/SVG graphics, pitch decks, social/ad creative suites, packaging dielines, and print-ready pre-press deliverables (CMYK, bleed, PDF/X). Use for branding, graphic design, print, packaging, decks, and visual identity audits."
---

# Brand Identity, Graphic Design, Packaging, and Print Production

Brings agency-grade art direction and pre-press technical accuracy to brand systems, vector graphics, decks, social suites, merchandise, and physical print/packaging (extending **Projects 24**). Pair with rule [`13-design-systems-brand-and-ux`](../../rules/13-design-systems-brand-and-ux.md) and exact WCAG luminance math, `ISO 15930`/`ISO 12647-2` print specs, and licensing tables in [`references/prepress-color-and-licensing-standards.md`](references/prepress-color-and-licensing-standards.md).

## 1. Brand Identity & Visual System Blueprint

Before generating logos, banners, or layouts, lock down a concise **Identity Spine**:
1. **Brand Positioning & Personality Dials**: 3 defining attributes + a **"Not Like" list** (e.g., *"Authoritative & tactile—not sterile corporate blue, not playful cartoon neon"*).
2. **Color Architecture**: Primary, secondary, neutral surface ramp, and semantic status swatches specified across **Hex / sRGB** (digital), **Measured Contrast Pairs** (WCAG 2.2 AA `>= 4.5:1` text / `>= 3:1` graphics), and **CMYK / Pantone** equivalents (print, never auto-converted blindly without proof tweaks).
3. **Typography Pairing & License Verification**: Display + Body + Monospace/Data fonts with explicit scale ratios, line-height/tracking rules, and verified license scope (OFL or commercial desktop/web/print/broadcast rights).
4. **Logo & Mark Construction**: Clear geometry that stays legible at `16x16 px` favicon size and monochrome 1-color emboss/stamp scale; minimum clear-space rule and misuse guardrails.

## 2. Digital Graphic, Deck & Multi-Channel Asset Production

- **Verify Live Platform Dimensions**: Confirm current aspect ratios, pixel dimensions, file-size caps, and UI overlay dead zones per placement (`16:9` presentation `1920x1080`, `1.91:1` OpenGraph `1200x630`, `4:5` feed `1080x1350`, `9:16` vertical `1080x1920`).
- **SVG & Vector Hygiene**: Clean viewBox, semantic grouping, minimal anchor points, accessible `<title>`/`aria-hidden`, and zero embedded unoptimized 10 MB bitmaps hiding inside `.svg` wrappers.
- **Executive & Pitch Decks**: One governing takeaway per slide (headline states the conclusion, not merely a topic label), consistent grid alignment, high-contrast charts, and zero 10-bullet walls of 11pt text.
- **Poster Art Direction (`10-Foot / 3-Foot / 1-Foot` Hierarchy)**: Design key-art, event, film (`27x40"` one-sheet), retail (`18x24"`, `24x36"`), and academic/conference (`A0`/`A1`) posters across three deliberate viewing distances:
  1. **`10+ Feet (3 m)`**: One unmistakable silhouette/key-art focal anchor + high-contrast primary headline (`<= 5–7` words).
  2. **`3 Feet (1 m)`**: Date, venue/URL, core offer, or 3-column structured visual findings (`academic poster: >= 24pt body, >= 36pt subheads, >= 40% whitespace/diagrams`).
  3. **`1 Foot (0.3 m)`**: Billing block, legal/sponsor credits, and **scannable QR code** (trial sizing rule `width >= Viewing_Distance / 10` and `>= 25 mm`, then test the actual encoded content on printed proofs at intended distances, `100% K` dark modules on quiet white zone `>= 4 modules` wide).
  Scale effective raster resolution to viewing distance (`300 PPI` handbills/A3; `150–200 PPI` `A1`/`24x36"`; `100–150 PPI` `A0`/bus-shelter; `15–30 PPI` billboards—see formula in [`references/prepress-color-and-licensing-standards.md`](references/prepress-color-and-licensing-standards.md)) and keep essential type inside frame/bezel/grommet safe margins (`>= 12–25 mm` on large format).

## 3. Print and packaging preflight

Specify and verify every physical production parameter before sending files to press:
- **Geometry**: Exact **Trim Size**, **Bleed** (e.g. `3 mm` to `5 mm` or `0.125 in` = `3.175 mm` extended artwork past trim on all edges), **Safe Margin** (`>= 5 mm` inside trim), and separate spot-color **Dieline / Fold / Score / Varnish** layers per printer requirements. Inspect plates and verify that technical cut lines will be excluded from printing.
- **Color & Ink**: Target ICC profile (e.g., `FOGRA39 / ISO Coated v2` or `GRACoL`, confirmed with the printer), rich black formula (`C60 M40 Y40 K100` for large fills) vs **100% K-only (`C0 M0 Y0 K100`)** for small body text (`<= 12 pt`) and barcodes to reduce misregistration risk. Verify quiet zones, overprint settings and scanability on a physical proof.
- **Resolution & Fonts**: For close viewing, a common target is `300 PPI` at final print scale (`600–1200 PPI` for 1-bit line art). For large formats use the agreed viewing-distance target; all fonts embedded or outlined on a press copy (`PDF/X-1a` or `PDF/X-4` with crop/bleed marks as requested by the press house).

- **Practitioner Trap & Fix (`Case 15`)**: Converting RGB `#000000` can produce 4-plate rich black that halos small type and breaks QR scanners while out-of-gamut neons turn muddy—soft-proof to printer CMYK ICC (`PDF/X-4`), lock `100% K` on body/QRs, and drill `#57` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 4. Verification Checklist

- [ ] Distinct visual identity documented with measured contrast ratios and verified font/asset licenses
- [ ] Digital assets match exact channel dimensions and UI safe zones
- [ ] Print/packaging specs verify trim, bleed, `100% K` body text/barcodes, agreed effective resolution, dieline separations, and `PDF/X` preflight
