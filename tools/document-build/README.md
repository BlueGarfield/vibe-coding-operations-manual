# Reproducible manual exports

Build the complete ordered chapters 01–16, licensing scope, references/attribution, MIT text, and font permission into the same DOCX/PDF edition. Original build code is MIT; educational prose and original diagrams are CC BY 4.0 under the repository [license scope](../../LICENSE.md). Third-party tools/fonts retain their own licenses.

## Toolchain and commands

Use Python 3.12, Pandoc 3.1.11.1, Chromium, LibreOffice headless, and DejaVu Sans / DejaVu Sans Mono. Install Python dependencies from `requirements.txt` in a virtual environment and run `npm ci --prefix tools/document-build --ignore-scripts` for the integrity-pinned Mermaid renderer. The actual versions used are captured in `build-manifest.json`; the first candidate used the environment's LibreOffice 26.8.0.0.alpha0-codex.1. Reproduction on a different rendering toolchain may change pagination and hashes, so render and review again.

From the repository root:

```sh
python3 -m pip install -r tools/document-build/requirements.txt
npm ci --prefix tools/document-build --ignore-scripts
LIBREOFFICE=/path/to/soffice CHROMIUM=/path/to/chromium \
  python3 tools/document-build/build.py --output build/manual
python3 tools/document-build/validate.py --output build/manual
```

The build refuses uncommitted document inputs. `--allow-dirty` is only for layout previews; those manifests are explicitly marked and cannot be release assets. No production service or application is contacted. Chromium is used headlessly to render local Mermaid source; no browser login is involved.

## Provenance and reproducibility

The build embeds the source commit and SHA-256 manifest of content, license notices, build code, and dependency pins. It transforms a combined Pandoc AST, prefixes chapter anchors to avoid collisions, maps included chapter links internally, and pins supporting-file links to the source commit on GitHub. It renders seven Mermaid diagrams and inserts them as raster images with source-derived alternative text. The original Mermaid source remains in the repository.

Pandoc generates DOCX; styling adds a typographic cover, page numbers, chapter boundaries, and license notices. LibreOffice renders the actual DOCX to PDF. A second render fills the linked table of contents from actual pagination, so readers do not depend on an application refreshing TOC fields. This PDF is also the visual proof for the DOCX in that renderer. Other Word processors can paginate differently; a second Word-engine comparison is not claimed.

ZIP timestamps/order and document creation metadata are normalized to the source commit timestamp. PDF metadata and document IDs are normalized. Repeat the build with the same source, dependency lock, fonts, browser, and renderer, then compare the two asset hashes. Byte reproducibility must be measured, not assumed.

Generated assets and proofs stay under ignored `build/` until reviewed. Copy approved candidate PDF, DOCX, manifest, and `SHA256SUMS` to `release/assets/` for review in PR #3. The document-source commit is an ancestor of the asset commit, avoiding a self-referential binary hash. Before tagging, verify the manifest's input hashes against the final candidate tree: no document input may have changed. Do not require the embedded SHA to equal a later binary-only commit; the manifest establishes the exact source relationship.

## Validation and review

`validate.py` checks chapter and control coverage, CSV/checklist alignment, local Markdown anchors, DOCX internal links/media, PDF contents and links, page numbers, and input/asset hashes. It executes the existing repository workflow checks locally, without claiming that local execution is GitHub Actions evidence. It renders every PDF page and creates contact sheets for visual inspection; the validator cannot replace visual review or establish legal rights, accessibility conformance, security certification, or production readiness. Keep actual findings and limitations in the release report.

Publication remains gated by the [publication checklist](../../release/v1.0.0-publication-gate.md), documented rights disposition, exact-candidate human approval, and existing repository governance. This build never merges, tags, uploads, or deploys.
