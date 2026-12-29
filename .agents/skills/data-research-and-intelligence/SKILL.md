---
name: data-research-and-intelligence
description: "Conducts rigorous quantitative data analysis, deep web and market intelligence (/browser), academic literature synthesis, citation verification, and executive reporting. Use when analyzing CSV/Excel/SQL datasets, researching competitors or vendors, verifying facts, or synthesizing multi-source intelligence reports."
---

# Data Analysis, Deep Research, and Competitive Intelligence

Produces decision-grade research and quantitative insights without fabricated citations, survivorship bias, or arithmetic hallucinations.

## 1. Frame the Research Question & Evidence Schema

1. Define the **exact decision** the research informs, the **evaluation criteria**, the **time horizon / freshness cutoff**, and the **source hierarchy** (Primary filings, peer-reviewed studies, official pricing/docs, raw datasets > reputable trade press > secondary blogs).
2. Define a structured extraction schema upfront (columns, units, inclusion/exclusion rules, confidence tier) so multi-page or multi-agent research lands in comparable rows.

## 2. Autonomous Web & Competitive Intelligence (`/browser` + Search)

- Use `search_web` for broad factual discovery and primary doc lookup; delegate JS-rendered apps, multi-step onboarding funnels, interactive pricing calculators, and visual UX comparisons to the **`/browser` subagent**.
- Instruct `/browser` to record exact URLs, access dates, tier constraints, hidden fees, and verbatim feature claims, and to mark gated/unreachable pages `BLOCKED / UNVERIFIED` rather than guessing.
- Cross-check pivotal claims across **at least two independent sources** and note discrepancies explicitly instead of averaging them away.

## 3. Quantitative Data Analysis Hygiene (Spreadsheets, CSV, SQL, Python)

1. **Profile Raw Data First**: Count total rows, missing/null rates, duplicate keys, date ranges, timezone conventions, currency units, and outliers *before* computing aggregates.
2. **Join & Denominator Integrity**: Check row counts before and after every join to catch fan-out duplication or silent inner-join drops. State exact denominators for every percentage or conversion rate.
3. **Compute via Code, Never Mental Math**: Run deterministic calculations (Python/Node/SQLite or verified spreadsheet formulas) in the sandbox for sums, medians, percentiles, cohort retention, regressions, and p-values/confidence intervals. Report both mean and median when distributions are skewed.
4. **Separate Correlation from Causation**: Flag confounders, sample-size limits, seasonality, and selection bias plainly.

## 4. Deliverable Packaging (Artifact Pattern)

Deliver findings in an executive-ready **Artifact**:
- **Headline Verdict & Top 3 Takeaways** (with confidence ratings: `High / Medium / Low`)
- **Structured Comparison Matrix or Summary Table** (every number tied to source + date)
- **Methodology, Caveats & Open Unknowns** (what could flip the conclusion)

- **Practitioner Trap & Fix (`Case 30`)**: One-to-many SQL `LEFT JOIN` fan-out silently inflates revenue, while blended averages hide segment declines (*Simpson's Paradox*)—assert pre/post-join row counts (`CTE` pre-aggregation) and stratify cohorts in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 5. Verification Checklist

- [ ] Every statistic, quote, URL, and citation verified against a real source (zero fabricated references)
- [ ] All arithmetic, row counts, and unit conversions verified programmatically
- [ ] Facts, modeled estimates, and unverified gaps clearly distinguished
