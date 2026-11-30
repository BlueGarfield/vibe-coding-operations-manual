# Next.js + Supabase: adapting the manual

> **Illustrative operational guidance only.** This is not a tested reference
> implementation or a deployable app. Adapt and verify every decision for
> your project, versions, hosting environment, and threat model.

This example adapts the [manual's lifecycle](../../README.md#engineering-lifecycle)
to a Next.js web app using Supabase for data and authentication: discover,
design, implement, test, obtain human approval, release, and learn. It does not
claim that these checks have already passed.

## Decide before generating code

- **Rendering and trust boundary:** Choose App Router or Pages Router and
  identify what runs in the browser, on the server, or at the edge. Treat
  browser input and client-side checks as untrusted; enforce authorization at
  the data or server boundary.
- **Data access:** Decide which operations may use a browser Supabase client
  under Row Level Security (RLS), and which need a server-only operation.
  Inventory tables, ownership and tenant relationships, and permitted actions.
  Enable RLS and write policies explicitly for every exposed table; verify
  related views, functions, storage, and other exposed resources separately.
- **Identity:** Choose login and recovery methods, session lifetime, and
  callback URLs for each environment. Decide how server-side rendering obtains
  and refreshes sessions using the supported approach for the chosen versions.
  A session or a user ID supplied by the browser alone is not authorization.
- **Operations:** Choose separate development, staging, and production
  projects, migration and rollback ownership, and hosting/region requirements.
  Use synthetic data outside production. Define who may approve privileged
  operations and access production data.

## Lifecycle and controls

1. **Scope and design.** Document user journeys, data classification, tenant
   boundaries, abuse cases, and acceptance criteria. Map each read and write to
   an authenticated principal and an RLS policy or server-side authorization
   rule. Plan what happens when authorization, session refresh, or the database
   is unavailable.
2. **Build locally.** Follow the current Next.js and Supabase documentation for
   the selected versions. Track schema changes as reviewed migrations, not
   manual production edits. Validate inputs on the server, limit returned
   columns, handle errors without exposing sensitive details, and protect
   state-changing endpoints against applicable CSRF and replay risks.
3. **Configure securely.** Browser-exposed values such as a Supabase publishable
   key (or legacy anon key) are not secrets and must be protected by policies,
   not obscurity. Never put a secret/service-role key in client code or a
   public environment variable: it can bypass RLS. Keep privileged keys in
   server-only secret management, use them only when necessary, and rotate them
   if exposed. Review logs, build artifacts, and repository history for secrets.
   Avoid caching user-specific responses in shared caches; configure cookies,
   redirects, and allowed origins for the actual deployment.
4. **Verify.** With isolated test users and tenants, exercise each table and
   operation as anonymous, owner, another user, and privileged server context.
   Confirm denied reads and writes, including direct API calls that bypass the
   UI. Test login, logout, expiration, refresh, recovery, redirect validation,
   and access after role or membership changes. Test storage policies separately
   if files are used. Run the project's lint, type, unit, integration, and
   end-to-end checks; add regression tests for failures and migrations.
5. **Release and operate.** Apply migrations to staging first; verify forward
   migration and a documented recovery plan with representative data. Monitor
   authentication failures, authorization denials, errors, latency, and resource
   usage without logging tokens or sensitive payloads. Assign an incident owner,
   rollback criteria, backup restoration checks, and a way to revoke sessions
   or rotate credentials. Recheck policies when the schema or roles change.

## Example AI prompt

> Help plan a Next.js + Supabase feature for **[describe feature and data]**.
> Our chosen versions and deployment environment are **[fill in]**. Identify
> browser/server trust boundaries, tables and RLS policies, session handling,
> migration and rollback concerns, and tests for cross-user and cross-tenant
> access. State assumptions and uncertainties; do not invent test results,
> credentials, or project settings. Propose a small change and verification
> commands appropriate to the actual repository, then stop for human review
> before any production or privileged operation.

## Human gates and exit criteria

| Gate | Human decision | Evidence required to proceed |
| --- | --- | --- |
| Design | Product and security owners approve the data and access model. | Documented actors, policies, sensitive data, and failure cases; open risks have owners. |
| Pre-merge | A reviewer checks generated code, migrations, and policy changes. | Applicable automated checks pass; negative authorization tests cover the changed access paths; no secrets are present. |
| Release | The release owner authorizes deployment and migration. | Staging checks pass, recovery and monitoring are ready, and any exceptions are explicitly accepted. |
| Post-release | The operator confirms health or initiates rollback. | Smoke checks and monitored signals meet agreed thresholds; incidents and follow-up work have owners. |

These are suggested gates, not evidence that a particular project has met them.
