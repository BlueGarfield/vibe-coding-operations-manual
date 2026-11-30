# Rollback

Rollback restores an agreed safe service state; it may require more than redeploying an older artifact. The service owner decides whether rollback is safer than a forward fix.

## Prepare before release

1. Identify the last known-good artifact and configuration, owners, deployment steps, permissions, dependencies, and expected recovery time. Verify the artifact and recovery access are available.
2. Define measurable triggers, who can stop the rollout, communication channels, and who authorizes rollback. Practice in a representative environment when feasible.
3. Assess backward compatibility of schema and messages, feature flags, external side effects, and data written since release. Define migration recovery, backup restoration, reconciliation, and data-loss consequences; do not assume an old binary can read a new schema.

## Execute

4. Stop further rollout and notify the release owner and on-call team. Preserve relevant telemetry and record the time and affected version.
5. The authorized human selects rollback, forward fix, or incident escalation based on current conditions. Disable a feature or redeploy the known-good artifact using approved procedures; handle migrations and side effects according to the pre-reviewed plan.
6. Verify service health, business behavior, data integrity, and dependency compatibility. Reconcile affected transactions and communicate customer impact where needed. If recovery fails or risk grows, escalate to [incident management](incident-management.md).
7. Document the decision, actions, observed outcome, and follow-up. Do not retry the original release until the cause and updated plan are reviewed.

## Exit criteria and approval

- The service meets pre-agreed recovery checks, data reconciliation is complete or tracked, and monitoring is in place.
- The service owner approves the recovered state; an incident commander approves closure if an incident was declared. The release owner approves any subsequent redeployment.
