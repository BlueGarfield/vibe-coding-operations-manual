# App store readiness

> Reusable operational prompt; not a tested implementation or a guarantee of store approval.

## Inputs
- App, version, supported devices and regions, store(s), and intended submission date: `[fill in]`
- Current applicable store policies and links with retrieval dates, privacy disclosures, permissions, and monetization model: `[fill in]`
- Build, signing and distribution process, test results, accessibility and listing assets: `[fill in]`
- Review account requirements and submission owner: `[fill in]`

## Steps
1. Identify applicable, current store rules for each platform and region; flag rules that cannot be verified.
2. Review functionality, crashes, device compatibility, permissions, account access/deletion where applicable, privacy disclosures, payments, and external links against those rules.
3. Check listing metadata, screenshots, age rating, support contacts, build/version details, and reviewer instructions for consistency with the actual app.
4. Verify release build and signing evidence without requesting or exposing private keys; compare declared data use with observed behavior.
5. Produce platform-specific blockers, corrective actions, and a submission and rollback/withdrawal plan.

## Output and evidence
Provide a per-store pass/fail/unknown checklist with policy URL and retrieval date, sanitized artifact or test evidence, owner, and remediation. Include listing and build checks, review notes, and outstanding questions; exclude credentials and customer data.

## Uncertainty and approvals
Policies change and store review outcomes cannot be guaranteed. Record unverified rules, regions, devices, and disclosures. Product, legal/privacy, and release owners should approve claims, disclosures, risk exceptions, and the final submission; do not submit without authorization.
