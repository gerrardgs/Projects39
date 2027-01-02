# Reuse a reference and check what changed

Use this guide when the task depends on current information, when looking for examples or when adding a source to Projects 39. Start with the decision someone will make. Check the few facts that could change it.

## Find the starting material

| Need | First stop | What to look for next |
| --- | --- | --- |
| A concept or technical standard | [Reference directory](../../../../docs/UNIVERSAL-REFERENCES.md) | Current edition, corrections, applicable version, regional differences |
| An app, library or workflow | [Toolkit](../../../../docs/UNIVERSAL-TOOLKIT.md) | Official documentation, release history, installed version, plan limits and a small local test |
| A skill, practice site or case | [Practice library](../../hardskills-accelerated-learning/assets/practice/index.html) and [study guide](../../hardskills-accelerated-learning/references/practice-and-case-study-guide.md) | Provider's current exercise or incident report and an unfamiliar variant |
| A post, new tool or creative reference | [Source review rule](../../../rules/15-social-media-osint-and-web-data.md) and [intake procedure](../../agent-harness-setup-guardrails-and-subagents/references/social-skill-intake.md) | Original creator, publication date, full context, rights and a different approach to the same brief |
| A study, market figure or local decision | [Research skill](../SKILL.md) | Original report, table or methods, observation period, units, geography and contrary evidence |

From the repository root, run `python3 scripts/practice.py "SQL" --source roadmap.sh --group Skill --brief` or `python3 scripts/practice.py "YouTube reach" --brief`. The command assembles a **local research brief**. It performs no network access. For a topic outside the catalog, use the procedure below with the closest domain skill.

## Refresh during the task

1. **Set the scope.** State the decision, date, region, software version or audience. Identify the stored assumption most likely to change the outcome. Keep stable background short.
2. **Check the original.** Open the current specification, release note, original dataset, publication or author's account. Record the exact passage or table. Separate when the change took effect, when the material was published and when you checked it. A later retrieval date alone does not resolve a conflict.
3. **Look beyond the saved list.** Search the changed claim plus the scope and a term such as `release notes`, `erratum`, `limitations`, `methodology` or `postmortem`. Try the local language and official local source where appropriate. Find a different implementation, independent result, failure case or opposing explanation. Count reposts of one report once.
4. **Decide what transfers.** Check whether the evidence covers this version, population, use case and time window. A provider can define its own metric. Its marketing claim about superior outcomes still needs independent evidence. Explain any disagreement or unavailable source. Keep the last known date visible if the current claim cannot be checked.
5. **Test an original adaptation.** Describe the idea in your own words. Change one thing, keep a baseline and choose a result that would make you reject the change. Use only assets permitted for the intended use. Record the result or label the test as proposed.
6. **Keep the useful change.** When maintaining this project, update the narrowest relevant source record, skill or example. Preserve the old name and effective date when meaningful. Retain a general rule only when it applies beyond a single provider or example. For a task that only asks for an answer, report the correction and evidence in the answer.

For a current question, recheck the applicable source each time. A saved note can become stale tomorrow. If offline, work from the dated snapshot, identify what could have changed and specify the unresolved check. No clock or background job runs from this guide.

## Examples of decisions that change

### Software

A brief mentions Play with Docker. Check the [retirement notice](https://forums.docker.com/t/play-with-docker-is-deprecated-and-will-be-unavailable-starting-march-1-2026-learn-about-alternatives/151177) and [Docker's current learning path](https://docs.docker.com/learn/paths/get-started-with-docker-containers/). The announced end of the hosted lab was 1 March 2026. The replacement is a course. Check its setup requirements before promising a browser-only exercise. A learner without a runtime can still draw a volume lifecycle and predict which files survive container replacement. Record that as a design exercise.

### Social analytics

[YouTube's Shorts guidance](https://support.google.com/youtube/answer/10059070?hl=en) dates a view-counting change to 31 March 2025. Starts and replays count toward views. The earlier measure is available as engaged views. For a comparison spanning that change, confirm the report fields, time periods and traffic sources. If only totals with different definitions survive, leave growth unresolved. A proposed creative experiment can still compare two original introductions with a consistent metric.

### Creative work

Browse the [Met's Open Access collection](https://www.metmuseum.org/hubs/open-access) and [Library of Congress reuse sets](https://www.loc.gov/free-to-use/). Pick a specific work, check its record and rights statement, and save the creator, title and item URL. For a new poster, borrow a principle such as hierarchy or contrast. Draft a new composition. Ask a reader to identify the event, date and location after one glance. Keep the reference separate from the evidence that the new design worked.

### Learning

[Pan and Rickard's 2018 meta-analysis](https://pubmed.ncbi.nlm.nih.gov/29733621/) reports that transfer from practice testing varies by task. The assessment here is a local design choice. Change an input, context or constraint and have the learner explain a new result without hints. Record the outcome of that attempt separately from completion of the first exercise.

## Save a review

Use the following fields in a brief or handoff. Leave unknowns explicit. Keep private client data, personal identifiers, access tokens and tracking links out of shared files.

```text
Decision, audience and scope
Prior assumption and location
Source, exact passage or table, effective date and date checked
Additional source or counterexample and whether it is independent
Supported finding and limits
Inspiration and proposed original adaptation
Baseline, test, result and remaining uncertainty
Change made or reason to keep the current version
Trigger for checking again
```

The [review notes](../../hardskills-accelerated-learning/assets/practice/sources.js) store reusable public findings by exercise. Each note has a check date, a bounded observation, supporting links, a proposed experiment and a reason to recheck. Add a new entry for a new finding. If a finding is superseded, update its active wording, preserve the relevant history in the changelog and adjust affected worksheets. Keep the [catalog](../../hardskills-accelerated-learning/assets/practice/catalog.js) membership separate from the evidence for a claim. Run the [contributor checks](../../../../docs/CONTRIBUTING.md#3-run-the-checks) before sharing changes.
