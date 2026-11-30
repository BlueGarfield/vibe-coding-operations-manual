# 11 — Google Play release

Store policies and console workflows change. Use current Google Play guidance and the actual account's console to determine what applies to a particular app, account, and release. This is a preparation workflow, not a substitute for platform review or legal advice.

## Prepare

1. Identify the app, account owner, intended audience, and release candidate. Confirm that the submitter is authorized and that the build has passed the team's release checks.
2. Inventory app behavior, permissions, data collection and sharing, third-party SDKs, purchases, and any reviewer access needed to evaluate the app. Verify facts with the people who operate the service; do not infer them from generated copy.
3. Draft the listing, support and privacy information, screenshots, and review notes. Check that they accurately describe the submitted build. Test review credentials and provide them securely through the platform's supported process when applicable.
4. Compare the submission with current documentation and the prompts in Play Console. Resolve applicable questions with the account owner and qualified advisers. Do not assume a particular disclosure, review timeline, or testing track applies without checking.
5. Test distribution and upgrade paths for the intended audience. Document outstanding limitations and the recovery or release-halt plan.

### Official Google starting points

- [Google Play Developer Program Policies](https://play.google.com/about/developer-content-policy/)
- [Set up a test](https://support.google.com/googleplay/android-developer/answer/9845334)
- [Data safety guidance](https://support.google.com/googleplay/android-developer/answer/10787469)

Consult the current pages and console for authoritative, app-specific details. A link here is not a representation that every part applies to every app.

## Review and submit

> Agent prompt: Using the supplied build description, data inventory, and official Google links, draft a submission checklist and review notes. Separate confirmed facts from questions for the owner. Do not invent permissions, disclosures, policy requirements, or review results; do not submit or change store settings.

A human checks the build, listing, disclosures, account, and target release settings, then explicitly approves submission. Record the submitted version and status. If reviewers request changes, evaluate them, retest the changed build, and obtain fresh approval before resubmitting or releasing.

## Exit criteria

- The owner has checked current applicable Google guidance and completed applicable console fields with verified information.
- Test results, known limitations, and review access instructions are recorded.
- An authorized human approved the exact submission; acceptance and release are recorded separately rather than assumed.
