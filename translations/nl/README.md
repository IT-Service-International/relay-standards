![n0hup // RELAY | Standards & Conventions](assets/repository-banner.svg)

# n0hup // RELAY | Standards & Conventions

**RSC v1.1.0 · Stabiele release**

Een uniform raamwerk voor merkidentiteit, open internetconventies, technische documentatie en reproduceerbare PDF-publicatie. Beheerd door IT Service International.

## In één oogopslag

| Standards | Lettertypebibliotheek | PDF-profielen | CLI |
|---|---|---|---|
| 16 | 12 families / 180 bestanden | 5 | `relay-doc` |

## Begin hier

- [Merkhandboek (Markdown)](BRAND-BOOK.md) · [Merkhandboek (PDF)](docs/pdf/RELAY-Brand-Book-v1.1.pdf)
- [Lettertypecatalogus en licenties](fonts/README.md) · [Lettertypemanifest](fonts/manifest.json)
- [CLI-handleiding](docs/RELAYDOC.md) · [Documentsjabloon](templates/document.md)
- [Documentworkflow](docs/WORKFLOW.md) · [Typografiegids](docs/TYPOGRAPHY-GUIDE.md) · [Lettertypecatalogus PDF](docs/pdf/RELAY-Font-Catalog-v1.1.pdf) · [RFC-referenties](REFERENCES.md)
- [Releasechecklist](RELEASE-CHECKLIST.md) · [Distributievermelding](REPOSITORY-NOTICE.md)

## Merkpalet

![Merkkleurenpalet](assets/palette.svg)

## Installatie

Zie [installatie, bijwerken en verwijderen](docs/INSTALL.md). Vanuit een vertrouwde checkout: `./install.sh install` (geen sudo).

## Snelstart

Vereist Pandoc, XeLaTeX en texlua. Glow is optioneel voor Markdown-voorvertoning.

```bash
./bin/relay-doc doctor
./bin/relay-doc profiles
./bin/relay-doc preview examples/sample.md
./bin/relay-doc render examples/sample.md --profile technical --output sample.pdf
./bin/relay-doc check sample.pdf
```

De renderer controleert lettertype-insluiting vóór publicatie en weigert bestaande bestanden te overschrijven.

## Documentprofielen

| Profile | PDF-voorvertoning |
|---|---|
| Business | [business.pdf](examples/pdf-jetbrains/business.pdf) |
| Technical | [technical.pdf](examples/pdf-jetbrains/technical.pdf) |
| Legal | [legal.pdf](examples/pdf-jetbrains/legal.pdf) |
| Editorial | [editorial.pdf](examples/pdf-jetbrains/editorial.pdf) |
| Terminal | [terminal.pdf](examples/pdf-jetbrains/terminal.pdf) |

## Standaardenregister

| ID | Standaard | Versie |
|---|---|---|
| [RSC-001](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-001-brand-identity.html) | [Merkidentiteit](standards/RSC-001-brand-identity.md) | 1.1 |
| [RSC-002](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-002-email-messaging.html) | [E-mail en berichten](standards/RSC-002-email-messaging.md) | 1.1 |
| [RSC-003](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-003-netiquette-conduct.html) | [Netiquette en gedrag](standards/RSC-003-netiquette-conduct.md) | 1.1 |
| [RSC-004](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-004-typography-colors.html) | [Typografie en kleuren](standards/RSC-004-typography-colors.md) | 1.1 |
| [RSC-005](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-005-internationalization.html) | [Internationalisering](standards/RSC-005-internationalization.md) | 1.1 |
| [RSC-006](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-006-date-time-logging.html) | [Datum, tijd en logging](standards/RSC-006-date-time-logging.md) | 1.1 |
| [RSC-007](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-007-technical-documentation.html) | [Technische documentatie](standards/RSC-007-technical-documentation.md) | 1.1 |
| [RSC-008](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-008-content-media-formats.html) | [Inhouds- en mediaformaten](standards/RSC-008-content-media-formats.md) | 1.1 |
| [RSC-009](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-009-naming-conventions.html) | [Naamgevingsconventies](standards/RSC-009-naming-conventions.md) | 1.1 |
| [RSC-010](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-010-versioning-release-management.html) | [Versiebeheer en releasebeheer](standards/RSC-010-versioning-release-management.md) | 1.1 |
| [RSC-011](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-011-markdown-authoring.html) | [Standaard voor Markdown](standards/RSC-011-markdown-authoring.md) | 1.1 |
| [RSC-012](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-012-document-typography-layout.html) | [Documenttypografie en lay-out](standards/RSC-012-document-typography-layout.md) | 1.1 |
| [RSC-013](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-013-pdf-publishing.html) | [Standaard voor PDF-publicatie](standards/RSC-013-pdf-publishing.md) | 1.1 |
| [RSC-014](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-014-document-templates-profiles.html) | [Documentsjablonen en profielen](standards/RSC-014-document-templates-profiles.md) | 1.1 |
| [RSC-015](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-015-document-naming-classification.html) | [Documentnaamgeving en classificatie](standards/RSC-015-document-naming-classification.md) | 1.1 |
| [RSC-016](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-016-font-library-licensing.html) | [Lettertypebibliotheek en licenties](standards/RSC-016-font-library-licensing.md) | 1.1 |

## Licenties

Originele software: MIT · Documentatie: CC BY 4.0 · Merk: rechten voorbehouden. Zie [licentiematrix](LICENSING.md) en [softwarelicentie](LICENSE).

## Documentatieportaal

[Portaalinstructies](docs/PORTAL.md) · [Catalogusbron](portal/index.html). Openbare website: https://n0hup.nl/docs/standards/. De catalogus toont de vertaalstatus; Engels blijft normatief.

## Continue integratie

Zie [CI-controles en lokale testinstructies](docs/CI.md).

## Governance

Dit repository bevat de stabiele openbare release. Software en originele documentatie gebruiken respectieve open licenties; merkrechten blijven voorbehouden. Zie [LICENSING.md](LICENSING.md). Lettertypen van derden behouden hun originele licenties. macOS-smoketests geslaagd; Linux- en Windows-compatibiliteit niet onafhankelijk geverifieerd. Bewaar hier geen vertrouwelijke of klantdocumenten.

Beheerd door **IT-Service-International**.
