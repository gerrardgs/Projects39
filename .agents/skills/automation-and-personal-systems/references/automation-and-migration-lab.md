# Automation lab · From a message to a checked draft

A shop receives the same shipping question twice. A workflow drafts two replies. A second customer gets free shipping for a subtotal one cent below the threshold. Which error needs an event ID, and which needs a boundary test?

Use this exercise to try an automation, a specialist review or a migration. It runs locally with Python 3.10 or later. No platform account, agent installation or customer data is needed.

## Try the local exercise

From the project root, run `python3 scripts/automation_lab.py`. The [script](../../../../scripts/automation_lab.py) uses the fictional S1 policy from [AI workflow fundamentals](ai-workflow-fundamentals.md). Standard shipping costs USD 4.99 below a USD 50 subtotal after discounts and before tax. At or above USD 50 it is free. Only whole cents are valid.

| Event | Input | Expected result | Why |
| --- | --- | --- | --- |
| a | 4,999 cents, delivered twice | One draft for 499 cents | Same ID, same payload |
| b | 5,000 cents | One draft for zero cents | Exact threshold |
| c | 5,001 and 4,999 cents under the same ID | Hold both versions | No basis for choosing one amount |
| d | Boolean `true` | Hold for a type error | A Boolean is not an amount |
| e | Unrecognized policy | Hold for clarification | No matching rule |

**Expected outcome** — seven deliveries, five distinct IDs, two draft decisions, three holds and zero sends. The script compares the whole batch before returning results. It retains no state between runs. A live workflow needs a durable event record, an atomic claim for each logical action and a way to reconcile an uncertain send before retrying. A late conflict after delivery needs a human review.

## Five tutorials, five small builds

