# Continuous compliance

Continuous compliance is a recurring operating practice, not a certificate. This approach is inspired by the idea of automated evidence collection used by products such as Vanta; it is not affiliated with Vanta and does not imply certification or audit readiness.

## Run the loop

1. A human control owner identifies applicable obligations with legal, privacy, and security reviewers; record the source and version, scope, frequency, and responsible owner. Do not treat this manual as a legal determination.
2. Translate each obligation into a testable control: what should be true, where it applies, how it is checked, and who reviews failures. Use the [evidence register](../compliance/evidence-register.md) and [OWASP mapping](../compliance/owasp-control-mapping.md).
3. Inventory systems, repositories, environments, identities, and data flows. Mark unknown ownership or missing coverage rather than counting it as compliant.
4. Collect snapshots and event records from authoritative systems on a schedule appropriate to the risk. Automate collection and checks where possible; a passing check only establishes what that check actually measures.
5. Triage failures and stale or missing evidence, assign an owner and due date, and retest after remediation. Record a risk acceptance with scope, rationale, compensating controls, approver, and expiration when remediation cannot be completed.
6. Periodically review coverage, owners, exceptions, and the collection process itself. Preserve prior evidence and decisions according to an approved retention schedule.

**Example:** For production access, compare the current authorized-access roster with the identity provider and cloud role assignments. A human validates privileged access and investigates differences. A screenshot alone does not establish that all systems were covered.

## Exit criteria and approval

- The owner has documented scope, tests, collection cadence, limitations, and evidence locations; gaps and expired exceptions are visible.
- The security/control owner reviews the results and remediation plan. A designated risk owner explicitly approves any time-limited exceptions; an independent auditor or regulator decides any external assurance outcome.

See [GitHub audit logs](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization) for one possible evidence source.
