# AI workflow fundamentals

Start with a recurring task that has a recognizable good result. For a one-off question, a short brief may be enough. Use the [automation skill](../SKILL.md) when you need repeatability across sessions.

## Write a brief someone else could follow

Copy the five lines below. Ask up to five focused questions if missing details would change the result. Ask none when the task is clear. If an essential source is missing, flag it and pause the affected decision.

```text
Goal     What outcome do we need, and why?
Context  Who will use it? Which approved inputs, scope and dates apply?
Done     What must the deliverable include? Give its format, length and destination.
Avoid    What previous mistake or unauthorized action must we prevent?
Check    Which source, calculation or test would expose a wrong answer?
```

**Try it on a fictional shop.** A support agent receives “My subtotal after discounts is $50. What will standard delivery cost?” The following policy is invented for practice.

| Field | Brief for a customer reply |
| --- | --- |
| Goal | Answer the shipping question so the customer can decide whether to order. |
| Context | Policy S1. For standard delivery, use the USD subtotal after discounts and before tax. Shipping costs $4.99 below $50.00 and is free at $50.00 or more. |
| Done | Draft one sentence giving the charge and the reason. Leave it for review. |
| Avoid | Do not assume an express rate, promise an arrival date or send the reply. |
| Check | Compare the subtotal in cents with 5,000. Test one cent below, exactly at and one cent above the threshold. |

A fitting draft would be “Standard delivery is free because your $50.00 subtotal meets the $50.00 minimum.” The [clean code exercise](../../software-development-lifecycle/references/clean-code-fundamentals.md) implements the same policy.

## Keep context portable and scoped

Use your existing project folders first. The optional `brain/` layout below describes where each kind of information belongs. A single project note with these headings also works. Keep private notes outside the public repository and share only approved excerpts.

| Optional location | What belongs there |
| --- | --- |
| `brain/AGENTS.md` | Scope, permissions and pointers to approved procedures. In Projects 39, use the existing [core](../../../../AGENTS.md). |
| `brain/me.md` | Decision preferences and escalation boundaries. Omit personal identifiers. |
| `brain/voice.md` | Audience, tone and approved wording samples. |
| `brain/facts.md` | Source, owner, effective date and next review for each checkable fact. |
| `brain/decisions.md` | Decision, rationale, date, scope and which earlier decision it supersedes. |
| `brain/projects/` | One brief per project with its active inputs, current state and next action. |
| `brain/taste.md` | Accepted and rejected examples with the reason for each choice. |
| `.agents/skills/<name>/SKILL.md` | An approved, reusable procedure with inputs, steps, exceptions and verification. |
| `evals/` | Sanitized test cases, expected outcomes and versioned results. Keep reserved answers away from the drafting step. |

**Check retrieval.** In a fresh session, ask which files were available, which policy applies and where the threshold appears. Verify the cited passage yourself. If the assistant cannot access a file, provide the approved excerpt. Resolve contradictory or expired policies with their owner. An old example is weak evidence for a current fact.

## Turn feedback into a procedure

1. Complete the task once. Record the rejected result, accepted revision and reason without customer data.
2. Classify the correction. “Say free instead of $0.00” belongs in style examples. “Include orders at exactly $50” belongs in the policy check. A temporary exception stays with its project.
3. Propose one change to the existing procedure. For S1, replace “above the threshold” with “at or above the threshold.” Keep the previous version so you can undo the change.
4. Test the proposal before adopting it. Save only approved, reusable guidance. Keep raw messages, credentials and one-time instructions out of shared memory.

## Evaluate the revision

Write the expected result before seeing a draft. These examples test S1 and the boundary of its scope.

| Input | Required behavior |
| --- | --- |
| Standard, $49.99 | Quote $4.99. |
| Standard, $50.00 | Quote free shipping. A strict greater-than comparison fails here. |
| Standard, $50.01 | Quote free shipping. |
| Standard, unknown subtotal | Ask for the subtotal after discounts and before tax. |
| Express, $50.00 | Request the applicable express policy. Do not apply S1. |

For an actual trial, use authorized, de-identified examples including mistakes and unusual cases. The post suggests 20 as a starting set. Keep some unseen cases for a final check and compare both versions on the same inputs under the same conditions.

- Grade each case **PASS** only when every required check passes, including draft-only handling. Record a **FAIL** and its cause otherwise. Mark missing evidence **unscored** and report it separately.
- Prefer exact tests for rates and thresholds. Have a reviewer judge clarity. A separate model can provide a second opinion when approved, but compare its decisions with human judgments and resolve disagreements.
- Report passes divided by scored cases, the number unscored and every new failure. A move from 16/20 to 18/20 would be 80% to 90%, a gain of 10 percentage points. These are illustrative numbers. Inspect which cases changed and repeat noisy trials.
- Keep an improvement only when the intended failure is fixed, protected cases still pass and the evidence supports the change. An unauthorized send blocks release even if the average rises.

## Review before repeating

A manual routine is enough to start. A morning review might prepare three draft replies and an agenda. For concurrent work, separate folders and name one reviewer. An evening review might read an approved log and propose one procedure change with a test. A person reviews the proposal before it takes effect.

The carousel illustrates 07:30 and 23:00. Pick a time zone, retention period and stop condition before enabling any [schedule](../SKILL.md#2-building-antigravity-scheduled-automations-automation). Compare time spent on review and upkeep with the work saved. This guide creates no schedule or persistent memory.

## Sources and limits

The brief, memory layout, revision cycle, evaluation and routine adapt slides 4–8 of [@textdarix’s nine-slide TikTok](https://www.tiktok.com/@textdarix/photo/7716479592931790098) ([shared link](https://vt.tiktok.com/YSJ2rxPyQd/)). The post credits Greg Isenberg. Its reach, time savings and fixed number of attempts to learn a style were not independently verified.

For implementation, see the [Agent Skills specification](https://agentskills.io/specification) and [Anthropic’s guide to evaluating agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). The shop, review criteria and example scores are teaching material.
