# Audio Loudness Standards and Two-Pass FFmpeg Mastering Reference

Objective measurement and normalization protocols for [`audio-mixing-and-mastering`](../SKILL.md), grounded in **ITU-R BS.1770-5**, **EBU R 128**, **ATSC A/85**, and AES streaming guidance (**TD1008**, 2021, since carried into **AES77-2023**; both replace TD1004).

---

## 1. Platform & Broadcast Target Matrix

| Distribution Standard / Platform | Integrated Loudness (`I`) | Maximum True Peak (`TP`) | Loudness Range (`LRA`) / Dialog Anchor |
| :--- | :--- | :--- | :--- |
| **EBU R 128 (European Broadcast TV)** | `-23.0 LUFS` (`+/- 0.2 LU` measurement tolerance; `+/- 1.0 LU` only where the exact target is not practically achievable, such as live programmes; R 128 v5, 2023) | `-1.0 dBTP` | Max short-term `-18 LUFS` where specified; `LRA` typically `5–15 LU` |
| **ATSC A/85 (US / North America Broadcast)** | `-24.0 LKFS` (`+/- 2.0 LU`; dialog-gated anchor) | `-2.0 dBTP` | Anchor on speech/dialogue intelligence where gated |
| **Netflix / Long-Form Streaming Post** | `-27.0 LKFS` (`+/- 2.0 LU` dialog-gated, ITU-R BS.1770) | `-2.0 dBTP` | Preserve wide theatrical dynamic range |
| **Podcast Stereo & Mobile Video (common platform practice)** | `-16.0 LUFS` (`+/- 1.0 LU`) | `-1.0 dBTP` (`-1.5 dBTP` for AAC/Opus) | `4–8 LU` LRA so quiet syllables stay clear in car/street noise |
| **Podcast Mono Spoken Word** | `-19.0 LUFS` (`+/- 1.0 LU`) | `-1.0 dBTP` | Single-channel mono file (`-ac 1`) avoids 3 dB stereo-panning surprises |
| **Spotify / YouTube / Tidal Normalization Ref** | `-14.0 LUFS` playback normalization reference | `-1.0 dBTP` (`-2.0 dBTP` recommended by Spotify when mastering louder than `-14 LUFS` to avoid lossy AAC/Ogg clipping) | Tracks louder than `-14 LUFS` are turned down linearly; quieter tracks are only turned up until True Peak headroom runs out |
| **AES TD1008 distribution guidance (for services, not a mastering target)** | `-18 LUFS` speech; `-16 LUFS` track-normalized music; `-14 LUFS` for the loudest track of an album-normalized set | See the AES document | Applied by the distributor at playback or encoding; figures taken from published summaries of TD1008 |
| **Apple Music (Sound Check)** | `-16.0 LUFS` (`+/- 1.0 LU` album/track reference) | `-1.0 dBTP` | Preserve album track-to-track relative dynamics via album normalization |

---

## 2. Deterministic Two-Pass FFmpeg `loudnorm` Recipe

Never use single-pass `loudnorm` on final masters (single-pass uses dynamic DRC that can pump music intros). Run **Pass 1 (Measure)** then **Pass 2 (Linear Gain + True-Peak Limiter)**, and **always pin `-ar 48000` (or `-ar 44100`)** because FFmpeg's `loudnorm` filter internally upsamples to `192 kHz` for true-peak detection and leaves output at `192 kHz` if `-ar` is omitted!

```bash
# Pass 1: Measure exact BS.1770 stats as JSON
ffmpeg -hide_banner -i premaster.wav \
  -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json \
  -f null - 2> /tmp/loudnorm_pass1.log

# Pass 2: Apply linear normalization using Pass 1 measured_* values + pinned sample rate
ffmpeg -hide_banner -i premaster.wav \
  -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-18.42:measured_TP=-3.10:measured_LRA=6.80:measured_thresh=-28.75:offset=0.12:linear=true:print_format=summary" \
  -ar 48000 -c:a pcm_s24le master_48k_24b.wav

# Independent QC Verification via ebur128
ffmpeg -nostats -i master_48k_24b.wav -af ebur128=peak=true -f null -
```

---

## 3. Phase, Mono Fold-Down & Sample-Rate Integrity Checks

- **Phase Correlation (`astats` / `aphasemeter`)**: Verify stereo phase correlation stays positive (`> 0.0`, ideally `+0.3` to `+1.0` on core vocals/bass); `-1.0` cancels out completely on mono phone speakers!
- **Dither Rule**: Export `24-bit` PCM (`pcm_s24le`) for modern streaming aggregators and video muxing; apply triangular/TPDF dither (`aresample=dither_method=triangular`) **once and only once** when bouncing a final `16-bit` (`pcm_s16le`) CD/legacy master.
