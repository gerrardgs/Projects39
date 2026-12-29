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
- **Thresholds**: Normal text `< 18pt` (`24px` regular) or `< 14pt` (`~18.66px` bold) requires **`CR >= 4.5:1`** (`7.0:1` for AAA). Large text and non-text UI components/graphical objects require **`CR >= 3.0:1`**.

---

## 2. International Print & Packaging Standards (`ISO 15930` & `ISO 12647-2`)

| Parameter | Standard Specification | Why Printers Reject Files That Miss It |
| :--- | :--- | :--- |
| **Exchange Standard** | **ISO 15930**: `PDF/X-1a` (strict flattened CMYK + spot) or `PDF/X-4` (live transparency + ICC color-managed, modern offset/digital default) | Missing fonts, RGB live objects without output intent, or low-res linked assets fail RIP preflight |
| **Lithographic Color Profile** | **ISO 12647-2**: Europe coated `PSO Coated v3 (FOGRA51)` or `ISO Coated v2 (FOGRA39)`; Uncoated `PSO Uncoated v3 (FOGRA52)`; North America `GRACoL 2013` / `SWOP` | Exceeding **Total Area Coverage (`TAC` / `TIL`)** (`~300%` coated, `~260–280%` uncoated) causes wet ink set-off and smudging on press |
| **Black Ink Rules** | **Small body text (`<= 12 pt`) & EAN/UPC/QR Barcodes**: `C0 M0 Y0 K100` (`100% K` overprint). **Large dark solids**: Rich Black (`C60 M40 Y40 K100`, `TAC = 240%`) | 4-color `C+M+Y+K` registration drift of even `0.1 mm` halos tiny type and makes retail barcodes unreadable |
| **Bleed, Trim & Quiet Zone** | Bleed `>= 3.0 mm` (`0.125 in`) standard sheetfed (`>= 5.0 mm` corrugated/packaging); Safe zone `>= 5.0 mm` inside trim | Mechanical guillotine tolerance (`+/- 0.5–1.5 mm`) leaves white paper slivers if artwork stops at `TrimBox` |
| **Packaging Dielines & Finishes** | Dedicated vector layers named `DIELINE_CUT`, `FOLD_SCORE`, `SPOT_UV`, `FOIL` colored as `100%` custom **Spot Color** set to **Overprint Stroke/Fill** | If left as process CMYK or Knockout, the bright magenta dieline either prints onto the box or punches a white gap underneath! |

---

## 3. Design Tokens (DTCG `2025.10`) & Asset Licensing Matrix

- **W3C Design Tokens Community Group (`2025.10` Stable Spec)**: Store tokens with explicit `$type` (`color`, `dimension`, `fontFamily`, `duration`, `cubicBezier`), `$value`, and `$description`, separating **Primitive** scales from **Semantic** role aliases (`color.surface.card -> {color.neutral.50}`).
- **Font & Media License Audit**:
  - **SIL Open Font License (`OFL-1.1`)**: Free for commercial desktop, web (`WOFF2`), print, video, and app embedding; cannot sell the font file standalone.
  - **Commercial Font EULAs**: Separate licenses are typically required for **Desktop/Print** vs **Webfont pageview tiers** vs **Mobile App / Broadcast / E-book embedding**—never embed a desktop-only `.otf` inside a shipped mobile app or web bundle!

---

## 4. Poster & Large-Format Viewing-Distance Resolution Math

Human 20/20 visual acuity resolves approximately $1\text{ arcminute}$ ($1/60^\circ$) of detail. Setting one pixel equal to one arcminute, the resolution $\text{PPI}_{\min}$ needed at viewing distance $D_{\text{inches}}$ is:
$$\text{PPI}_{\min} = \frac{1}{D_{\text{inches}} \cdot \tan(1/60\,^\circ)} \approx \frac{3438}{D_{\text{inches}}}$$

| Poster / Display Format | Typical Dimensions | Typical Viewing Distance $D$ | Minimum Effective $\text{PPI}$ | Recommended Safe Margin & Bleed |
| :--- | :--- | :--- | :--- | :--- |
| **Handbill / `A4` / `A3` Flyer** | `297 x 420 mm` (`11.7 x 16.5 in`) | `12 in` (`0.3 m`) | **`300 PPI`** (`3438 / 12 ≈ 287`, rounded up to the `300 PPI` print convention) | `3 mm` bleed, `>= 8 mm` safe margin |
| **Medium Poster (`A2` / `18x24 in`)** | `420 x 594 mm` / `18 x 24 in` | `20–24 in` (`0.5–0.6 m`) | **`200–240 PPI`** (`300 PPI` fine art) | `3–5 mm` bleed, `>= 12 mm` frame lip safe zone |
| **Large Poster (`A1` / `24x36 in` / `27x40 in` Film)** | `594 x 841 mm` / `24 x 36 in` | `36 in` (`0.9 m`) | **`150–200 PPI`** (`3438 / 36 ≈ 95.5`, `1.5x` safety) | `5 mm` bleed, `>= 15–20 mm` lightbox/snap-frame safe zone |
| **Conference / Street (`A0` / 6-Sheet Abribus)** | `841 x 1189 mm` / `1200 x 1800 mm` | `60–72 in` (`1.5–1.8 m`) | **`100–150 PPI`** (vectors stay infinite-res) | `5–10 mm` bleed, `>= 25 mm` hardware clamp safe zone |
| **Highway / Building Billboard** | `14 x 48 ft` (`4.3 x 14.6 m`) | `50–100+ ft` (`15–30+ m`) | **`15–30 PPI`** at `100%` scale | Verify vinyl pocket/hem/grommet wrap specs with vendor |
