# Apple App Store release checklist

Use the current [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) and [App Store Connect documentation](https://developer.apple.com/help/app-store-connect/) as the authority. Applicability varies with the app, account, region, and release; this checklist is not a guarantee of acceptance.

## Before submission

- [ ] A human identifies applicable current guidelines, agreements, and platform requirements for the app and records the reviewed versions or dates.
- [ ] Test the actual release build on supported devices, including sign-in, permissions, purchase flows where applicable, errors, and accessibility. Fix crashes and broken links.
- [ ] Verify listing text, screenshots, age rating, contact details, and review notes accurately reflect the build. Supply reviewer access or instructions when needed, using an approved channel and test accounts without real customer data.
- [ ] Compare actual data collection, SDK behavior, privacy policy, and [App Privacy details](https://developer.apple.com/app-store/app-privacy-details/); have the privacy owner verify disclosures and any required choices.
- [ ] Review applicable account deletion, payments, subscriptions, and content policies in the current guidelines rather than assuming every rule applies.
- [ ] Verify signing, build identity, release configuration, and provenance; keep credentials in approved storage. Attach test results, disclosure review, and submission record to the [evidence register](evidence-register.md).

## Exit criteria and approval

- Release and privacy owners review the build, listing, evidence, and unresolved issues. The authorized human submits and monitors App Review; only Apple can determine acceptance.
- On rejection, record the reason, remediate and retest before resubmitting. A submission or acceptance is not evidence that every security or legal obligation is satisfied.
