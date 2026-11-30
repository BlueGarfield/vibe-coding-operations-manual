# Code review

> Reusable operational prompt; not a tested implementation or a replacement for a human reviewer.

## Inputs
- Change description, base and head revisions or diff, requirements, and constraints: `[fill in]`
- Relevant tests, architecture, coding conventions, and authorized tooling: `[fill in]`
- Critical paths and risk areas: `[fill in]`

## Steps
1. Understand intent and inspect the changed code in its calling and data-flow context.
2. Look for correctness, security, concurrency, error handling, compatibility, performance, and maintainability regressions relevant to the change.
3. Compare behavior with requirements; inspect or run targeted tests when authorized, including edge cases and failure paths.
4. Report actionable findings only, explaining a concrete trigger, impact, location, and potential remedy; separate optional suggestions from defects.
5. Summarize test coverage and remaining risk without claiming unexecuted tests passed.

## Output and evidence
Return findings ordered by severity with sanitized file/line references, reproduction conditions, confidence, and suggested verification. Include scope, commands and results actually observed, and any non-blocking suggestions. Do not include credentials or customer data.

## Uncertainty and approvals
State assumptions, unreviewed areas, and tests not run. A no-findings result is not proof of correctness. Repository maintainers must approve the change and any risk acceptance; obtain authorization for production or destructive tests.
