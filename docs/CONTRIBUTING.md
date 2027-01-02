# Contributing & Extending Projects 39

Quality standards and deterministic checks for adding new rules, skills, reference annexes, Antigravity playbooks, or cross-AI-tool prompts to **Projects 39**.

---

## 1. Project conventions and platform limits

| Component | Path | Check | Why It Exists |
| :--- | :--- | :--- | :--- |
| **Always-On Core** | `AGENTS.md` | Project target below 200 lines, with links to the rules, skill catalog and docs | Keep the core easy to review. No universal model threshold is assumed. |
| **Aggregate Always-On Budget** | `AGENTS.md` + `always_on` rules (`01`–`05`) | Track raw UTF-8 bytes locally. Check actual active rule usage in the client. | [Antigravity](https://antigravity.google/docs/rules.md) can replace rules with pointers above its 20,000-token budget. Byte counts alone cannot establish token use. |
| **Scoped Normative Rules** | `.agents/rules/NN-<slug>.md` | Local convention of at most 12,000 characters, valid trigger and quoted description | Also check [Google’s byte limit after expansion](https://antigravity.google/docs/rules.md). |
| **Universal Skills** | `.agents/skills/<kebab-name>/SKILL.md` | `name` (`1–64` chars, `^[a-z0-9]+(-[a-z0-9]+)*$`) must match folder name; `description <= 1024` chars; file `< 500` lines; listed in `.agents/SKILLS.md` | [Agent Skills Specification (`agentskills.io`)](https://agentskills.io/specification) & Claude/Antigravity skill validators |
| **Skill Reference Annexes** | `.agents/skills/<name>/references/*.md` | Must be linked explicitly from parent `SKILL.md` | Prevents orphaned files that no agent can discover |
| **Portable prompts** | `docs/ALL-PUBLIC-AI-TOOLS-COMPATIBILITY.md` Section 3 | Short version below 1,500 characters and full version below 4,000 | Check the destination field and account before transferring instructions. |

---

## 2. Review the evidence

- Test changes to shared instructions on both a technical and a nontechnical example. Check that each task loads the intended material.
- Verify each consequential claim against the applicable primary source. Include the edition, date, scope, units and a link near the claim. Record any unavailable source or disagreement. See the [research workflow](../.agents/skills/data-research-and-intelligence/SKILL.md).
- Link local files by relative path and external material by HTTPS. Check headings in the rendered document, especially headings that include punctuation or non-Latin characters.
- Use the human contributor’s Git identity and omit automated AI co-author trailers. Preserve required attribution and disclosures.

## 3. Run the checks

Reading the guides requires no software setup. To check the calculations from the project root, run `python3 scripts/check_examples.py` with Python 3.10 or newer. It uses the standard library.

For the full review, use a virtual environment. These commands assume a POSIX shell. Only the initial dependency installation needs package access.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/check_project.py
python scripts/check_examples.py
python -m unittest discover -s scripts -p 'test_*.py'
```

| Check | What a pass establishes |
| --- | --- |
| [Project structure](../scripts/check_project.py) | The relative links resolve locally, the checked headings exist, catalog entries match the files and the rule, skill, prompt and configuration checks pass. The script counts HTTPS references without visiting them. |
| [Calculations](../scripts/check_examples.py) | The independent numerical checks and casebook mapping pass. Seven examples also match the numbers printed in the guides, covering payback, exam fees, audio gain, print bleed, retries, database capacity and selection rates. |
| [Regression tests](../scripts/test_checks.py) | The checkers recognize valid samples and catch deliberately introduced errors in temporary data. |
| [Automation lab tests](../scripts/test_automation_lab.py) | Verify boundary amounts, replay conflicts, holds and comparison of saved candidate results. Run `python3 scripts/automation_lab.py` to see the synthetic batch. |
| [Practice library tests](../scripts/test_practice.py) | Confirm coverage, unique destinations, evidence labels, local skill and case mappings, dated sources, offline terminal search and research briefs. Test the [browser view](../.agents/skills/hardskills-accelerated-learning/assets/practice/index.html) separately by filtering, clearing, selecting a local drill, opening research notes and saving a sheet. |
| [Social-post register tests](../scripts/test_skill_intake.py) | The original slide positions, evidence locations, local skill routes and unverified status remain consistent. Later candidate decisions belong in separate review records. |

To check the [clean code exercise](../.agents/skills/software-development-lifecycle/references/clean-code-fundamentals.md), inspect the examples and run `python3 -m doctest -v .agents/skills/software-development-lifecycle/references/clean-code-fundamentals.md`. The exercise compares the original and refactored behavior. The offline link checker never executes document examples.

For an optional audio test, run `python scripts/check_examples.py --audio` with FFmpeg and ffprobe installed. The test generates noise in memory. It checks the normalization mode, sample rate, bit depth and peak, then checks loudness on a band-limited sample. The wideband comparison reports any deviation separately. Measure every real deliverable before release.

If a check fails, inspect the named file and its source first. For an intentional catalog change, update the affected indexes and the expected totals in the scripts together. For a reworded example, verify the numbers and adjust the matching pattern. Run the checks again and review `git diff --check` in a Git checkout. These checks cannot establish that an external claim is true, a service remains available or a client enforces a rule.
