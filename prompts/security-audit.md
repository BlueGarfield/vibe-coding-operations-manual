# Security audit

> Reusable operational prompt; not a tested implementation or a security certification.

## Inputs
- Authorized scope, systems and revision, threat model, data classification, and trust boundaries: `[fill in]`
- Security requirements, relevant policies, prior findings, and available control evidence: `[fill in]`
- Test environment, permitted techniques, rules of engagement, and contacts: `[fill in]`

## Steps
1. Map assets, entry points, identities, privileges, data flows, and external dependencies.
2. Review authentication, authorization, input handling, session management, secret handling, encryption, logging, dependency and infrastructure controls against the stated requirements.
3. Trace representative sensitive flows and assess likely abuse paths using non-destructive, authorized checks. Avoid real credentials and customer data.
4. For each finding document preconditions, impact, likelihood, affected components, confidence, and a proportionate remediation and verification.
5. Identify missing controls and evidence, prioritize residual risk, and suggest owners and retest criteria.

## Output and evidence
Return a scope and method, prioritized findings, control status (implemented/partial/missing/unknown), remediation plan, and residual risks. Reference sanitized code locations, configuration, tests, or dated artifacts; distinguish verified observations from hypotheses.

## Uncertainty and approvals
List untested surfaces, access restrictions, assumptions, and evidence gaps; absence of findings is not assurance. Obtain explicit human authorization before active or disruptive testing, accessing sensitive environments, changes, disclosure, or accepting security risks.
