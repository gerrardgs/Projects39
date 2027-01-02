# Pre-Press Print, Color Science, Contrast Math, and Licensing Reference

Technical reference for [`brand-graphic-and-print-design`](../SKILL.md) and [`digital-design-and-prototyping`](../../digital-design-and-prototyping/SKILL.md).

---

## 1. Exact WCAG 2.2 Relative Luminance & Contrast Formula

Never eyeball contrast from screenshots. Compute exact WCAG 2.2 contrast ratio $CR$ from 8-bit sRGB channels $(R_8, G_8, B_8) \in [0, 255]$:

1. Normalize each channel $C_s = C_8 / 255$, then linearize:
   $$C_{\text{lin}} = \begin{cases} C_s / 12.92 & \text{if } C_s \le 0.04045 \\ ((C_s + 0.055) / 1.055)^{2.4} & \text{if } C_s > 0.04045 \end{cases}$$
2. Compute relative luminance $L = 0.2126 R_{\text{lin}} + 0.7152 G_{\text{lin}} + 0.0722 B_{\text{lin}}$.
3. Compute contrast ratio (where $L_1 \ge L_2$):
   $$CR = \frac{L_1 + 0.05}{L_2 + 0.05}$$
- **[WCAG 2.2](https://www.w3.org/TR/WCAG22/) thresholds.** At AA, normal text needs `4.5:1`. Large text (at least `18 pt` regular or `14 pt` bold, or equivalent) needs `3:1`. At AAA the corresponding values are `7:1` and `4.5:1`. At AA, required non-text visuals covered by SC 1.4.11 need `3:1` against adjacent colors. Apply the stated exceptions and compare before rounding. On white, `#777777` gives about `4.478:1` and fails normal-text AA.

---

## 2. International Print & Packaging Standards (`ISO 15930` & `ISO 12647-2`)

Confirm trim, marks, output intent, total ink coverage and finishing separations with the printer. Numeric settings below are examples.

| Parameter | Example production specification | Preflight risk |
| :--- | :--- | :--- |
| **Exchange Standard** | **ISO 15930**: `PDF/X-1a` (strict flattened CMYK + spot) or `PDF/X-4` (live transparency + ICC color-managed, modern offset/digital default) | Missing fonts, RGB live objects without output intent, or low-res linked assets fail RIP preflight |
| **Lithographic Color Profile** | **ISO 12647-2**: Europe coated `PSO Coated v3 (FOGRA51)` or `ISO Coated v2 (FOGRA39)`; Uncoated `PSO Uncoated v3 (FOGRA52)`; North America `GRACoL 2013` / `SWOP` | Exceeding **Total Area Coverage (`TAC` / `TIL`)** (`~300%` coated, `~260–280%` uncoated) causes wet ink set-off and smudging on press |
| **Black ink** | Small black text and barcodes often use a single plate (`C0 M0 Y0 K100`). For large solids one possible rich black is `C60 M40 Y40 K100` (`TAC = 240%`). | Check separation and overprint previews against actual background art. Keep the symbol and quiet zone clear of interfering artwork. Proof contrast and scanability. |
| **Bleed, Trim & Quiet Zone** | Bleed `3 mm` or `0.125 in` (`3.175 mm`) per job, e.g. `5 mm` for some packaging; Safe zone `>= 5.0 mm` inside trim | Mechanical guillotine tolerance (`+/- 0.5–1.5 mm`) leaves white paper slivers if artwork stops at `TrimBox` |
| **Packaging Dielines & Finishes** | Dedicated vector layers named `DIELINE_CUT`, `FOLD_SCORE`, `SPOT_UV`, `FOIL` colored as `100%` custom **Spot Color** set to **Overprint Stroke/Fill** | Confirm technical separations are routed correctly and excluded from unintended printing. Overprint alone does not hide a dieline. |

---

## 3. Design Tokens (DTCG `2025.10`) & Asset Licensing Matrix

- **[Design Tokens Community Group format 2025.10](https://www.designtokens.org/tr/2025.10/format/)** requires `$value`. The type must resolve using specification rules. Our convention uses explicit `$type` and optional `$description`, with semantic aliases such as `color.surface.card -> {color.neutral.50}`.
- **Font & Media License Audit**:
  - **SIL Open Font License (`OFL-1.1`)**: Free for commercial desktop, web (`WOFF2`), print, video, and app embedding; cannot sell the font file standalone.
  - **Commercial Font EULAs**: Separate licenses are typically required for **Desktop/Print** vs **Webfont pageview tiers** vs **Mobile App / Broadcast / E-book embedding**—never embed a desktop-only `.otf` inside a shipped mobile app or web bundle!

---

## 4. Poster & Large-Format Viewing-Distance Resolution Math

Human 20/20 visual acuity resolves approximately $1\text{ arcminute}$ ($1/60^\circ$) of detail. Setting one pixel equal to one arcminute, the approximate resolution $\text{PPI}_{\mathrm{est}}$ at viewing distance $D_{\text{inches}}$ is:
$$\text{PPI}_{\mathrm{est}} = \frac{1}{D_{\text{inches}} \cdot \tan(1/60\,^\circ)} \approx \frac{3438}{D_{\text{inches}}}$$

| Poster / Display Format | Typical Dimensions | Typical Viewing Distance $D$ | Example delivery PPI with margin | Recommended Safe Margin & Bleed |
| :--- | :--- | :--- | :--- | :--- |
| **Handbill / `A4` / `A3` Flyer** | A4 `210 x 297 mm`, A3 `297 x 420 mm` | `12 in` (`0.3 m`) | **`300 PPI`** (`3438 / 12 = 286.5`, rounded up to the `300 PPI` print convention) | `3 mm` bleed, `>= 8 mm` safe margin |
| **Medium Poster (`A2` / `18x24 in`)** | `420 x 594 mm` / `18 x 24 in` | `20–24 in` (`0.5–0.6 m`) | **`200–240 PPI`** (`300 PPI` fine art) | `3–5 mm` bleed, `>= 12 mm` frame lip safe zone |
| **Large Poster (`A1` / `24x36 in` / `27x40 in` Film)** | `594 x 841 mm` / `24 x 36 in` | `36 in` (`0.9 m`) | **`150–200 PPI`** (`3438 / 36 ≈ 95.5`, at least `1.5×` this estimate) | `5 mm` bleed, `>= 15–20 mm` lightbox/snap-frame safe zone |
| **Conference / Street (`A0` / 6-Sheet Abribus)** | `841 x 1189 mm` / `1200 x 1800 mm` | `60–72 in` (`1.5–1.8 m`) | **`100–150 PPI`** (retain vector outlines until rasterization) | `5–10 mm` bleed, `>= 25 mm` hardware clamp safe zone |
| **Highway / Building Billboard** | `14 x 48 ft` (`4.3 x 14.6 m`) | `50–100+ ft` (`15–30+ m`) | **`15–30 PPI`** at `100%` scale | Verify vinyl pocket/hem/grommet wrap specs with vendor |
