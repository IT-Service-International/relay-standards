![n0hup // RELAY | Standards & Conventions](assets/repository-banner.svg)

# n0hup // RELAY | Standards & Conventions

**RSC v1.1.0 · إصدار مستقر**

إطار موحد لهوية العلامة وأعراف الإنترنت المفتوحة والتوثيق التقني ونشر PDF القابل للتكرار. تديره IT Service International.

## نظرة عامة

| المعايير | مكتبة الخطوط | ملفات PDF | CLI |
|---|---|---|---|
| 16 | 12 عائلة / 180 ملفاً | 5 | `relay-doc` |

## ابدأ هنا

- [دليل العلامة (Markdown)](BRAND-BOOK.md) · [دليل العلامة (PDF)](docs/pdf/RELAY-Brand-Book-v1.1.pdf)
- [دليل الخطوط والتراخيص](fonts/README.md) · [بيان الخطوط](fonts/manifest.json)
- [دليل CLI](docs/RELAYDOC.md) · [قالب وثيقة](templates/document.md)
- [سير الوثائق](docs/WORKFLOW.md) · [دليل الطباعة](docs/TYPOGRAPHY-GUIDE.md) · [دليل الخطوط PDF](docs/pdf/RELAY-Font-Catalog-v1.1.pdf) · [مراجع RFC](REFERENCES.md)
- [قائمة مراجعة الإصدار](RELEASE-CHECKLIST.md) · [إشعار التوزيع](REPOSITORY-NOTICE.md)

## لوحة العلامة

![لوحة ألوان العلامة](assets/palette.svg)

## التثبيت

انظر [التثبيت والتحديث والإزالة](docs/INSTALL.md). من نسخة موثوقة: `./install.sh install` (دون sudo).

## بدء سريع

يتطلب Pandoc وXeLaTeX وtexlua. Glow اختياري لمعاينة Markdown.

```bash
./bin/relay-doc doctor
./bin/relay-doc profiles
./bin/relay-doc preview examples/sample.md
./bin/relay-doc render examples/sample.md --profile technical --output sample.pdf
./bin/relay-doc check sample.pdf
```

يفحص المصير تضمين الخطوط قبل النشر ويرفض استبدال الملفات الموجودة.

## ملفات تعريف الوثائق

| Profile | معاينة PDF |
|---|---|
| Business | [business.pdf](examples/pdf-jetbrains/business.pdf) |
| Technical | [technical.pdf](examples/pdf-jetbrains/technical.pdf) |
| Legal | [legal.pdf](examples/pdf-jetbrains/legal.pdf) |
| Editorial | [editorial.pdf](examples/pdf-jetbrains/editorial.pdf) |
| Terminal | [terminal.pdf](examples/pdf-jetbrains/terminal.pdf) |

## سجل المعايير

| المعرف | المعيار | النسخة |
|---|---|---|
| [RSC-001](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-001-brand-identity.html) | [هوية العلامة](standards/RSC-001-brand-identity.md) | 1.1 |
| [RSC-002](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-002-email-messaging.html) | [البريد والمراسلات](standards/RSC-002-email-messaging.md) | 1.1 |
| [RSC-003](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-003-netiquette-conduct.html) | [آداب الشبكة والسلوك](standards/RSC-003-netiquette-conduct.md) | 1.1 |
| [RSC-004](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-004-typography-colors.html) | [الطباعة والألوان](standards/RSC-004-typography-colors.md) | 1.1 |
| [RSC-005](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-005-internationalization.html) | [التدويل](standards/RSC-005-internationalization.md) | 1.1 |
| [RSC-006](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-006-date-time-logging.html) | [التاريخ والوقت والسجلات](standards/RSC-006-date-time-logging.md) | 1.1 |
| [RSC-007](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-007-technical-documentation.html) | [التوثيق التقني](standards/RSC-007-technical-documentation.md) | 1.1 |
| [RSC-008](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-008-content-media-formats.html) | [تنسيقات المحتوى والوسائط](standards/RSC-008-content-media-formats.md) | 1.1 |
| [RSC-009](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-009-naming-conventions.html) | [قواعد التسمية](standards/RSC-009-naming-conventions.md) | 1.1 |
| [RSC-010](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-010-versioning-release-management.html) | [إدارة النسخ والإصدارات](standards/RSC-010-versioning-release-management.md) | 1.1 |
| [RSC-011](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-011-markdown-authoring.html) | [معيار Markdown](standards/RSC-011-markdown-authoring.md) | 1.1 |
| [RSC-012](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-012-document-typography-layout.html) | [طباعة الوثائق وتخطيطها](standards/RSC-012-document-typography-layout.md) | 1.1 |
| [RSC-013](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-013-pdf-publishing.html) | [معيار نشر PDF](standards/RSC-013-pdf-publishing.md) | 1.1 |
| [RSC-014](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-014-document-templates-profiles.html) | [قوالب الوثائق وملفات التعريف](standards/RSC-014-document-templates-profiles.md) | 1.1 |
| [RSC-015](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-015-document-naming-classification.html) | [تسمية الوثائق وتصنيفها](standards/RSC-015-document-naming-classification.md) | 1.1 |
| [RSC-016](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-016-font-library-licensing.html) | [مكتبة الخطوط والتراخيص](standards/RSC-016-font-library-licensing.md) | 1.1 |

## الترخيص

البرنامج الأصلي: MIT · الوثائق: CC BY 4.0 · العلامة: الحقوق محفوظة. انظر [مصفوفة الترخيص](LICENSING.md) و[ترخيص البرنامج](LICENSE).

## بوابة الوثائق

[تعليمات البوابة](docs/PORTAL.md) · [مصدر الدليل](portal/index.html). الموقع العام: https://n0hup.nl/docs/standards/. يوضح الدليل تغطية الترجمات؛ الإنجليزية المرجع المعياري.

## التكامل المستمر

انظر [فحوص CI وتعليمات الاختبار المحلي](docs/CI.md).

## Governance

يحتوي المستودع على الإصدار العام المستقر. يستخدم البرنامج والوثائق الأصلية تراخيصهما المفتوحة؛ حقوق العلامة محفوظة. انظر [LICENSING.md](LICENSING.md). تحتفظ خطوط الأطراف الثالثة بتراخيصها. نجحت اختبارات macOS؛ لم يتحقق مستقلاً من توافق Linux وWindows. لا تحفظ وثائق سرية أو خاصة بالعملاء هنا.

تديره **IT-Service-International**.
