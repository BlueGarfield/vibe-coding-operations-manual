# 07 — Database and API

Data and interfaces outlive individual features. Design for explicit ownership, safe access, compatibility and recovery. Examples below are conceptual and do not prescribe a database, framework or deployment platform.

## Model data deliberately

1. Identify entities, relationships, ownership, retention and deletion requirements. Collect only data needed for the stated purpose.
2. Classify data and define who can read, create, update and delete it. Separate tenant or user ownership from identifiers supplied by clients.
3. Choose stable identifiers and enforce applicable uniqueness, required fields and referential integrity in the database as well as validating at the application boundary.
4. Define transaction boundaries and concurrency behavior. Decide what happens on retries and partial failure.
5. Index measured access patterns, keeping write cost and sensitive data exposure in mind. Use pagination with bounded limits for large lists.
6. Document backup, restore, retention and deletion procedures, including copies and logs. Test restoration in a safe environment.

Example model for the shift list in [product requirements](03-product-requirements.md): a shift has an identifier, organization identifier, title, start time and status. An authenticated coordinator can list only shifts belonging to organizations they are authorized to manage. The client-provided organization identifier is never proof of membership.

## Design an API contract

Specify the operation, input, output, error behavior, authorization and compatibility expectations before implementation. For example:

```text
GET /organizations/{organizationId}/open-shifts?limit=<bounded-number>
Authorization: authenticated coordinator with access to organizationId
Success: 200 with a paginated list of shift summaries
Invalid input: 400; unauthenticated: 401
Unauthorized: 403, or 404 when the policy intentionally hides existence
Failure: generic error response; diagnostic details stay in protected logs
```

Choose and document one unauthorized-resource policy consistently. Define maximum page size, ordering, cursor behavior and the response schema. Validate types, lengths, ranges and content on the server; use parameterized database queries rather than concatenating input. Restrict allowed methods and content types, use transport encryption, and apply rate limits appropriate to the threat model.

Authentication establishes identity; authorization decides whether that identity can perform an action on a specific resource. Enforce both on every protected request, including direct object access. Never rely on hidden UI controls or sequential identifiers for access control. Avoid logging tokens, credentials or sensitive request bodies.

## Safe schema and contract changes

```mermaid
flowchart LR
    P[Plan and approve] --> B[Verify backup and restore]
    B --> E[Expand: additive schema]
    E --> D[Deploy compatible readers and writers]
    D --> F[Backfill and verify]
    F --> S[Switch reads and observe]
    S --> A[Approve removal of old path]
    A --> C[Contract: remove old schema]
```

For a breaking change, document old and new clients, migration order and deprecation window. Use an expand–migrate–contract approach when both versions must coexist: add the new representation, deploy compatible code, backfill in bounded batches, verify data and behavior, switch traffic, then remove the old representation only after explicit approval. Ensure concurrent writes cannot leave the new representation stale, for example through a carefully tested dual-write or synchronization strategy.

Before any production migration, a human must approve the exact script, target, impact, deployment window, backup and recovery plan. Rehearse on representative synthetic or approved sanitized data. Test rollback **and** restore: a down migration may not recover deleted or transformed data. Stop and escalate if verification fails; do not automatically continue to destructive cleanup.

## Verification checklist

- Test valid and invalid inputs, authentication, cross-user and cross-tenant access, pagination boundaries, timeouts and dependency failures.
- Test duplicate requests, transactions and concurrent updates where relevant. Make retry semantics explicit; use idempotency keys for operations that require them.
- Verify migrations from the current schema, backfill correctness and compatibility with old and new application versions. Measure impact on realistic data volumes.
- Review secret handling, encryption, least-privilege database accounts, audit logging and retention. Audit logs should be access-controlled and avoid sensitive values.

## Reusable design prompt

```text
Design a data model and API for [feature] with [user roles and constraints].
Provide a contract, validation rules, resource-level authorization, error and
pagination behavior, concurrency and retry semantics, and data retention.
Propose an additive migration, backfill verification, compatibility window,
rollback and restore plan. Use synthetic examples only. Identify decisions and
production actions that require human approval; do not execute migrations.
```

## Exit criteria

- Data ownership, classifications, access rules, retention and API contract are documented.
- Tests cover authorization boundaries, invalid inputs, failure and concurrency risks appropriate to the feature.
- Migration and compatibility plans have been rehearsed; backup restoration and recovery responsibilities are verified.
- A human approves any production migration, access change or destructive cleanup after reviewing evidence.

## Further reading

- [OWASP: API Security Top 10](https://owasp.org/www-project-api-security/)
- [OWASP: SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OWASP: Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
