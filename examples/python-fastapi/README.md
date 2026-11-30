# Python + FastAPI: adapting the manual

> **Illustrative operational guidance only.** This is not a tested reference
> implementation or a deployable app. Check the guidance against the selected
> Python, FastAPI, database, and deployment versions and your threat model.

This example adapts the [manual's lifecycle](../../README.md#engineering-lifecycle)
to an API: discover, design, implement, test, obtain human approval, release,
and learn. It does not assume a particular database, identity provider, or
hosting platform.

## Decide before generating code

- **API and consumers:** Define endpoints, authentication method, data
  classification, compatibility and versioning, error contract, and expected
  traffic. Decide whether generated OpenAPI documentation is publicly exposed.
- **Identity and authorization:** Choose the token/session issuer and map
  principals to roles, resources, and tenants. Enforce object-level access for
  every operation, not just endpoint-level authentication.
- **Persistence and concurrency:** Choose a database, transaction boundaries,
  migrations, and backup/recovery ownership. Decide where asynchronous I/O is
  needed; do not run blocking work on the event loop without an appropriate
  strategy. Specify background-job durability and idempotency if jobs are used.
- **Operations:** Choose environment separation, deployment topology, trusted
  proxy settings, secrets management, rate limits, and ownership of production
  access. Use synthetic data in nonproduction environments.

## Lifecycle and controls

1. **Scope and design.** Map inputs, trust boundaries, sensitive data, and
   abuse cases. Specify per-resource permissions and tenant isolation, request
   size and pagination limits, failure behavior, and measurable acceptance
   criteria. Review dependency and database choices before generating code.
2. **Implement and migrate.** Use FastAPI request and response models to
   validate input and constrain output; explicitly handle authorization and
   errors in server-side dependencies or service logic. Use parameterized
   database operations, short-lived transactions, and reviewed migrations.
   Do not rely on validation alone to authorize access. Keep secrets in the
   deployment's secret management, not source, images, or example files.
3. **Secure the boundary.** If using JWTs, verify signature, allowed algorithms,
   issuer, audience, expiry, and other claims required by the chosen identity
   protocol; do not trust unverified claims. Apply least-privilege database
   access, restrictive CORS where browsers are clients, appropriate CSRF
   protections for cookie-based authentication, and rate limits at an
   appropriate layer. Configure trusted proxies deliberately and avoid exposing
   stack traces, tokens, or sensitive request bodies in responses and logs.
4. **Verify.** Run the project's formatter/linter, type checks, and tests.
   Exercise request validation, authentication failures, expired or invalid
   tokens, and object-level access for anonymous users, owners, other users,
   and other tenants. Include direct API tests, concurrency and transaction
   failures, migration tests against an isolated database, and regression tests
   for fixed defects. Check generated API documentation against actual access
   rules and test critical paths with the real database engine when feasible.
5. **Release and operate.** Apply and verify migrations in staging first.
   Establish health checks, timeouts, structured logs with sensitive fields
   excluded, and alerts for errors, latency, saturation, and authentication
   failures. Document deployment rollback, database recovery, backup restoration,
   credential rotation, and incident ownership; test recovery before relying on it.

## Example AI prompt

> Help plan a FastAPI endpoint for **[describe operation, data, and actors]**.
> The Python and FastAPI versions, database, and authentication method are
> **[fill in]**. Identify validation and object-level authorization, tenant
> isolation, transactions, error handling, migration and operational risks.
> Propose tests including unauthorized and cross-tenant requests. State
> assumptions and do not invent test results, credentials, or infrastructure.
> Suggest incremental changes and verification commands for the actual
> repository; stop before production or privileged operations.

## Human gates and exit criteria

| Gate | Human decision | Evidence required to proceed |
| --- | --- | --- |
| Design | API and security owners approve the contract and access model. | Actors, data flows, permissions, limits, and unresolved risks are documented. |
| Pre-merge | A reviewer examines generated code, dependencies, and migrations. | Applicable checks pass, including negative authorization and validation tests; no secrets are present. |
| Release | The release owner approves deployment and database changes. | Staging checks pass, migration recovery is documented, and monitoring and incident ownership are ready. |
| Post-release | The operator confirms service health or initiates recovery. | Smoke checks and service signals meet agreed thresholds; exceptions and follow-up work have owners. |

These are suggested gates, not evidence that a particular project has met them.
