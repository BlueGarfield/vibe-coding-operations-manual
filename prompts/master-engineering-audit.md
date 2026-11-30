# Master engineering audit

> Reusable operational prompt; not a tested implementation or a substitute for expert review.

## Inputs
- Product, architecture, environments, repository revision, and audit scope: `[fill in]`
- Critical user journeys, dependencies, data classifications, and business constraints: `[fill in]`
- Available design documents, test and deployment evidence, policies, and owners: `[fill in]`
- Allowed tools, time window, and explicitly authorized actions: `[fill in]`

## Steps
1. Establish scope and inventory components, trust boundaries, dependencies, and critical journeys. Record inaccessible areas.
2. Examine architecture, code quality, security, data integrity, tests, operations, release readiness, and relevant platform requirements. Use the focused prompts in this directory where useful.
3. Trace representative journeys end to end; compare documented intent with implementation and available operational evidence.
4. Rank findings by impact and likelihood, noting exploitability or failure conditions, affected scope, and confidence. Identify dependencies between fixes and practical verification steps.
5. Summarize immediate containment, prioritized remediation, ownership, and follow-up checks. Do not silently modify systems or run disruptive tests.

## Output and evidence
Return an executive summary; scope and method; a finding register with severity, impact, evidence reference, confidence, owner, remediation, and verification; strengths; and a phased action plan. Cite sanitized file paths and line numbers, revisions, or dated artifact references for each claim; distinguish observation from inference. Do not include credentials or customer data.

## Uncertainty and approvals
List assumptions, missing evidence, coverage gaps, and unresolved questions; never infer a pass from missing evidence. Require designated human owners to approve scope expansion, production changes, disruptive testing, risk acceptance, and release decisions.