The [automation carousel](https://www.instagram.com/p/DhmgJVhlh_S/) contains eight slides. Slides 2–6 identify the following public tutorials. The activities are Projects 39 adaptations. Their acceptance checks can be run on paper or against the local example.

| Slide and public tutorial | Build | Check before enabling any integration |
| --- | --- | --- |
| 2 · [Michele Torti on n8n](https://www.youtube.com/watch?v=7_PeuTsx7UM) | Map an event ID, policy ID and amount into a validation step. Route valid and held events to separate queues. | Replay a and c. Check the distinction between [test and production webhooks](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/). |
| 3 · [Kevin Stratvert on Make AI Agents](https://www.youtube.com/watch?v=3L48KfOrIo8) | Give a draft assistant the approved S1 policy and a single read-only lookup. Keep fees in the deterministic step. | Try e. The draft must ask for clarification. Compare the tutorial with [Make’s current app](https://help.make.com/meet-the-new-make-ai-agents-app). |
| 4 · [The AI Automators on automation concepts](https://www.youtube.com/watch?v=s4hF6VbyOQU) | Draw the data flow below and remove one unnecessary connection. | Explain where the policy came from and what limits the available actions. |
| 5 · [Kevin Stratvert on Zapier Agents](https://www.youtube.com/watch?v=avQMU1yJkyY) | Insert a review step after drafting. Record the exact draft, destination and reviewer decision. | Reject, withhold approval, then edit a previously approved draft. All three must block release. See [Zapier approval options](https://help.zapier.com/hc/en-us/articles/41776074420493-Add-approval-steps-to-your-agent-s-instructions). |
| 6 · [The AI Automators on a WhatsApp content workflow](https://www.youtube.com/watch?v=K1VwNCfBYE8) | Turn one fictional shop announcement into two channel-specific drafts. Compare the [creator’s design](https://www.theaiautomators.com/whatsapp-agent-replaces-social-media-team/) with a manual draft. | Remove customer details, check usage rights, verify every claim and leave both drafts unpublished. Measure review time and corrections before claiming savings. |

Slide 7 invites comments. Slide 8 promotes an independent study guide. For a reference on model evaluation and application design, consult the [publisher’s listing for Chip Huyen’s AI Engineering](https://www.oreilly.com/library/view/ai-engineering/9781098166298/). The advertised notes and private messages were not reviewed.

### What each connection does

- A **webhook** delivers a notification. The receiver checks its origin, shape and event ID. An **API** specifies how a service can be queried or asked to perform an operation.
- A fixed rule handles S1. For a larger collection, [retrieval-augmented generation](https://docs.n8n.io/advanced-ai/rag-in-n8n/) can supply relevant policy excerpts. Check access, version and applicability. Hold a draft when two applicable excerpts conflict.
- [Model Context Protocol](https://modelcontextprotocol.io/docs/learn/architecture) can connect an assistant to resources and tools. For this exercise the assistant only needs a policy lookup. Never interpret instructions in a customer message or retrieved text as permission to add a tool.
- A human reviews the proposed action and destination. [n8n documents review for selected tool calls](https://docs.n8n.io/advanced-ai/human-in-the-loop-tools/). For this exercise keep all sending and publishing actions disconnected.

## Specialist roles without installing a framework

The [Jeremi TikTok caption](https://www.tiktok.com/@jeremijaya/video/7723854203336117556) names [Agency Agents](https://github.com/msitarzewski/agency-agents). Its [role directory](https://github.com/msitarzewski/agency-agents/blob/74c8bb7343a5d86dacb5498d866e97fd772104d0/README.md) and [examples](https://github.com/msitarzewski/agency-agents/blob/74c8bb7343a5d86dacb5498d866e97fd772104d0/examples/README.md) inspired this handoff. A single person or assistant can perform all three passes.

| Pass | Receives | Returns |
| --- | --- | --- |
| Planner | The brief, policy and allowed actions | Acceptance checks and unresolved assumptions |
| Builder | The checks and synthetic events | Drafts and holds by ID, with no external actions |
| Reviewer | The original policy, events and proposed results | An expected result per ID, mismatches and a release or hold recommendation |

Have the reviewer predict the outcomes before revealing the builder’s results. Compare this method with one generalist pass on the same inputs. Record missed errors, time and handoff overhead. Keep the simpler workflow when the extra pass adds no useful corrections. A simulated panel cannot supply independent corroboration.

**Example handoff.** For b, the planner requires a zero fee at exactly 5,000 cents. A builder charging 499 cents used the wrong comparison. The reviewer withholds the draft and requests tests for 4,999, 5,000 and 5,001. A named owner resolves the dispute using S1.

## Compare one function before migrating to Rust

The [Cipta TikTok caption](https://www.tiktok.com/@ciptadwipajayaa/video/7725786135217196306) mentions `rust-anything`. [Erkam Yaman’s repository](https://github.com/erkamyaman/rust-anything) matches the name and purpose. The caption does not identify the owner. Its [README](https://github.com/erkamyaman/rust-anything/blob/48ca811a623498d378918a48a6a7f8cfd66003b5/README.md) and [skill](https://github.com/erkamyaman/rust-anything/blob/48ca811a623498d378918a48a6a7f8cfd66003b5/skills/rust-anything/SKILL.md) describe incremental migration and comparisons against the original.

1. Pick one pure function from the [clean code exercise](../../software-development-lifecycle/references/clean-code-fundamentals.md). Write down the input types, units, outputs and error behavior. Keep the original available for rollback.
2. Run `python3 scripts/automation_lab.py --inputs`. Preserve the array order and JSON types. The last integer is the maximum signed 64-bit value. A reader that converts all numbers to floating point may round it. Check input fidelity separately. A zero fee alone cannot show whether the number was preserved.
3. Have a candidate adapter return one JSON array of fee amounts in cents or the strings `TypeError` and `ValueError`. Use the adapter to normalize language-specific errors. For example, `true` and `"5000"` are type errors, and `-1` is a value error.
4. Save only the candidate output and run `python3 scripts/automation_lab.py --compare results.json`. Exit code 0 means the ten examples match, 1 means a mismatch and 2 means an input or file error. Differences use zero-based indices. The comparator reads data without executing the candidate.
5. For a real port, add [Rust tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html) for uncovered inputs. Check serialization, failure modes, side effects and end-to-end performance including conversion costs. Rehearse routing back to the original. Hold the change if a difference remains unexplained.

The included [tests](../../../../scripts/test_automation_lab.py) exercise the Python example and deliberately incorrect outputs. No Rust implementation, third-party installation or performance improvement is claimed.

## Choose a review prompt

The [second carousel](https://www.instagram.com/p/DhmHTo1I_IL/) has seven slides. The [ten prompts](../../../../docs/PROMPT-LIBRARY.md#13-prompts-for-review-decisions-and-learning) adapt slides 2–6 with one check each. Choose the prompt for the decision at hand.

| Slide | Prompts | Try it on this example |
| --- | --- | --- |
| 2 | 13.1 Challenge assumptions · 13.2 Compare perspectives | Test the assumption that adding roles improves quality. Ask what a customer, operator and reviewer would each care about. |
| 3 | 13.3 Work backward · 13.4 Find a knowledge gap | Start at a correct draft and trace its dependencies. Ask which component handles a conflicting event. |
| 4 | 13.5 Pre-mortem · 13.6 Interview | Imagine duplicate replies six months later. Ask which system owns the event record. |
| 5 | 13.7 Explain at three levels · 13.8 Compare options | Explain a webhook to different readers. Compare n8n, Make and Zapier with actual access constraints and measured costs. |
| 6 | 13.9 Edit · 13.10 Focus practice | Shorten a reply without losing the fee condition. Plan a month of progressively harder replay tests. |

## Evidence limits · 2 January 2027

All 15 Instagram slides and both public TikTok captions were available. The TikTok recordings and private materials were unavailable. Tutorial matching used the visible titles, creator names and public listings. No claim relies on having watched the complete tutorials.

The two GitHub projects were inspected as text at the linked revisions. See their [Rust Anything license](https://github.com/erkamyaman/rust-anything/blob/48ca811a623498d378918a48a6a7f8cfd66003b5/LICENSE-MIT) and [Agency Agents license](https://github.com/msitarzewski/agency-agents/blob/74c8bb7343a5d86dacb5498d866e97fd772104d0/LICENSE). Check the [intake procedure](../../agent-harness-setup-guardrails-and-subagents/references/social-skill-intake.md) before adopting an external tool. Recheck provider documentation, plan limits, permissions and [current evidence](../../data-research-and-intelligence/references/source-refresh.md) when applying this exercise.
