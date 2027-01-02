"""Python 3 standard library. Optional --audio requires FFmpeg and ffprobe with lavfi."""

import argparse
import json
import math
import re
import subprocess
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check(label, actual, expected, tolerance=1e-8):
    if not math.isclose(actual, expected, abs_tol=tolerance):
        raise ValueError(f"{label} expected {expected}, got {actual}")
    print(f"{label} = {actual:.8g}")


def numbers():
    # Directly balance 100 units sold at $1 with variable cost $0.40.
    for price, shift in [(1.20, -25), (0.80, 50)]:
        units = 100 * (1 - 0.40) / (price - 0.40)
        check(f"Volume change (%) at price {price:.2f}", units - 100, shift)
    check("Contribution at former 40 cent cost and new 40 cent price", 0.40 - 0.40, 0)
    check(
        "LTV inflation for annualized versus constant monthly ARPU",
        (1200 * 0.6 / 0.02) / (100 * 0.6 / 0.02),
        12,
    )
    check("Equity budget (USD)", 10000 * 0.01, 100)
    for units, pip in [(100000, 10), (10000, 1), (1000, 0.10)]:
        check(f"USD per EUR/USD pip, {units} EUR", units * 0.0001, pip)
    check("EUR units before costs, 25 pip stop", 100 / (25 * 0.0001), 40000)
    check("USD loss at 40 pip fill, 40000 units", 40000 * 0.0001 * 40, 160)
    check("Annual intervals when charged every 8h for 365 days", 365 * 24 / 8, 1095)
    # Purchase one unit of each asset at the initial ratio. Rebalance to new price under x*y=1.
    for ratio, percent in [(1.25, -0.62), (2, -5.72), (4, -20)]:
        x = math.sqrt(1 / ratio)
        lp = ratio * x + 1 / x
        check(
            f"LP vs hold (%) at ratio {ratio}",
            100 * (lp / (ratio + 1) - 1),
            percent,
            0.005,
        )
    for pct, recovery in [(10, 11.11), (20, 25), (25, 33.33), (50, 100), (80, 400)]:
        check(
            f"Recovery (%) from {pct}% loss",
            100 * (100 / (100 - pct) - 1),
            recovery,
            0.005,
        )
    check("LDO load loss (W), zero quiescent current", 12 * 0.5 - 3.3 * 0.5, 4.35)
    # Passive RC rise from 30% to 70%.
    k = math.log(0.7 / 0.3)
    check("RC factor", k, 0.8473, 0.00005)
    check("Pull-up lower limit (ohm)", (3.3 - 0.4) / 0.003, 967, 0.5)
    check("Pull-up upper limit (kOhm)", 300e-9 / (k * 100e-12) / 1000, 3.54, 0.005)
    check("4.7 kOhm capacitance limit (pF)", 300e-9 / (k * 4700) * 1e12, 75, 0.5)
    check("2.2 kOhm, 100 pF rise (ns)", k * 2200 * 100e-12 * 1e9, 186.4, 0.05)
    check("40 kOhm, 100 pF rise (ns)", k * 40000 * 100e-12 * 1e9, 3389, 0.5)
    check("1/8 inch bleed (mm)", 25.4 / 8, 3.175)
    check("Rich black total ink (%)", sum([60, 40, 40, 100]), 240)
    for distance, expected in [(12, 286.48), (36, 95.49)]:
        check(
            f"PPI at {distance} inches",
            1 / math.tan(math.radians(1 / 60)) / distance,
            expected,
            0.005,
        )
    for channel, expected in [(0, 21), (118, 4.5422), (119, 4.4781), (255, 1)]:
        x = channel / 255
        luminance = x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
        check(
            f"Contrast of gray {channel}/255 against white",
            1.05 / (luminance + 0.05),
            expected,
            0.00005,
        )
    check(
        "Case 04 worst-case leaf attempts for three retries per layer", (1 + 3) ** 3, 64
    )
    check(
        "Case 04 worst-case leaf attempts for three total attempts per layer", 3**3, 27
    )
    check("Case 30 revenue increase (%) at 3.4x", (3.4 - 1) * 100, 240)
    check("Case 31 at least one false positive (%)", 100 * (1 - 0.95**25), 72.26, 0.005)
    check(
        "Case 17 remaining capacitance after illustrative 75% loss (uF)",
        10 * (1 - 0.75),
        2.5,
    )
    check(
        "Price to preserve a 60% contribution margin on cost 0.40", 0.40 / (1 - 0.60), 1
    )
    check(
        "Example 50x exposure, 1% adverse move, pre-cost equity loss (%)",
        50 * 0.01 * 100,
        50,
    )
    check("Selection-rate ratio (30% compared with 40%)", 0.30 / 0.40, 0.75)
    # Synthetic checks for stable-growth DCF, FX effects and gross-profit payback.
    discount = 0.10
    growth = 0.03
    year_one = 100
    closed = year_one / (discount - growth)
    finite = sum(
        year_one * (1 + growth) ** (t - 1) / (1 + discount) ** t for t in range(1, 501)
    )
    check("DCF 500 years vs growing perpetuity", finite, closed)
    check(
        "Cash after 100 opening, +30 CFO, -20 CFI, -5 CFF and -3 FX",
        100 + 30 - 20 - 5 - 3,
        102,
    )
    check("Months to recover CAC 300 on ARPU 100 at 60% margin", 300 / (100 * 0.6), 5)
    check(
        "Original loudnorm example predicted peak (dBTP)",
        -3.10 + (-16 - (-18.42)),
        -0.68,
    )


