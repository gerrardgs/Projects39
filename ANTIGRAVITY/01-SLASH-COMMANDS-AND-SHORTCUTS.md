# 01. Slash Commands, `@` Mentions, and IDE Shortcuts

Mastering Antigravity's command vocabulary turns unfocused back-and-forth chatting into structured, predictable execution across coding, business, creative production, and personal workflows.

---

## 1. Core Slash Commands (`/`)

Check [Google's command matrix](https://antigravity.google/docs/slash-commands.md) for the active client and plan. Type `/` to see available commands. CLI shell flags and interactive slash commands are separate interfaces. In CLI 1.6.4, `agy --help` lists `--mode`, `--sandbox`, `--effort`, `--print` and `--print-timeout`. Run `agy help plugin` or `agy help mcp` before managing integrations.

### A. Discovery, Interrogation & Planning

| Command | What It Does | Pro Tip / Non-Coding Use Case |
| :--- | :--- | :--- |
| **`/grill-me [topic]`** | Launches an interactive interview where the agent asks high-leverage questions with recommended options to expose blind spots, edge cases, and unstated assumptions before acting. | Use before launching a business offer, signing a vendor contract, planning an event, designing hardware, or writing a PRD. |
| **`/plan [task]`** | Explores context in read-only mode and writes a structured **Implementation Plan** artifact (goal, affected files/deliverables, verification checks, risks) without mutating your workspace. | Chain **`/plan /grill-me <goal>`** to move seamlessly from interactive Q&A straight into a reviewable blueprint. |

### B. Autonomous Execution & Deep Reasoning

| Command | What It Does | Pro Tip / Non-Coding Use Case |
| :--- | :--- | :--- |
| **`/goal [objective]`** | Keeps working until the agent reports completion or you cancel. [Goal mode](https://antigravity.google/docs/commands/goal.md) has no iteration cap. Monitor cost and verify results separately. | Pair with a concrete pass condition: *"Standardize all 24 SOP files to the template and verify zero broken links."* |
| **`/boost [problem]`** | Deploys deep multi-perspective thinking, strategic planning, adversarial critique, and rigorous verification on a single hard problem. | Ideal for gnarly bugs, pricing/unit-economics stress tests, contract risk audits, or logical proof checking. |
| **`/swarm [task]`** | Coordinates workers on a shared board. Sleeping workers consume no tokens while waiting. | Split independent tasks and assign each edited file to one owner. |
| **`/run-workflow [task]`** | Generates an orchestration script in the App or CLI. | Inspect the generated code, permissions and stopping conditions before execution. |
| **`/teamwork [project]`** | On eligible paid plans, spawns an autonomous multi-role agent team (planner, builders, challengers, auditors) for large multi-milestone projects. | Lock down a clear 1-page charter first so the team builds against measurable acceptance gates. |

### C. Web, Automation & Background Operations

| Command | What It Does | Pro Tip / Non-Coding Use Case |
| :--- | :--- | :--- |
| **`/browser [task]`** | Delegates live web navigation, clicking, scrolling, form testing, and visual inspection to the browser subagent. The App can use a built-in browser. The CLI can share your existing Chrome sign-ins. | Use for competitor onboarding teardowns, live pricing matrices, travel/vendor research, or checking localhost responsive layouts. |
| **`/schedule <when> <task>`** | Wakes the agent once or repeatedly in the current conversation. Use [persistent automation](https://antigravity.google/docs/commands/automation.md) for tasks that must survive restarts. | Use for a bounded reminder while checking an active build. |
| **`/automation`** | Creates a persistent local task in the App or an eligible cloud task on Web. | Review **Automations → Paused**, inspect permissions and turn it on when approved. Local runs need the computer awake and connected. |

### D. Memory, Context Hygiene & Customization

| Command | What It Does | Pro Tip / Non-Coding Use Case |
| :--- | :--- | :--- |
| **[`/learn [rule or lesson]`](https://antigravity.google/docs/commands/learn.md)** | Proposes a rule or skill from a correction, preference or solved workflow. Review it before saving. | Try `/learn Draft a project rule for one-sentence replies to standard delivery questions.` Check its scope and examples first. |
| **`/compact`** | Summarizes and compresses long conversation history to free up context window tokens while preserving decisions and state. | Run right after finishing Phase 1 of a project before starting Phase 2 so the model stays sharp. |
| **`/btw [side question]`** | Answers a quick side question without derailing or polluting the main execution trajectory (CLI / supported surfaces). | Use for quick unit conversions, regex checks, or terminology lookups mid-build. |
| **`/plugin`** | Opens the CLI plugin panel. For shell operations consult `agy help plugin`. | Review each package before activating plugins, hooks or bundled servers. |
| **`/theme`** | In the App, scaffolds a desktop theme plugin. In the CLI, manages terminal color schemes. | Create high-contrast light/dark reading themes tailored to long editorial or research sessions. |
| **`/<skill-name>`** | Directly invokes any installed workspace or plugin skill by name. | Type `/` and filter to jump straight into a custom SOP or runbook in `.agents/skills/`. |

### E. CLI (`agy`) Administrative Commands

Inside the `agy` terminal interface:
- **`/help`** — Check in-session help and the command picker in your build.
- **`/mcp`**: Inspects, restarts, disables, or authenticates configured MCP servers.
- **`/usage`** — Check current quota and credits. The shell equivalent is `agy usage`. Availability varies by plan.
- **`/credits`**: Checks personal Google One AI credits (Workspace credits are managed in `gemini.admin.google.com`).
- **`/exit`** or **`/quit`** (or `Ctrl+D Ctrl+D`): Cleanly exits the CLI session.

---

## 2. High-Signal Context Injection (`@` Mentions & Media)

Never make the agent guess which file or document you mean, and avoid pasting 1,000 raw lines when a clean pointer works better:

- **`@file` and `@folder`**: Attach exact workspace files or directories (`@AGENTS.md`, `@docs/pricing-model.csv`, `@02_script/`).
- **`@conversation`**: Reference decisions or Artifacts from an earlier conversation without repeating the entire backstory.
- **`@terminal`**: Attach recent terminal output directly when debugging a failed build or script.
- **`@rule` and `@mcp`**: Explicitly pull an on-demand rule or MCP server/tool into focus for the current turn.
- **Drag-and-Drop / Paste Media**: Drop screenshots, whiteboard photos, PDFs, spreadsheets (`.xlsx`), audio clips (`.wav`/`.mp3`), or short videos (`.mp4`) directly into the chat canvas for multimodal analysis.

---

## 3. Antigravity IDE Three-Modality Speed System

When working inside **Antigravity IDE** (or official extensions for VS Code, JetBrains, Android Studio, Visual Studio, Zed, Xcode, Eclipse), match the AI modality to edit size:

1. **Passive — `Tab` (Autocomplete, Supercomplete, Tab-to-Jump, Tab-to-Import)**:
   - Best for single lines, repetitive structural edits across nearby lines, auto-adding missing imports, and jumping the cursor to the next logical edit site.
   - *Tip*: Press `Cmd+Right` (macOS) or `Ctrl+Right` (Windows/Linux) to accept a suggestion **word-by-word** when only the first half of a line is what you want.
2. **Instructive — `Cmd+I` / `Ctrl+I` (Inline Command)**:
   - Best for surgical, single-block transformations (rewriting a paragraph's tone, converting a JSON sample into strict types, adding docstrings, refactoring one function).
   - *Tip*: Highlight the exact lines first—then inspect the resulting diff for unintended changes.
3. **Collaborative — Sidebar Agent & Planning Mode**:
   - Best for multi-file features, research, terminal verification, browser checks, and MCP workflows.
   - *Tip*: Use **Inline Code Lenses** above functions/classes and **Diagnostic Auto-Fix** on compiler/lint squiggles to launch pre-scoped agent fixes in one click.

---

## 4. Five Power Command Chains

1. **Project kickoff**:
   `/plan /grill-me <your rough idea and constraints>` -> answer 3–5 questions -> review Artifact plan -> click **Proceed** (or run `/goal` on the approved plan).
2. **The Competitor-to-Prototype Pipeline**:
   `/browser Visit <3 competitor URLs> and compile a feature, pricing, and UX friction matrix Artifact` -> `/plan Draft an improved interactive HTML prototype addressing the top 3 gaps`.
3. **Refactoring with regression checks**:
   `/plan Refactor @src/billing to isolate pure tax math from I/O with characterization tests first` -> execute -> `/boost Audit the diff for rounding, currency, and timezone edge cases`.
4. **The SOP Crystallizer**:
   Perform a messy multi-step task once with the agent -> verify the final output -> `/learn Package the exact verified steps we just used into a reusable workspace skill in .agents/skills/`.
5. **The Long-Session Refresh**:
   Finish Milestone 1 -> save state to an Artifact or `docs/HANDOFF.md` -> `/compact` -> start Milestone 2 with crisp context headroom.
