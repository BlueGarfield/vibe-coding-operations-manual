# 08 — Testing and quality assurance

Tests are evidence about specific behavior, not proof that an application is safe. Agree on the user journeys and risks before asking an agent to generate tests; review the assertions as carefully as the implementation.

## Plan the evidence

1. List critical journeys (for example: sign in, create an item, pay, and recover access), including failure and cancellation paths. Record the expected result and the person who will accept it.
2. Map each risk to the cheapest useful check: unit tests for business rules, integration tests for boundaries such as a database or payment provider, and a small number of end-to-end tests for complete journeys. Include accessibility, privacy, security, and performance checks where relevant.
3. Use isolated test accounts and synthetic data. Never copy production secrets or real customer data into prompts, logs, screenshots, or shared test fixtures.
4. Make failures observable: save the command, environment, commit, result, and relevant sanitized logs. A test that passes only after retries is not a clean pass; investigate the flake.
5. Test on representative devices, screen sizes, browsers, and network conditions chosen for the product. Include keyboard-only navigation, screen-reader labels, error messages, and recovery after interruption.

### Example acceptance table

| Journey | Check | Expected evidence |
| --- | --- | --- |
| Save a draft | Submit valid and invalid input; reload | Valid draft persists; invalid input has a useful error and no partial save |
| Lose connection | Interrupt the request, then retry | User sees a recoverable state; no duplicate action after retry |
| Change account | Sign out and sign in as another test user | No prior user's private data is visible |

These are examples, not claims about any particular application. Define expected behavior with the product owner, especially for duplicate or partial operations.

## Work with an agent

> Given these acceptance criteria and repository conventions, propose a test matrix for normal, boundary, failure, authorization, and accessibility cases. Identify missing specifications. Add focused tests using existing tools; do not contact production or use real personal data. Show the commands, results, and any untested risks. Do not change the expected behavior to make tests pass without asking.

Review the proposed matrix before execution. Inspect test setup and assertions for false positives, mocks that hide integration failures, and tests that merely repeat the implementation. Run the smallest relevant suite first, then the agreed release checks. Record manual checks and their results alongside automated results; do not mark a check passed if it was not run.

## Exit criteria

- Critical journeys and failure cases have named owners and recorded results on the release candidate.
- Relevant automated checks pass, and representative manual and accessibility checks are recorded.
- Failures and untested areas are fixed or explicitly accepted by the responsible human, with a follow-up owner and date. A human approves release; an agent does not waive a failed gate.

For a SaaS release, acceptance of nonblocking residual risks follows the [Chapter 16 release gates](16-production-saas-readiness.md#four-release-decision-gates). A critical failed or unverified release-blocking control remains NO-GO; human risk acceptance does not waive it.
