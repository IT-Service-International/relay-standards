# n0hup // RELAY / Standards & Conventions
**RSC v1.1 | 2026-12-05**

Connection lost. Mission continues.

Release candidate: 16 consolidated standards. Established identity and approved direction are consolidated here; implementation-dependent settings are target recommendations, not claims of completed deployment.

| ID | Standard | Version |
|---|---|---|
| RSC-001 | [Brand Identity](standards/RSC-001-brand-identity.md) | 1.1 |
| RSC-002 | [Email & Messaging](standards/RSC-002-email-messaging.md) | 1.1 |
| RSC-003 | [Netiquette & Conduct](standards/RSC-003-netiquette-conduct.md) | 1.1 |
| RSC-004 | [Typography & Colors](standards/RSC-004-typography-colors.md) | 1.1 |
| RSC-005 | [Internationalization](standards/RSC-005-internationalization.md) | 1.1 |
| RSC-006 | [Date, Time & Logging](standards/RSC-006-date-time-logging.md) | 1.1 |
| RSC-007 | [Technical Documentation](standards/RSC-007-technical-documentation.md) | 1.1 |
| RSC-008 | [Content & Media Formats](standards/RSC-008-content-media-formats.md) | 1.1 |
| RSC-009 | [Naming Conventions](standards/RSC-009-naming-conventions.md) | 1.1 |
| RSC-010 | [Versioning & Release Management](standards/RSC-010-versioning-release-management.md) | 1.1 |
| RSC-011 | [Markdown Authoring Standard](standards/RSC-011-markdown-authoring.md) | 1.1 |
| RSC-012 | [Document Typography & Layout](standards/RSC-012-document-typography-layout.md) | 1.1 |
| RSC-013 | [PDF Publishing Standard](standards/RSC-013-pdf-publishing.md) | 1.1 |
| RSC-014 | [Document Templates & Profiles](standards/RSC-014-document-templates-profiles.md) | 1.1 |
| RSC-015 | [Document Naming & Classification](standards/RSC-015-document-naming-classification.md) | 1.1 |
| RSC-016 | [Font Library & Licensing](standards/RSC-016-font-library-licensing.md) | 1.1 |

## Publication profiles
Business, technical, legal, editorial, terminal. Markdown is the source. PDF is the publication.

```sh
./bin/relay-doc examples/sample.md --profile technical --output sample.pdf
```

Requires Pandoc, XeLaTeX and the profile fonts. See [SETUP](SETUP.md). Standards use BCP 14 requirement levels as defined in RSC-007. References: [RFC index](REFERENCES.md).

## Fonts

See [Font Library](fonts/README.md). JetBrains Mono 2.304 is bundled under SIL OFL 1.1 and loaded by file path. Updated PDF samples are in examples/pdf-jetbrains/.

## Internal documents

Private working files, where present, are maintained separately under internal/ and excluded from Git. They are not part of the public standards release.

## Getting started

- [Brand Book](BRAND-BOOK.md)
- [RelayDoc CLI manual](docs/RELAYDOC.md)
- [Document workflow and Vim/Glow](docs/WORKFLOW.md)
- [Complete font catalog](fonts/README.md)
- [Typography selection guide](docs/TYPOGRAPHY-GUIDE.md)
- [Brand Book PDF](docs/pdf/RELAY-Brand-Book-v1.1.pdf)
- [Font Catalog PDF](docs/pdf/RELAY-Font-Catalog-v1.1.pdf)
- [Smoke test results](tests/SMOKE-RESULTS.txt)
