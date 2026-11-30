# Database audit

> Reusable operational prompt; not a tested implementation or permission to access production data.

## Inputs
- Database engines and versions, schemas, environments, revision, owners, and authorized scope: `[fill in]`
- Data classification, retention obligations, service objectives, migration history, and recovery requirements: `[fill in]`
- Sanitized schema, query plans, metrics, access policy, backup and restore evidence: `[fill in]`

## Steps
1. Inventory data stores, ownership, critical entities, dependencies, and sensitive data flows using sanitized artifacts.
2. Review schema constraints, relationships, transaction boundaries, access privileges, encryption, retention, and auditability.
3. Assess query and index evidence, capacity, contention, replication, backup integrity, and restore exercises against objectives.
4. Examine migration compatibility, reversibility, and recovery procedures; identify integrity and availability risks.
5. Prioritize improvements and verification, including safe staging tests and rollback considerations.

## Output and evidence
Return an inventory and finding register with severity, impact, evidence reference, confidence, owner, remediation, and verification. Cite sanitized schema, plans, metrics, configuration, and dated restore results; avoid raw records, credentials, and customer data.

## Uncertainty and approvals
Mark missing samples, inaccessible systems, untested restores, and unverified assumptions as unknown. Database and security owners must approve access, production queries, schema changes, migrations, retention changes, and risk acceptance; do not run disruptive or destructive operations without explicit authorization.
