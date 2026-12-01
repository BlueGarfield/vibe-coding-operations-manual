# 06 — DevSecOps

Build security, quality and operations into each change rather than treating them as a final scan. Tests and scanners provide evidence, not proof of correctness. A human must interpret results and accept residual risk.

## Plan checks around risk

| Level | Purpose | Example |
| --- | --- | --- |
| Static and supply chain | Detect style, type, vulnerable dependency or known security issues. | Run configured linters and dependency and secret scanners. |
| Unit | Check a small rule in isolation. | Reject a date range whose end precedes its start. |
| Integration | Exercise boundaries between components. | Reject access to another user's record against a test database. |
| End-to-end | Exercise a critical user journey in a safe environment. | Sign in as a test user and find an open shift. |
| Manual | Assess qualities automated checks may miss. | Navigate with a keyboard and inspect error messages. |

Use synthetic fixtures and isolated test services. Keep tests repeatable: control time, randomness and external dependencies where possible. Cover normal operation, invalid input, boundaries, empty data, unauthorized access, dependency failures and recovery. Include accessibility, privacy, performance and compatibility where relevant.

## Build and release pipeline

1. Run focused checks during development and required checks on the proposed change. Record commands, environment and results, including skipped checks and reasons.
2. Build reproducible artifacts where practical. Restrict workflow permissions, protect credentials and review third-party actions or build steps before use.
3. Review scan findings and false-positive decisions with an authorized human. Do not silently weaken tests or suppress findings merely to make a pipeline green.
4. Rehearse deployment, migration and rollback in an appropriate test environment. Check backup restoration for changes that may lose data.
5. Obtain explicit human approval for production deployment and other sensitive operations. Identify the exact artifact, target, impact, monitoring and recovery owner.
6. Deploy, observe health and user-facing signals, and stop or roll back according to the agreed criteria. Record incidents and follow-up actions.

```mermaid
flowchart LR
    C[Change] --> T[Test and scan]
    T --> R[Human review of evidence]
    R --> A[Human production approval]
    A --> D[Deploy]
    D --> M[Monitor]
    M -->|Failure threshold| B[Rollback or recovery]
```

CI is an independent repeat of checks, not a production approval. Protect test credentials and avoid logging sensitive fixtures or responses. A leaked secret must be revoked or rotated through the provider and assessed under the incident process; deleting it from the latest file alone does not remove it from history, logs or caches.

## Reusable test and release prompt

```text
For [feature] and criteria [criteria], propose a risk-based test matrix:
normal, boundary, invalid, unauthorized, failure and recovery cases. Identify
automated and manual checks, security scans, deployment monitoring and
rollback conditions. Use synthetic data. Run only [approved commands] and
report exact results and checks not run. Do not deploy or change credentials.
```

## Exit criteria

- Critical acceptance criteria have checks or documented gaps with owners.
- Applicable tests, scans and manual scenarios have recorded results.
- Failures are resolved or explicitly accepted by the responsible human with follow-up.
- Production approval, monitoring, rollback and recovery ownership are established.

## Further reading

- [GitHub: Building and testing with GitHub Actions](https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing)
- [GitHub: Security hardening for GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
- [OWASP: Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)

For a SaaS release, accept only nonblocking residual risks under the [Chapter 16 release gates](16-production-saas-readiness.md#four-release-decision-gates); unresolved release-blocking controls remain NO-GO regardless of risk acceptance.
