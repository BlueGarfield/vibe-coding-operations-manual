# 16 — Production SaaS Readiness: From AI-Generated Prototype to Commercial Software

The Vibe Coding Operations Manual · Clickless Lab | BlueGarfield Venture Studios

A working prototype is a starting point. This stack-agnostic framework helps founders and engineering teams assess whether an AI-built SaaS candidate has sufficient evidence for commercial production. It is operational guidance, not a tested implementation, legal determination, or formal compliance certification. It does not establish readiness for any particular application.

## Use this assessment with the existing manual

This chapter adds a release assessment view of existing practices rather than a second control policy. `SAAS-01` through `SAAS-38` are unique assessment identifiers, not OWASP or regulatory identifiers. Map them to existing organizational control IDs in the [SaaS control register](../templates/saas-control-register.csv) and reuse current evidence from the [security control matrix](../templates/security-control-matrix.md) and [evidence register](../compliance/evidence-register.md). Do not create duplicate controls, tests, or evidence records when the same scoped evidence supports multiple objectives.

Start with the [SaaS readiness checklist](../templates/saas-readiness-checklist.md), use the [audit prompt](../prompts/saas-production-audit.md) for bounded assistance, and record decisions using the [SaaS release gate playbook](../playbooks/saas-release-gate.md). Existing [GitHub governance](05-github-governance.md), [release checklist](../templates/release-checklist.md), and production approval policies continue to apply. Assessment does not authorize settings, access, spending, production testing, deployment, or merge changes.

## Scope, statuses, and evidence

Record product, markets, platforms, architecture, data classes, candidate revision/artifact, target environment, assessment date, and human owners. Inventory payment flows, dependencies, tenant boundaries, and critical journeys. Use synthetic data; store only sanitized references to restricted evidence, never credentials or customer data.

| Status | Meaning |
| --- | --- |
| PASS | Verified through supporting evidence for the stated scope and candidate. |
| FAIL | Requirement not satisfied. |
| UNKNOWN | Insufficient verification, including missing, stale, incomplete, or inaccessible evidence. |
| N/A | Documented non-applicability reviewed by the accountable owner. |

Implementation maturity in the existing security control matrix (implemented, partial, or missing) is separate from the evidence result here. Implemented never automatically means PASS; a not-applicable entry still requires reviewed scope and rationale before N/A.

Start every register row as UNKNOWN. An implementation, test file, agent assertion, or checklist tick alone is not PASS. Evidence records include source, collector, collection date, coverage period, environment, revision, method/command, expected and actual results, limitations, and reviewer. Link remediation and retest results without overwriting history. Reassess evidence affected by changes; N/A requires a scope-specific rationale and human review, not an empty field.

Risk classifications below are recommended starting points: **Critical** concerns unauthorized access, serious loss, financial integrity, or release authority; **High** concerns material customer, security, legal, or reliability harm; **Moderate** concerns bounded operational or cost exposure. Owners confirm impact and may increase severity for their context. Severity and status are separate from the release-blocker decision; Moderate does not imply optional.

For each applicable control, the stated release-blocking condition or insufficient evidence to rule it out means NO-GO. A PASS label cannot override contradictory evidence. Resolve blockers by remediation and verified retest or a documented correction of applicability; an aggregate score, majority of passing controls, AI recommendation, or risk acceptance cannot override an unresolved release-blocking control. Nonblocking residual risks follow the existing [risk register](../templates/risk-register.md): record scope, rationale, compensating measures, authorized human owner, due date, expiry, and retest. Exceptions do not convert FAIL or UNKNOWN to PASS or waive a binding obligation. Gate 4 cannot be N/A or delegated to an agent.

## Reference architecture and evidence boundaries

```mermaid
flowchart TD
    C[Customers] --> N[Network Security]
    N --> F[Application Frontend]
    F --> A[Authentication and Authorization]
    A --> S[Application Services]
    S --> T[Tenant Isolation]
    T --> D[Database and Storage]
    S --> B[Billing and Payment Integrations]
    S --> X[External APIs]
    N -.-> M[Monitoring and Incident Management]
    F -.-> M
    A -.-> M
    S -.-> M
    T -.-> M
    D -.-> M
    B -.-> M
    X -.-> M
    G[Cross-cutting governance: Security, evidence, testing and human approvals]
    G -.-> N
    G -.-> F
    G -.-> A
    G -.-> S
    G -.-> T
    G -.-> D
    G -.-> B
    G -.-> X
    G -.-> M
```

This is a conceptual boundary map, not a prescribed deployment topology. Components can be combined or provider-managed, but their responsibilities still need evidence. Map external monitoring to provider health, integration errors, and support escalation where direct instrumentation is unavailable. Monitoring must minimize sensitive data; arrows do not authorize customer surveillance or data sharing.

## Assessment controls

