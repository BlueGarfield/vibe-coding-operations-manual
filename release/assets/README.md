# Community Edition v1.0.0 review assets

Candidate exports for human review in PR #3. These are not a published GitHub release. Final rights disposition and exact-candidate maintainer approval remain required under the [publication gate](../v1.0.0-publication-gate.md).

- [PDF manual](The_Vibe_Coding_Operations_Manual_v1.0.0.pdf)
- [Word manual](The_Vibe_Coding_Operations_Manual_v1.0.0.docx)
- [SHA-256 sums](SHA256SUMS)
- [Document-source and toolchain manifest](build-manifest.json)
- [Actual supplemental validation results](validation-results.json)
- [Two-build byte reproducibility comparison](reproducibility.json)

Both formats contain all 16 chapters, all 38 controls, a linked contents page, seven rendered diagrams, references, attribution, license scope/notices, page numbers, and source revision. The PDF renders the actual DOCX using LibreOffice; other Word processors may paginate differently.

The document-source commit is `3d1f886886d150130c794b7e19fcddd686c10012`. Binaries and reports are committed later to avoid self-reference. Verify all manifest input hashes against the final candidate tree before tagging; no input may change without a rebuild. See [build instructions](../../tools/document-build/README.md) and [publication readiness](../v1.0.0-readiness-report.md).

Educational material is CC BY 4.0 and original software MIT only within the maintainer's rights, with external material/trademarks/fonts excluded from those grants. Read [license scope](../../LICENSE.md), [third-party notices](../THIRD_PARTY_NOTICES.md), and [rights inventory](../v1.0.0-rights-inventory.md). No application certification or production approval is implied.
