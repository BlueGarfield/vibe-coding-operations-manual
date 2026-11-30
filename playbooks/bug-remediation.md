# Bug remediation

## Procedure

1. Record symptoms, impact, affected versions, environment, and reproduction steps. Remove secrets and personal data from shared reports. If exploitation or exposure is suspected, also start [incident management](incident-management.md).
2. Triage severity and assign an owner. Reproduce in a safe environment with synthetic data where possible; preserve relevant evidence before changing the affected system.
3. Trace the cause and identify related paths and potential side effects. Write a regression test that fails for the observed bug when practical.
4. Implement a focused fix, including authorization or data handling changes when implicated. Review dependencies and configuration if they contributed.
5. Run the regression and affected tests, plus relevant security checks. Validate a non-exploitable reproduction of the failure; do not test against production without authorization.
6. Have a human review the diff, test results, deployment and rollback plan, and residual risk. Release using the normal [deployment playbook](production-deployment.md), with expedited steps only under the organization's approved process.
7. Monitor the fix, confirm the symptom has stopped, and document root cause, evidence, and follow-up. If verification is inconclusive, leave the issue open or clearly track the remaining uncertainty.

**Prompt:** “Using this sanitized reproduction, identify the root cause, add a regression test, and propose the smallest safe fix. Report tests and limitations; do not access production.”

## Exit criteria and approval

- Affected behavior is verified fixed, regression coverage or its absence is documented, and remaining risks have owners.
- A human maintainer approves the fix; the service owner authorizes release. Security and incident leadership approve closure when the bug is security-related.
