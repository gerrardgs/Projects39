---
name: data-research-and-intelligence
description: "Conducts rigorous quantitative data analysis, deep web and market research, academic literature synthesis, citation verification, and executive reporting. Use when analyzing CSV/Excel/SQL datasets, researching competitors or vendors, verifying facts, refreshing saved sources, researching new examples, or synthesizing multi-source intelligence reports."
---

# Data Analysis, Deep Research, and Competitive Intelligence

Use this workflow to make a research decision traceable to the documents and data behind it.

## 1. Frame the Research Question & Evidence Schema

1. Define the **exact decision** the research informs, the **evaluation criteria**, the **time horizon / freshness cutoff**, and the **source hierarchy** (Primary filings, peer-reviewed studies, official pricing/docs, raw datasets > reputable trade press > secondary blogs).
2. Define a structured extraction schema upfront (columns, units, inclusion/exclusion rules, confidence tier) so multi-page or multi-agent research lands in comparable rows.

## 2. Find and verify evidence

- For a recurring topic, start with the [source review guide](references/source-refresh.md). From the project root, run `python3 scripts/practice.py "topic" --brief` or open the [research index](../hardskills-accelerated-learning/assets/practice/index.html). Use only relevant notes. Check the original evidence and seek a source outside the saved list before making a current claim.
- Distinguish a dated observation, a proposed adaptation and a measured result. If a source has changed, report what changed and which recommendation it affects. When updating the project, record the citation, scope and next review trigger.

- When mapping or compressing many files, keep the source location for each relationship. Mark inferred links. Compare the summary with the original for missing negations, units, exceptions and date ranges before using it to make a decision.

- Use available search tools or authorized sources. If an interactive page requires a browser, check access before continuing. Record any blocked page and which claim it leaves open. Never submit a form or start a trial just to check a price.
- Open the original source and check the supporting passage. For a paper, verify the title, authors, year and persistent identifier, then check the population, comparison, outcome and limitations. Distinguish an abstract review from a full-text review.
- Seek independent corroboration for pivotal claims. Trace repeated coverage back to its origin. When only one authority defines a fee or policy, identify that authority and flag the limits of any independent confirmation.
- Record conflicting results separately. Compare dates, units, populations, regions, fees, tax treatment and plan conditions before drawing a conclusion.

For each consequential claim, keep one evidence row. Use `unverified` for a missing primary passage and `modeled` for a calculation based on explicit assumptions.

| Claim and scope | Source and location | Dates | Check and result | Remaining uncertainty |
| --- | --- | --- | --- | --- |
| What the decision depends on | URL or file, section, table or page | Effective date and date checked | Recalculation or independent comparison | What could change the decision |

For a larger review, also record queries, search dates, databases, exclusions and coverage limits. See the [verification rule](../../rules/03-verification-and-truth.md).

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

- **Check for double counting.** If one sale joins to three line items, summing the sale total after the join counts that sale three times. Aggregate at the intended level and reconcile the total against the sales table. Compare cohort results separately to detect composition effects. See [Case 30](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 5. Verification Checklist

- [ ] Each reported finding has a supporting source, scope and date. Missing evidence is explicitly marked.
- [ ] All arithmetic, row counts, and unit conversions verified programmatically
- [ ] Facts, modeled estimates, and unverified gaps clearly distinguished
