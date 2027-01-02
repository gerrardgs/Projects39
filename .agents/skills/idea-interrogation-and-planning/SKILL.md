---
name: idea-interrogation-and-planning
description: "Transforms raw, underspecified ideas across business, software, hardware, marketing, creative media, or personal life into stress-tested specifications, pre-mortems, and checkable execution plans. Use when kicking off a new project, shaping a PRD or brief, or running a /grill-me interrogation."
---

# Idea Interrogation and Execution Planning

Prevent wasted weeks on flawed premises by stress-testing assumptions first and locking down measurable acceptance criteria before execution.

Pick a [review prompt](../../../docs/PROMPT-LIBRARY.md#13-prompts-for-review-decisions-and-learning) for the main uncertainty. Challenge assumptions, work backward, try a pre-mortem or test the weights behind a decision. Skip questions already answered in the brief.

## 1. The 5-Question Interrogation Tree (`/grill-me` Method)

Walk through unresolved branches of the decision tree **one high-leverage question at a time** (offering a `(Recommended)` default plus concrete trade-offs):

1. **Outcome & User/Audience**: Who specifically uses or benefits from this, what painful problem triggers action *today*, and how will we measure success objectively?
2. **Hard Constraints & Non-Goals**: What are the non-negotiable ceilings (budget, deadline, platform, regulations, safety, hardware/runtime limits) and what are we explicitly *not* building?
3. **Edge Cases & Failure Modes**: What happens on empty/bad input, supply delay, traffic spike, hostile user behavior, low motivation, or zero budget?
4. **Simpler Alternative Check**: Could an existing standard library, spreadsheet, static page, off-the-shelf part, or 2-day manual concierge pilot validate this 10x faster?
5. **Reversibility & Rollback**: Is this a two-way door (fast experiment) or a one-way door (needs margin of safety and staged gates)?

## 2. Universal Implementation Plan Blueprint

Before executing multi-step changes, deliver a concise plan matching this structure:

```text
Goal:               <one sentence: what will be true when finished>
Acceptance Checks:  <2-5 objective, measurable pass/fail tests decided upfront>
Assumptions:        <stated defaults; flag anything unverified>
Scope & Non-Goals:  <in scope vs explicitly deferred>
Ordered Steps:      1. <action> -> Verify: <exact check>
                    2. <action> -> Verify: <exact check>
Blind Spots:        <pre-mortem: top 3 reasons this could fail in the real world + mitigations>
Risks & Undo Path:  <side effects and exact rollback procedure>
```

## 3. Tracer-Bullet Sequencing

- Order tasks so the **riskiest unknown is tested first** via an end-to-end "tracer bullet" (a minimal working slice from input to verified output) rather than building 100% of Layer 1 before discovering Layer 3 is impossible.
- Mark blocking edges between tasks clearly so independent tasks can run in parallel (for example via `/swarm` or separate Git worktrees).

- **Practitioner Trap & Fix (`Case 23`)**: Spending 6 weeks polishing Layer 1 before testing demand or regulatory blockers—validate the riskiest unknown in `48–72h` via a manual concierge pilot or Tracer Bullet and commit strictly to `p80` buffered schedules ([`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)).

## 4. Verification Gate

- [ ] Every vague adjective ("fast", "modern", "profitable", "high-quality") translated into a measurable number or rubric check
- [ ] At least one simpler baseline alternative evaluated honestly
- [ ] Pre-mortem blind spots and undo path documented before mutation begins
