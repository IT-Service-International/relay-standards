![n0hup // RELAY | Standards & Conventions](assets/repository-banner.svg)

# n0hup // RELAY | Standards & Conventions

**RSC v1.1.0 · Stabile Version**

Ein einheitlicher Rahmen für Markenidentität, offene Internetkonventionen, technische Dokumentation und reproduzierbare PDF-Veröffentlichung. Betreut von IT Service International.

## Auf einen Blick

| Standards | Schriftbibliothek | PDF-Profile | CLI |
|---|---|---|---|
| 16 | 12 Familien / 180 Dateien | 5 | `relay-doc` |

## Einstieg

- [Markenhandbuch (Markdown)](BRAND-BOOK.md) · [Markenhandbuch (PDF)](docs/pdf/RELAY-Brand-Book-v1.1.pdf)
- [Schriftkatalog und Lizenzierung](fonts/README.md) · [Schriftmanifest](fonts/manifest.json)
- [CLI-Handbuch](docs/RELAYDOC.md) · [Dokumentvorlage](templates/document.md)
- [Dokumentenworkflow](docs/WORKFLOW.md) · [Typografieleitfaden](docs/TYPOGRAPHY-GUIDE.md) · [Schriftkatalog PDF](docs/pdf/RELAY-Font-Catalog-v1.1.pdf) · [RFC-Referenzen](REFERENCES.md)
- [Freigabecheckliste](RELEASE-CHECKLIST.md) · [Verteilungshinweis](REPOSITORY-NOTICE.md)

## Markenfarbpalette

![Markenfarbpalette](assets/palette.svg)

## Installation

Siehe [Installation, Aktualisierung und Deinstallation](docs/INSTALL.md). Aus einem vertrauenswürdigen Checkout: `./install.sh install` (ohne sudo).

## Schnellstart

Erfordert Pandoc, XeLaTeX und texlua. Glow ist optional für Markdown-Vorschau.

```bash
./bin/relay-doc doctor
./bin/relay-doc profiles
./bin/relay-doc preview examples/sample.md
./bin/relay-doc render examples/sample.md --profile technical --output sample.pdf
./bin/relay-doc check sample.pdf
```

Der Renderer prüft die Schrifteinbettung vor Veröffentlichung und verweigert das Überschreiben vorhandener Dateien.

## Dokumentprofile

| Profile | PDF-Vorschau |
|---|---|
| Business | [business.pdf](examples/pdf-jetbrains/business.pdf) |
| Technical | [technical.pdf](examples/pdf-jetbrains/technical.pdf) |
| Legal | [legal.pdf](examples/pdf-jetbrains/legal.pdf) |
| Editorial | [editorial.pdf](examples/pdf-jetbrains/editorial.pdf) |
| Terminal | [terminal.pdf](examples/pdf-jetbrains/terminal.pdf) |

## Standardregister

| ID | Standard | Version |
|---|---|---|
| [RSC-001](https://n0hup.nl/docs/standards/articles/de--standards--RSC-001-brand-identity.html) | [Markenidentität](standards/RSC-001-brand-identity.md) | 1.1 |
| [RSC-002](https://n0hup.nl/docs/standards/articles/de--standards--RSC-002-email-messaging.html) | [E-Mail und Nachrichten](standards/RSC-002-email-messaging.md) | 1.1 |
| [RSC-003](https://n0hup.nl/docs/standards/articles/de--standards--RSC-003-netiquette-conduct.html) | [Netiquette und Verhalten](standards/RSC-003-netiquette-conduct.md) | 1.1 |
| [RSC-004](https://n0hup.nl/docs/standards/articles/de--standards--RSC-004-typography-colors.html) | [Typografie und Farben](standards/RSC-004-typography-colors.md) | 1.1 |
| [RSC-005](https://n0hup.nl/docs/standards/articles/de--standards--RSC-005-internationalization.html) | [Internationalisierung](standards/RSC-005-internationalization.md) | 1.1 |
| [RSC-006](https://n0hup.nl/docs/standards/articles/de--standards--RSC-006-date-time-logging.html) | [Datum, Zeit und Protokollierung](standards/RSC-006-date-time-logging.md) | 1.1 |
| [RSC-007](https://n0hup.nl/docs/standards/articles/de--standards--RSC-007-technical-documentation.html) | [Technische Dokumentation](standards/RSC-007-technical-documentation.md) | 1.1 |
| [RSC-008](https://n0hup.nl/docs/standards/articles/de--standards--RSC-008-content-media-formats.html) | [Inhalts- und Medienformate](standards/RSC-008-content-media-formats.md) | 1.1 |
| [RSC-009](https://n0hup.nl/docs/standards/articles/de--standards--RSC-009-naming-conventions.html) | [Namenskonventionen](standards/RSC-009-naming-conventions.md) | 1.1 |
| [RSC-010](https://n0hup.nl/docs/standards/articles/de--standards--RSC-010-versioning-release-management.html) | [Versionierung und Freigabemanagement](standards/RSC-010-versioning-release-management.md) | 1.1 |
| [RSC-011](https://n0hup.nl/docs/standards/articles/de--standards--RSC-011-markdown-authoring.html) | [Standard für Markdown-Erstellung](standards/RSC-011-markdown-authoring.md) | 1.1 |
| [RSC-012](https://n0hup.nl/docs/standards/articles/de--standards--RSC-012-document-typography-layout.html) | [Dokumenttypografie und Layout](standards/RSC-012-document-typography-layout.md) | 1.1 |
| [RSC-013](https://n0hup.nl/docs/standards/articles/de--standards--RSC-013-pdf-publishing.html) | [Standard für PDF-Veröffentlichung](standards/RSC-013-pdf-publishing.md) | 1.1 |
| [RSC-014](https://n0hup.nl/docs/standards/articles/de--standards--RSC-014-document-templates-profiles.html) | [Dokumentvorlagen und Profile](standards/RSC-014-document-templates-profiles.md) | 1.1 |
| [RSC-015](https://n0hup.nl/docs/standards/articles/de--standards--RSC-015-document-naming-classification.html) | [Dokumentbenennung und Klassifizierung](standards/RSC-015-document-naming-classification.md) | 1.1 |
| [RSC-016](https://n0hup.nl/docs/standards/articles/de--standards--RSC-016-font-library-licensing.html) | [Schriftbibliothek und Lizenzierung](standards/RSC-016-font-library-licensing.md) | 1.1 |

## Lizenzierung

Originalsoftware: MIT · Dokumentation: CC BY 4.0 · Marke: Rechte vorbehalten. Siehe [Lizenzmatrix](LICENSING.md) und [Softwarelizenz](LICENSE).

## Dokumentationsportal

[Portalanleitung](docs/PORTAL.md) · [Katalogquelle](portal/index.html). Öffentliche Website: https://n0hup.nl/docs/standards/. Der Katalog zeigt den Übersetzungsstand; Englisch bleibt normativ.

## Kontinuierliche Integration

Siehe [CI-Prüfungen und lokale Testanleitung](docs/CI.md).

## Governance

Dieses Repository enthält die stabile öffentliche Version. Software und Originaldokumentation nutzen ihre jeweiligen freien Lizenzen; Markenrechte bleiben vorbehalten. Siehe [LICENSING.md](LICENSING.md). Drittanbieter-Schriften behalten ihre Originallizenzen. macOS-Smoke-Tests bestanden; Linux- und Windows-Kompatibilität nicht unabhängig geprüft. Keine vertraulichen oder Kundendokumente hier speichern.

Betreut von **IT-Service-International**.
