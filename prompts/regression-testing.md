# Regression testing

> Reusable operational prompt; not a tested implementation or a claim that tests passed.

## Inputs
- Change, base and candidate revisions, affected components, and acceptance criteria: `[fill in]`
- Critical journeys, supported environments, existing tests, and known risks: `[fill in]`
- Test data policy, available environments, time budget, and authorized actions: `[fill in]`

## Steps
1. Map changed behavior and dependencies to critical journeys and likely regression risks.
2. Select tests for normal, boundary, failure, compatibility, accessibility, and security-sensitive behavior as relevant; prioritize by risk.
3. Define reproducible setup, sanitized synthetic data, steps, expected results, and cleanup for each case.
4. Run only authorized checks in the specified environment, capturing actual results and failures; investigate discrepancies without masking them.
5. Summarize coverage, defects, deferred tests, and recommended release follow-up.

## Output and evidence
Provide a test matrix with case ID, requirement/risk, environment, expected and actual outcome, pass/fail/blocked/not run, evidence reference, and owner. Cite sanitized logs or reports, commands, revisions, and dates; exclude secrets and customer data.

## Uncertainty and approvals
Record untested platforms, flaky tests, environment differences, and assumptions; never mark blocked or not-run cases as passed. Test and release owners approve coverage exceptions and release decisions. Obtain explicit authorization for production, load, or destructive testing.
