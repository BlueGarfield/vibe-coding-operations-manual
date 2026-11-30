# Feature development

## Procedure

1. The product owner defines the problem, users, acceptance criteria, constraints, and out-of-scope behavior. Identify impacted systems, data, and responsible humans.
2. Review architecture and trust boundaries. Update the [threat model](../security/threat-model.md), [privacy assessment](../security/data-privacy.md), and applicable store disclosures when the feature changes data or functionality.
3. Break work into reviewable changes. Use an agent only within an approved scope; give sanitized context and prohibit autonomous deployment or approval.
4. Implement with least privilege, input validation, error handling, accessibility, and appropriate observability. Review any new [dependencies](../security/dependency-security.md) before adoption.
5. Add tests for normal behavior, failure cases, authorization, privacy, and regression risks as applicable. Run relevant project checks; record commands, results, and any untested paths.
6. Review the diff and generated artifacts for correctness, secrets, licensing, and unintended scope. Link decisions and test evidence without claiming coverage not actually achieved.
7. Prepare rollout, monitoring, and rollback plans. Follow [production deployment](production-deployment.md); update documentation and user-facing disclosures as needed.

**Prompt:** “Implement the stated acceptance criteria within these files. Include negative authorization tests, list assumptions and commands run, and do not deploy or approve your own changes.”

## Exit criteria and approval

- Acceptance criteria and relevant tests pass, evidence is linked, risks and gaps are tracked, and rollout/rollback are prepared.
- A human reviewer approves the code; product and security/privacy owners approve applicable risks and behavior. The release owner separately authorizes deployment.
