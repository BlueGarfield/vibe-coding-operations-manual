# Dependency security

Dependencies include direct and transitive packages, build tools, container images, and CI actions. Their security and license status can change after installation.

## Before adoption and throughout use

1. Identify the package, exact version or immutable revision, source, maintainer, license, purpose, and alternatives. Review maintenance signals and the requested permissions; a popular package is not automatically safe.
2. Review known advisories for the exact version and ecosystem, including transitive dependencies. Check exploitability in the actual deployment and available fixed versions. Consult the [GitHub Advisory Database](https://github.com/advisories); absence of an advisory is not proof of safety.
3. Pin or lock dependencies using the ecosystem's supported mechanism; use trusted registries and integrity verification where available. Pin CI actions to an immutable commit SHA where feasible. Review lockfile and generated changes.
4. Enable suitable dependency inventory and alerts, assign an owner, and regularly review updates. See [GitHub Dependabot alerts](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-alerts) and [secure use of GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions).
5. Prioritize a finding by exposure, affected versions, reachable functionality, and impact. Upgrade or mitigate, run relevant tests and scans, and record the resolution. For deferral, document a risk owner, compensating controls, and expiry.

**Example:** An alert names a vulnerable transitive package. Inspect the lockfile and dependency path, determine whether the affected code is reachable, update the parent package or apply a supported override, and test the resulting build. Do not dismiss solely because the package is indirect.

## Exit criteria and approval

- Inventory and lockfile reflect the deployed artifacts; alerts are resolved or have documented time-bound exceptions, with validation results recorded.
- A human maintainer approves adoption and upgrades; the security/risk owner approves exceptions, and the release owner approves production deployment.

For a SaaS release, apply the [Chapter 16 release gates](../manual/16-production-saas-readiness.md#four-release-decision-gates). Risk acceptance covers only nonblocking residual findings; an unresolved release-blocking dependency finding or unknown critical coverage remains NO-GO.
