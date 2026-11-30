# 05 — GitHub governance

GitHub can support an auditable collaboration process, but repository settings do not replace accountable people. Decide who owns the repository, reviews changes and can administer settings; grant the minimum permissions required and review access regularly.

## Set up the repository

1. Document purpose, maintainers, contribution and security reporting paths, and an appropriate license.
2. Organize work in issues with acceptance criteria, risk and an owner. Avoid placing secrets or sensitive personal data in issues, pull requests or logs.
3. Use a branch for each coherent change. Protect important branches with rules or rulesets appropriate to the repository: require reviews and relevant checks, restrict direct changes and specify who may bypass rules.
4. Define reviewer ownership for sensitive paths and require independent review where feasible. Decide how conflicts of interest, emergency changes and exceptions are handled.
5. Restrict administrator privileges, use strong authentication and regularly review collaborator, integration and automation permissions.
6. Configure appropriate dependency, code and secret scanning features when available; verify coverage and ownership of findings. Availability and configuration depend on the repository and GitHub plan.

## Pull request workflow

```mermaid
flowchart LR
    I[Issue and acceptance criteria] --> B[Branch and implement]
    B --> P[Pull request with evidence]
    P --> C[Required checks]
    C --> R{Human review}
    R -- Revise --> B
    R -- Approve --> M[Merge under repository policy]
    M --> D[Separate approved release]
```

In the pull request describe the problem, scope, user-visible behavior, tests actually run, security impact, migration or rollback considerations and outstanding risks. Review the diff, including configuration and deleted code. Trace authorization and data handling, assess dependencies, and inspect failure cases. An agent summary or green check does not replace human review.

Approving a pull request does not automatically authorize production deployment, changes to privileges or destructive migrations. An authorized human must approve those actions separately according to policy. Document emergency bypasses and follow up on them.

## Reusable review prompt

```text
Review [pull request or diff] against [acceptance criteria]. Identify concrete
correctness, security, accessibility and regression risks with file locations
and a reproducible scenario. Separate confirmed findings from hypotheses.
Do not modify files or claim tests passed unless you ran them. Identify any
change requiring human approval before merge or release.
```

## Exit criteria

- Owners, permissions, branch protections, required checks and exception paths are documented.
- The change has a linked purpose, reviewable diff and accurate verification evidence.
- A human has reviewed behavior, dependencies and unresolved risks.
- Merge and release approvals follow their respective policies.

## Further reading

- [GitHub: About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [GitHub: About pull request reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews)
- [GitHub: About secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning)
