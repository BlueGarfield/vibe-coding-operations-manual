# SaaS release gate

This playbook records decisions for the [Chapter 16](../manual/16-production-saas-readiness.md) assessment. It supplements [production deployment](production-deployment.md), [rollback](rollback.md), [GitHub governance](../manual/05-github-governance.md), and the [release checklist](../templates/release-checklist.md). It does not change existing approval authority or authorize an agent to merge or deploy.

## Prepare the decision package

1. Name the authorized human release owner and applicable security, architecture, engineering/QA, finance/billing, privacy/legal, support, and operations reviewers. Record delegated authority and backup contacts under existing policy.
2. Identify the exact source revision, immutable artifact, configuration/schema versions, target environment, release window, customer/data scope, and current obligation sources. Separate assessment permissions from production execution permissions.
3. Complete the [SaaS readiness checklist](../templates/saas-readiness-checklist.md) and all 38 rows of the [control register](../templates/saas-control-register.csv). Map existing control IDs and [evidence register](../compliance/evidence-register.md) references; avoid duplicate records. Review evidence currency, provenance, actual test outcomes, uncertainty, N/A rationales, and retests.
4. Resolve release blockers before GO. Applicable blocking conditions that are met or cannot be ruled out mean NO-GO. An UNREVIEWED applicability or UNASSESSED blocker disposition prevents final authorization. Remediate and retest or establish reviewed non-applicability with evidence; a passing score or risk exception cannot waive a blocker.
5. Record nonblocking residual risks through the existing [risk register](../templates/risk-register.md), including rationale, compensating controls, accountable human decision, remediation owner/due date, expiry, and review. Keep FAIL/UNKNOWN results visible; acceptance is not PASS and cannot waive a binding obligation.

## Gate 1: Architecture and security readiness

Primary coverage: SAAS-01–SAAS-11 and SAAS-23. Architecture and security owners review source provenance, controlled merges, independent review, dependencies, secrets, identities, server-side authorization, tenant boundaries, privileged access, input/rate controls, encryption, and environment isolation. Use the existing [threat model](../security/threat-model.md) and [access control](../security/access-control.md) procedures.

**GO:** scoped architecture and security evidence is reviewed and no release blocker remains. **NO-GO:** any relevant blocker, unverified trust boundary, unauthorized access path, unsafe isolation, or insufficient evidence remains. Record reviewer, date, scope, evidence, and reasoning.

## Gate 2: Functional and regression readiness

Primary coverage: SAAS-12–SAAS-16 and SAAS-24–SAAS-26. Engineering and QA owners review candidate-specific unit, integration, end-to-end, regression, failure/recovery, deployment/rollback, migration, and load evidence under [testing and QA](../manual/08-testing-and-qa.md) and [CI/CD](../manual/09-cicd.md).

**GO:** critical acceptance criteria and safe release/recovery behavior have representative recorded results, required checks meet their criteria, and no release blocker remains. **NO-GO:** critical behavior fails or remains unverified, required tests lack disposition, or migration, recovery, deployment, or capacity blockers remain. A skipped or flaky check is not a clean pass.

## Gate 3: Commercial and operational readiness

Primary coverage: SAAS-17–SAAS-22 and SAAS-27–SAAS-37. Applicable billing/finance, privacy/legal, support, and operations owners review payment lifecycle integrity, obligations, budgets, data lifecycle/disclosures/vendors, monitoring, tested restoration, measured RTO/RPO, incidents, and support. Use [continuous compliance](../security/continuous-compliance.md), [data privacy](../security/data-privacy.md), and [production operations](../manual/12-production-operations.md).

**GO:** applicable commercial obligations and operational responsibilities have reviewed evidence and named owners; no release blocker remains. **NO-GO:** unresolved obligations/applicability, financial integrity, privacy, support, monitoring, restoration, or recovery blockers remain. Provider-managed behavior still needs scoped evidence; provider branding or a contract alone is not verification.

## Gate 4: Human release authorization

Primary coverage: SAAS-38 and the entire decision package. The authorized human release owner verifies Gates 1–3 are GO for the same candidate/target; all 38 rows have reviewed applicability, status, evidence or explicit gaps, owners, and blocker disposition; no unresolved blocker remains; and required nonblocking risk decisions are current.

**GO:** that human explicitly authorizes the exact artifact, environment, window, operators, approved deployment/migration sequence, monitoring observer/window, stop thresholds, customer communication, and recovery plan under existing policy. **NO-GO:** a prior gate is NO-GO, any blocker or unassessed blocker remains, authorization is absent/stale, or candidate, scope, target, or authority is unclear. Gate 4 cannot be N/A, inferred from CI, or signed by an agent. Merge approval does not authorize production deployment.

## Decision record and invalidation

Copy this record for each gate; retain attributable history and restricted evidence links.

| Field | Value |
| --- | --- |
| Gate / decision | `[1–4 / GO or NO-GO]` |
| Candidate / artifact / configuration / schema / target / window | `[exact identifiers]` |
| Scope, applicability, control register version, and evidence | `[references]` |
| Human reviewer / authority / decision date / validity window | `[record; pending until actual review]` |
| Findings, uncertainties, blockers, and resolution/retest | `[references; never prefill success]` |
| Nonblocking residual risks / approver / expiry | `[references]` |
| Rationale and required follow-up / owner / due date | `[record]` |
| Monitoring / stop criteria / recovery owner and plan | `[references]` |

Changes to source, dependencies, configuration, schema, data processing, obligations, artifact, or target trigger impact review, rerun affected tests and gates, and require renewed human authorization where scope changed. Evidence must still cover the candidate at the time of release. A reviewer may reopen earlier gates when a later finding invalidates their assumptions.

After authorization, an authorized operator follows the existing [production deployment](production-deployment.md) procedure within its authority. Record actual health/journey observations and incident or recovery decisions separately; never prefill a successful outcome. Production recovery and consequential actions retain their existing human approval requirements. Stop and use [incident management](incident-management.md) when agreed thresholds or authority boundaries are exceeded.