Recommended owners are accountable human roles; a small team may combine roles while preserving independent review and approval boundaries. Each verification is a procedure to perform in an authorized safe environment, not a claim that testing occurred. Use the linked existing procedures for implementation detail.

## Section 1: Code quality and governance

Reuse [GitHub governance](05-github-governance.md), [DevSecOps](06-devsecops.md), [dependency security](../security/dependency-security.md), and [secrets management](../security/secrets-management.md).

### SAAS-01 — Source control and version management

- **Control objective:** Trace the release to reviewed source.
- **Implementation guidance:** Keep source and deployment configuration in version control; identify immutable source and artifact revisions.
- **Verification procedure:** Trace the candidate artifact to its commit and build record; inspect change history and uncommitted differences.
- **Required supporting evidence:** Commit, artifact digest, build provenance, and change record.
- **Recommended control owner:** Engineering lead
- **Risk classification:** High
- **Release-blocking conditions:** Candidate source or artifact cannot be identified or reproduced sufficiently for recovery.
- **Applicability criteria:** All releases.

### SAAS-02 — Branch protection and controlled merges

- **Control objective:** Prevent unreviewed changes to release branches.
- **Implementation guidance:** Apply existing branch rules, required checks, and documented bypass authority; do not change governance during assessment.
- **Verification procedure:** Inspect effective rules and a representative merged change, including bypass records.
- **Required supporting evidence:** Dated rules export, required-check results, and merge or bypass record.
- **Recommended control owner:** Repository maintainer
- **Risk classification:** High
- **Release-blocking conditions:** Release changes bypass required checks or approval without authorized disposition.
- **Applicability criteria:** All release branches; verify platform feature availability.

### SAAS-03 — Independent code review

- **Control objective:** Have a qualified person independently assess release risk.
- **Implementation guidance:** Use the existing PR process and assign a reviewer other than the change author; an agent review supplements human review.
- **Verification procedure:** Match the reviewed diff and approval to the candidate; check sensitive paths and subsequent changes.
- **Required supporting evidence:** PR diff, reviewer identity, approval, and outstanding review findings.
- **Recommended control owner:** Engineering reviewer
- **Risk classification:** High
- **Release-blocking conditions:** Required independent human review is absent or material review findings remain unresolved.
- **Applicability criteria:** All release changes; small teams arrange an independent reviewer.

### SAAS-04 — Dependency vulnerability scanning

- **Control objective:** Identify and disposition dependency exposure.
- **Implementation guidance:** Inventory direct and transitive dependencies and lockfiles; use supported scanners and the existing remediation process.
- **Verification procedure:** Run configured scans for the candidate; inspect coverage, advisory currency, reachability, and remediation decisions.
- **Required supporting evidence:** Dependency inventory, scan commands and reports, triage, and retest references.
- **Recommended control owner:** Security lead
- **Risk classification:** High
- **Release-blocking conditions:** An exploitable release-blocking dependency finding or unknown critical dependency coverage remains.
- **Applicability criteria:** All third-party dependencies, including build tooling and deployed images.

### SAAS-05 — Secrets management

- **Control objective:** Keep credentials out of source and unauthorized hands.
- **Implementation guidance:** Use approved secret storage, scoped identities, separate environment credentials, and rotation procedures.
- **Verification procedure:** Inspect references and permissions without revealing values; run authorized scans and review rotation evidence.
- **Required supporting evidence:** Sanitized scan report, secret-store configuration references, access review, and rotation records.
- **Recommended control owner:** Security lead
- **Risk classification:** Critical
- **Release-blocking conditions:** Exposed active credentials, unauthorized secret access, or unmanaged production secrets remain.
- **Applicability criteria:** All systems and integrations using credentials; document credential-free exceptions.

## Section 2: Authentication and security

Reuse [Access control](../security/access-control.md), [threat model](../security/threat-model.md), [database and API](07-database-and-api.md), and [data privacy](../security/data-privacy.md).

### SAAS-06 — Authentication and session management

- **Control objective:** Establish identity and bound session lifetime.
- **Implementation guidance:** Use supported authentication; define login, recovery, expiry, revocation, and secure session storage against the threat model.
- **Verification procedure:** Test valid and invalid login, recovery, logout, expired and revoked sessions, and privileged MFA where required.
- **Required supporting evidence:** Authentication design, sanitized configuration, and positive and negative test results.
- **Recommended control owner:** Security lead
- **Risk classification:** Critical
- **Release-blocking conditions:** Protected access works without valid identity or compromised sessions cannot be revoked.
- **Applicability criteria:** Any authenticated customer, service, or administrator access.

### SAAS-07 — Server-side authorization

