---
name: agent-harness-setup-guardrails-and-subagents
description: "Architects deterministic environment setup, AI agent harnesses (Model Proposes, Harness Executes), 5-layer safety guardrails, lifecycle hooks, context-isolated subagent topologies, and harness replay evals across Google Antigravity and custom Python/TypeScript agent stacks. Use for project setup, agent guardrails, agent harnesses, parent-subagent orchestration or reviewing third-party skills and plugins."
---

# Environment Setup, Agent Harness Engineering, Guardrails, and Subagents

Implements the foundational law of production agentic systems: **Intelligence is probabilistic; the Harness and Guardrails must be deterministic.** Applies across Google Antigravity (`AGENTS.md`, `hooks.json`, `invoke_subagent`, `run_workflow`) and custom SDK stacks (`google-antigravity`, `google-genai`, MCP servers, Python/TypeScript orchestrators). Pair with rules [`04-security-privacy-and-safety`](../../rules/04-security-privacy-and-safety.md), [`05-clean-execution-and-antigravity`](../../rules/05-clean-execution-and-antigravity.md), and [`06-antigravity-platform-mastery`](../../rules/06-antigravity-platform-mastery.md).

### Reviewing a suggested skill or plugin

Start with the desired outcome and the [existing skills](../../SKILLS.md). For recommendations from social posts, use the [intake procedure](references/social-skill-intake.md) and [card register](assets/social-skill-leads.csv). Try the local check first. If a capability is missing, copy the [single-tool review form](assets/skill-review.md) outside discovery paths. Keep the candidate unverified until all eight checks pass for the same revision and client.

## 1. Zero-Friction Deterministic Workspace Setup

Every project (IT codebase, data lab, creative studio, or operations vault) must bootstrap reproducibly in `< 5 minutes`:
1. **Idempotent Bootstrap Check**: Verify runtime versions, lockfiles (`package-lock.json`, `uv.lock`, `Cargo.lock`), required CLIs (`--version`), and directory scaffolding non-destructively—re-running setup must never wipe user data.
2. **Credential & Config Separation**: Commit `.env.example` documenting variable names, expected formats, and least-privilege scopes; load real secrets strictly via ignored environment variables or OS/cloud secret stores—never hardcoded defaults.
3. **Smoke-Test Readiness Gate**: Finish setup with one fast `< 10s` health verification (sandbox write/clean check, schema validation, unit smoke test, and MCP/tool connectivity check) before starting feature work.

## 2. Agent Harness Architecture (*Model Proposes, Harness Executes*)

Never allow raw LLM text outputs to mutate databases, shells, or external APIs directly:
- **CPU vs Operating System Split**:
  - **Model (Reasoning CPU)**: Reads bounded context and emits typed tool-call intents or structured JSON plans.
  - **Harness (Execution OS)**: Validates arguments against strict JSON Schemas, enforces permission tiers and token/wall-clock budgets (a host-enforced limit where available), runs commands inside an isolated sandbox, captures structured `stdout/stderr` tails, checkpoints state, and logs traces (`OpenTelemetry GenAI` spans).
- **Bounded Recovery & Circuit Breakers**: Cap consecutive identical tool failures at `<= 2–3` retries (feeding exact compiler/validator errors back for reflection), enforce hard per-task `max_tokens`, `max_agents`, and `max_seconds` ceilings, and fail closed (`BLOCKED`) when required credentials or approvals are missing.
- **Harness-Level Replay Evals**: Test the *harness itself* against seeded faults—malformed tool JSON, hanging network timeouts, indirect prompt injections inside fixture files, and runaway loops—verifying graceful halt and zero unauthorized side effects.

## 3. Five safeguards and their limits

