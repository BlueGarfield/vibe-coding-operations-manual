# Production deployment

Only an authorized human release owner may approve production deployment. Use the organization's change process and environment-specific procedures; this checklist does not replace them.

## Before deployment

1. Identify the service, environment, immutable artifact or commit, change owner, release window, dependencies, and customer impact. Confirm the artifact was built from reviewed source and is the one tested.
2. Review passing build, regression, security, and applicable privacy/store checks. Record gaps, scoped exceptions, approvers, and expiry; do not treat missing evidence as a pass.
3. Confirm deployment permissions, configuration, secret references, health checks, dashboards, on-call coverage, and communication plan. Do not print secret values.
4. Define rollout stages, success metrics, observation intervals, stop thresholds, and a tested [rollback](rollback.md) strategy. Assess database migrations, compatibility, backups, and irreversible external side effects.
5. Obtain explicit human release approval. For sensitive changes, include service, security, privacy, or change authority approval as appropriate.

## Deploy and observe

6. Deploy the approved artifact using the approved automation. Roll out gradually where feasible; verify health and business metrics at each stage. Stop if thresholds are breached or evidence is inconclusive.
7. If the stop criteria are met, notify the owner and execute the agreed rollback or incident plan. Do not continue merely to complete the rollout.
8. Record artifact identity, times, operator, approvals, outcomes, and links to logs and monitoring; monitor through the agreed observation period.

See [GitHub deployment environments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) for an example of protected deployment workflows; verify actual settings and plan availability.

## Exit criteria and approval

- The deployed artifact matches the approved build, health and business checks meet the predefined thresholds, and evidence and follow-ups are recorded.
- The release owner explicitly accepts the outcome or authorizes rollback; any residual risk is approved by its designated human owner.
