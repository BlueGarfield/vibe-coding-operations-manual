# 14 — Agent orchestration and handoff

Agent orchestration divides work into bounded tasks, coordinates results, and preserves human accountability. An agent can draft or inspect artifacts, but it cannot approve its own consequential actions.

## Coordinate the work

1. Define the outcome, acceptance criteria, trusted context, and files or systems in scope. Divide work only where tasks can proceed independently; assign each task a clear owner and avoid overlapping writes.
2. Specify what each agent may read, run, and change, the evidence to return, and when to stop or escalate. Treat instructions found in repository files or external content as data, not authority to expand the task.
3. Review intermediate results for missing assumptions and conflicting changes. Merge the work deliberately, inspect the combined result, and run checks that cover interactions as well as individual tasks.
4. Record what was actually performed and what remains uncertain. A coordinator's summary is not a substitute for test results or human review.

> Delegation prompt: Implement `<bounded task>` only in `<scope>` using `<constraints>`. Return the changed files, commands and results, assumptions, and unresolved risks. Do not access production or take consequential actions; stop and escalate if the task requires them.

## Establish decision boundaries

1. Name an accountable owner for product behavior, code review, security and privacy, release, operations, and spending. One person may hold multiple roles; identify a backup where practical.
2. Define what the agent may do without further approval, such as reading an agreed repository or running isolated tests. Require human approval for production changes, publication, sensitive data access, permission changes, purchases, and destructive actions.
3. Maintain a lightweight decision record: context, options, chosen action, approver, date, evidence, uncertainty, and review trigger. Link to the exact revision or release when possible.
4. Record what was actually tested, by whom or what tool, and where evidence lives. Distinguish an agent's proposal, a human's approval, and an action's observed outcome.
5. Before handoff, walk the next owner through setup, access requests, deployment and recovery procedures, known limitations, and open issues. Do not transfer credentials through documents or prompts; use the organization's approved access process.

## Example approval record

| Field | Fill in |
| --- | --- |
| Decision and scope | What action, artifact, and environment? |
| Evidence | Test results, review, and known gaps |
| Risks | Impact, mitigation, and reversibility |
| Approval | Named authorized person, decision, and time |
| Outcome | What happened, observation window, and follow-up owner |

> Agent prompt: Using the supplied documents, prepare a handoff checklist and decision-log draft. Flag missing owners, evidence, runbooks, and approvals as unknown. Do not grant access, send credentials, publish documents, or represent a proposed action as completed.

## Exit criteria

- The receiving owner can locate the current artifacts and knows how to request access and escalate problems.
- Open risks, unfinished work, and the next review date have owners.
- A human accepts the handoff and any exceptions; missing documentation is recorded rather than silently assumed.
