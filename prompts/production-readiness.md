# Production readiness

> Reusable operational prompt; not a tested implementation or a production go-live authorization.

## Inputs
- Release candidate and revision, target environments, architecture, and release window: `[fill in]`
- Service objectives, capacity assumptions, critical dependencies, and support ownership: `[fill in]`
- Test results, deployment and rollback procedures, monitoring, on-call, and recovery evidence: `[fill in]`
- Constraints, authorized checks, and applicable release policy: `[fill in]`

## Steps
1. Inventory critical flows, dependencies, configuration, migration requirements, and failure modes.
2. Check test coverage and results, capacity evidence, security controls, observability and alert routing, backup/restore, and runbooks against stated objectives.
3. Review deployment sequencing, feature flags, health checks, rollback feasibility, data migration reversibility, and decision thresholds.
4. Identify blockers and owners; propose a bounded pre-release verification and post-release monitoring plan.
5. State a recommendation of ready, ready with accepted risks, or not ready, conditional on the evidence available.

## Output and evidence
Provide a readiness checklist with pass/fail/unknown, severity, owner, evidence reference, and next action; include a launch/rollback plan and dated decision record. Cite sanitized configuration, revision, test reports, or exercise results; do not expose secrets or customer data.

## Uncertainty and approvals
Record missing tests, unverified operational assumptions, and checks not performed. The recommendation is not approval: release owner, operations/on-call, security, and other required stakeholders must approve deployment and exceptions under local policy. Obtain authorization before production or disruptive checks.

For SaaS assessments, apply the [Chapter 16 release gates](../manual/16-production-saas-readiness.md#four-release-decision-gates): only nonblocking residual risks may be accepted; unresolved release blockers remain NO-GO and cannot be overridden by a score or recommendation.
