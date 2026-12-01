# Contributing

Thank you for helping make engineering practices accessible. See [Licensing](LICENSE.md) for the MIT and CC BY 4.0 scopes. Submit only material you have the right to contribute under the applicable terms and identify third-party content and attribution.

1. Search existing issues and open an issue for substantial changes. Never include secrets, private data, or vulnerability details in a public issue.
2. Make a focused change. Explain the audience, problem, assumptions, and limitations; link primary sources for platform requirements and security claims.
3. Keep examples synthetic and label untested material. For CoStint, distinguish founder-reported claims from independently verified evidence and do not invent facts.
4. Review Markdown, relative links, and diagrams. Run applicable repository checks and describe what you did and could not verify.
5. Open a pull request with the template, risk assessment, and evidence. A human maintainer reviews and approves changes; CI success is not a substitute for review.

For private security reports, follow [SECURITY.md](SECURITY.md). Participation is subject to the [Code of Conduct](CODE_OF_CONDUCT.md).

## Repository checks

The GitHub Actions workflows check top-level Markdown headings and ordinary inline local link destinations, and scan tracked text for a few common credential patterns. They do not validate anchors, external links, every Markdown construct, every secret type, or the accuracy of content. Review those manually and use GitHub's available secret-scanning and repository security features where supported. CI runs on pushes, pull requests, and manual dispatch; inspect the check results on the pull request.
