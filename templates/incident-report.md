# Incident report

> Operational template; not a tested implementation or a substitute for an incident response policy. Exclude real credentials and customer data.

## Inputs and ownership
- Incident ID, service, severity, lead, and status: `[values]`
- Start, detection, mitigation, and resolution times with time zone: `[values or unknown]`
- Incident policy, affected systems, and authorized evidence sources: `[references]`

## Steps
1. Establish impact and timeline, assigning an incident lead and action owners.
2. Preserve sanitized evidence and record observations separately from hypotheses.
3. Document containment, recovery, communications, and the authority behind decisions.
4. Verify recovery, identify contributing factors when supported, and track follow-up through closure.

## Outputs
- Summary and user/business impact: `[describe or unknown]`
- Detection, containment, recovery, and verification: `[describe]`
- Cause and contributing factors: `[confirmed / suspected / unknown with rationale]`

| Time / zone | Event or decision | Owner | Evidence reference |
|---|---|---|---|
| `[time]` | `[observation or action]` | `[role]` | `[sanitized reference]` |

| Follow-up | Owner | Due date | Verification / status |
|---|---|---|---|
| `[action]` | `[role]` | `[date]` | `[reference / status]` |

## Evidence and uncertainty
- Evidence provenance, preservation location, and access restrictions: `[references]`
- Missing telemetry, unconfirmed hypotheses, unresolved impact, and open risks: `[list]`

## Human approval gates
- Incident lead approves operational decisions and closure under policy: `[role / decision / date]`
- Security, legal/privacy, communications, or other applicable owners approve notifications and exceptions: `[role / decision / date]`