def values(path: Path, pattern: str) -> tuple[Decimal, ...]:
    """Fail if the worked example disappears or changes shape without review."""
    matches = list(re.finditer(pattern, path.read_text(encoding="utf-8"), re.MULTILINE))
    if len(matches) != 1:
        raise ValueError(
            f"{path.name}: expected exactly one matching worked example, found {len(matches)}"
        )
    return tuple(Decimal(x.replace(",", "")) for x in matches[0].groups())


def document_examples(root: Path) -> None:
    revenue, margin, cost, profit, months = values(
        root / "README.md",
        r"A subscription brings in \$([\d.]+) per customer per month\. Gross margin is ([\d.]+)% and it costs \$([\d.]+) [^\n]+\n\n[^\n]*Monthly gross profit is \$([\d.]+) per customer[^\n]*gives ([\d.]+) months",
    )
    if revenue * margin / 100 != profit or profit <= 0 or profit * months != cost:
        raise ValueError("README: inconsistent gross profit or payback period")
    fees = root / "docs/GLOBAL-CERTIFICATIONS-AND-CREDENTIALS-PLAYBOOK.md"
    enrollment, early, standard, lo, hi = values(
        fees,
        r"lists USD ([\d,]+) to enroll plus USD ([\d,]+) early or ([\d,]+) standard per part\.[^\n]*pays USD ([\d,]+)–([\d,]+)",
    )
    if (lo, hi) != (enrollment + 2 * early, enrollment + 2 * standard):
        raise ValueError("FRM guide: check enrollment plus two exam fees")
    refs = root / ".agents/skills"
    audio_doc = (
        refs / "audio-mixing-and-mastering/references/loudness-and-delivery-specs.md"
    )
    source, peak, gain, target, output, limit = values(
        audio_doc,
        r"Input at `([-\d.]+) LUFS` and `([-\d.]+) dBTP` needs `([+\d.]+) dB` to reach `([-\d.]+) LUFS`\. That would produce `([-\d.]+) dBTP`, above the `([-\d.]+) dBTP` ceiling",
    )
    if (target - source, peak + gain) != (gain, output) or output <= limit:
        raise ValueError(
            "Audio guide: the stated gain, resulting peak or ceiling conflict is wrong"
        )
    print_doc = (
        refs
        / "brand-graphic-and-print-design/references/prepress-color-and-licensing-standards.md"
    )
    inches, mm = values(print_doc, r"Bleed `3 mm` or `([\d.]+) in` \(`([\d.]+) mm`\)")
    if inches * Decimal("25.4") != mm:
        raise ValueError("Print guide: check bleed conversion")
    cases = root / "docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md"
    retries, total = values(cases, r"`4³ = (\d+)`[^\n]*`3³ = (\d+)`")
    if (retries, total) != ((1 + 3) ** 3, 3**3):
        raise ValueError("Case 04: retries and attempts are inconsistent")
    available, reserved, other, spare, budget, pools, cap = values(
        cases,
        r"`(\d+) total − (\d+) reserved − (\d+) other − (\d+) spare = (\d+)` application connections\. With `(\d+)` identical direct pools and no overflow, that permits at most `(\d+)` connections per pool",
    )
    if (
        pools <= 0
        or available - reserved - other - spare != budget
        or budget // pools != cap
    ):
        raise ValueError("Connection budget: check capacity and per-pool limit")
    hiring = root / "docs/RECRUITMENT-INTERVIEW-PSYCHOTEST-AND-CASE-PLAYBOOK.md"
    rate, highest, ratio, cutoff = values(
        hiring, r"`([\d.]+)% ÷ ([\d.]+)% = ([\d.]+)` falls below `([\d.]+)`"
    )
    if (
        highest <= 0
        or rate != highest * ratio
        or ratio >= cutoff
        or cutoff != Decimal("0.8")
    ):
        raise ValueError("Selection rates: check the ratio and four-fifths comparison")
    print("Verified 7 worked examples in the project text")


