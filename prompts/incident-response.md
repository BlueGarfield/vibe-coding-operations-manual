# Incident response

> Reusable operational prompt; not a tested implementation or a replacement for an organization's incident plan.

## Inputs
- Current symptoms, discovery time and time zone, affected service, severity criteria, and incident lead: `[fill in]`
- Available telemetry, recent changes, runbooks, contacts, and communication channels: `[fill in]`
- Authorized actions, escalation policy, and evidence preservation requirements: `[fill in]`

## Steps
1. Establish an incident lead, timeline, affected scope, and current user impact; escalate per policy.
2. Collect and preserve sanitized evidence with timestamps and provenance; distinguish facts from hypotheses and avoid unnecessary access to sensitive data.
3. Develop containment and recovery options with expected impact, dependencies, and rollback plans. Follow the established emergency authorization process before action.
4. Coordinate communications, track decisions and actions with owners, and monitor recovery against agreed indicators.
5. Confirm stabilization with the incident lead; arrange follow-up, root-cause analysis, and corrective actions without prematurely declaring a cause.

## Output and evidence
Maintain a timestamped timeline, impact and status summary, hypotheses, evidence references, decisions and approvals, action owners, communications, and recovery verification. Sanitize logs and reports; do not include credentials or customer data.

## Uncertainty and approvals
Explicitly mark unknown impact, unconfirmed causes, missing telemetry, and open risks. The incident lead and designated operators authorize containment, production changes, external notifications, closure, and risk acceptance according to policy; emergency authority must be recorded, not assumed.
