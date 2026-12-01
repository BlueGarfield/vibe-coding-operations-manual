# SaaS readiness checklist

> Reusable operational template; not a tested implementation, certification, or release authorization. Start with UNKNOWN results and use synthetic data only.

## Scope and ownership

- Product, markets, customer types, platforms, data classes, and assessment date: `[fill in]`
- Candidate commit/artifact, target environment, architecture and threat model: `[references]`
- Release owner, engineering/QA, security, billing/finance, privacy/legal, operations, and support owners: `[roles]`
- Authorized inspection/test scope, constraints, budgets, and prohibited actions: `[record]`
- Existing organizational control matrix, evidence register, test plan, and risk register: `[references]`
- Source standards/provider/platform versions, effective dates, and applicability reviewer: `[record]`

## Assessment workflow

1. Read [Chapter 16](../manual/16-production-saas-readiness.md); copy the [38-row control register](saas-control-register.csv) for this candidate. Preserve every ID, including rows later marked N/A. Use `existing_control_id` to map to the [security control matrix](security-control-matrix.md); reuse evidence rather than duplicate controls.
2. Set `applicability` to APPLICABLE or N/A after reviewing each row's criteria. Replace UNREVIEWED with a scoped rationale and named reviewer; N/A also needs `status=N/A`. Record the assigned human owner and any increased risk classification.
3. Collect actual, sanitized evidence through the [evidence register](../compliance/evidence-register.md). Record candidate, environment, date, method, expected/actual outcome, coverage, provenance, and limitations there; link it from the CSV. Keep sensitive evidence restricted.
4. Record PASS only after verification, FAIL for an unsatisfied requirement, UNKNOWN for insufficient verification, or N/A for reviewed non-applicability. Missing or stale evidence is UNKNOWN; an example or test file is not a result.
5. Set `blocker_disposition` to UNRESOLVED, RESOLVED, or NOT_TRIGGERED with supporting evidence and rationale in `actual_result`/`limitations`; leave UNASSESSED until reviewed. N/A uses NOT_TRIGGERED with applicability evidence. Missing evidence to rule out a blocker is UNRESOLVED. Reopen the disposition if evidence changes.
6. Assign remediation and due dates, rerun affected tests, and record retest references. Use the [risk register](risk-register.md) for nonblocking residual risks, with authorized owner, rationale, compensating measures, expiry, and review. Acceptance does not change FAIL/UNKNOWN to PASS or waive an unresolved blocker.
7. Apply all four gates with the [release gate playbook](../playbooks/saas-release-gate.md). Do not calculate a score that can override blockers. Approval of this document or PR is not production authorization.

## Coverage checklist

Each item confirms assessment completion, not PASS. The CSV and linked evidence hold actual results; check a box only when status, applicability, owner, evidence/gap, and blocker disposition have been reviewed.

