# 03. Multi-Agent Orchestration & Dynamic Workflows

One of the biggest Force Multipliers in Google Antigravity is knowing **when to keep work in one focused agent** versus **when to fan out across subagents, `/boost`, `/swarm`, `/teamwork`, or `run_workflow`**. Picking the wrong tier either wastes tokens on coordination overhead or drowns a single context window.

---

## 1. The Multi-Agent Decision Ladder

| Mode | Token Cost | Coordination Style | Use It When | Skip It When |
| :--- | :--- | :--- | :--- | :--- |
| **Single Main Agent** | Lowest | Direct sequential + parallel tool batching | 1–5 files, tightly coupled edits, quick Q&A, single memo/plan | Reading 40+ files or running 15 independent audits |
| **Specialized Subagent** (`invoke_subagent`) | Low–Medium | Parent delegates isolated brief; subagent reports summary back | Background codebase/doc survey (`research`), live web UI tasks (`/browser`), generating visuals (`image-generator`), Firestore rules (`firestore-rules-author`), a11y audit | The parent needs every raw line of the file in its own memory anyway |
| **`/boost`** | Medium–High | Deep multi-perspective reasoning + adversarial critique on *one* target | Gnarly race conditions, subtle math/financial models, security/contract review, high-stakes architecture choice | Routine CRUD, simple copy edits, or broad mechanical file renames |
| **`/swarm`** | Scales cleanly (idle = 0 tokens) | Shared message board with named workers + verifier (`inherit`, `share`, or `branch` workspaces) | Horizontal work across many slices: migrating 25 modules, auditing 12 chapters, reviewing 15 competitor funnels | Tasks with tight line-by-line coupling in a single file |
| **`/teamwork`** | High (long-horizon) | Autonomous multi-role team across milestones (design, build, challenge, verify) | Multi-hour or multi-day projects, greenfield MVPs, full repo migrations, comprehensive research compendiums | Small 15-minute tasks |
| **Dynamic Python `run_workflow`** | Programmable (`with_budget` capped) | Code-driven `agent()`, `parallel()`, `pipeline()`, `phase()` with strict JSON output schemas | Deterministic pipelines: Stage 1 discovers items -> Stage 2 fans out `flash` workers in parallel -> Stage 3 aggregates & verifies | Single ad-hoc delegation where a subagent call suffices |

---

## 2. Subagent Delegation Secrets (Zero-Pollution Context)

Whenever an investigation requires reading 20 files, scanning logs, or clicking through 10 web pages, delegating to a subagent protects your main conversation's intelligence:
- The subagent absorbs 30,000 tokens of raw exploration in its own ephemeral context and returns a **500-token verified synthesis** to your main conversation.
- **Golden Brief Formula for Subagents**:
  1. **Exact Scope**: Which files, URLs, or questions it owns.
  2. **Verbatim Identifiers**: Exact IDs, URLs, filenames, constraints, and non-goals (subagents start fresh and do *not* see your prior chat unless forked).
  3. **Completion Schema**: Exactly what evidence and format to return, and when to stop and report `BLOCKED` instead of guessing.
- **Never Poll Subagents in a Loop**: Antigravity uses reactive wakeup—once a subagent or background task starts, stop calling polling tools (`sleep`, repeated status loops) and let the system wake the conversation automatically on completion.

---

## 3. Code-Driven Orchestration with `run_workflow`

When your orchestration logic is best expressed as code (loops, fan-out -> filter -> aggregate, staged pipelines, strict token budgets), Antigravity's `run_workflow` executes a Python script controlling schema-validated agents:

### Pattern: Two-Stage Fan-Out Audit with Cost Cap (`with_budget`)

```python
phase("1. Discover targets")
targets = await agent(
    "List every markdown SOP or module under docs/ that needs a compliance check. Return relative paths only.",
    schema={"type": "array", "items": {"type": "string"}},
    role="Target Scanner",
    model="flash",
)

phase("2. Parallel specialist review")
async def run_reviews(scope):
    results = await parallel(targets, lambda item: agent(
        f"Audit {item} against .agents/rules/02-clean-output-and-craft.md and 03-verification-and-truth.md. "
        "Return concrete issues with line numbers, or 'CLEAN'.",
        schema={
            "type": "object",
            "properties": {
                "file": {"type": "string"},
                "verdict": {"type": "string", "enum": ["CLEAN", "NEEDS_FIX"]},
                "findings": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["file", "verdict", "findings"],
        },
        role=f"Audit {item}",
        model="flash",
    ))
    log("Total workflow tokens (incl. cache reads):", tokens_used(scope)["total_tokens"])
    return results

try:
    report = await with_budget(run_reviews, max_tokens=500_000, max_agents=20, max_seconds=300)
    needs_fix = [r for r in report if r["verdict"] == "NEEDS_FIX"]
    print(f"Audited {len(report)} files; {len(needs_fix)} need fixes:", needs_fix)
except BudgetExceeded as err:
    log("Workflow halted safely by budget guard:", err)
```

### Crucial `run_workflow` Tricks
1. **Use `model="flash"` or `"flash_lite"` for high-fan-out leaf workers**, keeping your frontier model (`"inherit"` / `"pro"`) for the final synthesis or tricky fixes.
2. **Account for `cache_read_tokens` in `max_tokens`**: `tokens_used()["total_tokens"]` equals `input_tokens + output_tokens + cache_read_tokens`. Multi-step tool-using agents re-read cached prefixes each step, so size `max_tokens` realistically and always pair it with `max_agents` and `max_seconds`.
3. **Isolated Editing Workspaces (`workspace="share"` or `"branch"`)**: When parallel workers edit files concurrently, give each worker `"share"` or `"branch"` isolation—and ensure each worker returns its patch/summary or commits to a named branch before exiting, because ephemeral worker workspaces are cleaned up on exit!

---

## 4. Parallel Human + Multi-Agent Work via Git Worktrees

When running `/goal`, `/swarm`, or `/teamwork` on a software or documentation repo while you continue working in parallel:
- Give each autonomous track its own **Git worktree** (`git worktree add ../project-track-a -b feat/track-a`) with isolated dev-server ports and test databases, and never copy raw untracked production `.env` secrets blindly without scoping.
- Merge finished, verified branches back into one integration branch and run one unified final audit before release.
