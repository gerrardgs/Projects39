# Single-tool review

Copy this form into a review record outside skill, plugin and hook discovery paths. Use one record per revision and target app. Begin **Unverified**. Record pass, fail or unknown with dated evidence in each row. An empty cell means unknown.

| Check | Evidence to record | Finding | Result |
| --- | --- | --- | --- |
| Exact source | Post, slide, original label, resolved URL, component path and immutable release or commit | | |
| Publisher | Owner, independent first-party pointer, transfers, package identity and signer where available | | |
| License | License at the chosen revision, intended use, notices and separate asset or runtime terms | | |
| App | Target app, version, OS, discovery path, dependencies and actual loaded component | | |
| Permissions | Required and observed reads, writes, hooks, children, destinations, credentials, retention and cost | | |
| Maintenance | Dated release or commit, archive state, open issues, security response and update plan | | |
| Overlap | Nearest local skill, identical input, baseline outcome and remaining gap | | |
| Sandbox | Isolation boundary, fixture, expected and observed behavior, denial test, repeat run and cleanup | | |

## Decision

- Record the reviewer, date, evidence location and unresolved questions. Redact logs.
- Keep **Unverified** if any check fails or lacks evidence. A complete pass applies only to the recorded scope. Reopen review for a changed publisher, revision, app or permission set.
- State the local procedure to keep, the specific benefit of any proposed change and how to undo it. Record installation authorization separately. This form gives no permission to install or activate anything.