def catalog():
    doc = (ROOT / "docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md").read_text(
        encoding="utf-8"
    )
    for name, vals, size in [
        ("practice projects", re.findall(r"^(\d+)\. [🟢🟡🔴]", doc, re.MULTILINE), 64),
        ("cases", re.findall(r"^### Case (\d+) ", doc, re.MULTILINE), 40),
        ("skill rows", re.findall(r"^\| (\d+) \| \[", doc, re.MULTILINE), 36),
    ]:
        if list(map(int, vals)) != list(range(1, size + 1)):
            raise ValueError((name, vals))
        print(f"{size} consecutive {name}")
    refs = re.findall(
        r"^\| \d+ \| \[.*?\]\(\.\./\.agents/skills/([^/]+)/SKILL.md\)",
        doc,
        re.MULTILINE,
    )
    if sorted(refs) != sorted(
        p.parent.name for p in (ROOT / ".agents/skills").glob("*/SKILL.md")
    ):
        raise ValueError("Casebook skill map does not match skill folders")
    print("Skill targets match folders")


def audio(band_limited):
    # Diagnostic pink noise with two levels. No playback, network, or files.
    noise = r"anoisesrc=color=pink:amplitude=0.2:sample_rate=48000:duration=10:seed=11,volume=if(lt(t\,5)\,0.5\,1):eval=frame"
    if band_limited:
        noise = noise.replace("0.5", "0.8") + ",lowpass=f=6000"
    print(subprocess.check_output(["ffmpeg", "-version"], text=True).splitlines()[0])

    def run(options):
        proc = subprocess.run(
            [
                "ffmpeg",
                "-hide_banner",
                "-nostats",
                "-f",
                "lavfi",
                "-i",
                noise,
                "-af",
                "loudnorm=" + options + ":print_format=json",
                "-ar",
                "48000",
                "-c:a",
                "pcm_s24le",
                "-f",
                "wav",
                "pipe:1",
            ],
            capture_output=True,
            check=True,
            timeout=45,
        )
        report = re.search(rb'\{[^{}]*"input_i"[^{}]*\}', proc.stderr)
        if report is None:
            raise ValueError("No loudnorm JSON report in FFmpeg output")
        stats = json.loads(report[0])
        return stats, proc.stdout

    def apply(target, expected_mode):
        measured, _ = run(target)
        fields = {
            "measured_I": "input_i",
            "measured_TP": "input_tp",
            "measured_LRA": "input_lra",
            "measured_thresh": "input_thresh",
            "offset": "target_offset",
        }
        opts = "".join(f":{k}={measured[v]}" for k, v in fields.items())
        result, wav = run(target + opts + ":linear=true")
        print(target + opts, result["normalization_type"])
        if result["normalization_type"] != expected_mode:
            raise ValueError(result)
        return wav

    wav = apply("I=-16:TP=-1.5:LRA=11", "linear")
    apply("I=-12:TP=-1.5:LRA=11", "dynamic")
    stream = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", "pipe:0"],
            input=wav,
        )
    )["streams"][0]
    check("Sample rate (Hz)", int(stream["sample_rate"]), 48000)
    check("PCM bits", int(stream["bits_per_sample"]), 24)
    meter = (
        subprocess.run(
            [
                "ffmpeg",
                "-nostats",
                "-i",
                "pipe:0",
                "-af",
                "ebur128=peak=true",
                "-f",
                "null",
                "-",
            ],
            input=wav,
            capture_output=True,
            check=True,
            timeout=45,
        )
        .stderr.decode()
        .split("Summary:")[-1]
    )
    reading = re.search(r"I:\s*(-?[\d.]+) LUFS", meter)
    peak = re.search(r"Peak:\s*(-?[\d.]+)", meter)
    if not reading or not peak:
        raise ValueError("Missing loudness or true peak in the EBU R128 summary")
    observed = float(reading[1])
    if band_limited:
        check("Band-limited loudness (LUFS)", observed, -16, 0.2)
    print(f"Measured {observed:g} LUFS, true peak {peak[1]} dBTP")
    if float(peak[1]) > -1.5:
        raise ValueError("Measured true peak exceeds test threshold")
    return observed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audio", action="store_true")
    args = parser.parse_args()
    numbers()
    catalog()
    document_examples(ROOT)
    print("PASS — arithmetic, casebook mapping and worked examples.")
    if args.audio:
        wide = audio(False)
        limited = audio(True)
        print(f"Band-limited sample passed at {limited:g} LUFS (target −16 ±0.2 LU).")
        if math.isclose(wide, -16, abs_tol=0.2):
            print(f"Wideband control was within tolerance at {wide:g} LUFS.")
        else:
            print(
                f"WARNING — wideband control measured {wide:g} LUFS, outside −16 ±0.2 LU. Review final audio before delivery."
            )
