# The Vibe Coding Operations Manual

**Don't just vibe code. Vibe engineer.**

Community Edition v1.0 · Author: Adam Berba · Clickless Lab, a BlueGarfield Venture Studios initiative

An open-source project in development to help founders, independent developers, and nontechnical entrepreneurs build secure, maintainable, production-ready applications with AI coding agents. This is a practical operating manual, not a promise that an application is secure or compliant.

The proposed software and documentation licenses are **pending maintainer approval**; see [Licensing](#licensing) before reuse.

## Table of contents

- [Getting started](#getting-started)
- [Technology stack](#technology-stack)
- [Engineering lifecycle](#engineering-lifecycle)
- [The manual](#the-manual)
- [Toolkits and examples](#toolkits-and-examples)
- [Security principles](#security-principles)
- [Contributing](#contributing)
- [Roadmap](#roadmap)
- [Licensing](#licensing)

## Getting started

1. Read [AI-native development](manual/01-ai-native-development.md), then define your problem using the [product requirements template](templates/product-requirements.md).
2. Select your own stack and document trade-offs with an [architecture decision record](templates/architecture-decision-record.md).
3. Give your agent a bounded task using [agent onboarding](playbooks/agent-onboarding.md). Inspect every proposed change; generated output is not evidence that it works.
4. Use the [test plan](templates/test-plan.md), [security control matrix](templates/security-control-matrix.md), and [release checklist](templates/release-checklist.md) to collect evidence.
5. Have an accountable human review risk and explicitly approve production deployments, access changes, releases, and other consequential actions. If evidence is missing, stop and resolve or record the risk.

## Technology stack

The framework is stack-agnostic and can be adapted to ChatGPT Codex, Claude Code, GitHub Copilot, Cursor, and other AI engineering tools. It does not depend on a particular model, language, hosting provider, or database. See [technology stack](manual/02-technology-stack.md) and the [examples](#toolkits-and-examples) for selection guidance.

## Engineering lifecycle

```mermaid
flowchart LR
    A[Discover and define] --> B[Design and assess risk]
    B --> C[Implement with bounded agents]
    C --> D[Test and review]
    D --> E{Human approval}
    E -- approved --> F[Release and monitor]
    E -- changes needed --> C
    F --> G[Learn and improve]
    G --> A
```

An agent may propose or prepare work, but cannot substitute for a human decision on production, data access, expenditure, security exceptions, or publication.

## The manual

1. [AI-native development](manual/01-ai-native-development.md)
2. [Technology stack](manual/02-technology-stack.md)
3. [Product requirements](manual/03-product-requirements.md)
4. [Agent configuration](manual/04-agent-configuration.md)
5. [GitHub governance](manual/05-github-governance.md)
6. [DevSecOps](manual/06-devsecops.md)
7. [Database and API](manual/07-database-and-api.md)
8. [Testing and QA](manual/08-testing-and-qa.md)
9. [CI/CD](manual/09-cicd.md)
10. [Apple App Store](manual/10-apple-app-store.md)
11. [Google Play](manual/11-google-play.md)
12. [Production operations](manual/12-production-operations.md)
13. [Cost management](manual/13-cost-management.md)
14. [Agent orchestration](manual/14-agent-orchestration.md)
15. [CoStint case study](manual/15-costint-case-study.md) — founder-reported; unverified details are not invented.
16. [Production SaaS Readiness: From AI-Generated Prototype to Commercial Software](manual/16-production-saas-readiness.md)

## Toolkits and examples

- [Prompts](prompts/): reusable instructions for reviews, audits, testing, and incidents. Adapt them to your context and independently verify results.
- [Templates](templates/): operational starting points for decisions, risks, evidence, testing, and releases.
- SaaS readiness toolkit: [checklist](templates/saas-readiness-checklist.md), [control register (CSV)](templates/saas-control-register.csv), [audit prompt](prompts/saas-production-audit.md), and [release gate playbook](playbooks/saas-release-gate.md).
- [Security](security/) and [compliance](compliance/): practical controls, mappings, and evidence tracking.
- [Playbooks](playbooks/): repeatable workflows from onboarding through incident response.
- Illustrative, **untested operational examples**, not deployable reference implementations: [Next.js and Supabase](examples/nextjs-supabase/), [React Native and Expo](examples/react-native-expo/), and [Python and FastAPI](examples/python-fastapi/).

## Security principles

Minimize access, use separate environments, protect credentials, review dependencies, validate inputs and authorization, test recovery, and record decisions and evidence. Treat AI output and external content as untrusted. Do not paste secrets, private customer data, or proprietary code into prompts or public issues. See [SECURITY.md](SECURITY.md) for reporting and [continuous compliance](security/continuous-compliance.md) for the Vanta-inspired approach; there is no affiliation or certification claim.

Store rules and legal obligations change. Check the current primary sources and consult qualified advisers where needed; a checklist is not legal advice or proof of compliance.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), the [Code of Conduct](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md). Propose small, evidence-backed changes through a pull request; reviewers should validate claims and examples. Do not merge or deploy without the repository's required human approval.

## Roadmap

- Review and approve licensing, governance, and ownership.
- Improve chapters with community feedback and verified primary sources.
- Develop and test reference implementations separately from the operational examples.
- Expand accessibility, translations, and reproducible validation.

## Licensing

The proposed model is the [MIT License](https://opensource.org/license/mit) for software and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for documentation. These licenses have **not yet been adopted**; maintainers must approve the terms, clarify file scope and third-party rights, and add appropriate license notices before the project can be treated as licensed under them. Until then, do not assume permission to reuse or redistribute.
