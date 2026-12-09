![n0hup // RELAY | Standards & Conventions](assets/repository-banner.svg)

# n0hup // RELAY | Standards & Conventions

**RSC v1.1.0 · Stable release**

A unified framework for brand identity, open internet conventions, technical documentation and reproducible PDF publishing. Maintained by IT Service International.

## At a glance

| Standards | Font library | PDF profiles | CLI |
|---|---|---|---|
| 16 | 12 families / 180 files | 5 | `relay-doc` |

## Start here

- [Brand Book (Markdown)](BRAND-BOOK.md) · [Brand Book (PDF)](docs/pdf/RELAY-Brand-Book-v1.1.pdf)
- [Font catalog and licensing](fonts/README.md) · [Font manifest](fonts/manifest.json)
- [CLI manual](docs/RELAYDOC.md) · [Document template](templates/document.md)
- [Document workflow](docs/WORKFLOW.md) · [Typography guide](docs/TYPOGRAPHY-GUIDE.md) · [Font catalog PDF](docs/pdf/RELAY-Font-Catalog-v1.1.pdf) · [RFC references](REFERENCES.md)
- [Release checklist](RELEASE-CHECKLIST.md) · [Distribution notice](REPOSITORY-NOTICE.md)

## Brand palette

![Brand color palette](assets/palette.svg)

## Installation

See [installation, update and uninstall](docs/INSTALL.md). From a trusted checkout: `./install.sh install` (no sudo).

## Quick start

Requires Pandoc, XeLaTeX and texlua. Glow is optional for Markdown preview.

```bash
./bin/relay-doc doctor
./bin/relay-doc profiles
./bin/relay-doc preview examples/sample.md
./bin/relay-doc render examples/sample.md --profile technical --output sample.pdf
./bin/relay-doc check sample.pdf
```

The renderer checks font embedding before publication and refuses to overwrite existing files.

## Document profiles

| Profile | PDF preview |
|---|---|
| Business | [business.pdf](examples/pdf-jetbrains/business.pdf) |
| Technical | [technical.pdf](examples/pdf-jetbrains/technical.pdf) |
| Legal | [legal.pdf](examples/pdf-jetbrains/legal.pdf) |
| Editorial | [editorial.pdf](examples/pdf-jetbrains/editorial.pdf) |
| Terminal | [terminal.pdf](examples/pdf-jetbrains/terminal.pdf) |

## Standards registry

| ID | Standard | Version |
|---|---|---|
| [RSC-001](https://n0hup.nl/docs/standards/articles/standards--RSC-001-brand-identity.html) | [Brand Identity](standards/RSC-001-brand-identity.md) | 1.1 |
| [RSC-002](https://n0hup.nl/docs/standards/articles/standards--RSC-002-email-messaging.html) | [Email & Messaging](standards/RSC-002-email-messaging.md) | 1.1 |
| [RSC-003](https://n0hup.nl/docs/standards/articles/standards--RSC-003-netiquette-conduct.html) | [Netiquette & Conduct](standards/RSC-003-netiquette-conduct.md) | 1.1 |
| [RSC-004](https://n0hup.nl/docs/standards/articles/standards--RSC-004-typography-colors.html) | [Typography & Colors](standards/RSC-004-typography-colors.md) | 1.1 |
| [RSC-005](https://n0hup.nl/docs/standards/articles/standards--RSC-005-internationalization.html) | [Internationalization](standards/RSC-005-internationalization.md) | 1.1 |
| [RSC-006](https://n0hup.nl/docs/standards/articles/standards--RSC-006-date-time-logging.html) | [Date, Time & Logging](standards/RSC-006-date-time-logging.md) | 1.1 |
| [RSC-007](https://n0hup.nl/docs/standards/articles/standards--RSC-007-technical-documentation.html) | [Technical Documentation](standards/RSC-007-technical-documentation.md) | 1.1 |
| [RSC-008](https://n0hup.nl/docs/standards/articles/standards--RSC-008-content-media-formats.html) | [Content & Media Formats](standards/RSC-008-content-media-formats.md) | 1.1 |
| [RSC-009](https://n0hup.nl/docs/standards/articles/standards--RSC-009-naming-conventions.html) | [Naming Conventions](standards/RSC-009-naming-conventions.md) | 1.1 |
| [RSC-010](https://n0hup.nl/docs/standards/articles/standards--RSC-010-versioning-release-management.html) | [Versioning & Release Management](standards/RSC-010-versioning-release-management.md) | 1.1 |
| [RSC-011](https://n0hup.nl/docs/standards/articles/standards--RSC-011-markdown-authoring.html) | [Markdown Authoring Standard](standards/RSC-011-markdown-authoring.md) | 1.1 |
| [RSC-012](https://n0hup.nl/docs/standards/articles/standards--RSC-012-document-typography-layout.html) | [Document Typography & Layout](standards/RSC-012-document-typography-layout.md) | 1.1 |
| [RSC-013](https://n0hup.nl/docs/standards/articles/standards--RSC-013-pdf-publishing.html) | [PDF Publishing Standard](standards/RSC-013-pdf-publishing.md) | 1.1 |
| [RSC-014](https://n0hup.nl/docs/standards/articles/standards--RSC-014-document-templates-profiles.html) | [Document Templates & Profiles](standards/RSC-014-document-templates-profiles.md) | 1.1 |
| [RSC-015](https://n0hup.nl/docs/standards/articles/standards--RSC-015-document-naming-classification.html) | [Document Naming & Classification](standards/RSC-015-document-naming-classification.md) | 1.1 |
| [RSC-016](https://n0hup.nl/docs/standards/articles/standards--RSC-016-font-library-licensing.html) | [Font Library & Licensing](standards/RSC-016-font-library-licensing.md) | 1.1 |

## Licensing

Original software: MIT · Documentation: CC BY 4.0 · Brand: reserved. See [licensing matrix](LICENSING.md) and [software license](LICENSE).

## Documentation portal

[Portal instructions](docs/PORTAL.md) · [Catalogue source](portal/index.html). Public website: https://n0hup.nl/docs/standards/. The catalogue indicates translation coverage; English remains normative.

## Continuous integration

See [CI checks and local test instructions](docs/CI.md).

## Governance

This repository contains the stable public release. Software and original documentation use their respective open licenses; brand assets remain reserved. See [LICENSING.md](LICENSING.md). Third-party fonts retain their original licenses. macOS smoke tests passed; Linux and Windows compatibility has not been independently verified. Do not store confidential or customer documents here.

Maintained by **IT-Service-International**.
