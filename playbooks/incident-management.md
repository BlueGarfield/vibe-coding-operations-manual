# Incident management

Use the organization's incident contacts and legal obligations; this playbook supplies an operational baseline, not a notification deadline or legal determination.

## Respond

1. Detect and triage: record time, reporter, symptoms, affected systems, and potential impact. Assign an incident commander and severity under the organization's process; establish an appropriate secure communication channel.
2. Contain: limit ongoing harm while preserving evidence. For an exposed credential, revoke or rotate it at the issuer and examine usage; deleting it from a file is not enough. Coordinate containment with service owners to avoid unnecessary loss of evidence or availability.
3. Investigate: preserve relevant logs, artifact identities, timestamps, access records, and chain of custody in access-controlled storage. Record uncertainty, scope, and actions; avoid copying secrets or personal data into general channels.
4. Engage security, service, privacy/legal, communications, and leadership as appropriate. Privacy/legal owners assess whether and when notifications are required. Only authorized humans communicate externally.
5. Eradicate and recover: remediate the cause, validate fixes, restore service or [roll back](rollback.md), and monitor for recurrence. Document decisions, side effects, and residual risk.
6. Close and learn: confirm ownership of follow-up items, conduct a blameless review, and update controls, tests, runbooks, and evidence. Keep incident records according to the approved retention and legal-hold policy.

**Initial handoff:** “Observed at `<time>`; affected service `<service>`; current impact `<known/unknown>`; containment `<action>`; incident commander `<role>`; next update `<time>`.” These are placeholders, not actual incident records.

## Exit criteria and approval

- Containment, recovery, monitoring, impact assessment, and assigned follow-ups are documented; unresolved uncertainty is explicit.
- The human incident commander and service owner approve closure. Security and privacy/legal owners approve their respective assessments and any required notification decisions.
