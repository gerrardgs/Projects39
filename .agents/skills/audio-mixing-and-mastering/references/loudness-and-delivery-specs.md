# Audio Loudness Standards and Two-Pass FFmpeg Mastering Reference

Working measurement examples for [`audio-mixing-and-mastering`](../SKILL.md), with references to **ITU-R BS.1770-5**, **EBU R 128**, **ATSC A/85**, and AES streaming guidance (**TD1008** and **AES77-2023**). Confirm the current delivery agreement and measurement method with the recipient. Values for podcasts and mobile delivery are example house targets.

---

## 1. Platform & Broadcast Target Matrix

| Distribution Standard / Platform | Integrated Loudness (`I`) | Maximum True Peak (`TP`) | Loudness Range (`LRA`) / Dialog Anchor |
| :--- | :--- | :--- | :--- |
| **EBU R 128 (European Broadcast TV)** | `-23.0 LUFS` (`+/- 0.2 LU` measurement tolerance; `+/- 1.0 LU` only where the exact target is not practically achievable, such as live programmes; R 128 v5, 2023) | `-1.0 dBTP` | Max short-term `-18 LUFS` where specified; `LRA` typically `5–15 LU` |
| **ATSC A/85** | `-24 LKFS` when metadata and a prior agreement are absent, approximately `±2 dB` measurement variation anticipated | Below `-2 dBTP` | Follow the applicable content and dialogue measurement procedure. |
| **[Netflix dubbing, BWAV ADM](https://partnerhelp.netflixstudios.com/hc/en-us/articles/38234663714835-BWAV-ADM-Creation-Guidelines-for-Dubbing)** | `-27 LKFS` dialogue-gated for the summed 5.1 mix in this brief | Confirm the peak limit in the applicable production brief | Verify mix type, dialogue gating and deliverable-specific conditions. |
| **Podcast Stereo & Mobile Video (common platform practice)** | `-16.0 LUFS` (`+/- 1.0 LU`) | `-1.0 dBTP` (`-1.5 dBTP` for AAC/Opus) | Example `4–8 LU` LRA window. Test dialogue intelligibility separately. |
| **Podcast Mono Spoken Word** | `-19.0 LUFS` (`+/- 1.0 LU`) | `-1.0 dBTP` | State the assumed playback mapping. Check whether dual-mono compensation applies. |
| **Spotify Normal** | `-14 LUFS` playback reference, subject to listener settings and client support | Spotify recommends below `-1 dBTP`, or below `-2 dBTP` for masters louder than `-14 LUFS` | Album and track modes differ. Check YouTube and Tidal separately. |
| **[AES TD1008, Table 1](https://aes.org/wp-content/uploads/2026/10/20210924_TD1008_v3.13.pdf#page=8)** | `-18 LUFS` measurable speech anchor, `-16 LUFS` track-normalized music, `-14 LUFS` loudest album track in album mode | `≤ -1 dBTP` at a lossy codec input | Distributor recommendations. Select the correct program type and measurement method. |
| **Apple Music (Sound Check)** | Verify current playback behavior and delivery specification | Use the distribution agreement | Check album dynamics and encoded output. |

---

Sources include [EBU Tech 3343](https://tech.ebu.ch/docs/tech/tech3343v4_1.pdf), [ATSC A/85](https://www.atsc.org/wp-content/uploads/2025/06/A85-2013-with-Corrigendum-No-1.pdf) and [Spotify normalization](https://support.spotify.com/us/artists/article/loudness-normalization/).

## 2. Two-pass FFmpeg `loudnorm` example

Use the same source, channel mapping, preprocessing and targets in both passes. The example assumes one audio stream. Dynamic mode upsamples to `192 kHz` for peak detection. Set the delivery rate explicitly. In [FFmpeg `loudnorm`](https://ffmpeg.org/ffmpeg-filters.html#loudnorm), `linear=true` requests constant gain. The filter can switch to dynamic processing when measured values are missing, source LRA exceeds the target or predicted peak exceeds the ceiling. Inspect the reported mode and remeasure the final file. For a strict linear requirement, stop if the filter falls back.

```bash
# Bash with Python 3, ffmpeg and ffprobe. Run where premaster.wav exists.
python3 - <<'PY'
import json, math, re, subprocess
from pathlib import Path

target = "loudnorm=I=-16:TP=-1.5:LRA=11"
output = "master_48k_24b.wav"
if Path(output).exists():
    raise SystemExit("Output exists. Choose a new file name.")

def render(options, destination):
    args = ["ffmpeg", "-n", "-nostdin", "-hide_banner", "-nostats",
            "-i", "premaster.wav", "-map", "0:a:0", "-af",
            options + ":print_format=json", *destination]
    proc = subprocess.run(args, stderr=subprocess.PIPE, text=True)
    if proc.returncode:
        raise SystemExit(proc.stderr)
    report = re.search(r'\{[^{}]*"input_i"[^{}]*\}', proc.stderr)
    if not report:
        raise SystemExit("Missing loudnorm measurement report")
    return json.loads(report[0])

first = render(target, ["-f", "null", "-"])
fields = {"measured_I": "input_i", "measured_TP": "input_tp",
          "measured_LRA": "input_lra", "measured_thresh": "input_thresh",
          "offset": "target_offset"}
values = {k: float(first[v]) for k, v in fields.items()}
if not all(math.isfinite(x) for x in values.values()):
    raise SystemExit("Nonfinite measurements. Inspect the audio first.")
if values["measured_LRA"] > 11 or values["measured_TP"] - 16 - values["measured_I"] > -1.5:
    raise SystemExit("Linear gain cannot meet the targets. Review the mix.")
params = "".join(f":{k}={v}" for k, v in values.items())
second = render(target + params + ":linear=true", ["-ar", "48000", "-c:a", "pcm_s24le", output])
print(second)
if second.get("normalization_type") != "linear":
    raise SystemExit("Hold the rendered file. Linear mode was not confirmed.")
subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                "stream=sample_rate,bits_per_sample,channels", output], check=True)
subprocess.run(["ffmpeg", "-nostats", "-i", output, "-af",
                "ebur128=peak=true", "-f", "null", "-"], check=True)
PY
```

---

Compare final loudness, true peak, channels, sample rate and bit depth with the brief before accepting the file. The commands print the results for review. A successful exit alone cannot certify the master.

**Worked check.** Input at `-18.42 LUFS` and `-3.10 dBTP` needs `+2.42 dB` to reach `-16 LUFS`. That would produce `-0.68 dBTP`, above the `-1.5 dBTP` ceiling. Revise the target or approve dynamics processing. A local FFmpeg 8.1.2 test with band-limited noise used `input_i=-31.17`, `input_tp=-16.80`, `input_lra=2.00`, `input_thresh=-41.17` and `target_offset=-0.60`. The output was linear at `-16.2 LUFS` and `-1.6 dBTP`. A second, wideband control with different level changes measured `-16.5 LUFS` and `-1.7 dBTP` despite reporting linear mode. It missed the example tolerance of `±0.2 LU`. The two inputs differ in more than bandwidth, so this comparison cannot isolate the cause. [Repeat the diagnostic](../../../../docs/CONTRIBUTING.md#3-run-the-checks) on your own build.

## 3. Phase, Mono Fold-Down & Sample-Rate Integrity Checks

- **Phase correlation** is a diagnostic. Use `aphasemeter` and audition a level-matched mono fold-down. Equal-amplitude, opposite-polarity signals cancel exactly when summed. Positive average correlation can still hide cancellation in a frequency band.
- **Dither Rule**: Export `24-bit` PCM (`pcm_s24le`) for modern streaming aggregators and video muxing; apply triangular/TPDF dither (`aresample=dither_method=triangular`) **once and only once** when bouncing a final `16-bit` (`pcm_s16le`) CD/legacy master.
