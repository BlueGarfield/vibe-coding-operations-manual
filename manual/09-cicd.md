# 09 — Continuous integration and delivery

Continuous integration (CI) checks changes in a repeatable environment. Continuous delivery prepares a tested artifact for release; it does not mean an agent can approve deployment. A release needs a named human owner, an observable result, and a recovery plan.

## Build the pipeline

1. Select the repository events that trigger checks and the environments they may access. Run untrusted changes without production credentials or privileged deployment permissions.
2. Install from the project's locked dependencies where available, then run relevant lint, build, and automated tests. Include the checks agreed in [testing and QA](08-testing-and-qa.md). Keep logs free of credentials and unnecessary personal data.
3. Produce an identifiable artifact tied to the source revision. Record the command, environment, results, and artifact identifier; don't describe skipped or failing checks as passes.
4. Limit access to CI secrets and deployment permissions. Review third-party actions, dependencies, and agent-suggested commands before adding them. If a credential is exposed, contain and rotate it rather than merely deleting the string.
5. Rehearse release in a representative non-production environment. Test configuration, service health, and a minimal user journey with test accounts.

## Release safely

Identify the exact artifact, target environment, release owner, change summary, and release window. Document a pause and rollback or roll-forward plan. For migrations, assess compatibility, backup restoration, and potential data loss separately: reverting application code does not necessarily undo data changes. Set a monitoring window, named observer, and specific conditions for stopping.

Obtain explicit human approval for the specific production deployment, migration, or rollback. Confirm the target and artifact again, then use the project's documented mechanism. If staged rollout is available, begin with a small exposure and observe against the agreed criteria before expanding. Record timestamps, observations, and decisions. Stop when results are unexpected.

> Agent prompt: Draft a CI and release plan for revision `<revision>` and environment `<environment>` from the supplied repository conventions and test results. Include permissions, prerequisites, validation, failure signals, rollback limitations, and an approval checkpoint. Mark missing information as unknown. Do not execute deployments, alter infrastructure, or access production data.

## Exit criteria

- The release candidate's checks, artifact, known risks, and target environment are recorded.
- A human approves any production action and the deployed artifact is verified; an agent does not waive a failed gate.
- Smoke checks and monitoring observations are recorded, and any recovery or follow-up has an owner.
