# Evidence register

An evidence register connects a control to verifiable records. It is an index, not a place to paste credentials, personal data, or sensitive raw logs. Start with empty entries; never fabricate evidence or mark a control passed because an example exists.

## Record template

| Field | What to record |
| --- | --- |
| Control and source | Internal control ID, obligation or standard reference and version, if applicable |
| Scope and owner | Systems, environments, period, accountable owner, and reviewer |
| Test and result | Method, expected condition, actual result, limitations, and pass/fail/unknown |
| Evidence | Access-controlled immutable or versioned link, source system, collector, collection time, and coverage period |
| Follow-up | Gap or exception, owner, due date, risk approval and expiry, remediation and retest links |
| Lifecycle | Retention classification, review date, and disposal approach under the approved schedule |

**Illustrative entry, not actual evidence:** Control: production access review. Scope: named production systems for a stated quarter. Method: compare the identity provider roster and role assignments with approved access. Evidence: a restricted link to the comparison and human approval. Result: `unknown` until the review is actually completed. Note systems not included and differences requiring follow-up.

## Maintain the register

1. Collect from the authoritative system and verify timestamps, scope, integrity, and access restrictions. Prefer stable, versioned references and record who collected them.
2. A reviewer checks whether evidence supports the specific claim and whether it is current. Missing, stale, incomplete, or inaccessible evidence is `unknown` or a gap, not a pass.
3. Protect evidence according to its sensitivity; retain and dispose under an approved policy and any applicable hold. Correct errors with an attributable history rather than silently replacing records.
4. Reconcile open gaps and exceptions with [continuous compliance](../security/continuous-compliance.md) and retest remediation.

## Exit criteria and approval

- Each in-scope control has an owner, scoped result, evidence reference or explicit gap, and review date.
- The control owner and an authorized human reviewer approve the record; the risk owner signs any exception. External auditors independently assess sufficiency.
