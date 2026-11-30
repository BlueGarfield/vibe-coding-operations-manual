# 02 — Technology stack

Select technology for the problem and the team, not because an agent can generate it quickly. A stack is a set of choices across user interfaces, services, data storage, deployment and operations; this manual does not require specific vendors or languages.

## Make a decision

1. List requirements and constraints: expected workload, accessibility, data sensitivity, integrations, supported environments, budget and team skills.
2. Identify existing systems and compatibility obligations. Prefer established, supported components when they meet the need.
3. Compare a small number of alternatives against the same criteria, including learning curve, maintainability, observability, portability, operational cost, license and security support.
4. Prototype the highest-risk integration with synthetic data. Measure only what the prototype actually demonstrates.
5. Record the decision, trade-offs, assumptions, owner and a date or trigger for reassessment. An agent's recommendation is a hypothesis, not a procurement or security approval.

Example decision record:

```text
Decision: Choose [option] for [need].
Alternatives: [options and reasons].
Evidence: [prototype results, support and license review].
Trade-offs: [operational burden, compatibility, cost assumptions].
Risks and mitigations: [risk, owner, action].
Review trigger: [changed requirement or date].
```

## Build a reproducible workspace

Document prerequisites, supported runtime versions, setup, run and test commands, configuration keys and troubleshooting. Pin tools and dependencies where supported, and maintain a lockfile where appropriate. Verify the instructions from a clean checkout. Separate local, test, staging and production configuration; use synthetic or explicitly approved sanitized data outside production.

Provide a configuration template with placeholders only. Store actual credentials in an approved secret manager, limit access and rotate exposed values. Before adding a dependency, review its purpose, exact identity and version, license, maintainers and known advisories, including relevant transitive dependencies. Use the ecosystem's package manager and document material decisions.

```text
APP_ENV=development
DATABASE_URL=<supply-a-local-test-database-url>
SERVICE_TOKEN=<retrieve-from-approved-secret-store>
```

These are placeholders, not usable credentials. Do not copy production values into templates, prompts or logs.

## Approval gate

A human must approve access rights, production configuration and exceptions to dependency or licensing policy. Inspect commands before executing installations, infrastructure changes or destructive operations; dependency installation scripts can run code. A test environment should have limited credentials and should not be assumed safe merely because it is non-production.

## Reusable prompt

```text
Compare [options] for [user need] using [constraints and existing systems].
Provide a decision matrix, operational and security trade-offs, assumptions,
unknowns and a small prototype plan using synthetic data. Do not invent
benchmark results, install dependencies or access production. Flag decisions
that require human approval.
```

## Exit criteria

- The selected stack and alternatives are documented against actual requirements.
- Setup and validation instructions are reproducible, with limitations recorded.
- Configuration is separated by environment and templates contain no real secrets.
- Dependencies and production-access decisions have required human approval.

## Further reading

- [GitHub: About the dependency graph](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-the-dependency-graph)
- [OWASP: Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
