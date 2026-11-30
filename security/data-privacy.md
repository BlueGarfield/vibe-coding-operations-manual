# Data privacy

Collect and use only data needed for an approved purpose. Applicable laws, contracts, store disclosures, and retention periods depend on the product and jurisdiction; involve a qualified privacy or legal reviewer instead of assuming this page establishes compliance.

## Practical workflow

1. Map data by category, purpose, source, processing, storage, recipients, transfer, retention, and deletion path. Include analytics, crash reports, vendors, backups, and agent prompts. Assign an owner to each flow.
2. Minimize collection and access. Use synthetic or appropriately de-identified data in development and tests; do not assume de-identification is irreversible. Avoid sending personal data or secrets to an external model or tool without an approved basis and safeguards.
3. Review the applicable legal basis, notices, choices, and user-rights processes with the privacy owner. Record vendor/subprocessor decisions and cross-border transfer review where applicable.
4. Protect data in transit and at rest using approved configurations, limit access, and avoid sensitive fields in logs. Define retention and deletion, including handling of backups, and periodically test the process.
5. Before a change, compare actual collection and SDK behavior against product notices and platform disclosures. Route incidents involving personal data through [incident management](../playbooks/incident-management.md); legal/privacy owners determine any notification obligations.

**Example:** Before adding crash reporting, identify fields and recipients, disable unnecessary identifiers, inspect a synthetic test report, document retention, and have the privacy owner check disclosures before release.

See [Apple privacy details](https://developer.apple.com/app-store/app-privacy-details/) and [Google Play Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en).

## Exit criteria and approval

- The data map, retention/deletion approach, vendor review, and disclosures reflect the actual release; unresolved questions are tracked.
- The privacy owner and service owner approve the processing and release; legal review is obtained when required by the organization.
