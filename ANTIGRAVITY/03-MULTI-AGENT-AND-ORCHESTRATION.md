# 03. Multi-Agent Orchestration & Dynamic Workflows

Use one agent for tightly coupled work. For independent tasks, compare coordination effort with the benefit of parallel review. File counts and relative costs below are planning heuristics. Verify available tools and measure usage in your client.

---

## 1. The Multi-Agent Decision Ladder

| Mode | Token Cost | Coordination Style | Use It When | Skip It When |
| :--- | :--- | :--- | :--- | :--- |
| **Single Main Agent** | Lowest | Direct sequential + parallel tool batching | 1–5 files, tightly coupled edits, quick Q&A, single memo/plan | Reading 40+ files or running 15 independent audits |
| **Specialized Subagent** (`invoke_subagent`) | Low–Medium | Parent delegates isolated brief; subagent reports summary back | Background codebase/doc survey (`research`), live web UI tasks (`/browser`), generating visuals (`image-generator`), Firestore rules (`firestore-rules-author`), a11y audit | The parent needs every raw line of the file in its own memory anyway |
| **`/boost`** | Medium–High | Deep multi-perspective reasoning + adversarial critique on *one* target | Gnarly race conditions, subtle math/financial models, security/contract review, high-stakes architecture choice | Routine CRUD, simple copy edits, or broad mechanical file renames |
| **`/swarm`** | Active work varies. Sleeping members wait without using tokens. | Shared message board with named workers + verifier (`inherit`, `share`, or `branch` workspaces) | Horizontal work across many slices: migrating 25 modules, auditing 12 chapters, reviewing 15 competitor funnels | Tasks with tight line-by-line coupling in a single file |
| **`/teamwork`** | High (eligible paid plans) | Autonomous multi-role team across milestones (design, build, challenge, verify) | Multi-hour or multi-day projects, greenfield MVPs, full repo migrations, comprehensive research compendiums | Small 15-minute tasks |
| **Python `/run-workflow`** | Depends on the generated script | Code-driven `agent()`, `parallel()`, `pipeline()`, `phase()` with strict JSON output schemas | Deterministic pipelines: Stage 1 discovers items -> Stage 2 fans out `flash` workers in parallel -> Stage 3 aggregates & verifies | Single ad-hoc delegation where a subagent call suffices |

---

## 2. Briefing a subagent

For a broad review, assign each investigator a specific question and make the evidence inspectable.
- Request a short evidence summary and inspect the underlying sources. Context and cost vary by host, model and task.
- **Include three items in the brief**:
  1. **Exact Scope**: Which files, URLs, or questions it owns.
  2. **Verbatim Identifiers**: Exact IDs, URLs, filenames, constraints, and non-goals (subagents start fresh and do *not* see your prior chat unless forked).
  3. **Completion Schema**: Exactly what evidence and format to return, and when to stop and report `BLOCKED` instead of guessing.
- **Never Poll Subagents in a Loop**: Antigravity uses reactive wakeup—once a subagent or background task starts, stop calling polling tools (`sleep`, repeated status loops) and let the system wake the conversation automatically on completion.

---

## 3. Code-driven orchestration with `/run-workflow`

When your orchestration logic is best expressed as code (loops, fan-out -> filter -> aggregate, staged pipelines, strict token budgets), Google documents [`/run-workflow`](https://antigravity.google/docs/dynamic-workflows.md) for the App and CLI. Review the generated script before running it. Workflow helpers and top-level `await` require the host runtime.

### Example of a bounded review

This workflow example limits the work list to two fixed files and requests read-only reviewers. Run it only in a compatible Antigravity workflow host after checking the account's permissions and cost limits. The item count does not cap tokens or wall time.

```python
phase("Review selected documentation")
targets = ["docs/README.md", "docs/ARCHITECTURE.md"]
reviews = await parallel(
    targets,
    lambda path: agent(
        f"Review {path} without editing. Return a defect and its line number, "
        "CLEAN if checked with no defect, or BLOCKED if inaccessible.",
        schema={"type": "string"},
        type_name="research",
        role=f"Review {path}",
    ),
)
for path, result in zip(targets, reviews):
    log(f"{path} — {result}")
```

1. Check `flash`, `flash_lite` or `pro` availability before selecting a tier. The default is `inherit`.
2. The public guide documents `agent`, `parallel`, `pipeline` and `phase`. The original `with_budget`, `BudgetExceeded` and `tokens_used` signatures remain unverified. Use a tested host limit and confirm cancellation before relying on unattended spending controls.
3. For concurrent edits, `branch` creates an isolated Git worktree and `share` creates another working copy with shared repository storage. Retain changes explicitly before cleanup. Process shared files sequentially.
4. Check the expected path list against returned reviews. A failed parallel task may cancel its siblings. Report missing reviews as incomplete.

---

## 4. Parallel Human + Multi-Agent Work via Git Worktrees

When running `/goal`, `/swarm`, or `/teamwork` on a software or documentation repo while you continue working in parallel:
- Give each autonomous track its own **Git worktree** (`git worktree add ../project-track-a -b feat/track-a`) with isolated dev-server ports and test databases, and never copy raw untracked production `.env` secrets blindly without scoping.
- Merge finished, verified branches back into one integration branch and run one unified final audit before release.
