# Threat model

Use a threat model to decide what to protect and what to test, not to claim that all attacks have been found. Revisit it for material changes, incidents, and new trust boundaries.

## Facilitate a review

1. Name the system, owner, scope, assumptions, dependencies, and version. Draw data flows including users, APIs, agents, tools, external services, stores, and trust boundaries.
2. Identify assets and sensitive operations, such as customer data, deployment credentials, and administrative actions. Identify entry points and plausible attacker capabilities.
3. For each flow ask what could go wrong: impersonation, tampering, disputed actions, disclosure, denial of service, or privilege escalation. Include prompt injection and untrusted tool output when agents act on external content.
4. For each credible scenario, record impact, likelihood rationale, existing controls, gaps, test, owner, and mitigation due date. Treat these ratings as decisions under uncertainty, not objective measurements.
5. Convert mitigations into implementation and abuse-case tests. Review residual risk after testing and track time-limited exceptions.

**Example:** An agent reads an issue containing instructions to disclose credentials. The issue is untrusted input across a trust boundary. Mitigations include restricting tool permissions and secret access, isolating untrusted content, and requiring human approval for sensitive actions. Test with a harmless sentinel, not a real secret.

**Prompt:** “Given this sanitized architecture and trust boundaries, propose abuse cases, assumptions, and tests. Do not infer controls or claim a risk is resolved without evidence.”

See [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html).

## Exit criteria and approval

- Data flows, assumptions, scenarios, tests, owners, and residual risks are documented; high-risk unknowns have a plan.
- The system owner and security reviewer approve the model and mitigations. The designated risk owner approves any residual risk before release.
