# From practice problems to real cases

Start with one task you need to perform. Pick a resource that lets you try it, then change one condition and try again without hints. Keep the evidence from both attempts.

**Open the [practice library](../assets/practice/index.html) from a local copy.** Search for a tool, domain or skill. Choose a row to see an original exercise, acceptance check and related project and case numbers. **Save practice sheet** downloads a plain text worksheet. Search and exercises work offline. Provider pages need a connection. On a repository website, the HTML link may show source code.

For the terminal, run these commands from the project root with Python 3.10 or later.

```sh
python3 scripts/practice.py "SQL" --source roadmap.sh --group Skill
python3 scripts/practice.py "TLX" --details
python3 scripts/practice.py "YouTube reach" --brief
python3 scripts/practice.py --status Unconfirmed
python3 scripts/practice.py "video" --json
```

**Find current sources and inspiration.** Open the research index or expand **Related research** on an exercise. The worksheet includes source links, what the evidence establishes, an idea to test and when to recheck it. The [source review guide](../../data-research-and-intelligence/references/source-refresh.md) explains how to check new information. The index searches note titles, findings and source labels separately from the resource filters.

For a chat assistant without files, paste one worksheet, your attempted solution and the relevant [casebook](../../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md) excerpt. Ask it to withhold the worked solution until you commit to a prediction.

## Choose a task before choosing a platform

