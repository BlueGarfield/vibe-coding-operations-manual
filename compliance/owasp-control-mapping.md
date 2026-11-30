# OWASP control mapping

Use [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) as a source of verifiable application-security requirements and the [OWASP Top 10](https://owasp.org/www-project-top-ten/) as an awareness and prioritization aid. They are different resources: a Top 10 category is not a complete test or a certification.

## Make a defensible mapping

1. Record the ASVS version, chosen verification level, system boundary, and applicability decision. Review the actual text and identifiers in that version; identifiers can change between versions.
2. For each applicable requirement, record the exact identifier and wording or a reference to it, internal control, implementation location, test method, owner, evidence, result, and review date. Mark non-applicability with a rationale approved by the control owner.
3. Run tests against the stated scope, record failures and limitations, and link results in the [evidence register](evidence-register.md). A policy alone does not prove implementation; one successful test does not establish coverage of every endpoint.
4. Track gaps and retest fixes. A risk owner approves any exception with expiry; review mappings when the system or standard changes.

| Example area | Internal control | Possible evidence | Limitation |
| --- | --- | --- | --- |
| Authorization | Server checks object and tenant access for each request | Automated cross-tenant denial test and reviewed policy | Only the tested paths and roles are covered |
| Authentication | Approved authentication and session configuration | Configuration review and session tests | Evidence must match the deployed environment |
| Data protection | Restrict and protect sensitive data | Data-flow review and configuration inspection | Does not prove every data flow was identified |

These are illustrative mappings, not claims that a particular ASVS requirement is met. Add exact version-specific identifiers only after checking the standard.

## Exit criteria and approval

- The control owner reviews scope, exact mappings, evidence, gaps, and exceptions; security approves the verification approach and results.
- A human risk owner approves unresolved risk before release. Do not describe the system as ASVS-verified or certified without the appropriate substantiation and authority.
