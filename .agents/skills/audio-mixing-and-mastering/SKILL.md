---
name: audio-mixing-and-mastering
description: "Guides music, podcast, voiceover, film/video sound, and broadcast audio mixing and mastering: gain staging, EQ, dynamics, stereo/mono imaging, noise reduction, LUFS/dBTP loudness targets, FFmpeg/DAW measurement, and stem delivery. Use whenever editing, mixing, cleaning, or mastering audio."
---

# Audio Editing, Mixing, and Loudness Mastering

Applies objective acoustic and broadcast engineering standards so music, podcasts, voiceovers, and video soundtracks translate cleanly across earbuds, phones, club systems, cars, and streaming platforms. Pair with rule [`09-editing-mastering-and-media`](../../rules/09-editing-mastering-and-media.md) and full ITU/EBU/ATSC/platform specs + 2-pass `loudnorm` recipes in [`references/loudness-and-delivery-specs.md`](references/loudness-and-delivery-specs.md).

## 1. Non-Destructive Prep & Gain Staging

1. **Archive Raw Sources**: Keep untouched `24-bit` or `32-bit float` (`48 kHz` for video/broadcast, `44.1/48/96 kHz` for music) WAV masters before processing.
2. **Clean Before Sweetening**: Remove DC offset, edit breaths/clicks at zero-crossings with short micro-fades (`5–15 ms`), apply gentle high-pass filtering to remove sub-rumble (`70–90 Hz` on speech; `20–35 Hz` on full mixes), and tame room resonance/noise conservatively without metallic warbling artifacts.
3. **Headroom for Mastering**: Leave `-6 dBFS` to `-3 dBFS` true-peak headroom on pre-master mixes with master-bus clippers/limiters bypassed (or deliver both limited reference and unlimited pre-master).

## 2. Mixing Signal Chain Fundamentals

- **Subtractive EQ -> Compression -> Additive/Tonal EQ -> De-Essing -> Spatial (Reverb/Delay on sends)**:
  - Unmask competing elements (for example, carve subtle `2–4 kHz` presence pocket in music beds or use dynamic EQ / sidechain ducking `-6` to `-12 dB` whenever voiceover speaks).
  - Keep low frequencies below `~100–120 Hz` centered in mono for tight translation and vinyl/club safety.

## 3. Mastering Targets by Medium (Measure with `ebur128`, Never By Ear Alone)

| Deliverable Type | Integrated Loudness Target | Max True Peak (`dBTP`) | Loudness Range (`LRA`) / Notes |
| :--- | :--- | :--- | :--- |
| **Streaming Music (Spotify, Apple, YouTube)** | `-14 LUFS` baseline (or `-9` to `-14 LUFS` genre-appropriate without pumping/clipping) | **`<= -1.0 dBTP`** (`<= -2.0 dBTP` ideal for lossy codecs) | Preserve punch and micro-dynamics; never crush transients just to look loud |
| **Stereo Podcast / Mobile Video (Reels, Shorts, YouTube VO)** | **`-16 LUFS`** (`+/- 1.0 LU`) | **`<= -1.0 dBTP`** | `4–8 LU` LRA for clear intelligibility in noisy commutes |
| **Mono Spoken Podcast** | **`-19 LUFS`** (`+/- 1.0 LU`) | **`<= -1.0 dBTP`** | Verify single-speaker mono channel routing |
| **Broadcast TV (EBU R128 / ATSC A/85)** | **`-23.0 LUFS`** (EU) / **`-24.0 LKFS`** (US); EBU allows `+/- 0.2 LU` for measurement and `+/- 1.0 LU` for live, ATSC `+/- 2.0 LU` | **`<= -1.0` to `-2.0 dBTP`** | Strict compliance required for broadcast QC |

### Quick CLI Verification Command (`ffmpeg`)
```bash
ffmpeg -nostats -i master.wav -af ebur128=peak=true -f null -
```
Read the final summary block for **Integrated loudness (`I: ... LUFS`)**, **Loudness range (`LRA: ... LU`)**, and **True peak (`Peak: ... dBFS`)**. Note: if applying two-pass `loudnorm` in FFmpeg, explicitly pin `-ar 48000` (or `44100`), because `loudnorm` upsamples internally to `192 kHz` if output sample rate is left unspecified!

## 4. Final Mastering QC & Delivery Package

- **Mono & Phase Check**: Sum left + right to mono and verify vocal/lead balance does not hollow out or vanish (`correlation > 0`).
- **Tails, Fades & Dither**: Check clean start pad (`100–300 ms`), natural reverb tail fade-out to digital black, and apply proper dither **once** only when reducing bit depth to `16-bit` PCM.
- **Deliverable Bundle**: Master WAV + Instrumental + Acapella/VO-only + TV track (for music) or Dialogue/Music/SFX stems (for post), labeled with sample rate, bit depth, BPM/key, and measured LUFS/dBTP.

- **Practitioner Trap & Fix (`Case 36`)**: Single-pass `ffmpeg loudnorm` pumps quiet pauses, silently upsamples files to `192 kHz`, and out-of-phase stereo wideners vanish on mono phone speakers—always run two-pass linear `loudnorm` with explicit `-ar 48000`, verify mono correlation `> 0`, and drill `#58` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 5. Verification Checklist

- [ ] Integrated LUFS, LRA, and True Peak (`dBTP`) measured objectively and within target tolerance
- [ ] Mono fold-down, head/tail fades, and zero inter-sample clipping confirmed
- [ ] Exact sample rate (`44.1` or `48 kHz`) and bit depth verified on exported files
