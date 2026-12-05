![n0hup // RELAY | Standards & Conventions](assets/repository-banner.svg)

# n0hup // RELAY | Standards & Conventions

**Version 1.1 · Публічны кандыдат у рэліз**

Адзіная сістэма брэнда, адкрытых інтэрнэт-канвенцый, тэхнічнай дакументацыі і ўзнаўляльнай публікацыі PDF. Суправаджае IT Service International.

## Каротка

| Стандарты | Бібліятэка шрыфтоў | PDF-профілі | CLI |
|---|---|---|---|
| 16 | 12 сямействаў / 180 файлаў | 5 | `relay-doc` |

## Пачаць тут

- [Брэндбук (Markdown)](BRAND-BOOK.md) · [Брэндбук (PDF)](docs/pdf/RELAY-Brand-Book-v1.1.pdf)
- [Каталог шрыфтоў і ліцэнзій](fonts/README.md) · [Маніфест шрыфтоў](fonts/manifest.json)
- [Кіраўніцтва CLI](docs/RELAYDOC.md) · [Шаблон дакумента](templates/document.md)
- [Працэс дакументаў](docs/WORKFLOW.md) · [Кіраўніцтва па тыпаграфіцы](docs/TYPOGRAPHY-GUIDE.md) · [Каталог шрыфтоў PDF](docs/pdf/RELAY-Font-Catalog-v1.1.pdf) · [Крыніцы RFC](REFERENCES.md)
- [Кантрольны спіс рэлізу](RELEASE-CHECKLIST.md) · [Паведамленне аб распаўсюджванні](REPOSITORY-NOTICE.md)

## Палітра брэнда

![Каляровая палітра брэнда](assets/palette.svg)

## Усталёўка

Гл. [усталёўка, абнаўленне і выдаленне](docs/INSTALL.md). З даверанай копіі: `./install.sh install` (без sudo).

## Хуткі пачатак

Патрэбны Pandoc, XeLaTeX і texlua. Glow неабавязковы для прагляду Markdown.

```bash
./bin/relay-doc doctor
./bin/relay-doc profiles
./bin/relay-doc preview examples/sample.md
./bin/relay-doc render examples/sample.md --profile technical --output sample.pdf
./bin/relay-doc check sample.pdf
```

Рэндэрэр правярае ўбудоўванне шрыфтоў перад публікацыяй і не перазапісвае існыя файлы.

## Профілі дакументаў

| Profile | Прагляд PDF |
|---|---|
| Business | [business.pdf](examples/pdf-jetbrains/business.pdf) |
| Technical | [technical.pdf](examples/pdf-jetbrains/technical.pdf) |
| Legal | [legal.pdf](examples/pdf-jetbrains/legal.pdf) |
| Editorial | [editorial.pdf](examples/pdf-jetbrains/editorial.pdf) |
| Terminal | [terminal.pdf](examples/pdf-jetbrains/terminal.pdf) |

## Рэестр стандартаў

| ID | Стандарт | Версія |
|---|---|---|
| RSC-001 | [Ідэнтычнасць брэнда](standards/RSC-001-brand-identity.md) | 1.1 |
| RSC-002 | [Электронная пошта і паведамленні](standards/RSC-002-email-messaging.md) | 1.1 |
| RSC-003 | [Сеткавы этыкет і паводзіны](standards/RSC-003-netiquette-conduct.md) | 1.1 |
| RSC-004 | [Тыпаграфіка і колеры](standards/RSC-004-typography-colors.md) | 1.1 |
| RSC-005 | [Інтэрнацыяналізацыя](standards/RSC-005-internationalization.md) | 1.1 |
| RSC-006 | [Дата, час і журналяванне](standards/RSC-006-date-time-logging.md) | 1.1 |
| RSC-007 | [Тэхнічная дакументацыя](standards/RSC-007-technical-documentation.md) | 1.1 |
| RSC-008 | [Фарматы змесціва і медыя](standards/RSC-008-content-media-formats.md) | 1.1 |
| RSC-009 | [Правілы наймення](standards/RSC-009-naming-conventions.md) | 1.1 |
| RSC-010 | [Версіі і кіраванне рэлізамі](standards/RSC-010-versioning-release-management.md) | 1.1 |
| RSC-011 | [Стандарт Markdown](standards/RSC-011-markdown-authoring.md) | 1.1 |
| RSC-012 | [Тыпаграфіка і макет дакументаў](standards/RSC-012-document-typography-layout.md) | 1.1 |
| RSC-013 | [Стандарт публікацыі PDF](standards/RSC-013-pdf-publishing.md) | 1.1 |
| RSC-014 | [Шаблоны і профілі дакументаў](standards/RSC-014-document-templates-profiles.md) | 1.1 |
| RSC-015 | [Найменне і класіфікацыя дакументаў](standards/RSC-015-document-naming-classification.md) | 1.1 |
| RSC-016 | [Бібліятэка шрыфтоў і ліцэнзіі](standards/RSC-016-font-library-licensing.md) | 1.1 |

## Ліцэнзаванне

Арыгінальнае ПЗ: MIT · Дакументацыя: CC BY 4.0 · Брэнд: правы захаваны. Гл. [матрыца ліцэнзій](LICENSING.md) і [ліцэнзія ПЗ](LICENSE).

## Партал дакументацыі

[Інструкцыя партала](docs/PORTAL.md) · [Крыніца каталога](portal/index.html). Публічны сайт: https://n0hup.nl/docs/standards/. Каталог паказвае паўнату перакладаў; англійская застаецца нарматыўнай.

## Бесперапынная інтэграцыя

Гл. [праверкі CI і лакальныя тэсты](docs/CI.md).

## Governance

Рэпазіторый - публічны кандыдат, не канчатковы рабочы рэліз. ПЗ і арыгінальная дакументацыя выкарыстоўваюць адпаведныя адкрытыя ліцэнзіі; правы брэнда захаваны. Гл. [LICENSING.md](LICENSING.md). Шрыфты трэціх бакоў захоўваюць арыгінальныя ліцэнзіі. Smoke-тэсты macOS пройдзены; сумяшчальнасць Linux і Windows і поўная візуальная праверка PDF не пацверджаны. Не захоўваць канфідэнцыйныя і кліенцкія дакументы.

Суправаджае **IT-Service-International**.
