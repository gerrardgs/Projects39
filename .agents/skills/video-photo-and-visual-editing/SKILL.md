---
name: video-photo-and-visual-editing
description: "Guides video editing, storyboarding, motion graphics, color correction and grading (SDR/HDR/ACES), photo retouching, captioning, FFmpeg/sharp delivery pipelines, and anti-repetition series variation. Use for YouTube, Reels/TikTok/Shorts, commercial video, photography, and visual post-production."
---

# Video Editing, Photo Retouching, Color Grading, and Visual Mastering

Combines broadcast/cinema post-production standards (**Projects 24**) with deterministic, non-repetitive studio pipelines (**Projects 29**) so visual media looks intentional, accessible, and technically bulletproof.

## 1. Storyboard, Pacing & Series Variation Gate

1. **Lock the Edit Spine Before Rendering**: Map `Timecode -> Visual Beat / Shot -> Spoken VO / On-Screen Text -> Sound Cue -> Viewer Retention Purpose`.
2. **Respect Platform Safe Zones & Bumper Timing**: For `9:16` vertical video (`1080x1920`), keep all essential text and faces inside the clean central canvas—clear of top status bars (`0–180 px`), bottom caption/scrub overlays (`1520–1920 px`), and right-side action icons (`940–1080 px`). Place any brand intro bumper (`1.5–3.5s`) *after* a `0–8s` cold-open hook, match bumper/stinger loudness to main dialogue (`+/- 1 LU`), and keep end-card/outro bumpers clear of YouTube End-Screen overlay boxes.
3. **Anti-Repetition Variation Check (Projects 29 Standard)**: Across serialized videos or visual campaigns, log and vary:
   - Color palette (`>= 3` of 5 primary swatches changed from prior episode)
   - Typography pairing (display + body + mono)
   - Opening hook archetype (never repeat the same hook pattern in 2 consecutive releases)
   - Visual motion/transition repertoire and musical key/BPM

## 2. Color Correction & Grading Pipeline

- **Order of Operations**: `Camera Log / RAW Input Transform -> Working Color Space (ACEScct / DaVinci WG / Linear) -> Primary Exposure & White Balance -> Shot-to-Shot Skin-Tone & Contrast Matching -> Creative Look / Grade -> Target Output Transform (Rec.709 / sRGB SDR or Rec.2100 PQ/HLG HDR)`.
- Judge exposure and skin tones on **scopes** (Waveform, Parade, Vectorscope skin-tone line), never solely on an uncalibrated laptop screen.
- Tag output containers explicitly (`-colorspace bt709 -color_primaries bt709 -color_trc bt709`) so browsers and mobile players do not shift gamma.

## 3. Photo Retouching & Web/Print Export Hygiene

- **Non-destructive RAW workflow**: Preserve natural skin texture and true product colors; verify any required regulatory disclosures for commercial/AI retouching.
- **Privacy & Delivery**: Strip unintended EXIF GPS coordinates, camera serial numbers, and local file-path XMP metadata before public upload while preserving copyright/C2PA Content Credentials when desired. Export responsive web sets (`AVIF`, `WebP`, `sRGB JPEG`) or print-ready `PDF/X` (job-specific effective PPI, ICC profile and bleed size, e.g. 0.125 in = 3.175 mm).

## 4. Technical Mastering & Accessibility QC

- **Transcript and code-driven edits.** Keep source timecodes with each proposed cut. Listen across the join for clipped speech, retime captions and compare the edited meaning with the source. For a generated sequence, compare the first, middle and last rendered frames against the timeline. Check that missing assets surface visibly and the export leaves the master intact.

Run objective verification before publishing:
- **Stream & Duration QC (`ffprobe`)**: Exact resolution, constant frame rate, pixel format (`yuv420p` for universal web playback), `+faststart` moov atom for instant streaming, and synced audio/video duration.
- **Captions & Contrast**: Accurate timed `.srt`/`.vtt` subtitles generated from measured speech timing; on-screen text contrast `>= 4.5:1` over motion via subtle scrims; zero photosensitive flash hazards (`<= 3` flashes/sec, WCAG 2.3.1).

- **Practitioner Traps & Fixes (`Cases 16, 29 & 35`)**: Raw smartphone JPEGs leak private home GPS EXIF, untagged exports shift gamma in browsers, and bottom-edge `9:16` captions hide behind TikTok/Reels overlays—strip GPS EXIF, tag `bt709` explicitly, and drill `#58` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 5. Verification Checklist

- [ ] Safe zones, `>= 4.5:1` text contrast, and flash-safety limits respected
- [ ] Container color tags, frame count, and integrated audio loudness verified via `ffprobe` / `ffmpeg`
- [ ] All fonts, footage, LUTs, and photos backed by documented licenses and privacy-clean metadata