- [ ] [SAAS-01 — Source control and version management](../manual/16-production-saas-readiness.md#saas-01--source-control-and-version-management)
- [ ] [SAAS-02 — Branch protection and controlled merges](../manual/16-production-saas-readiness.md#saas-02--branch-protection-and-controlled-merges)
- [ ] [SAAS-03 — Independent code review](../manual/16-production-saas-readiness.md#saas-03--independent-code-review)
- [ ] [SAAS-04 — Dependency vulnerability scanning](../manual/16-production-saas-readiness.md#saas-04--dependency-vulnerability-scanning)
- [ ] [SAAS-05 — Secrets management](../manual/16-production-saas-readiness.md#saas-05--secrets-management)
- [ ] [SAAS-06 — Authentication and session management](../manual/16-production-saas-readiness.md#saas-06--authentication-and-session-management)
- [ ] [SAAS-07 — Server-side authorization](../manual/16-production-saas-readiness.md#saas-07--server-side-authorization)
- [ ] [SAAS-08 — Multi-tenant data isolation](../manual/16-production-saas-readiness.md#saas-08--multi-tenant-data-isolation)
- [ ] [SAAS-09 — Administrative access restrictions](../manual/16-production-saas-readiness.md#saas-09--administrative-access-restrictions)
- [ ] [SAAS-10 — Input validation and rate limiting](../manual/16-production-saas-readiness.md#saas-10--input-validation-and-rate-limiting)
- [ ] [SAAS-11 — Encryption in transit and at rest](../manual/16-production-saas-readiness.md#saas-11--encryption-in-transit-and-at-rest)
- [ ] [SAAS-12 — Unit testing of critical business logic](../manual/16-production-saas-readiness.md#saas-12--unit-testing-of-critical-business-logic)
- [ ] [SAAS-13 — API and database integration testing](../manual/16-production-saas-readiness.md#saas-13--api-and-database-integration-testing)
- [ ] [SAAS-14 — End-to-end customer journey testing](../manual/16-production-saas-readiness.md#saas-14--end-to-end-customer-journey-testing)
- [ ] [SAAS-15 — Automated regression testing](../manual/16-production-saas-readiness.md#saas-15--automated-regression-testing)
- [ ] [SAAS-16 — Failure and recovery scenario testing](../manual/16-production-saas-readiness.md#saas-16--failure-and-recovery-scenario-testing)
- [ ] [SAAS-17 — Payment sandbox validation](../manual/16-production-saas-readiness.md#saas-17--payment-sandbox-validation)
- [ ] [SAAS-18 — Webhook signature verification](../manual/16-production-saas-readiness.md#saas-18--webhook-signature-verification)
- [ ] [SAAS-19 — Idempotency and duplicate-event handling](../manual/16-production-saas-readiness.md#saas-19--idempotency-and-duplicate-event-handling)
- [ ] [SAAS-20 — Subscription and entitlement reconciliation](../manual/16-production-saas-readiness.md#saas-20--subscription-and-entitlement-reconciliation)
- [ ] [SAAS-21 — Refunds, cancellations and failed payments](../manual/16-production-saas-readiness.md#saas-21--refunds-cancellations-and-failed-payments)
- [ ] [SAAS-22 — Applicable payment and tax obligations](../manual/16-production-saas-readiness.md#saas-22--applicable-payment-and-tax-obligations)
- [ ] [SAAS-23 — Development, staging and production isolation](../manual/16-production-saas-readiness.md#saas-23--development-staging-and-production-isolation)
- [ ] [SAAS-24 — Deployment and rollback validation](../manual/16-production-saas-readiness.md#saas-24--deployment-and-rollback-validation)
- [ ] [SAAS-25 — Database migration validation](../manual/16-production-saas-readiness.md#saas-25--database-migration-validation)
- [ ] [SAAS-26 — Performance and load testing](../manual/16-production-saas-readiness.md#saas-26--performance-and-load-testing)
- [ ] [SAAS-27 — Infrastructure budgets and cost alerts](../manual/16-production-saas-readiness.md#saas-27--infrastructure-budgets-and-cost-alerts)
- [ ] [SAAS-28 — Data inventory and retention policies](../manual/16-production-saas-readiness.md#saas-28--data-inventory-and-retention-policies)
- [ ] [SAAS-29 — Privacy policy and terms of service](../manual/16-production-saas-readiness.md#saas-29--privacy-policy-and-terms-of-service)
- [ ] [SAAS-30 — Customer data deletion and export](../manual/16-production-saas-readiness.md#saas-30--customer-data-deletion-and-export)
- [ ] [SAAS-31 — Third-party data-sharing assessment](../manual/16-production-saas-readiness.md#saas-31--third-party-data-sharing-assessment)
- [ ] [SAAS-32 — Applicable regulatory and platform requirements](../manual/16-production-saas-readiness.md#saas-32--applicable-regulatory-and-platform-requirements)
- [ ] [SAAS-33 — Application monitoring and alerting](../manual/16-production-saas-readiness.md#saas-33--application-monitoring-and-alerting)
- [ ] [SAAS-34 — Backup restoration testing](../manual/16-production-saas-readiness.md#saas-34--backup-restoration-testing)
- [ ] [SAAS-35 — Recovery time and recovery point objectives](../manual/16-production-saas-readiness.md#saas-35--recovery-time-and-recovery-point-objectives)
- [ ] [SAAS-36 — Incident response and escalation ownership](../manual/16-production-saas-readiness.md#saas-36--incident-response-and-escalation-ownership)
- [ ] [SAAS-37 — Customer support procedures](../manual/16-production-saas-readiness.md#saas-37--customer-support-procedures)
- [ ] [SAAS-38 — Human production release approval](../manual/16-production-saas-readiness.md#saas-38--human-production-release-approval)

## Gate decision record

| Gate | Decision: GO / NO-GO | Candidate / target | Evidence and blockers | Human reviewer / date |
| --- | --- | --- | --- | --- |
| 1 — Architecture and security | `[decision]` | `[scope]` | `[references]` | `[role/date]` |
| 2 — Functional and regression | `[decision]` | `[scope]` | `[references]` | `[role/date]` |
| 3 — Commercial and operational | `[decision]` | `[scope]` | `[references]` | `[role/date]` |
| 4 — Human release authorization | `[decision]` | `[exact artifact/target/window]` | `[prior gates and release plan]` | `[authorized human/date]` |

## Final review

- [ ] All 38 rows have unique IDs, reviewed applicability, named owners, results or explicit uncertainty, and blocker dispositions.
- [ ] Evidence is current for the candidate; failures, skipped checks, limitations, and retests are visible.
- [ ] No unresolved release-blocking control or unassessed blocker remains; aggregate status cannot waive one.
- [ ] Required human reviewers have recorded gate decisions and nonblocking residual risk approvals under existing policy.
- [ ] Exact release scope, monitoring window, stop conditions, recovery owner, and approval validity are recorded in the existing [release checklist](release-checklist.md).
- [ ] Changed code, configuration, data scope, obligations, or target reopens affected assessment and approvals.

Post-release evidence and outcome: `[record separately after an explicitly authorized release; never prefill success]`.
