---
name: software-development-lifecycle
description: "Guides clean, production-grade software engineering across backend, frontend, mobile, CLI, data/AI, security, testing, debugging, and deployment. Use when learning clean code fundamentals, writing new code, refactoring legacy systems, debugging failures, auditing security, or shipping software."
---

# Software Development Lifecycle (Clean Code & Clean Execution)

Distills the verified engineering discipline of **Projects 23 & 24**, [`rmyndharis/antigravity-skills`](https://github.com/rmyndharis/antigravity-skills), and the complete **[`roadmap.sh`](https://roadmap.sh/) Best-Practices & Production Casebook** ([`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)) into one end-to-end workflow. Pair with rule [`10-engineering-software-and-hardware`](../../rules/10-engineering-software-and-hardware.md) and `ISO/IEC 25010:2023`, `SWEBOK V4.0`, `OWASP`, and `NIST AI RMF` standards in [`references/quality-security-and-architecture-standards.md`](references/quality-security-and-architecture-standards.md).

Start with the [clean code exercise](references/clean-code-fundamentals.md). It shows how to name a business rule, simplify control flow and prove that a refactor preserves the tested behavior.

For a language migration, compare one function against the original before changing callers. The [Rust migration example](../automation-and-personal-systems/references/automation-and-migration-lab.md#compare-one-function-before-migrating-to-rust) includes a local, type-sensitive output check. Document unsupported inputs, side effects, performance evidence and how to undo the change.

## 1. Ground Before Touching Code

For a feature request, take the smallest slice a reviewer can exercise end to end. Compare reuse, configuration and new code against the same example. Record one expected outcome and one failure case. For browser or simulator work, start with a disposable profile, local data and a clear stop before any real submission.

1. Inspect manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `pubspec.yaml`, lockfiles), CI configs, and 2–3 neighboring modules to match exact runtime versions, naming, error patterns, and test runners.
2. **Native & Standard-Library First**: Use built-in platform capabilities (`fetch`, `node:test`, `node:crypto`, `pathlib`, `sqlite3`, native CSS `@layer`/container queries) before introducing external dependencies.
3. When a third-party package is genuinely required, verify its exact registry name, maintenance status, license compatibility, and vulnerability record (`npm audit`, `pip-audit`, `govulncheck`, `cargo audit`).

## 2. Architecture & Implementation Standards

- **Pure Core, Thin Imperative Shell**: Keep validation, state transitions, and calculations in pure functions (`input -> output`); isolate network, disk, database, clock, and randomness at explicit boundaries.
- **Complexity Ceilings**: Functions do one thing at one level of abstraction (cyclomatic complexity `<= 10`, nesting depth `<= 3`). Use guard clauses and explicit return/error types—never silence type checkers (`any`, `@ts-ignore`, `# type: ignore`) without user approval and inline justification.
- **Surgical Changes to Existing Code**: Touch only lines traceable to the task. Never delete or rewrite existing modules silently—propose removals with dependency impact and rollback steps first.
- **API, Performance & Data Safety (`roadmap.sh/best-practices` + Practitioner Standard)**:
  - **Frontend.** Set a project budget for the initial payload, for example `500 KB` compressed. Check page performance with field data, size images explicitly and optimize fonts. Combine automated accessibility checks with keyboard, visual and assistive technology testing.
  - **Backend and database.** [Size all pools together](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md) and test cold-cache behavior. For deep sequential pagination, consider an indexed cursor with a unique tiebreaker. Protect concurrent changes with atomic updates or appropriate locks. When a database change must trigger a message, consider a transactional outbox and idempotent consumers. Coalesce duplicate cache fills and stagger expiry.
  - **Security.** Validate inputs, parameterize queries and enforce tenant and object permissions on each request. A [UUID](https://www.rfc-editor.org/rfc/rfc9562.html) identifies a resource and grants no access by itself. For OAuth authorization code flows, follow [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) on PKCE. Use bounded retries where safe and return appropriate RFC 9457 errors without exposing secrets.
  - **Review.** Keep one logical change per pull request and follow the project’s 400-line limit. The reviewer must be able to explain each change, including generated code. For a fix, show a regression test that fails on the old behavior. For a refactor, run the same contract tests before and after.

## 3. Systematic Debugging (Never Guess-and-Patch)

1. **Reproduce deterministically**: Create a fast, red-capable failing test or reproduction command before changing production logic.
2. **Rank 3–5 falsifiable hypotheses**: Use `git bisect`, structured logs, or minimal isolation harnesses to eliminate causes one variable at a time.
3. **Reset after two failed fixes**: If two attempts fail, revert unproven patches, identify which foundational assumption was false, and re-plan.

## 4. Testing, Security & Release Gates

- **Tests**: Cover happy paths, boundary conditions, concurrency/retry behavior, and error paths. Avoid brittle mocks of internal implementation details.
- **Security Baseline (OWASP Top 10 / ASVS)**: Zero hardcoded secrets (`gitleaks` clean), strict authz checks on every object/action, CSRF/XSS/CSP defenses on web UIs, least-privilege CI tokens pinned to commit SHAs.
- **Ship & Rollback**: Ensure zero-downtime migrations (expand -> migrate -> contract), health checks, observability metrics, and a tested 1-command rollback path.

## 5. Verification Checklist

- [ ] Project formatter, linter, type-checker, and test suite executed and passing
- [ ] New or changed behavior covered by deterministic regression tests
- [ ] Zero leftover debug logs, `TODO` stubs, hardcoded credentials, or unapproved deletions
