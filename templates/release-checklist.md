# Release checklist

> Operational template; not a tested implementation or release authorization. Do not include real credentials or customer data.

## Inputs and ownership
- Release / revision / artifact: `[values]` · Environment / window: `[values]`
- Release lead, operators, on-call, and contacts: `[roles]`
- Requirements, runbooks, change record, and authorized scope: `[references]`

## Steps
1. Confirm prerequisites and evidence against release criteria; mark unknowns rather than guessing.
2. Review deployment order, data migration, monitoring, communication, and rollback plan.
3. Obtain required approvals before deployment; record actual actions and results.
4. Verify health and critical journeys after deployment, monitor against thresholds, and close or roll back under the agreed authority.

## Outputs
| Check | Status: pass / fail / unknown / not applicable | Evidence / date | Owner / action |
|---|---|---|---|
| Tests and security checks | `[status]` | `[sanitized reference]` | `[role]` |
| Configuration and dependencies | `[status]` | `[reference]` | `[role]` |
| Backup, migration and restore/rollback readiness | `[status]` | `[reference]` | `[role]` |
| Monitoring, alerts, support and communications | `[status]` | `[reference]` | `[role]` |
| Post-deployment verification | `[status]` | `[reference]` | `[role]` |

- Deployment steps / operator: `[list]`
- Rollback trigger, decision-maker, steps, and data implications: `[describe]`

## Evidence and uncertainty
- Artifact provenance, test and exercise results, and timestamps: `[sanitized references]`
- Open blockers, unknowns, exceptions, and monitoring window: `[list]`

## Human approval gates
- Release, operations/on-call, security, and other applicable owners: `[role / decision / date]`
- Risk exceptions and rollback/closure decisions: `[authorized role / decision / date]`
