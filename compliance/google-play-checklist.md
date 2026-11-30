# Google Play release checklist

Use the current [Google Play Developer Program Policies](https://play.google.com/about/developer-content-policy/) and [Play Console Help](https://support.google.com/googleplay/android-developer/) as the authority. Rules and applicability depend on the app, account, region, and release; this is not a guarantee of approval.

## Before submission

- [ ] A human reviews applicable current policies, agreements, and release requirements and records the review date and scope.
- [ ] Test the release artifact on supported devices, including sign-in, permissions, purchase flows where applicable, errors, and accessibility. Address crashes and broken links.
- [ ] Verify store listing, screenshots, content rating, contact details, and any reviewer instructions match the release. Provide approved test access when needed, without real customer data.
- [ ] Compare actual app and SDK behavior with the privacy policy and [Data safety form](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en); have the privacy owner review disclosures and applicable choices.
- [ ] Check current policies for applicable account deletion, payments, subscriptions, sensitive permissions, and target API requirements. Do not infer applicability from this list alone.
- [ ] Verify signing, artifact identity, release configuration, and provenance; store credentials securely. Record test results, policy review, disclosures, and submission in the [evidence register](evidence-register.md).

## Exit criteria and approval

- Release and privacy owners review the artifact, listing, evidence, and open issues. An authorized human submits and monitors the release; only Google can determine acceptance.
- For a rejection or policy warning, document the reason, remediate, and retest before resubmission. Approval is not proof of broader legal or security compliance.
