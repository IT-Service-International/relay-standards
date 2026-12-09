![n0hup // RELAY | Standards & Conventions](assets/repository-banner.svg)

# n0hup // RELAY | Standards & Conventions

**RSC v1.1.0 · Стабильный релиз**

Единая система фирменной идентичности, открытых интернет-конвенций, технической документации и воспроизводимой публикации PDF. Сопровождается IT Service International.

## Кратко

| Стандарты | Библиотека шрифтов | Профили PDF | CLI |
|---|---|---|---|
| 16 | 12 семейств / 180 файлов | 5 | `relay-doc` |

## Начало работы

- [Брендбук (Markdown)](BRAND-BOOK.md) · [Брендбук (PDF)](docs/pdf/RELAY-Brand-Book-v1.1.pdf)
- [Каталог шрифтов и лицензии](fonts/README.md) · [Реестр шрифтов](fonts/manifest.json)
- [Руководство CLI](docs/RELAYDOC.md) · [Шаблон документа](templates/document.md)
- [Процесс подготовки документов](docs/WORKFLOW.md) · [Руководство по типографике](docs/TYPOGRAPHY-GUIDE.md) · [Каталог шрифтов PDF](docs/pdf/RELAY-Font-Catalog-v1.1.pdf) · [Ссылки RFC](REFERENCES.md)
- [Контрольный список релиза](RELEASE-CHECKLIST.md) · [Уведомление о распространении](REPOSITORY-NOTICE.md)

## Палитра бренда

![Цветовая палитра бренда](assets/palette.svg)

## Установка

См. [установку, обновление и удаление](docs/INSTALL.md). Из доверенной копии: `./install.sh install` (без sudo).

## Быстрый старт

Требуются Pandoc, XeLaTeX и texlua. Glow необязателен для просмотра Markdown.

```bash
./bin/relay-doc doctor
./bin/relay-doc profiles
./bin/relay-doc preview examples/sample.md
./bin/relay-doc render examples/sample.md --profile technical --output sample.pdf
./bin/relay-doc check sample.pdf
```

Генератор проверяет встраивание шрифтов до публикации и не перезаписывает существующие файлы.

## Профили документов

| Профиль | Просмотр PDF |
|---|---|
| Business | [business.pdf](examples/pdf-jetbrains/business.pdf) |
| Technical | [technical.pdf](examples/pdf-jetbrains/technical.pdf) |
| Legal | [legal.pdf](examples/pdf-jetbrains/legal.pdf) |
| Editorial | [editorial.pdf](examples/pdf-jetbrains/editorial.pdf) |
| Terminal | [terminal.pdf](examples/pdf-jetbrains/terminal.pdf) |

## Реестр стандартов

| ID | Стандарт | Версия |
|---|---|---|
| [RSC-001](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-001-brand-identity.html) | [Фирменная идентичность](standards/RSC-001-brand-identity.md) | 1.1 |
| [RSC-002](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-002-email-messaging.html) | [Электронная почта и сообщения](standards/RSC-002-email-messaging.md) | 1.1 |
| [RSC-003](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-003-netiquette-conduct.html) | [Сетевой этикет и поведение](standards/RSC-003-netiquette-conduct.md) | 1.1 |
| [RSC-004](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-004-typography-colors.html) | [Типографика и цвета](standards/RSC-004-typography-colors.md) | 1.1 |
| [RSC-005](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-005-internationalization.html) | [Интернационализация](standards/RSC-005-internationalization.md) | 1.1 |
| [RSC-006](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-006-date-time-logging.html) | [Дата, время и журналы](standards/RSC-006-date-time-logging.md) | 1.1 |
| [RSC-007](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-007-technical-documentation.html) | [Техническая документация](standards/RSC-007-technical-documentation.md) | 1.1 |
| [RSC-008](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-008-content-media-formats.html) | [Форматы содержимого и медиа](standards/RSC-008-content-media-formats.md) | 1.1 |
| [RSC-009](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-009-naming-conventions.html) | [Правила именования](standards/RSC-009-naming-conventions.md) | 1.1 |
| [RSC-010](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-010-versioning-release-management.html) | [Версионирование и управление релизами](standards/RSC-010-versioning-release-management.md) | 1.1 |
| [RSC-011](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-011-markdown-authoring.html) | [Стандарт подготовки Markdown](standards/RSC-011-markdown-authoring.md) | 1.1 |
| [RSC-012](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-012-document-typography-layout.html) | [Типографика и оформление документов](standards/RSC-012-document-typography-layout.md) | 1.1 |
| [RSC-013](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-013-pdf-publishing.html) | [Стандарт публикации PDF](standards/RSC-013-pdf-publishing.md) | 1.1 |
| [RSC-014](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-014-document-templates-profiles.html) | [Шаблоны и профили документов](standards/RSC-014-document-templates-profiles.md) | 1.1 |
| [RSC-015](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-015-document-naming-classification.html) | [Именование и классификация документов](standards/RSC-015-document-naming-classification.md) | 1.1 |
| [RSC-016](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-016-font-library-licensing.html) | [Библиотека шрифтов и лицензирование](standards/RSC-016-font-library-licensing.md) | 1.1 |

## Лицензирование

Оригинальное ПО: MIT · Документация: CC BY 4.0 · Бренд: права сохранены. См. [матрицу лицензий](LICENSING.md) и [лицензию ПО](LICENSE).

## Портал документации

[Инструкция портала](docs/PORTAL.md) · [Исходник каталога](portal/index.html). Публичный сайт: https://n0hup.nl/docs/standards/. Каталог показывает полноту переводов; нормативным остаётся английский оригинал.

## Непрерывная интеграция

См. [проверки CI и локальные тесты](docs/CI.md).

## Управление

Репозиторий содержит стабильный публичный релиз. ПО и оригинальная документация используют соответствующие открытые лицензии; права на бренд сохранены. См. [LICENSING.md](LICENSING.md). Сторонние шрифты сохраняют исходные лицензии. Smoke-тесты macOS пройдены; совместимость Linux и Windows независимо не подтверждена. Не храните здесь конфиденциальные документы и документы клиентов.

Сопровождается **IT-Service-International**.
