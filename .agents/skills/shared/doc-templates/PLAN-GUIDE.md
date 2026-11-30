# Draft and review a plan

## Specialist roster

| Domain | Specialist |
| --- | --- |
| React, TypeScript, Tailwind, Next.js, Vite, Zustand, React Query | `fe-engineer` |
| Accessibility, SEO, Core Web Vitals, WCAG, ARIA, semantic HTML | `ui-engineer` |
| Bun.js, Elysia, Node.js, backend TypeScript APIs | `be-js-engineer` |
| Rust, Axum, Actix, Tokio, cargo | `be-rust-engineer` |
| Unit tests (Vitest, bun test), e2e tests (Playwright), coverage | `quality-engineer` |
| Security audit, OWASP, secrets, dependency scanning | `security-engineer` |
| Running verification commands and reporting output | `runner` |

Each specialist is a skill and a Claude Code subagent of the same name. In a monorepo (Turborepo + Bun workspaces), add the `monorepo` skill to every brief. A stack with no row gets no specialist: brief a general-purpose Child with the repo's conventions from `AGENTS.md`.

## 1. Plan

Write `plan.yaml` with `PLAN.md` from `doc-templates`. Ask at most one round of questions, in the `grilling` format.

**Gather facts with helpers, not by reading everything yourself.** In one turn, launch what the plan needs (roles and tiers from `delegation`):

- a `scout` per question about the code as it is: manifests and layout, the call sites and tests each slice touches, existing patterns to copy;
- the `research` skill per question outside the repo;
- a `runner` for the verify commands, once, so you know the baseline is green before any task changes it.

Open the cited lines for every fact a task's description will rely on. A plan built on a wrong scout answer fails in every task that inherits it.

**Slice vertically.** Each slice is a tracer bullet: a narrow but complete path through every layer it needs (schema, API, UI, tests), demoable or verifiable on its own. Prefactoring comes first. Wide mechanical refactors are the exception: expand, migrate in batches, contract, each its own slice.

**Split slices into tasks.** One task = one specialist's work, at most 3 files or about 500 lines. A slice that spans specialists becomes several tasks with the same `slice`, joined by a contract (the interface the producer hands the consumer).

- Title by deliverable ("Search API returns paged results"), not by code.
- Every task gets acceptance criteria, verification commands, and `context_files`.
- `agent` from the roster, and a `tier` (next paragraph).

**Choose the tier per task.** Use the signal table in `delegation` section 2: a task gets the lowest tier whose signals all hold.

- **Planning buys cheaper execution.** The more exact a task's description (the files, the contract it fulfils, the pattern to copy, the command that proves it), the lower the tier it can run on. Spend tokens here so the many tasks run on `fast` and `standard`.
- **`deep` is a planning smell.** A task needs it only when it still holds an unsettled decision. Settle that decision in the spec or a `codebase-design` rationale, or split the task so only the judgment part stays `deep` and the rest drops to `standard`.
- **Risk sets a floor.** Auth, payments, secrets, migrations, and public contracts: at least `standard`, reviewed on `deep`.
- **Tests and verification** are `standard` (writing tests) and `fast` (running them, via the `runner`).

The tier is set on every Child's spawn; a Child never inherits the expensive model. On failure the tier rises one step (`delegation` section 2), and it never drops.

Verification commands come from the target repo's verify table in `AGENTS.md`.

**Order into waves.** Wave 1: prefactors, shared types, scaffolding, everything with no dependencies. Later waves: tasks whose dependencies are done; maximize parallel work. After the slices: a `quality-engineer` wave for cross-slice and e2e tests, then a `security-engineer` wave. Ids are sequential (`task_001`, ...); no cycles; every dependency exists.

**Pre-mortem (complex plans only).** The 2 or 3 most likely ways the plan fails, with likelihood, impact, mitigation, and the assumptions that would invalidate it.

**Review with the user.** Present the slices as a numbered list with tasks, waves and blockers. Ask whether the granularity is right, each blocking edge is real, and any slice should be merged or split. Iterate until approved, then write `plan.yaml` with status `approved`. Simple and medium plans may proceed straight to execution unless the user asked to review; complex plans always wait.

**Replanning** after `needs_replan`: read the current plan and the error, and change only what the failure invalidated.
