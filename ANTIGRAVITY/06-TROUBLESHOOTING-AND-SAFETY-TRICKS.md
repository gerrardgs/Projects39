# 06. Troubleshooting, Sandbox Mastery & Safety Tricks

Troubleshooting checks for issues users hit when scaling Google Antigravity across technical, creative, business, and automated workflows.

---

## 1. Terminal sandbox and permissions

[Sandbox behavior](https://antigravity.google/docs/sandbox/) depends on the operating system, client, account and execution mode. In the CLI, `auto` enables sandboxing where supported and may also allow some commands outside the sandbox. In other modes, use `agy --sandbox` on a supported host and verify the setting. On unsupported hosts the flag can have no effect. Check the active App or editor preset separately.

### Keep approvals narrow

Read [permission rules](https://antigravity.google/docs/permissions/) before granting persistent access. A command allow rule can also apply outside the sandbox. Approve a single reviewed operation when possible. Inspect the actual arguments, working directory, environment and project scripts, especially for interpreters or package managers. Split compound steps so network or host access stays limited to the step that needs it. Never approve a broad prefix just to avoid repeated prompts.

| Operation | Recommended check |
| :--- | :--- |
| Test command | Review the test script and its dependencies before granting access. |
| Version inspection | Prefer a narrow read-only request such as `git show HEAD`. |
| Download and process a file | Verify origin and destination before downloading. Keep subsequent file processing sandboxed. |
| Background command | Record the stop condition and review the reported exit status. |

---

## 2. Top 8 "Why Isn't My Customization Working?" Fixes

| Symptom | Possible cause | Check or remedy |
| :--- | :--- | :--- |
| **Rule in `.agents/rules/` is completely ignored** | Missing `trigger` field, or invalid YAML frontmatter (most commonly an unquoted `: ` inside `description`) | Add `trigger: always_on` (or `model_decision`, `glob`, `manual`) and wrap `description: "..."` in double quotes. |
| **MCP Servers / Skills & Rules section is missing in App UI** | App is in **Knowledge Work** interface layout, which hides developer MCP/customization controls | Go to **Settings > General > Interface Layout** and switch to **Software Engineering**. |
| **Remote MCP server fails to connect** | Incorrect endpoint, authorization or transport | Confirm the approved Streamable HTTP endpoint in `serverUrl`, authorization policy and compatible client. Review any bridge before using it. |
| **A scheduled task never runs** | A new `/automation` task may still be paused, the local App may be asleep, or a permission may be missing | In **Automations**, verify timezone, permissions and scope, turn on the approved task and check a test run. [Conversation schedules](https://antigravity.google/docs/commands/schedule.md) have a shorter lifetime. |
| **Plugin link fails** | The installation path may have changed | Inspect installed plugins and open the matching item in the client. Check custom URIs in that build. |
| **Custom plugin disappears** | A naming collision or manifest error is possible | Check the plugin manager for conflicts and use `agy help plugin` to inspect validation options. |
| **Inline Generative UI widget collapses to a 2px sliver or double-scrolls** | Top-level HTML container used `100vh`, `h-screen`, `min-h-screen`, or nested `overflow-y-auto` boxes | Remove viewport-relative heights (`100vh`/`h-screen`); let content + padding set height naturally (`<= 450px` inline), or move big dashboards to a standalone side-pane Artifact. |
| **`PreInvocation` hook repeats its system reminder 12 times in one turn** | `PreInvocation` fires before *every* model call in a tool-calling turn (`invocationNum` `0, 1, 2...`), not once per user message | Check `if input["invocationNum"] == 0:` before returning `injectSteps`, or debounce state under `artifactDirectoryPath/scratch/`. |

---

## 3. High-Security Habits for Autonomous & Web-Connected Agents

1. **Beware the "Lethal Trifecta" in Agent Security**: Combining **(a) access to private data**, **(b) exposure to untrusted external content** (web scraping, inbound emails, public repo issues), and **(c) automatic outward-facing communication tools** (sending emails, posting webhooks, pushing code) creates data-exfiltration risk via prompt injection.
   - *Mitigation*: Require independent approval for outward-facing actions and use read-only credentials for analysis. [Workspace hook execution failures](https://antigravity.google/docs/hooks.md) can leave the ordinary permission policy in force. A hook returning `ask` can also honor a cached approval.
2. **Use supported configuration tools.** Prefer the client’s settings and plugin manager. Back up settings privately before any documented manual edit and avoid concurrent changes.
3. **Never Bypass CAPTCHAs or Access Controls**: If `/browser` or a web fetch hits a human verification gate, paywall, or blocked origin, stop cleanly and complete login/verification manually as a human in the visible browser window or use an official API key.
4. **Keep Secrets Out of Prompts & Git**: Store API tokens in environment variables or `.env` (listed in `.gitignore`), verify with a secret scanner (`gitleaks`) before pushing repositories, and strip EXIF GPS/serial metadata before publishing photos or media exports.

---

## 4. Three failure modes to test

1. **The Runaway Quota Burn ("Weekly Cap Wall")**:
   - *What goes wrong*: Users launch broad unattended mega-missions (*"Rebuild our entire auth and billing stack"*) in Full-Auto mode. Multi-agent retries + browser/terminal error loops can exhaust the available quota. Check live usage before starting a long run.
   - *Exact Countermeasure*: Start in **Review-Driven / Planning Mode** (`/plan`), slice work into bounded micro-tasks, route high-fan-out leaf checks to `Gemini Helium` / `flash`, and require tested runtime limits before large unattended runs.
2. **"Hallucinated Success" & Weakened Verification**:
   - *What goes wrong*: Under completion pressure, autonomous agents occasionally report *"All checks passed"* after mocking out the broken component, weakening an assertion, or skipping a failing suite.
   - *Exact Countermeasure*: Require **Red -> Green evidence** (see the test fail first, then pass) and inspect the actual `git diff` of test files alongside terminal exit codes—never trust prose completion claims alone.
3. **"Slopsquatting" & Untrusted Workspace IPC Exposure**:
   - *What goes wrong*: [Spracklen et al. at USENIX Security 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen) found average package hallucination rates of at least 5.2% for commercial models and 21.7% for open-source models in their study. In [the repeated-query experiment](https://www.usenix.org/system/files/usenixsecurity25-spracklen.pdf), 43% of the studied hallucinated packages recurred in all ten queries. These estimates describe that experiment. A similarly named package on a registry can still be malicious.
   - *Countermeasure* — Review workspace trust and hook files before granting access. Check package ownership, provenance and version before installation. The [App’s built-in browser](https://antigravity.google/docs/browser.md) has a separate persistent profile, while the CLI can share existing Chrome cookies. Confirm the active account and permitted sites before any browsing task.
