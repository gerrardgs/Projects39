---
name: software-development-lifecycle
description: "Guides clean, production-grade software engineering across backend, frontend, mobile, CLI, data/AI, security, testing, debugging, and deployment. Use when writing new code, refactoring legacy systems, debugging failures, auditing security, or shipping software."
---

# Software Development Lifecycle (Clean Code & Clean Execution)

Distills the verified engineering discipline of **Projects 23 & 24**, [`rmyndharis/antigravity-skills`](https://github.com/rmyndharis/antigravity-skills), and the complete **[`roadmap.sh`](https://roadmap.sh/) Best-Practices & Production Casebook** ([`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)) into one end-to-end workflow. Pair with rule [`10-engineering-software-and-hardware`](../../rules/10-engineering-software-and-hardware.md) and `ISO/IEC 25010:2023`, `SWEBOK V4.0`, `OWASP`, and `NIST AI RMF` standards in [`references/quality-security-and-architecture-standards.md`](references/quality-security-and-architecture-standards.md).

## 1. Ground Before Touching Code

1. Inspect manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `pubspec.yaml`, lockfiles), CI configs, and 2–3 neighboring modules to match exact runtime versions, naming, error patterns, and test runners.
2. **Native & Standard-Library First**: Use built-in platform capabilities (`fetch`, `node:test`, `node:crypto`, `pathlib`, `sqlite3`, native CSS `@layer`/container queries) before introducing external dependencies.
3. When a third-party package is genuinely required, verify its exact registry name, maintenance status, license compatibility, and vulnerability record (`npm audit`, `pip-audit`, `govulncheck`, `cargo audit`).

## 2. Architecture & Implementation Standards

- **Pure Core, Thin Imperative Shell**: Keep validation, state transitions, and calculations in pure functions (`input -> output`); isolate network, disk, database, clock, and randomness at explicit boundaries.
- **Complexity Ceilings**: Functions do one thing at one level of abstraction (cyclomatic complexity `<= 10`, nesting depth `<= 3`). Use guard clauses and explicit return/error types—never silence type checkers (`any`, `@ts-ignore`, `# type: ignore`) without user approval and inline justification.
- **Surgical Changes to Existing Code**: Touch only lines traceable to the task. Never delete or rewrite existing modules silently—propose removals with dependency impact and rollback steps first.
- **API, Performance & Data Safety (`roadmap.sh/best-practices` + Practitioner Standard)**:
  - *Frontend*: Keep critical initial payload `< 500 KB` compressed (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`), `WOFF2`/`AVIF`/`WebP` with explicit dimensions, and `0` `axe-core` WCAG 2.2 AA violations.
  - *Backend & DB*: Enforce connection pooling (`PgBouncer`), indexed keyset pagination over deep `OFFSET`, atomic `UPDATE ... WHERE` / `FOR UPDATE` concurrency, **Transactional Outbox + Idempotency Keys** (zero dual-writes!), `singleflight` + jittered caching, and ensure the primary DB survives a 100% cache cold-start.
  - *Security*: Validate inputs with strict schemas; enforce tenant/owner object-level authz (`BOLA` / `OWASP A01:2025`), non-enumerable `UUIDv7`/`ULID` public IDs, `OAuth 2.1 + PKCE`, parameterized SQL, bounded jittered retries, and `RFC 9457` errors.
  - *Anti-Vibe-Coding Gate*: Keep PRs `<= 400` lines; never ship AI-generated code without line-by-line human comprehension and a deterministic test proving it fails when reverted.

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
