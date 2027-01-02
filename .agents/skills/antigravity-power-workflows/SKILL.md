---
name: antigravity-power-workflows
description: "Guides optimal execution inside Google Antigravity using slash commands (/grill-me, /plan, /goal, /boost, /swarm, /teamwork, /browser, /schedule, /learn, /compact), Artifacts, Generative UI, MCP servers, and subagent delegation. Use when designing, optimizing, or running multi-step technical or non-technical workflows in Antigravity."
---

# Antigravity Power Workflows

Turn any ambiguous technical, creative, business, or personal request into a high-signal, token-efficient Google Antigravity workflow. Pair with [`ANTIGRAVITY/README.md`](../../../ANTIGRAVITY/README.md) and rule [`06-antigravity-platform-mastery`](../../rules/06-antigravity-platform-mastery.md).

## 1. Workflow Selection Matrix

For a list of suggested extensions, use the [social-post review](../agent-harness-setup-guardrails-and-subagents/references/social-skill-intake.md) first. Check the actual client and loaded skill path. A similarly named Claude plugin can depend on hooks or services unavailable in the target workspace.

| Task Shape | Recommended Antigravity Flow | Why It Wins |
| :--- | :--- | :--- |
| **Vague idea or high-stakes project** | `/plan /grill-me <idea>` -> approve plan Artifact -> execute | Exposes hidden edge cases before spending tokens or hours |
| **Multi-step autonomous goal with clear test** | Approve plan -> `/goal` bound to local check | Continues until cancellation or the agent signals completion. Check independent evidence |
| **One hard bug, mathematical model, or critical audit** | `/boost <target>` | Adversarial multi-perspective critique catches subtle flaws |
| **10–50 independent slices (files, chapters, URLs)** | `/swarm` or [`/run-workflow`](https://antigravity.google/docs/dynamic-workflows.md) with tested limits | Horizontal speed without bloating one conversation window |
| **Multi-day or multi-milestone greenfield build** | Charter doc -> `/teamwork` | Dedicated planner, builder, challenger, and verifier roles |
| **Live web app testing or competitor research** | `/browser <URLs + schema + completion condition>` | Check the [browser profile](https://antigravity.google/docs/browser.md) first. The CLI can share Chrome sign-ins |
| **Interactive visual explainer, calculator, or mockup** | Generative UI HTML Artifact (`<agent-embed>` if `<= 450px`) | Immediate dark/light theme interactive UI without external apps |
| **Recurring daily/weekly briefing or monitor** | [`/automation`](https://antigravity.google/docs/commands/automation.md) with a reviewed test run | Persistent task with scoped permissions |

## 2. Step-by-Step Execution Procedure

1. **Ground Context Cleanly**:
   - Batch all initial file reads and web/workspace searches in parallel on Turn 1.
   - Reference exact files via `@path` rather than pasting large blocks. For PDFs, spreadsheets, audio, and video, inspect targeted page/sheet/time windows first.
2. **Interrogate & Plan Before Mutating**:
   - Surface unstated assumptions explicitly. If a choice materially alters architecture, budget, voice, or scope, ask one crisp multiple-choice question with a `(Recommended)` default.
   - Output large blueprints, comparison tables, and prototypes as **Artifacts** rather than walls of chat prose.
3. **Execute Economically**:
   - Run deterministic local checks via concise CLI invocations (`--quiet`, `--short`, failing tails only).
   - Delegate noisy reconnaissance (reading 20 docs or browsing 8 competitor pages) to `research` or `browser` subagents so only verified summaries enter main memory.
4. **Crystallize & Refresh**:
   - When a new workflow or preference proves valuable, suggest `/learn` to persist it into `.agents/rules/` or `.agents/skills/`.
   - At major milestone boundaries, recommend `/compact` (or a fresh `@`-linked thread) to keep reasoning sharp.

- **Practitioner Trap & Fix (`Case 21`)**: Keeping one 400-turn mega-chat with 300 globally installed skills and spawning `/swarm` on 2-file edits burns weekly quota fast—scope `5–20` skills per workspace, isolate noisy searches in subagents, run `/compact` at milestones, and drill projects `#32`/`#52` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 3. Verification Checklist

- [ ] Right multi-agent tier chosen (no overkill swarm for a 2-file edit; no single-thread overload for a 40-file audit)
- [ ] Large structured deliverables isolated cleanly in Artifacts (and Generative UI widgets avoid `100vh`/`h-screen`)
- [ ] New `/automation` tasks shown under **Paused** until reviewed and turned on. `/schedule` is conversation-scoped
- [ ] Commands and permissions scoped narrowly without wildcards