Use these safeguards together and test the failure modes. [OWASP](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) describes residual prompt-injection risk even when instructions and data are separated. In [Antigravity](https://antigravity.google/docs/hooks.md), user and workspace hook crashes, timeouts and malformed outputs can fail open. Keep mandatory permission checks outside these hooks. Test whether the requested action actually stopped.

| Layer | Mechanism | Risk to test |
| :--- | :--- | :--- |
| **L1. Input & Data Quarantine** | Wrap external web/PDF/social/DB payloads in `<untrusted_data>` delimiters; strip hidden HTML/CSS/zero-width injection payloads | Indirect prompt injection hijacking tool calls (*Lethal Trifecta*) |
| **L2. Tool Risk-Tier IAM** | **Tier 0 (`Read-Only`)**: allow only authorized paths, identities and data; **Tier 1 (`Reversible Workspace Write`)**: sandbox auto-run + git diff; **Tier 2 (`Irreversible / External`)**: mandatory Human-in-the-Loop (`HITL`) approval | Unapproved deletions, production deploys, money spend, external emails/posts |
| **L3. Lifecycle Hooks** | Programmatic `PreToolUse` / `PostToolUse` middleware (`.agents/hooks.json`, schema validators, linters) | Dangerous shell patterns, broken YAML/JSON commits, unformatted edits |
| **L4. Output & Truth Filter** | Deterministic regex/AST secret & PII redaction + schema/math/citation verifier before final delivery | Leaked API keys/PII, broken links, arithmetic drift, fabricated DOIs |
| **L5. Sandbox & Egress Isolation** | Verify actual sandbox availability, network allowlists and writable mounts for the active client; elevate only the single command needing network | Silent data exfiltration, host filesystem corruption, unauthorized lateral movement |

## 4. Parent Agent & Subagent Topology Patterns

Start with a single pass. If the task benefits from separate responsibilities, define the inputs, permitted actions and expected evidence for each role. Try the [planner, builder and reviewer exercise](../automation-and-personal-systems/references/automation-and-migration-lab.md#specialist-roles-without-installing-a-framework) before adding complexity. One assistant can switch viewpoints. Delegating to other agents requires support and authorization in the active task.

1. **Choose the Simplest Sufficient Topology**:
   - **Single Agent**: `1–5` tightly coupled files or one memo/model (zero handoff overhead).
   - **Orchestrator -> Specialist Subagent (`invoke_subagent`)**: Noisy read-only codebase/literature reconnaissance (`research`), live DOM web interaction (`/browser`), media generation (`image-generator`), or isolated security rules (`firestore-rules-author`).
   - **Parallel Fan-Out -> Aggregator (`run_workflow` / `/swarm`)**: `10–50+` independent modules, chapters, or audits processed by `flash`-tier workers returning strict JSON schemas to one frontier synthesizer.
   - **Builder <-> Adversarial Verifier (`/boost` / Evaluator-Optimizer)**: Separate authoring from auditing on security-critical code, contracts, financial models, or final mastering.
2. **Five-Part Subagent Brief Contract**: Because fresh subagents do *not* inherit unspoken chat assumptions, pass: (a) **Exact Owned Scope**, (b) **Verbatim Identifiers/URLs/Paths** (never summarize IDs; omit secrets!), (c) **Explicit Non-Goals & Access Boundaries**, (d) **Structured Return Schema** (a concise synthesis with traceable evidence and unresolved gaps), and (e) **Fail-Closed `BLOCKED` Rule** (report unreachable gates honestly; never guess).
3. **Reactive Wakeup**: Never poll subagents or background tasks with `sleep` loops; yield cleanly and resume on system wakeup.

- **Practitioner Trap & Fix (`Cases 06, 12 & 21`)**: A large set of verbose REST tools can consume context and increase join errors—expose a guarded read-only `SQL/DuckDB` view instead, apply verified resource limits and check package provenance, and practice projects `#49`/`#52` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 5. Verification Checklist

- [ ] Setup is idempotent, secret-clean (`.env.example`), and ends with a passing smoke check
- [ ] Harness enforces JSON schema validation, retry/token/time budgets, and trace logging
- [ ] All 5 guardrail layers (`Quarantine -> Risk-Tier IAM -> Hooks -> Output Filter -> Sandbox`) verified active
- [ ] Subagent briefs include verbatim IDs, output schemas, and fail-closed `BLOCKED` rules without polling loops