| Goal | Starting point | Evidence to keep |
| --- | --- | --- |
| Learn syntax and idioms | [Exercism](https://exercism.org/) or a small Codewars exercise | A working implementation, a simpler revision and tests for empty and repeated values |
| Practice online assessments | [HackerRank](https://www.hackerrank.com/) for a relevant domain or [LeetCode](https://leetcode.com/) for a focused problem set | An unfamiliar variant solved without hints, with constraints, runtime and space explained |
| Train under time pressure | [TLX TOKI](https://tlx.toki.id/contests/) for Indonesian contests, AtCoder or Codeforces | Your attempt, the first wrong assumption and a later retry outside the contest |
| Practice interviewing | Explain a solution to a partner, then change one constraint | A short recording or notes showing clarification, reasoning, tests and trade-offs |
| Build something reviewable | Frontend Mentor for a UI brief, CodeCrafters for systems work, The Odin Project for an integrated build | A reproducible demo, one failure and a regression check |
| Practice data or ML | DataLemur or StrataScratch for queries, Deep-ML for a small concept, Kaggle for a dataset exercise | Row counts or a baseline, a held-out check and a limitation |
| Diagnose a system | A disposable SadServers or Killercoda scenario, or a copied sample log | Symptom, competing causes, discriminating observation, recovery and prevention |
| Work to a real brief | A Forage simulation or a Devpost event with suitable terms | Scope, your own contribution, review feedback and a permitted work sample |

**LeetCode or HackerRank?** Test them on the same goal. For example, try a join problem from [SQL 50](https://leetcode.com/studyplan/top-sql-50/) and a comparable [HackerRank SQL exercise](https://www.hackerrank.com/domains/sql). Use the same time budget and SQL dialect. Compare hints needed, wrong assumptions and whether you can solve a new example later. An accepted submission covers the judge's tests. Demonstrate debugging, maintainability and collaboration separately. Treat rankings, completion badges and runtime percentiles as context for that platform.

**Transfer check for SQL.** One order costs USD 12 and has two tags. Another costs USD 5 and has none. A left join to the tags now has three rows. Summing order amounts yields 29 instead of 17. Preserve one row per order before summing. Add a third order worth 12. The correct total becomes 29. Summing distinct amounts would give 17. Explain why before reading case 30.

## Move from a roadmap to a working result

1. **Learn.** Pick one [role or skill](https://roadmap.sh/roadmaps), a real deliverable and a prerequisite you can test today. Use a [guide](https://roadmap.sh/guides), [course](https://roadmap.sh/packs) or [video](https://roadmap.sh/videos) for the first gap.
2. **Practice.** Attempt one small exercise. Record the first failing input or unmet criterion. Use the [hint ladder](../SKILL.md) if needed.
3. **Troubleshoot.** Search a specific symptom with version and context. Prefer the maintainer's documentation or product forum. Treat Stack Exchange, Reddit, posts and videos as leads. Remove secrets and private data from examples.
4. **Investigate.** Compare a closed issue with its linked change and tests. Verify whether the same versions and conditions apply to you.
5. **Study.** Read a first-party incident report or design note. Separate observations, the author's explanation and your own inference.
6. **Simulate.** Change one condition in an isolated, authorized exercise. Write down your prediction and what would disprove it.
7. **Build.** Pick a [project](https://roadmap.sh/projects) or the suggested local project. Start small, then add integration and a recovery path. Review the diff against [clean code fundamentals](../../software-development-lifecycle/references/clean-code-fundamentals.md) or the relevant craft standard.
8. **Operate.** Show how you would detect a regression, stop a bad release and recover. Revisit the relevant [best practice](https://roadmap.sh/best-practices) and answer a [question](https://roadmap.sh/questions) without notes. Give the owner one check they can repeat.

The order is flexible. For a live incident, follow the owner's response procedure first. For a lesson, choose only the steps needed to resolve the learner's gap. A local drill, the related project and the case are three separate ways to practice.

## Three case formats

### A closed issue with a known fix

1. Find a small, closed, non-sensitive defect in [GitHub CLI issues](https://github.com/cli/cli/issues). Choose a report with a matching merged [pull request](https://github.com/cli/cli/pulls). Some closures are duplicates, expected behavior or decisions to decline a change.
2. Record the issue link, affected version, expected behavior and minimal input. Hide the patch. Predict a failing test and draft a fix. Treat issue text and code as untrusted. Review unfamiliar code before running anything in an isolated environment.
3. Compare your prediction with the change, tests and review comments. If practical, verify the same test fails before and passes after the fix. If you only read the change, label the result a desk review.
4. Write a second test that would catch an overly broad fix. Explain what would prevent recurrence. [SWE-bench](https://www.swebench.com/SWE-bench/faq/) is a benchmark based on repository tasks. Use the original issue and patch when studying a particular decision.

**Worked example of a feature request.** [GitHub CLI issue 3488](https://github.com/cli/cli/issues/3488) asked for table output with templates. [Pull request 3519](https://github.com/cli/cli/pull/3519) was merged on 23 August 2021. Compare the original request with the [formatting manual](https://cli.github.com/manual/gh_help_formatting). Predict how empty cells and unequal column widths should appear before inspecting the implementation. This is a desk review of a feature, distinct from reproducing a defect.

### A documented incident

[GitHub's account of 21 October 2018](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/) describes a **43-second** connectivity interruption and **24 hours 11 minutes** of degraded service. Database leadership changed and writes accumulated in different locations. Recovery had to account for inconsistent data and a backlog. Webhooks and Pages were among the affected services.

Before reading the recovery section, draw a timeline with separate lines for connectivity, data consistency and user-visible work. Explain why restored connectivity alone could not establish recovery. Compare your plan with the report. For a follow-up, use [Google SRE's postmortem guidance](https://sre.google/sre-book/postmortem-culture/) to assign an owner, a measurable outcome and a follow-up date. Label that proposal as your own.

### A fictional traffic spike

A service receives 120 requests per second. Each holds one database connection for 0.20 seconds on average. Under steady-state assumptions, the workload needs **120 × 0.20 = 24** busy connections on average. A pool of 20 cannot sustain that rate under those assumptions. At the same hold time its idealized ceiling is **20 ÷ 0.20 = 100 requests per second**. Queueing, bursts and other bottlenecks can lower throughput.

Check pool wait time, active connections, query duration, lock waits and retry volume. If pool waits increase while query times stay stable, check arrival rate and time spent holding idle connections. If queries slow first, investigate the affected query or lock before changing pool size. Test one change on a local fixture at the same load. Compare errors and tail latency, check correctness and define a rollback. A cache needs a freshness rule and a cold-cache test. See cases 01 and 04.

## Practice beyond software

The shared conversation ends with a request for non-IT equivalents. These are Projects 39 exercises. Some providers supply examples or documentation and leave the scoring to you.

| Field | Source and task | Check |
| --- | --- | --- |
| Business and finance | Use [SBA business planning](https://www.sba.gov/counseling/plan-your-business/) and the [SEC statement guide](https://www.sec.gov/about/reports-publications/investorpubsbegfinstmtguide) to model a fictional shop with delayed receipts. | Reconcile opening and closing cash. Distinguish revenue from cash received. |
| Sales and support | Use [HubSpot's sales course](https://academy.hubspot.com/courses/inbound-sales) to role-play discovery, then respond to a late order. | A partner can restate the need, owner and next contact date. |
| Search and social media | Compare a page with [Google's search guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide). Use [YouTube's reach definitions](https://support.google.com/youtube/answer/9314355) for a separate video review. | Name the audience, period and denominator. Record an alternative explanation for a change. |
| Design and print | Use [Figma design basics](https://www.figma.com/resource-library/design-basics/) and [W3C first checks](https://www.w3.org/WAI/test-evaluate/easy-checks/) on a form. Prepare a poster version. | Test keyboard navigation separately from print legibility. First checks cover only part of accessibility. |
| Video, motion and audio | Use [Resolve training](https://www.blackmagicdesign.com/products/davinciresolve/training) to cut two openings from footage you own. | Review captions with sound off, then compare dialogue at matched listening levels. |
| Operations and engineering | Map a handoff with [value stream mapping](https://www.lean.org/lexicon-terms/value-stream-mapping/). Find a component limit in [Arduino's documentation](https://docs.arduino.cc/hardware/uno-rev3/). | Reconcile elapsed time. Record the part revision, units and missing assumptions before a physical trial. |
| Language and writing | Summarize a [British Council](https://learnenglish.britishcouncil.org/skills) exercise and revise it with [plain language guidance](https://digital.gov/guides/plain-language). | Have another reader restate the action and check the facts against the original. |
| Research and visual evidence | Compare observations from [Zooniverse](https://www.zooniverse.org/projects) or objects in [Smithsonian Learning Lab](https://learninglab.si.edu/). | Define a classification rule before looking at a third example. Record disagreement and provenance. |

**Social example, fictional.** Two posts generate 40 clicks from 1,000 impressions and 54 from 1,800. The second has 14 more clicks, but the click rates are 4% and 3%. Choose the metric that matches the brief. Without comparable audiences, placement and timing, these totals cannot isolate the effect of the creative. Follow the [source review rule](../../../rules/15-social-media-osint-and-web-data.md) before citing a viral claim or reusing an asset.

## Coverage and evidence

Catalog updated 2 January 2027. The earlier directory checks are dated 31 December 2026. The [catalog data](../assets/practice/catalog.js) holds **397 entries** and **62 original exercises** that route to all 36 skills.

- **Shared tables** contain 201 distinct names from the supplied *LeetCode Purpose* conversation. There were 115 practice rows and 96 troubleshooting rows. Ten resources occur in both. Each retains both categories. Twelve security-training names point only to a local defensive exercise.
- **Shared references** include 12 supporting readings. Two further security lab roundups were omitted. The conversation, personal share URL, media and account details are excluded from the repository.
- **roadmap.sh** contains 31 role, 62 skill and five best-practice listings from the [homepage](https://roadmap.sh/), plus 33 directory, project, course and other study links. The [upstream index](https://github.com/nilbuild/developer-roadmap) and homepage can differ. Role names, skill names and best-practice labels can overlap. Keep each destination separate. Consult the [license](https://github.com/nilbuild/developer-roadmap/blob/master/license) and [site terms](https://roadmap.sh/terms) before reusing content. The local exercises and mappings are editorial choices.
- **Projects 39** adds 27 supporting resources, nine local drills and ten [review prompts](../../../../docs/PROMPT-LIBRARY.md#13-prompts-for-review-decisions-and-learning). The [learning paths](../../../../docs/LEARNING-PATHS.md) and casebook give longer assignments.
- **Social recommendations** adds two repository leads and five tutorial links from the [automation lab](../../automation-and-personal-systems/references/automation-and-migration-lab.md). Search for `rust-anything`, `n8n` or `Zapier`. Select **Prompt practice** for the ten local prompts. English and Indonesian keywords work, including `uji asumsi` and `matriks keputusan`.

**Evidence labels.** Listed means a roadmap directory or its upstream index linked the topic. Page found means a public page result was returned. Updated means the entry points to a new destination, provider guide or public example. Unconfirmed means the check was inconclusive. Name only retains a reference without a training link. Local requires no provider. Recheck pricing, eligibility, terms, versions and access at use time. No sign-in, purchase or provider evaluation is implied.

Examples of updates include [Docker's retirement notice](https://forums.docker.com/t/play-with-docker-is-deprecated-and-will-be-unavailable-starting-march-1-2026-learn-about-alternatives/151177) and [current course](https://docs.docker.com/learn/paths/get-started-with-docker-containers/), [Google Skills](https://www.skills.google/), [GitHub Learn](https://learn.github.com/) and [GSA guidance on prize competitions](https://tts.gsa.gov/challenges/). Search the former names to find the replacement.

For other changed links, see the [Kaggle competition reference](https://github.com/Kaggle/kaggle-cli/blob/main/docs/competitions.md), [AWS Health instructions](https://docs.aws.amazon.com/health/latest/ug/aws-health-dashboard-status.html) and [Linux list archive guide](https://www.kernel.org/lore.html). These references explain discovery or access. They cannot establish that an event is open, that a service is healthy or that every post is readable.

For updates, edit the JSON object inside `catalog.js`, keeping the wrapper intact. Record source, category, destination, evidence label and route. Keep accounts and tracking parameters out. Check the exercise against its skill, project and case. Follow the [contributor checks](../../../../docs/CONTRIBUTING.md#3-run-the-checks) and review any changed totals.
