# Access control

Access is a decision about a specific identity, resource, action, and context. Deny by default, enforce authorization on the server, and grant the least privilege needed for a bounded task.

## Operating procedure

1. Inventory human, service, and agent identities and the resources they can reach. Assign an accountable human owner to every non-human identity.
2. Define roles and permitted actions; separate development, staging, and production. Avoid shared accounts and standing administrative access where practical. Require strong authentication, including MFA where supported and appropriate.
3. Require a documented request, business purpose, scope, duration, and owner approval before granting access. Use temporary elevation for sensitive actions and log its use. A coding agent receives only the repositories, tools, data, and credentials needed for its task.
4. Enforce object-level authorization for every request, not just at the UI or route level. Test cross-user and cross-tenant access, administrative actions, and revoked sessions.
5. Review actual grants against current responsibilities on a risk-based schedule and after role changes. Remove access promptly on departure or when no longer needed; check service credentials and active sessions as well.
6. Record exceptions, compensating controls, owner, expiry, and review date; alert on sensitive access changes and investigate anomalies.

**Example:** A support role may view a customer's case but not export all customer records. A test should attempt to fetch another tenant's case using that role and confirm denial without disclosing the record.

See [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) and [GitHub repository roles](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization).

## Exit criteria and approval

- A resource owner verifies the grant and expiry; security reviews sensitive or exceptional access. Negative authorization tests and a record of the decision are available.
- The designated human approver authorizes production privilege changes; agents cannot approve their own access.