- **Control objective:** Enforce allowed actions at every protected boundary.
- **Implementation guidance:** Deny by default and enforce object, action, and role checks on the server, including jobs and exports.
- **Verification procedure:** Call endpoints directly using absent, wrong-role, and wrong-owner identities; verify denial and no side effects.
- **Required supporting evidence:** Role/action matrix, enforcement code references, and negative authorization results.
- **Recommended control owner:** Backend lead
- **Risk classification:** Critical
- **Release-blocking conditions:** Unauthorized read, write, export, or privileged action is possible, or enforcement is unverified.
- **Applicability criteria:** All protected resources and operations; public resources need documented scope.

### SAAS-08 — Multi-tenant data isolation

- **Control objective:** Prevent data or actions crossing tenant boundaries.
- **Implementation guidance:** Derive trusted tenant context server-side; cover queries, caches, storage, queues, logs, and background jobs.
- **Verification procedure:** Use two synthetic tenants to attempt cross-tenant reads, writes, searches, file access, and asynchronous work.
- **Required supporting evidence:** Tenancy design and results for every in-scope storage and processing boundary.
- **Recommended control owner:** Backend lead
- **Risk classification:** Critical
- **Release-blocking conditions:** Cross-tenant exposure or mutation exists, or any material tenant boundary is untested.
- **Applicability criteria:** Shared services serving multiple tenants; N/A requires evidence of a single-tenant model and isolation boundary.

### SAAS-09 — Administrative access restrictions

- **Control objective:** Limit privileged operations to approved identities.
- **Implementation guidance:** Apply least privilege, strong authentication, bounded elevation, audited support access, and existing human access approvals.
- **Verification procedure:** Compare actual grants to approved roles; test ordinary-user denial and expired elevation in a safe environment.
- **Required supporting evidence:** Sanitized access roster, approvals, privilege tests, and audit-log references.
- **Recommended control owner:** Security lead
- **Risk classification:** Critical
- **Release-blocking conditions:** Unapproved administration, shared unaccountable privileges, or missing required privileged authentication remains.
- **Applicability criteria:** Any administration, support impersonation, or infrastructure management path.

### SAAS-10 — Input validation and rate limiting

- **Control objective:** Bound untrusted input and abusive resource consumption.
- **Implementation guidance:** Validate types, sizes, formats, and queries on the server; set risk-based limits for costly and sensitive operations.
- **Verification procedure:** Test malformed, oversized, and injection-like synthetic input plus authorized bounded bursts; verify safe errors and throttling.
- **Required supporting evidence:** Validation rules, limit configuration, authorized test scope, and test results.
- **Recommended control owner:** Backend lead
- **Risk classification:** High
- **Release-blocking conditions:** Unsafe input can compromise data or critical endpoints permit unbounded abuse without effective mitigation.
- **Applicability criteria:** All untrusted inputs, including webhooks, uploads, and external API responses.

### SAAS-11 — Encryption in transit and at rest

- **Control objective:** Protect sensitive data across transport and storage boundaries.
- **Implementation guidance:** Inventory network and storage paths; use approved transport and storage encryption and controlled key lifecycle.
- **Verification procedure:** Inspect transport and storage settings, certificate validation, and key-access configuration; test representative paths.
- **Required supporting evidence:** Data-flow map, sanitized encryption settings, key ownership, and verification results.
- **Recommended control owner:** Platform security owner
- **Risk classification:** High
- **Release-blocking conditions:** Sensitive data has an unprotected transport or storage path, or key access is uncontrolled.
- **Applicability criteria:** All sensitive data paths, replicas, backups, logs, and integration traffic.

## Section 3: Testing and quality assurance

Reuse [Testing and QA](08-testing-and-qa.md), [DevSecOps](06-devsecops.md), [test plan](../templates/test-plan.md), and [regression testing prompt](../prompts/regression-testing.md).

### SAAS-12 — Unit testing of critical business logic

- **Control objective:** Verify consequential business rules independently.
- **Implementation guidance:** Identify critical calculations, state transitions, access decisions, and boundary behavior; use deterministic synthetic fixtures.
- **Verification procedure:** Run focused tests on the candidate; inspect assertions for normal, boundary, invalid, and concurrency cases where relevant.
- **Required supporting evidence:** Risk-to-test map, test code, commands, candidate revision, and actual results.
- **Recommended control owner:** Engineering lead
- **Risk classification:** High
- **Release-blocking conditions:** A critical rule fails or lacks meaningful verification.
- **Applicability criteria:** All critical business logic; document delegated provider behavior and integration coverage.

### SAAS-13 — API and database integration testing

- **Control objective:** Verify behavior at real integration boundaries.
- **Implementation guidance:** Use isolated services and representative schemas to test contracts, transactions, constraints, and authorization.
- **Verification procedure:** Run integration tests for success, invalid input, rollback, timeout, and unauthorized access.
- **Required supporting evidence:** Test environment and schema versions, fixtures, commands, and sanitized reports.
- **Recommended control owner:** Backend lead
- **Risk classification:** High
- **Release-blocking conditions:** Critical API or persistence behavior fails or remains unverified.
- **Applicability criteria:** All APIs, persistence, and service integrations used by the release.

