# Security control matrix

> Operational template; not a tested implementation or a compliance certification. Never include real credentials or customer data.

## Inputs and ownership
- System, scope, revision, owner, and assessment date: `[values]`
- Applicable policies, control framework/version, data classification, and threat model: `[references]`
- Assessment method, authorized access, and evidence sources: `[describe]`

## Steps
1. Select applicable controls and document scope and exclusions.
2. Map each requirement to an implementation and accountable owner.
3. Evaluate sanitized design and operating evidence; record untested controls as unknown.
4. Track gaps, remediation, verification, and review dates; escalate exceptions.

## Outputs
| Control ID / requirement | Implementation / scope | Owner | Status | Evidence / date | Gap, action and due date |
|---|---|---|---|---|---|
| `[id]` | `[description]` | `[role]` | `[implemented / partial / missing / unknown / not applicable]` | `[sanitized reference]` | `[action]` |

## Evidence and uncertainty
- Evidence provenance, assessment period, and limitations: `[describe]`
- Assumptions, untested controls, applicability rationale, and confidence: `[list]`
- Retest method and result for each remediation: `[reference]`

## Human approval gates
- Control and system owners approve mappings and remediation: `[role / decision / date]`
- Security/compliance owners approve applicable exceptions and residual risks: `[role / decision / expiration]`
- Obtain explicit authorization before active or production testing.
