# 07. Antigravity for Design Agencies & Production Studios

Check client-specific media support, plugin availability and installed CLI versions before using these examples. This guide describes how to turn Google Antigravity into a full-stack **Design Studio, Creative Post-Production House, Print/Packaging Pre-Press Desk, and Hardware/Event Production Command Center**—synthesizing **Projects 24** (design-to-code & media pipelines), **Projects 29** (deterministic 11-folder studio & anti-repetition registry), and Antigravity's native multimodal tools.

---

## 1. The Complete Design Workflow in Antigravity

| Design Discipline | Antigravity Setup & Tools | High-Leverage Studio Trick |
| :--- | :--- | :--- |
| **UI/UX & Interactive Prototypes** | `digital-design-and-prototyping` skill + Generative UI (`<agent-embed>`) + `/browser` | Skip static wireframes: generate a live light/dark interactive HTML prototype and test loading, empty, error and keyboard focus states across device widths. Verify measured contrast and manual keyboard access separately. |
| **Design Systems & Figma / Canva Sync** | Marketplace **Figma** & **Canva** plugins + DTCG design tokens | Read exact Figma variables/frames via MCP instead of eyeballing screenshots; compile semantic tokens once and verify every foreground/background contrast pair mathematically in Python/Node. |
| **Brand, Graphic & Deck Systems** | `brand-graphic-and-print-design` skill + `image-generator` (Nano Banana) + clean inline SVG | Lock an Identity Brief (3 personality dials + "Not Like" list + licensed font trio) in `01_rules/` so every deck, social card, and illustration stays visually cohesive. |
| **Print & Packaging Pre-Press** | `brand-graphic-and-print-design` skill + sandbox Python/Ghostscript/ImageMagick preflight | Have the agent audit PDF page boxes, effective resolution, black ink and overprint against the printer's job ticket. Example targets include 3 mm of bleed beyond trim and 300 ppi at final size. Verify barcode legibility *before* uploading to the print house. |
| **3D, CAD & Enclosures** | `hardware-electronics-and-engineering` + Marketplace **CAD and Simulation** plugin + headless `blender -b` | Render parametric CAD parts, PCBs, DXF drawings, and live 3D sidecar previews directly inside Antigravity while verifying mechanical fit tolerances (`mm`). |

---

## 2. Running a Deterministic Media & Motion Production Studio (Projects 29 Architecture)

Creative teams often lose hours to lost assets, unverified claims, inconsistent audio loudness, and repetitive videos that look identical week after week. Use the following 11-folder layout to track assets, evidence and checks across releases.

```text
studio/
├── AGENTS.md                        # Studio quality, licensing & mastering non-negotiables
├── _registry/
│   └── variation-ledger.json        # Tracks every episode's seed, palette, fonts, hook, BPM/key
└── productions/
    └── 001_campaign-launch/
        ├── 00_brief/                # Target platform, exact duration/dimensions, KPI
        ├── 01_rules/                # Episode tokens & variation.json
        ├── 02_script/               # Locked VO/copy & structured scene data
        ├── 03_storyboard/           # Timecoded visual beats & safe-zone map
        ├── 04_audio_inputs/         # 24-bit WAV stems, sidechain mix, timed .srt/.vtt
        ├── 05_engine_build/         # Deterministic frame = f(t, seed) / FFmpeg / Blender scripts
        ├── 06_assets/               # Fonts, footage, vectors + LICENSES.md
        ├── 07_exports/              # Master + 16:9 / 9:16 / 1:1 exports + contact_sheet.png
        ├── 08_audit/                # Automated ffprobe, ebur128 LUFS/dBTP & flash-safety report
        ├── 09_distribution/         # Platform titles, hooks, chapters, alt text, schedule
        └── 10_research/             # Verified primary sources & fact-check table
```

### Five Studio Multiplier Tricks in Antigravity

1. **Multimodal Timeline Critique**: Drop rough cuts (`.mp4`), contact sheets (`.png`), audio bounces (`.wav`), or multi-page decks (`.pdf`) directly into Antigravity chat. Ask for a timecoded critique of pacing stalls, safe-zone collisions, caption typos, and audio masking (sampled previews can miss single frames, so inspect critical cuts frame by frame in the source).
2. **Headless Creative CLI Engines**: Let Antigravity drive [FFmpeg](https://ffmpeg.org/ffmpeg-filters.html#ebur128-1), `ffprobe`, `blender --background`, `inkscape --export-type=pdf`, `sharp`/`magick`, and `libreoffice --headless` inside the terminal sandbox. Measure the actual export time and compare outputs.
3. **Parallel Multi-Channel Versioning via `/swarm` or `run_workflow`**: Once Master `001` passes Gate 7 QC, fan out parallel workers to generate localized subtitle packs (`.srt`/`.vtt`), channel-native distribution copy (YouTube, Reels, TikTok, LinkedIn, X, newsletter), and multi-aspect-ratio framing checks simultaneously.
4. **Mastering checks** — Confirm stream order with `ffprobe`. Run `ffmpeg -nostats -i master.mp4 -map 0:a:0 -af ebur128=peak=true -f null -` on the first audio track and repeat for each required mix. Compare integrated LUFS and true peak against the destination's delivery specification. Bare `ebur128` leaves peak measurement disabled. Normalization targets such as –14, –16 and –23 LUFS serve different contexts and require a delivery-specific tolerance and peak ceiling.
5. **Gemini Generative Media Integration**: Pair local deterministic pipelines with installed Gemini media skills (`gemini-api-cli` / `gemini-omni-flash-api` / `image-generator`) for rapid storyboard frames, reference B-roll ideation, voice/music drafts, and video pre-processing—always logging provenance and required disclosures cleanly in `06_assets/LICENSES.md`.

---

## 3. Physical Manufacturing & Live Event Production Control

- **Hardware & Physical Goods (`EVT -> DVT -> PVT -> MP`)**: Keep supplier quotes, costed BOM spreadsheets (`.xlsx`/`.csv`), datasheet PDFs, tolerance drawings, and incoming/outgoing **AQL inspection checklists** in one Antigravity workspace. Use sandbox Python scripts to stress-test landed unit margins (including freight, tariffs, scrap yield, and warranty reserves) before signing factory POs.
- **Live Events, Shoots & Broadcasts**: Build your minute-by-minute **Run of Show (`RoS`)** as a structured Markdown + CSV Artifact, run `/grill-me` to red-team single points of failure (venue Wi-Fi, wireless mic dropouts, power circuits, weather), and generate department-specific cue sheets (Stage, Audio, Video/Lighting, Front-of-House) automatically from one master schedule.