### SAAS-14 — End-to-end customer journey testing

- **Control objective:** Verify customers can complete critical journeys.
- **Implementation guidance:** Map acceptance criteria to complete journeys, including account recovery, purchase where applicable, and cancellation.
- **Verification procedure:** Run representative browser or device flows with synthetic accounts; include accessibility and interrupted journeys.
- **Required supporting evidence:** Journey matrix, environment, candidate, automated and manual results, and limitations.
- **Recommended control owner:** QA owner
- **Risk classification:** High
- **Release-blocking conditions:** A critical customer journey cannot complete correctly or has no representative evidence.
- **Applicability criteria:** All customer-facing releases; select devices and platforms based on audience.

### SAAS-15 — Automated regression testing

- **Control objective:** Detect reintroduced failures on subsequent changes.
- **Implementation guidance:** Maintain risk-based regression checks in existing CI; add coverage for corrected defects without weakening assertions.
- **Verification procedure:** Run the configured regression suite on the candidate and inspect skipped tests, retries, and check enforcement.
- **Required supporting evidence:** CI run, commands, suite scope, failure and flake triage, and revision.
- **Recommended control owner:** QA owner
- **Risk classification:** High
- **Release-blocking conditions:** Required regression checks fail, are skipped without disposition, or do not cover critical changed behavior.
- **Applicability criteria:** All maintained releases; a new product still needs a baseline suite.

### SAAS-16 — Failure and recovery scenario testing

- **Control objective:** Verify safe behavior when dependencies or operations fail.
- **Implementation guidance:** Define timeout, retry, partial write, outage, and restart scenarios with bounded stop conditions.
- **Verification procedure:** Inject faults only in authorized isolated environments; verify data integrity, user recovery, and alerts.
- **Required supporting evidence:** Approved scenario plan, observed outcomes, recovery timings, and unresolved gaps.
- **Recommended control owner:** QA and operations owners
- **Risk classification:** High
- **Release-blocking conditions:** A critical failure causes unrecoverable loss or unsafe side effects, or its recovery remains untested.
- **Applicability criteria:** All critical services and dependencies; select scenarios from the threat and failure model.

## Section 4: Payments and financial controls

