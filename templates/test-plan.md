# Test plan

> Operational template; not a tested implementation or evidence that tests passed. Use synthetic data, not real credentials or customer data.

## Inputs and ownership
- Product/change, requirements, candidate revision, and test owner: `[values]`
- Target environments, supported platforms, constraints, and dependencies: `[describe]`
- Test data policy, authorized actions, and applicable quality criteria: `[references]`

## Steps
1. Map requirements and risks to test types and critical journeys.
2. Define setup, synthetic data, expected outcomes, cleanup, and environment for each case.
3. Execute authorized tests, capture actual results and evidence, and record defects.
4. Re-test fixes and report coverage, remaining risks, and release recommendation.

## Outputs
- Scope / exclusions: `[list]` · Entry / exit criteria: `[measurable criteria]`
- Schedule, responsibilities, and escalation: `[describe]`

| Case ID / risk | Setup and steps | Expected result | Actual result / status | Evidence / owner |
|---|---|---|---|---|
| `[id]` | `[steps]` | `[result]` | `[pass / fail / blocked / not run]` | `[reference / role]` |

## Evidence and uncertainty
- Sanitized reports, commands, revisions, dates, and defect references: `[list]`
- Untested areas, environment differences, flaky cases, and assumptions: `[list]`
- Deferred work and impact on exit criteria: `[describe]`

## Human approval gates
- Test owner approves coverage and results: `[role / decision / date]`
- Release owner and applicable stakeholders approve exceptions and residual risks: `[role / decision / date]`
- Production, load, or destructive testing requires explicit authorization.
