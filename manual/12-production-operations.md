# 12 — Production operations and incidents

Operating a product means noticing problems, limiting harm, communicating clearly, and learning without inventing certainty. Define service ownership and an escalation route before relying on automation.

## Day-to-day operations

1. Name a primary and backup owner, a support contact, and a location for runbooks. List critical services, dependencies, and how to check their health.
2. Choose a small set of useful signals, such as failed requests, availability of critical journeys, and queue backlog where relevant. Set thresholds based on observed behavior and impact; avoid presenting example values as commitments.
3. Test alert routing and backup restoration in a safe environment. Record the test date, scope, result, and remaining gaps. An existing backup is not evidence that recovery works.
4. Control access to operational tools, review changes, and avoid putting sensitive data into tickets or logs. Review operational costs and capacity periodically.

## Incident workflow

```mermaid
flowchart TD
  A[Detect or receive report] --> B[Assess impact and appoint lead]
  B --> C[Contain using approved runbook]
  C --> D{Recovered?}
  D -- No --> E[Escalate and reassess]
  E --> C
  D -- Yes --> F[Verify recovery and communicate]
  F --> G[Review timeline and assign follow-ups]
```

Record what is known, what remains uncertain, the impact, and timestamps. The incident lead decides severity and communication cadence. Obtain human approval before consequential actions such as disabling accounts, changing access, deleting data, or initiating production recovery; use preapproved runbooks only within their documented authority. Escalate promptly if the situation exceeds that authority.

> Agent prompt: From these sanitized incident notes, draft a timeline, current impact, hypotheses clearly labeled as unconfirmed, next diagnostic steps, and a stakeholder update. Do not access production, execute commands, or include personal data. Identify decisions requiring an incident lead.

## Exit criteria

- The lead verifies the affected journey and relevant signals have recovered, or explicitly transfers ongoing monitoring to an owner.
- Stakeholders receive an appropriately scoped update; unresolved impact is not described as resolved.
- A review records evidence, contributing factors, uncertainties, and actionable follow-ups with owners and dates. Avoid blame and unsupported root-cause claims.
