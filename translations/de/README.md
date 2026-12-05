![n0hup // RELAY | Standards & Conventions](assets/repository-banner.svg)

# n0hup // RELAY | Standards & Conventions

**Version 1.1 · Öffentlicher Freigabekandidat**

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
| RSC-001 | [Markenidentität](standards/RSC-001-brand-identity.md) | 1.1 |
| RSC-002 | [E-Mail und Nachrichten](standards/RSC-002-email-messaging.md) | 1.1 |
| RSC-003 | [Netiquette und Verhalten](standards/RSC-003-netiquette-conduct.md) | 1.1 |
| RSC-004 | [Typografie und Farben](standards/RSC-004-typography-colors.md) | 1.1 |
| RSC-005 | [Internationalisierung](standards/RSC-005-internationalization.md) | 1.1 |
| RSC-006 | [Datum, Zeit und Protokollierung](standards/RSC-006-date-time-logging.md) | 1.1 |
| RSC-007 | [Technische Dokumentation](standards/RSC-007-technical-documentation.md) | 1.1 |
| RSC-008 | [Inhalts- und Medienformate](standards/RSC-008-content-media-formats.md) | 1.1 |
| RSC-009 | [Namenskonventionen](standards/RSC-009-naming-conventions.md) | 1.1 |
| RSC-010 | [Versionierung und Freigabemanagement](standards/RSC-010-versioning-release-management.md) | 1.1 |
| RSC-011 | [Standard für Markdown-Erstellung](standards/RSC-011-markdown-authoring.md) | 1.1 |
| RSC-012 | [Dokumenttypografie und Layout](standards/RSC-012-document-typography-layout.md) | 1.1 |
| RSC-013 | [Standard für PDF-Veröffentlichung](standards/RSC-013-pdf-publishing.md) | 1.1 |
| RSC-014 | [Dokumentvorlagen und Profile](standards/RSC-014-document-templates-profiles.md) | 1.1 |
| RSC-015 | [Dokumentbenennung und Klassifizierung](standards/RSC-015-document-naming-classification.md) | 1.1 |
| RSC-016 | [Schriftbibliothek und Lizenzierung](standards/RSC-016-font-library-licensing.md) | 1.1 |

## Lizenzierung

Originalsoftware: MIT · Dokumentation: CC BY 4.0 · Marke: Rechte vorbehalten. Siehe [Lizenzmatrix](LICENSING.md) und [Softwarelizenz](LICENSE).

## Dokumentationsportal

[Portalanleitung](docs/PORTAL.md) · [Katalogquelle](portal/index.html). Öffentliche Website: https://n0hup.nl/docs/standards/. Russische und deutsche Übersetzungen sind für den gesamten Katalog verfügbar; Englisch bleibt normativ.

## Kontinuierliche Integration

Siehe [CI-Prüfungen und lokale Testanleitung](docs/CI.md).

## Governance

Dieses Repository ist ein öffentlicher Freigabekandidat, keine endgültige Produktionsfreigabe. Software und Originaldokumentation nutzen ihre jeweiligen freien Lizenzen; Markenrechte bleiben vorbehalten. Siehe [LICENSING.md](LICENSING.md). Drittanbieter-Schriften behalten ihre Originallizenzen. macOS-Smoke-Tests bestanden; Linux- und Windows-Kompatibilität sowie vollständige visuelle PDF-Prüfung sind noch nicht bestätigt. Keine vertraulichen oder Kundendokumente hier speichern.

Betreut von **IT-Service-International**.
