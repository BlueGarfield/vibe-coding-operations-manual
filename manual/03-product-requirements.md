# 03 — Product requirements

Good implementation starts with a problem worth solving. An AI agent can structure ideas and identify gaps, but it cannot validate that a user need or business claim is real without evidence. Label generated assumptions as assumptions.

## From problem to slice

1. Name the user and their situation. Describe the friction without assuming a solution.
2. Define a desired outcome and a measurable signal. Specify a baseline or a plan to measure one, a target and a review date.
3. Record evidence and unknowns. Interview or observe users with appropriate consent; avoid putting identifying information in prompts.
4. List constraints: accessibility, privacy, security, time, integrations and operating environment.
5. Rank work by user value, risk and dependencies. Choose the smallest end-to-end slice that can be demonstrated and safely released.
6. Write acceptance criteria as observable behavior, including unauthorized access, empty states and failures.

Example:

| Field | Example |
| --- | --- |
| User and problem | A volunteer coordinator cannot easily see which shifts need coverage. |
| Outcome | Find uncovered shifts without reading several messages. |
| Signal | In a consented usability test, participants locate an uncovered shift in under two minutes; record the starting baseline. |
| First slice | Authorized coordinator views an ordered list of open shifts; no scheduling or notifications yet. |
| Assumptions | Coordinators already have accounts; the list is small enough to paginate. Verify both. |

## Acceptance criteria and risks

Write criteria that a reviewer can test without interpreting the implementation. For the example slice:

- Given an authorized coordinator and open shifts, the list shows each shift's date and title in date order.
- Given no open shifts, the page presents an understandable empty state.
- Given an unauthenticated or unauthorized request, the system does not disclose shift data.
- If loading fails, the user sees a useful error and can retry; sensitive details are not shown.

Maintain a lightweight risk register: risk, likelihood/impact, mitigation, owner and decision date. Record dependencies, decision alternatives and reversibility. Escalate sensitive data, security controls or production operations to the relevant human owner before starting the affected work.

## Break down and sequence

Split work into vertical slices rather than one task per technical layer. For each task record:

```text
Outcome: [observable change for a user]
In scope / out of scope: [...]
Acceptance criteria: [...]
Dependencies and assumptions: [...]
Security and privacy considerations: [...]
Validation: [specific checks and manual scenarios]
Approval: [who must approve which action]
```

Include a deployment and rollback task when the slice changes a running system. Prefer a small reversible change over a large speculative build. Revisit priorities when evidence changes.

## Reusable planning prompt

```text
Help break down this problem: [problem and evidence].
Users: [roles]. Constraints: [accessibility, privacy, environment].
Produce a small end-to-end first slice, testable acceptance criteria,
assumptions to validate, risks, dependencies, and a rollback consideration.
Include unauthorized and failure cases. Do not invent research findings
or claim an assumption is validated. Identify decisions needing a human.
```

Review the output with stakeholders. An AI-generated backlog is a draft, not permission to build or deploy.

## Exit criteria

- A named owner has accepted the problem, first slice and measurable outcome.
- Criteria cover success, empty, failure and access-control cases.
- Assumptions have an owner and validation plan; risks and dependencies are visible.
- Sensitive or irreversible work has an explicit approval path and recovery plan.

## Further reading

- [GitHub: Planning and tracking with Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects)
- [OWASP: Threat Modeling](https://owasp.org/www-community/Threat_Modeling)
