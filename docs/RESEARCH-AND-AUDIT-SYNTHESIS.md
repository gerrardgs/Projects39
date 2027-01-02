# Research findings and limits of the Projects 39 audit

**Partial verification, 29–30 December 2026.** The project contains operating rules, illustrative scenarios and empirical claims. The review checked structure across the project and selected consequential claims against primary sources. Examples below are prompts for review. No survey of how often people hold these views was available.

---

**31 December supplement.** The [practice guide](../.agents/skills/hardskills-accelerated-learning/references/practice-and-case-study-guide.md) distinguishes the shared conversation’s resource lists, the [roadmap.sh](https://roadmap.sh/) directory and Projects 39 exercises. The 31 December snapshot’s 380 entries included 19 inconclusive page checks, 12 name-only records and nine local drills. Directory membership and page results do not establish current access, cost or instructional quality. The [source review procedure](../.agents/skills/data-research-and-intelligence/references/source-refresh.md) covers 20 additional dated notes with 39 links. These are contextual references. Some sources also occur in the directory.

**2 January 2027 supplement.** The [automation lab](../.agents/skills/automation-and-personal-systems/references/automation-and-migration-lab.md) covers all 15 slides of two additional Instagram posts and the public captions of two TikToks. Five tutorial listings and six repository files were checked. These are source checks. Full video playback, installation, a Rust build and live workflow execution were outside the verified results. The library now has 397 entries, 62 exercises and 25 research notes with 55 links.

## 1. Six perspectives on the design

The six perspectives below are review questions chosen for this project. They highlight competing priorities and the evidence needed to make a decision.

| Perspective (POV) | Core Priority & Valid Insight | Blind Spot If Taken to an Extreme | How Projects 39 Reconciles It |
| :--- | :--- | :--- | :--- |
| **1. Cognitive research** | [Liu et al.](https://arxiv.org/abs/2307.03172) found retrieval sensitivity to position. [IFScale](https://arxiv.org/abs/2507.11538) evaluated keyword inclusion under many instructions. | A short core can omit important context. | Keep the core concise and retrieve the relevant guidance. The exact split is a local choice. |
| **2. Security engineering** | External content can mislead an agent that has access to tools and data. | Repetitive approval prompts can make meaningful warnings harder to see. | Restrict access independently and review consequential actions. See the [security policy](../SECURITY.md). |
| **3. Business operations** | Assisted research and drafting may save time. | A fluent summary can conceal a calculation or sourcing error. | Reproduce the arithmetic and label estimates and gaps. |
| **4. Creative production** | Meter readings and repeatable exports help control technical quality. | Objective checks alone cannot establish whether the result fits the audience. | Combine measurements with review by the intended audience. |
| **5. Hardware and operations** | Product defects can carry irreversible costs and safety hazards. | Excessive process can slow low-risk prototype work. | Classify risk before testing, follow component limits and require qualified sign-off for hazardous work. |
| **6. Cost and reliability** | Splitting independent tasks can improve coverage. | Coordination, tool fees and duplicated work can exceed any savings. | Compare measured cost and quality with a smaller trial before increasing parallelism. |

---

## 2. Ten common assumptions to test

The table separates what can go wrong from a suggested check. Confirm client-specific behavior in the installed version.

| # | Assumption | Evidence or limitation | Suggested check |
| :--- | :--- | :--- | :--- |
| **1** | Install every skill globally. | Discovery metadata can occupy context and several skills may overlap. | Begin with the smallest relevant set and verify selection. |
| **2** | Keep every task in one long thread. | Long-context retrieval performance depends on the task and model. | Keep primary evidence accessible and checkpoint decisions. |
| **3** | A newly scheduled automation will run automatically. | [Persistent automations](https://antigravity.google/docs/commands/automation.md) start paused. | Check timezone, permissions and next execution. |
| **4** | One account type determines all billing behavior. | [Plan and quota guidance](../ANTIGRAVITY/05-MODELS-QUOTA-AND-TOKEN-ECONOMY.md) distinguishes individual and managed accounts. | Confirm the actual billing administrator and usage limits. |
| **5** | A missing MCP setting means the capability has been removed. | Features vary by client, version and policy. | Check [troubleshooting](../ANTIGRAVITY/06-TROUBLESHOOTING-AND-SAFETY-TRICKS.md) and administrator settings. |
| **6** | Two passes always result in linear gain. | [FFmpeg](https://ffmpeg.org/ffmpeg-filters.html#loudnorm) can switch to dynamic processing when constraints conflict. | Inspect reported mode, output rate and independent final meter results. |
| **7** | Standard bleed and resolution work for all printers. | A 0.125-inch bleed is 3.175 mm. Resolution depends on viewing distance. | Check the job ticket, separations and physical proof. |
| **8** | Annual revenue per user can be divided by monthly churn. | In the simple constant-churn model, using an annualized revenue figure instead of its monthly equivalent inflates estimated lifetime value twelvefold. | Match periods first. For payback, divide acquisition cost by monthly gross profit per customer. See the [worked example](../README.md#try-a-small-example). |
| **9** | Rated capacitance guarantees effective capacitance. | DC bias effects vary by part. A linear regulator also dissipates power from ground current. | Check the part curve and measure board temperatures under load. |
| **10** | The method that works best on an immediate test will also win on a delayed test. | In [Roediger and Karpicke’s experiments](https://pubmed.ncbi.nlm.nih.gov/16507066/), repeated study helped on the immediate test, while retrieval practice improved delayed retention. | Match practice to the target skill and test recall after a delay. [Spacing effects](https://pubmed.ncbi.nlm.nih.gov/16719566/) depend on the retention interval. |

---

## 3. Quantitative Audit Ledger of Projects 39

The following checks address specific examples. Recalculate after changing any inputs.

1. **Context Window & Instruction-Density Budget Audit**:
   - The project aims to keep `AGENTS.md` below 200 lines. This is an editorial choice.
   - Recompute the core size and template counts with the [local checks](CONTRIBUTING.md#3-run-the-checks) after each change. Use client telemetry to measure actual token consumption.
   - Progressive-disclosure catalog: **15 on-demand `model_decision` rules** (`06`–`20`), **36 modular `SKILL.md` skills** (all `< 500` lines), **13 skill references** (7 formula and standards annexes, 1 skill review guide, 2 fundamentals guides, 1 practice guide, 1 source review guide and 1 automation lab), **9 `ANTIGRAVITY/` playbooks**, and **18 `docs/` reference manuals** (`19` files in `docs/` including `docs/README.md`) intended for selective loading. Verify actual startup costs per client.
2. **Formula & Dimensional Consistency Verification**:
   - *Unit Economics*: Break-even volume shift $\Delta Q_{\text{BE}} = -\Delta P / (CM_0 + \Delta P)$ verified algebraically from $Q_1(P_0(1+\Delta P) - C_v) = Q_0(P_0 - C_v) \implies Q_1/Q_0 - 1 = -\Delta P / (CM_0 + \Delta P)$ (where $CM_0 = (P_0 - C_v)/P_0$). Checked at $CM_0 = 0.60, \Delta P = +0.20 \implies -25.0\%$; $\Delta P = -0.20 \implies +50.0\%$.
   - *Color Contrast*: WCAG 2.2 sRGB linearization breakpoint $0.04045$, luminance weights $0.2126 R + 0.7152 G + 0.0722 B$, and contrast ratio $(L_1 + 0.05)/(L_2 + 0.05) \in [1, 21]$ verified against W3C WCAG 2.2 specification (`#FFFFFF` vs `#000000` $= 1.05 / 0.05 = 21.0:1$).
   - *Electrical & $I^2C$ Bus*: $R_{p(\min)} = (3.3 - 0.4) / 0.003 = 966.7\,\Omega$ and $R_{p(\max)} = 300\times 10^{-9} / (0.8473 \times 100\times 10^{-12}) = 3,540.7\,\Omega$ using the stated RC model ($0.8473 \approx \ln(0.7/0.3)$ RC rise-time constant from $0.3 V_{\text{DD}}$ to $0.7 V_{\text{DD}}$).
   - *Audio*. The original +2.42 dB gain would move a −3.10 dBTP peak to −0.68 dBTP, above the −1.5 dBTP limit. The [revised recipe](../.agents/skills/audio-mixing-and-mastering/references/loudness-and-delivery-specs.md) checks feasibility before output.
3. **Structural, Frontmatter & Link Integrity Audit**:
   - Every `.agents/rules/*.md` file verified for strict YAML frontmatter (`trigger: always_on | model_decision`, quoted `description`, `<= 12,000` chars).
   - Every `.agents/skills/<name>/SKILL.md` verified for exact directory-name match, valid `kebab-case`, `description <= 1024` chars, body `< 500` lines, and zero orphaned `references/*.md` files.
   - The [offline checks](CONTRIBUTING.md#3-run-the-checks) resolve parsed Markdown links and images, test local section references, and count external HTTPS occurrences. Code samples and raw text require separate review.
   - The 29 December 2026 source snapshot contained 414 distinct HTTPS Markdown destinations, including seven badges. A web index check returned page records for 363 other URLs and inconclusive results for 44. Page records do not verify claims or guarantee current access.
4. **Changes and remaining limits.** The [changelog](../CHANGELOG.md) summarizes the revisions. The checks validate the numbers as written in seven examples and separately test numerical assumptions. They do not confirm today’s market prices, exam fees or policies.

---

## 4. Limits and responsibilities

A trustworthy specification states its own boundaries plainly:

1. **Enforcement.** Use independent permissions and approval controls. Execution errors in workspace and user [hooks](https://antigravity.google/docs/hooks/) can leave the tool call allowed.
2. **Time-Sensitive External Drift**: Cloud pricing, Antigravity model tiers, browser Baseline tables, tax/regulatory statutes, and semiconductor lead times change continuously. Always run live verification (`search_web` on `antigravity.google`, official MCP docs, or primary registries) when making current commercial or technical commitments.
3. **Irreplaceable Human Judgement**: Licensed legal, medical, tax/CPA, and structural/PE sign-offs, real-world usability testing with people with disabilities, physical bench instrument measurements, and personal ethical/life values remain irreducibly human responsibilities.
