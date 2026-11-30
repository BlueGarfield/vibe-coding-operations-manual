# Secrets management

Treat passwords, private keys, tokens, signing keys, and recovery codes as secrets. Never put real values in source, prompts, tickets, screenshots, logs, or this manual.

## Procedure

1. Inventory each secret by identifier, owner, purpose, environments, consumers, privileges, expiration, and rotation/revocation method. Keep values only in an approved secrets manager.
2. Prefer short-lived, narrowly scoped credentials and workload identity over long-lived shared keys. Separate development, test, and production; restrict who and what can read each secret.
3. Inject secrets at runtime through the platform's approved integration. Do not pass them as command-line arguments or echo them; avoid exposing them to untrusted pull-request code or agent tools.
4. Enable and review appropriate secret scanning and push protection where available. Check configuration and repository/plan coverage rather than assuming every secret type is detected. See [GitHub secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning) and [push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection).
5. Rotate on the organization's approved schedule and after suspected exposure. Test rotation and rollback without copying values into evidence. Record the secret identifier, time, owner, and outcome, not the value.

## Suspected exposure

Treat the credential as compromised: restrict access and revoke or rotate it at the issuer, investigate usage and affected systems, and follow [incident management](../playbooks/incident-management.md). Removing a commit or deleting a file is not revocation. Coordinate history cleanup and notification with incident responders; preserve necessary evidence securely.

**Safe prompt:** “Review this configuration for references to environment variable names and suggest least-privilege scopes. Do not request or output secret values.” Use placeholders such as `<SECRET_REFERENCE>`, never realistic credentials.

## Exit criteria and approval

- The owner verifies consumers work after rotation, old credentials are revoked, and alerts and access are reviewed; unresolved exposure is tracked.
- A security owner approves the handling and any exception; a production service owner approves changes affecting availability.
