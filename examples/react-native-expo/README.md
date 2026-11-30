# React Native + Expo: adapting the manual

> **Illustrative operational guidance only.** This is not a tested reference
> implementation or a deployable app. Verify all behavior against the selected
> Expo, React Native, native platform, and backend versions.

This example adapts the [manual's lifecycle](../../README.md#engineering-lifecycle)
to an Expo app with a separately operated backend: discover, design, implement,
test, obtain human approval, release, and learn. Device behavior, distribution,
and backend authorization remain project-specific.

## Decide before generating code

- **Runtime and native needs:** Choose supported iOS and Android versions,
  managed Expo tooling or native customization, and whether a development build
  is needed for native modules. Expo Go does not include every native module;
  validate capabilities in the build you intend to ship.
- **Backend contract:** Define API authentication, authorization, error and
  pagination behavior, compatibility across app versions, and server-side
  ownership checks. A mobile client is untrusted even when distributed through
  an app store; never depend on hidden UI or an embedded key for access control.
- **Device data:** Classify tokens, cached content, and user data. Decide what
  can be stored offline, how long it remains, and what logout or account
  removal clears. Request only permissions required for a user-visible purpose.
- **Delivery:** Choose environments, build/signing ownership, release channels,
  and whether over-the-air updates are appropriate. Record store review and
  native-version constraints; an update cannot substitute for a new native build
  when it requires native changes.

## Lifecycle and controls

1. **Scope and design.** Map device, network, backend, and third-party data
   flows. Specify offline behavior, conflict handling, accessibility, supported
   devices, and recovery from interrupted requests. Document consent and
   retention requirements for analytics, notifications, and personal data.
2. **Build safely.** Validate API inputs on the backend, use HTTPS with normal
   certificate validation, and handle expired sessions and unreliable networks.
   Use platform-backed secure storage where appropriate for sensitive tokens;
   verify its platform-specific persistence and backup behavior rather than
   assuming logout or uninstall erases everything. Avoid tokens and personal
   data in logs, crash reports, URLs, and ordinary unencrypted storage.
3. **Protect configuration and identity.** App bundles and public Expo
   configuration are inspectable; do not embed secrets, signing keys, or
   privileged backend credentials. Keep signing material in approved secure
   storage with restricted access and a rotation/recovery plan. Use an
   appropriate mobile authentication flow, validate redirect/deep-link targets
   and state, and enforce authorization on the backend for every operation.
4. **Verify on devices.** Run the project's lint, type, unit, integration, and
   end-to-end checks. Test release-like builds on supported iOS and Android
   devices or simulators, including cold start, background/foreground,
   interrupted network, offline queue and retry, logout, expired credentials,
   permissions denied, deep links, and accessibility. Verify another user's
   data cannot be accessed through direct API calls. Check that logs and local
   storage do not expose sensitive data. Test update and rollback behavior for
   the selected release mechanism.
5. **Release and operate.** Test staging with synthetic accounts; review store
   metadata, privacy disclosures, permissions, and signing configuration.
   Stage rollout where supported; monitor crashes, API errors, adoption, and
   user reports without collecting unnecessary personal data. Maintain an
   incident owner, a rollback or corrective-release plan, and a way to revoke
   compromised sessions or credentials.

## Example AI prompt

> Help design **[describe feature]** for an Expo/React Native app targeting
> **[platform versions]**, with **[backend contract]**. Identify native-module
> and build assumptions, mobile storage and authentication risks, offline and
> accessibility behavior, and tests on both platforms. Do not invent test
> results, credentials, or platform capabilities. Propose incremental changes
> and checks for this repository; stop for human approval before changing
> signing, distribution, or production services.

## Human gates and exit criteria

| Gate | Human decision | Evidence required to proceed |
| --- | --- | --- |
| Design | Product, mobile, and security owners approve data flows and permissions. | Supported devices, backend access rules, offline behavior, and unresolved risks are documented. |
| Pre-merge | A reviewer inspects generated code and dependency/native changes. | Relevant checks and negative authorization tests pass; sensitive storage and logging are reviewed. |
| Release | A release owner approves the signed build and distribution plan. | Release-like platform tests pass; privacy disclosures, staged rollout, monitoring, and recovery plan are ready. |
| Post-release | An operator checks rollout health or starts recovery. | Crash and service signals meet agreed thresholds; exceptions and follow-up work have owners. |

These are suggested gates, not evidence that a particular project has met them.