Reuse [Database and API](07-database-and-api.md), [testing and QA](08-testing-and-qa.md), [data privacy](../security/data-privacy.md), and the [primary references](#primary-references-and-current-requirements).

### SAAS-17 — Payment sandbox validation

- **Control objective:** Verify commercial flows without moving real funds.
- **Implementation guidance:** Use provider sandbox accounts and synthetic payment methods; separate test and live credentials and endpoints.
- **Verification procedure:** Test success, decline, authentication challenge, timeout, and interrupted checkout against the candidate.
- **Required supporting evidence:** Provider and API version, sandbox configuration references, scenario results, and environment mapping.
- **Recommended control owner:** Payments engineer
- **Risk classification:** High
- **Release-blocking conditions:** Money or entitlement flows fail sandbox validation or test/live separation is uncertain.
- **Applicability criteria:** Products accepting payments through a provider or platform; N/A for releases with no payment flow.

### SAAS-18 — Webhook signature verification

- **Control objective:** Accept only authentic payment notifications.
- **Implementation guidance:** Use the provider-supported verifier on the original payload; enforce timestamp/replay rules where supported and separate endpoint secrets.
- **Verification procedure:** Send valid, tampered, missing-signature, wrong-environment, and stale notifications in a sandbox; verify rejection has no side effects.
- **Required supporting evidence:** Verifier code references, provider documentation version/date, and signed-event negative test results without secrets.
- **Recommended control owner:** Payments engineer
- **Risk classification:** Critical
- **Release-blocking conditions:** Forged or invalid payment notifications can alter financial or entitlement state, or verification is untested.
- **Applicability criteria:** Payment event receivers; document N/A if the provider integration has no webhooks.

### SAAS-19 — Idempotency and duplicate-event handling

- **Control objective:** Prevent repeated charges and duplicate state changes.
- **Implementation guidance:** Use provider idempotency facilities where supported and durable application deduplication with atomic state changes; handle retries and event reordering.
- **Verification procedure:** Replay events concurrently, out of order, and after a simulated crash; retry outbound payment requests and check single intended effects.
- **Required supporting evidence:** Idempotency design, event retention policy, concurrency tests, and reconciliation results.
- **Recommended control owner:** Payments engineer
- **Risk classification:** Critical
- **Release-blocking conditions:** Retries or duplicate events can duplicate charges, credits, or entitlements, or handling is unverified.
- **Applicability criteria:** Payment writes and asynchronous payment events; assess each operation separately.

### SAAS-20 — Subscription and entitlement reconciliation

- **Control objective:** Keep access aligned with authoritative billing state.
- **Implementation guidance:** Define a state machine and grace policy; reconcile provider records with local subscriptions and server-enforced entitlements.
- **Verification procedure:** Simulate missing and reordered events, upgrades, downgrades, renewal, and lapse; run reconciliation and verify corrected access.
- **Required supporting evidence:** State mapping, reconciliation reports, entitlement tests, and mismatch escalation procedure.
- **Recommended control owner:** Billing product owner
- **Risk classification:** High
- **Release-blocking conditions:** Unresolved billing/access mismatch grants unauthorized service or denies paid access without an approved resolution.
- **Applicability criteria:** Recurring billing or payment-linked entitlements; N/A requires no such commercial model.

### SAAS-21 — Refunds, cancellations and failed payments

- **Control objective:** Handle the full payment lifecycle accurately.
- **Implementation guidance:** Document customer and support workflows, permitted refund authority, cancellation timing, retry/grace policy, and ledger effects.
- **Verification procedure:** Exercise full and partial refunds where supported, cancellation, payment failure, and recovery in a sandbox; verify customer notices and access.
- **Required supporting evidence:** Lifecycle test results, support procedure, accounting mapping, and approved policy.
- **Recommended control owner:** Billing operations owner
- **Risk classification:** High
- **Release-blocking conditions:** Promised or required cancellation/refund behavior fails or financial and entitlement outcomes cannot be reconciled.
- **Applicability criteria:** Paid products; document provider and contractual applicability for each scenario.

### SAAS-22 — Applicable payment and tax obligations

- **Control objective:** Resolve payment and tax responsibilities before trading.
- **Implementation guidance:** Have qualified finance/legal owners identify merchant model, markets, card-data scope, tax, invoicing, and platform billing obligations; verify current official rules.
- **Verification procedure:** Review the obligation register against actual data flows and configured collection/invoicing; obtain qualified sign-off on unresolved applicability.
- **Required supporting evidence:** Dated primary sources, jurisdictions, responsibility allocation, configuration checks, and finance/legal decision.
- **Recommended control owner:** Finance and legal owners
- **Risk classification:** High
- **Release-blocking conditions:** A required payment, tax, or invoicing obligation is unmet or its applicability remains unresolved.
- **Applicability criteria:** Commercial transactions; requirements vary by market, merchant model, provider, and platform.

## Section 5: Infrastructure and scalability

Reuse [CI/CD](09-cicd.md), [database and API](07-database-and-api.md), [cost management](13-cost-management.md), [production deployment](../playbooks/production-deployment.md), and [rollback](../playbooks/rollback.md).

### SAAS-23 — Development, staging and production isolation

- **Control objective:** Keep test activity from affecting customers.
- **Implementation guidance:** Separate identities, secrets, data, billing modes, and resources; restrict cross-environment connectivity and deployment targets.
- **Verification procedure:** Inspect environment boundaries and permissions; test denied cross-environment access using approved safe methods.
- **Required supporting evidence:** Environment inventory, sanitized permission/configuration review, and isolation test results.
- **Recommended control owner:** Platform owner
- **Risk classification:** Critical
- **Release-blocking conditions:** Test tooling can modify production or production secrets/customer data are exposed to development.
- **Applicability criteria:** All releases; equivalent isolation must be evidenced even without a dedicated staging service.

### SAAS-24 — Deployment and rollback validation

- **Control objective:** Release the identified artifact with a workable recovery path.
- **Implementation guidance:** Use existing deployment and rollback playbooks; rehearse compatible rollback or roll-forward and define stop criteria.
- **Verification procedure:** Deploy the candidate to an isolated representative environment, run smoke checks, then rehearse recovery and verify artifact identity.
- **Required supporting evidence:** Rehearsal record, artifact digest, smoke results, recovery limitations, and operator/observer assignments.
- **Recommended control owner:** Release engineer
- **Risk classification:** High
- **Release-blocking conditions:** Deployment is unverified or no workable recovery exists for a critical failure.
- **Applicability criteria:** All deployable releases; data recovery is assessed separately from code rollback.

### SAAS-25 — Database migration validation

- **Control objective:** Preserve data and compatibility through schema changes.
- **Implementation guidance:** Follow the existing expand/migrate/contract procedure; plan bounded backfills, compatibility, backups, and restore.
- **Verification procedure:** Rehearse from the current schema on representative synthetic data; verify old/new clients, concurrency, integrity, and recovery.
- **Required supporting evidence:** Versioned scripts, schema versions, rehearsal results, timing, and migration/recovery approvals.
- **Recommended control owner:** Database owner
- **Risk classification:** Critical
- **Release-blocking conditions:** A migration risks unmitigated data loss or incompatible running versions, or rehearsal/recovery evidence is missing.
- **Applicability criteria:** Schema, data, index, or persistence-contract changes; N/A requires documented absence of changes.

### SAAS-26 — Performance and load testing

- **Control objective:** Meet agreed service objectives under expected demand.
- **Implementation guidance:** Define workload, capacity assumptions, journey objectives, budgets, and authorized stop limits; include noisy-tenant and saturation behavior.
- **Verification procedure:** Run bounded representative load tests in an approved environment; measure latency, errors, saturation, and recovery.
- **Required supporting evidence:** Workload and environment details, approved thresholds, measurements, bottlenecks, and limitations.
- **Recommended control owner:** Performance and platform owners
- **Risk classification:** High
- **Release-blocking conditions:** Critical journeys miss agreed objectives or expected-load capacity remains unverified.
- **Applicability criteria:** All critical workloads; scale test depth to expected demand and impact.

### SAAS-27 — Infrastructure budgets and cost alerts

- **Control objective:** Detect unsustainable spend before expansion.
- **Implementation guidance:** Use the existing cost process to inventory cost drivers, set approved budgets, assign alert recipients, and define response limits.
- **Verification procedure:** Review estimates against workload evidence and test alert delivery using supported safe methods; confirm escalation ownership.
- **Required supporting evidence:** Dated cost assumptions, approved budget, alert configuration/delivery test, and response plan.
- **Recommended control owner:** Finance and platform owners
- **Risk classification:** Moderate
- **Release-blocking conditions:** No approved budget or effective cost escalation exists for material infrastructure or third-party spend.
- **Applicability criteria:** Metered infrastructure, external APIs, storage, and AI usage; record fixed-cost rationale where applicable.

## Section 6: Privacy and compliance

Reuse [Data privacy](../security/data-privacy.md), [continuous compliance](../security/continuous-compliance.md), [evidence register](../compliance/evidence-register.md), [Apple App Store](10-apple-app-store.md), and [Google Play](11-google-play.md).

### SAAS-28 — Data inventory and retention policies

- **Control objective:** Know what data exists and how long it persists.
- **Implementation guidance:** Map purpose, classification, stores, recipients, backups, retention, deletion, and owners using the existing privacy process.
- **Verification procedure:** Trace representative synthetic records through services and compare actual retention jobs and stores to the inventory.
- **Required supporting evidence:** Versioned data map, approved retention schedule, job configuration, and sampled lifecycle results.
- **Recommended control owner:** Privacy and data owners
- **Risk classification:** High
- **Release-blocking conditions:** Sensitive data has unknown processing/retention ownership or actual retention violates an applicable obligation.
- **Applicability criteria:** All collected or derived data, including logs, analytics, backups, and agent inputs.

### SAAS-29 — Privacy policy and terms of service

- **Control objective:** Align customer disclosures and commitments with actual behavior.
- **Implementation guidance:** Have qualified reviewers prepare or review applicable notices and terms, consent/acceptance flows, and revision handling.
- **Verification procedure:** Compare collection, billing, sharing, and deletion behavior to published text and test disclosure/acceptance paths.
- **Required supporting evidence:** Versioned notices/terms, review decision, behavior comparison, and flow results.
- **Recommended control owner:** Legal and privacy owners
- **Risk classification:** High
- **Release-blocking conditions:** Required disclosures or terms are absent, materially inaccurate, or not presented when required.
- **Applicability criteria:** Customer-facing commercial services; legal owners determine required documents by market and model.

### SAAS-30 — Customer data deletion and export

- **Control objective:** Deliver authorized customer data lifecycle requests safely.
- **Implementation guidance:** Define identity verification, tenant-scoped export, deletion propagation, retention exceptions, backup handling, and response ownership.
- **Verification procedure:** Use synthetic accounts to request export/deletion; check completeness, format, other-tenant denial, downstream copies, and documented exceptions.
- **Required supporting evidence:** Request workflow, scoped test results, downstream confirmations, and approved retention exceptions.
- **Recommended control owner:** Privacy and backend owners
- **Risk classification:** High
- **Release-blocking conditions:** Applicable export/deletion requirements fail or a request exposes or deletes another customer's data.
- **Applicability criteria:** Services holding customer data; qualified review determines rights, deadlines, and lawful exceptions.

### SAAS-31 — Third-party data-sharing assessment

- **Control objective:** Control data sent to vendors and integrations.
- **Implementation guidance:** Inventory SDKs, external APIs, subprocessors, and AI tools; review purpose, minimization, contracts, transfers, permissions, and disclosures.
- **Verification procedure:** Inspect configured recipients and synthetic network/log samples against the approved vendor and data-flow inventory.
- **Required supporting evidence:** Vendor assessments, approved agreements/references, data-flow comparison, and review dates.
- **Recommended control owner:** Privacy and security owners
- **Risk classification:** High
- **Release-blocking conditions:** Sensitive data reaches an unapproved recipient or a required contractual/transfer safeguard is unresolved.
- **Applicability criteria:** All external data recipients, including telemetry, support, payment, and AI providers.

### SAAS-32 — Applicable regulatory and platform requirements

- **Control objective:** Resolve obligations for the actual release scope.
- **Implementation guidance:** Record markets, sectors, customer types, contracts, distribution platforms, official source versions/effective dates, and qualified reviewers.
- **Verification procedure:** Compare the release and disclosures to current applicable obligations and platform review checklists; record gaps and review outcomes.
- **Required supporting evidence:** Obligation register, dated authoritative sources, applicability rationale, and legal/platform review decisions.
- **Recommended control owner:** Legal and compliance owners
- **Risk classification:** High
- **Release-blocking conditions:** A binding requirement is unmet or material applicability is unresolved; a checklist cannot waive it.
- **Applicability criteria:** All releases; mobile/store rules apply only to relevant distribution, while other obligations still need review.

## Section 7: Production operations

Reuse [Production operations](12-production-operations.md), [incident management](../playbooks/incident-management.md), [incident report](../templates/incident-report.md), and [release checklist](../templates/release-checklist.md).

### SAAS-33 — Application monitoring and alerting

- **Control objective:** Detect customer-impacting failures with accountable response.
- **Implementation guidance:** Monitor critical journeys, errors, saturation, billing failures, and security signals; route actionable alerts to primary and backup owners.
- **Verification procedure:** Trigger safe synthetic failures and verify signal, notification, acknowledgement, and escalation without sensitive payloads.
- **Required supporting evidence:** Signal/threshold inventory, dashboards, alert delivery results, and coverage rota.
- **Recommended control owner:** Operations owner
- **Risk classification:** High
- **Release-blocking conditions:** Critical failures are invisible or alerts have no tested accountable recipient.
- **Applicability criteria:** All critical components and dependencies; use provider signals where direct instrumentation is unavailable.

### SAAS-34 — Backup restoration testing

- **Control objective:** Demonstrate recoverability of required data.
- **Implementation guidance:** Use the existing backup/restore process with protected copies, dependencies, configuration references, and isolated restore targets.
- **Verification procedure:** Restore a representative backup in an authorized isolated environment; verify integrity and application usability and record elapsed time.
- **Required supporting evidence:** Backup identity/date, restore commands, integrity results, timing, and coverage gaps.
- **Recommended control owner:** Database and operations owners
- **Risk classification:** Critical
- **Release-blocking conditions:** Required data cannot be restored or no current representative restore evidence exists.
- **Applicability criteria:** Persistent state needed for recovery; N/A requires evidence that all state is disposable or recoverable elsewhere.

### SAAS-35 — Recovery time and recovery point objectives

- **Control objective:** Match recovery capability to approved business tolerances.
- **Implementation guidance:** Agree RTO (maximum recovery duration) and RPO (maximum tolerable data loss expressed in time) per critical service; align dependencies and backups.
- **Verification procedure:** Compare measured recovery duration and restored-data age/loss in an exercise against approved objectives.
- **Required supporting evidence:** Approved RTO/RPO, exercise timeline, restored recovery point, dependency coverage, and gap actions.
- **Recommended control owner:** Service and operations owners
- **Risk classification:** High
- **Release-blocking conditions:** Critical recovery objectives are undefined, unmet, or unsupported by exercise evidence.
- **Applicability criteria:** All critical services and state; document zero-state or reconstructable-state assumptions.

### SAAS-36 — Incident response and escalation ownership

- **Control objective:** Provide an authorized response when harm occurs.
- **Implementation guidance:** Use the existing incident process with lead, backup, severity criteria, runbooks, communications, and legal/security escalation.
- **Verification procedure:** Run a tabletop covering customer impact and a security/data incident; test contacts and decision authority.
- **Required supporting evidence:** Dated runbook, roster, exercise observations, approval boundaries, and follow-up actions.
- **Recommended control owner:** Incident lead
- **Risk classification:** High
- **Release-blocking conditions:** No accountable incident lead, usable escalation path, or authority for critical response exists.
- **Applicability criteria:** All production services and third-party dependency incidents.

### SAAS-37 — Customer support procedures

- **Control objective:** Resolve customer problems safely and predictably.
- **Implementation guidance:** Define contact routes, coverage, triage, identity verification, billing escalation, privacy handling, and customer communications without overpromising.
- **Verification procedure:** Submit synthetic access, billing, and data requests where applicable; trace response, escalation, and restricted support-tool use.
- **Required supporting evidence:** Support runbook, coverage/commitments, test tickets, access boundaries, and escalation results.
- **Recommended control owner:** Support owner
- **Risk classification:** Moderate
- **Release-blocking conditions:** Customers have no working support route or support workflows permit unauthorized data/access changes.
- **Applicability criteria:** All commercial services; choose coverage appropriate to stated customer commitments.

### SAAS-38 — Human production release approval

- **Control objective:** Ensure an accountable human authorizes the exact release.
- **Implementation guidance:** Use the four gates and existing release process; bind approval to artifact, environment, window, unresolved risks, operators, and stop conditions.
- **Verification procedure:** Verify gate decisions and authorized signatures; compare the proposed target/artifact to the approval before any action.
- **Required supporting evidence:** Dated human authorization, gate evidence, risk decisions, release plan, and artifact/target identifiers.
- **Recommended control owner:** Authorized release owner
- **Risk classification:** Critical
- **Release-blocking conditions:** Gate 1–3 is NO-GO, any release blocker remains unresolved, or exact human authorization is absent or stale.
- **Applicability criteria:** Every production release; agents cannot self-approve, merge, deploy, or waive gates.

## Four release decision gates

Record GO or NO-GO, human reviewer, date, candidate/artifact, target, evidence references, unresolved findings, and decision rationale at each gate. The primary groups below organize assessment; cross-cutting findings can reopen any affected gate. An unassessed applicable blocker is unresolved. Check every one of the 38 rows before final authorization.

| Gate | Primary controls and human reviewer | GO criteria | NO-GO criteria |
| --- | --- | --- | --- |
| Gate 1: Architecture and security readiness | SAAS-01–SAAS-11 and SAAS-23; architecture and security owners | Architecture, trust/tenant boundaries, threat model, governance, and environment isolation have reviewed evidence; no unresolved blocker. | Unauthorized access, unsafe isolation/secrets, unresolved architecture/security blocker, or insufficient evidence. |
| Gate 2: Functional and regression readiness | SAAS-12–SAAS-16 and SAAS-24–SAAS-26; engineering and QA owners | Candidate-specific business, integration, journey, regression, failure, deployment/migration, and capacity evidence is reviewed; no unresolved blocker. | Critical check fails or is unverified, or deployment/migration/recovery/performance blocker remains. |
| Gate 3: Commercial and operational readiness | SAAS-17–SAAS-22 and SAAS-27–SAAS-37; billing, finance, privacy/legal, support, and operations owners as applicable | Applicable payment, legal/platform, data, cost, monitoring, restore, recovery, support, and incident duties have owners and reviewed evidence; no unresolved blocker. | Commercial obligation, financial integrity, data lifecycle, or operational blocker is unresolved or applicability cannot be established. |
| Gate 4: Human release authorization | SAAS-38 plus all prior decisions; authorized human release owner | Gates 1–3 are GO for the same candidate and target; all blockers resolved; residual nonblocking risks recorded under existing policy; exact artifact, environment, window, operators, monitoring/stop criteria, and recovery plan explicitly authorized. | Any prior gate is NO-GO, blocker unresolved, approval absent/stale, scope changed, or release identity/authority is unclear. |

GO is scoped and time-bound. Source, dependency, configuration, schema, obligation, or target changes require impact review and rerunning affected checks/gates; do not reuse stale approvals. Gate 4 is authorization under existing policy, not an instruction for an agent to execute. Merge approval and production release approval are separate. Use the existing [production deployment](../playbooks/production-deployment.md) and [rollback](../playbooks/rollback.md) procedures after authorization; record actual post-release observations separately from readiness evidence.

## Primary references and current requirements

Reference pages reviewed on 2026-12-01. These sources guide assessment design; the 38 IDs are not a complete normative mapping. Record the edition, requirement identifier, effective date, scope, and date checked when adopting a requirement. Recheck current authoritative requirements for each release. Never infer legal applicability or certification from a source link or passing checklist.

- [OWASP ASVS](https://asvs.owasp.org/): select web application verification requirements and depth appropriate to the threat model.
- [OWASP MASVS](https://mas.owasp.org/MASVS/): add mobile-client assessment when mobile apps are in scope; web/backend verification alone does not cover the client.
- [OWASP API Security](https://owasp.org/projects/api-security-project): inform API abuse and authorization scenarios; a risk list is not exhaustive verification.
- [NIST Secure Software Development Framework](https://csrc.nist.gov/projects/ssdf): use secure development practices and record the adopted publication/version, distinguishing drafts from final publications.
- [GitHub security documentation](https://docs.github.com/en/code-security) and [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches): verify actual settings, bypasses, coverage, and feature availability.
- [Stripe webhook documentation](https://docs.stripe.com/webhooks): one provider example for signature verification, duplicate delivery, and event ordering. Use the official documentation for the actual provider, endpoint configuration, and API version; do not assume identical behavior across providers.
- [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) and [Google Play Developer Policy Center](https://play.google/developer-content-policy/): review current billing, privacy, account, and distribution requirements when applicable, including regional and effective-date differences. Use the existing [Apple checklist](../compliance/apple-app-store-checklist.md) and [Google Play checklist](../compliance/google-play-checklist.md).

Payment, tax, privacy, and sector obligations depend on jurisdictions, contracts, data, merchant model, and distribution. Qualified owners must consult current regulators, tax authorities, provider agreements, and platform rules for that scope and record their determination. This chapter deliberately provides no universal tax rate, legal deadline, service objective, or compliance claim.
