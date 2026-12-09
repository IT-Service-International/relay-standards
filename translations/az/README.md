![n0hup // RELAY | Standards & Conventions](assets/repository-banner.svg)

# n0hup // RELAY | Standards & Conventions

**RSC v1.1.0 · Sabit buraxılış**

Brend kimliyi, açıq internet konvensiyaları, texniki sənədləşmə və təkrarlana bilən PDF nəşri üçün vahid sistem. IT Service International tərəfindən müşayiət edilir.

## Qısa baxış

| Standartlar | Şrift kitabxanası | PDF profilləri | CLI |
|---|---|---|---|
| 16 | 12 ailə / 180 fayl | 5 | `relay-doc` |

## Buradan başlayın

- [Brend kitabı (Markdown)](BRAND-BOOK.md) · [Brend kitabı (PDF)](docs/pdf/RELAY-Brand-Book-v1.1.pdf)
- [Şrift kataloqu və lisenziyalar](fonts/README.md) · [Şrift manifesti](fonts/manifest.json)
- [CLI təlimatı](docs/RELAYDOC.md) · [Sənəd şablonu](templates/document.md)
- [Sənəd iş axını](docs/WORKFLOW.md) · [Tipoqrafiya təlimatı](docs/TYPOGRAPHY-GUIDE.md) · [Şrift kataloqu PDF](docs/pdf/RELAY-Font-Catalog-v1.1.pdf) · [RFC istinadları](REFERENCES.md)
- [Buraxılış siyahısı](RELEASE-CHECKLIST.md) · [Paylama bildirişi](REPOSITORY-NOTICE.md)

## Brend palitrası

![Brend rəng palitrası](assets/palette.svg)

## Quraşdırma

Bax [quraşdırma, yeniləmə və silinmə](docs/INSTALL.md). Etibarlı nüsxədən: `./install.sh install` (sudo olmadan).

## Sürətli başlanğıc

Pandoc, XeLaTeX və texlua tələb olunur. Glow Markdown önbaxış üçün seçimdir.

```bash
./bin/relay-doc doctor
./bin/relay-doc profiles
./bin/relay-doc preview examples/sample.md
./bin/relay-doc render examples/sample.md --profile technical --output sample.pdf
./bin/relay-doc check sample.pdf
```

Render aləti nəşrdən əvvəl şrift yerləşdirilməsini yoxlayır və mövcud faylı əvəz etmir.

## Sənəd profilləri

| Profile | PDF önbaxış |
|---|---|
| Business | [business.pdf](examples/pdf-jetbrains/business.pdf) |
| Technical | [technical.pdf](examples/pdf-jetbrains/technical.pdf) |
| Legal | [legal.pdf](examples/pdf-jetbrains/legal.pdf) |
| Editorial | [editorial.pdf](examples/pdf-jetbrains/editorial.pdf) |
| Terminal | [terminal.pdf](examples/pdf-jetbrains/terminal.pdf) |

## Standart reyestri

| ID | Standart | Versiya |
|---|---|---|
| [RSC-001](https://n0hup.nl/docs/standards/articles/az--standards--RSC-001-brand-identity.html) | [Brend kimliyi](standards/RSC-001-brand-identity.md) | 1.1 |
| [RSC-002](https://n0hup.nl/docs/standards/articles/az--standards--RSC-002-email-messaging.html) | [Elektron poçt və mesajlaşma](standards/RSC-002-email-messaging.md) | 1.1 |
| [RSC-003](https://n0hup.nl/docs/standards/articles/az--standards--RSC-003-netiquette-conduct.html) | [Şəbəkə etiketi və davranış](standards/RSC-003-netiquette-conduct.md) | 1.1 |
| [RSC-004](https://n0hup.nl/docs/standards/articles/az--standards--RSC-004-typography-colors.html) | [Tipoqrafiya və rənglər](standards/RSC-004-typography-colors.md) | 1.1 |
| [RSC-005](https://n0hup.nl/docs/standards/articles/az--standards--RSC-005-internationalization.html) | [Beynəlmiləlləşdirmə](standards/RSC-005-internationalization.md) | 1.1 |
| [RSC-006](https://n0hup.nl/docs/standards/articles/az--standards--RSC-006-date-time-logging.html) | [Tarix, vaxt və jurnallaşdırma](standards/RSC-006-date-time-logging.md) | 1.1 |
| [RSC-007](https://n0hup.nl/docs/standards/articles/az--standards--RSC-007-technical-documentation.html) | [Texniki sənədləşmə](standards/RSC-007-technical-documentation.md) | 1.1 |
| [RSC-008](https://n0hup.nl/docs/standards/articles/az--standards--RSC-008-content-media-formats.html) | [Məzmun və media formatları](standards/RSC-008-content-media-formats.md) | 1.1 |
| [RSC-009](https://n0hup.nl/docs/standards/articles/az--standards--RSC-009-naming-conventions.html) | [Adlandırma qaydaları](standards/RSC-009-naming-conventions.md) | 1.1 |
| [RSC-010](https://n0hup.nl/docs/standards/articles/az--standards--RSC-010-versioning-release-management.html) | [Versiyalaşdırma və buraxılışların idarə edilməsi](standards/RSC-010-versioning-release-management.md) | 1.1 |
| [RSC-011](https://n0hup.nl/docs/standards/articles/az--standards--RSC-011-markdown-authoring.html) | [Markdown tərtib standartı](standards/RSC-011-markdown-authoring.md) | 1.1 |
| [RSC-012](https://n0hup.nl/docs/standards/articles/az--standards--RSC-012-document-typography-layout.html) | [Sənədlərin tipoqrafiyası və tərtibatı](standards/RSC-012-document-typography-layout.md) | 1.1 |
| [RSC-013](https://n0hup.nl/docs/standards/articles/az--standards--RSC-013-pdf-publishing.html) | [PDF nəşr standartı](standards/RSC-013-pdf-publishing.md) | 1.1 |
| [RSC-014](https://n0hup.nl/docs/standards/articles/az--standards--RSC-014-document-templates-profiles.html) | [Sənəd şablonları və profilləri](standards/RSC-014-document-templates-profiles.md) | 1.1 |
| [RSC-015](https://n0hup.nl/docs/standards/articles/az--standards--RSC-015-document-naming-classification.html) | [Sənədlərin adlandırılması və təsnifatı](standards/RSC-015-document-naming-classification.md) | 1.1 |
| [RSC-016](https://n0hup.nl/docs/standards/articles/az--standards--RSC-016-font-library-licensing.html) | [Şrift kitabxanası və lisenziyalar](standards/RSC-016-font-library-licensing.md) | 1.1 |

## Lisenziyalaşdırma

Orijinal proqram: MIT · Sənədlər: CC BY 4.0 · Brend: hüquqlar qorunur. Bax [lisenziya matrisi](LICENSING.md) və [proqram lisenziyası](LICENSE).

## Sənədləşmə portalı

[Portal təlimatı](docs/PORTAL.md) · [Kataloq mənbəyi](portal/index.html). Açıq sayt: https://n0hup.nl/docs/standards/. Kataloq tərcümə əhatəsini göstərir; ingilis dili normativdir.

## Davamlı inteqrasiya

Bax [CI yoxlamaları və lokal test təlimatı](docs/CI.md).

## Governance

Repo sabit açıq buraxılışı ehtiva edir. Proqram və orijinal sənədlər müvafiq açıq lisenziyalardan istifadə edir; brend hüquqları qorunur. Bax [LICENSING.md](LICENSING.md). Üçüncü tərəf şriftləri orijinal lisenziyalarını saxlayır. macOS smoke testləri keçib; Linux və Windows uyğunluğu müstəqil təsdiqlənməyib. Burada məxfi və müştəri sənədlərini saxlamayın.

Müşayiət edir **IT-Service-International**.
