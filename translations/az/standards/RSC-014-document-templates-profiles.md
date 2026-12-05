---
title: "Sənəd şablonları və profilləri"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-014"
status: "Buraxılış namizədi v1.1"
---

# Profillər
- business: məktublar, təkliflər, kommersiya hesabatları.
- technical: təlimatlar, əməliyyat prosedurları, texniki qeydlər, insident hesabatları.
- legal: müqavilələr və rəsmi hüquqi sənədlər.
- editorial: manifestlər, məqalələr və təhlillər.
- terminal: status bülletenləri və CLI nəşrləri.

Profillər profiles/*.yaml-də. Ümumi LaTeX tərtibatı templates/layout.tex. templates/document.md-dən başlayın. Standart olaraq açıq çap sənədi. Tünd terminal variantı və ayrıca üz qabığı gələcək təkmilləşdirmələrdir.

Nümunə: bin/relay-doc examples/sample.md --profile technical --output sample.pdf.

## Dəyişiklik tarixçəsi

| Versiya | Tarix | Dəyişiklik |
|---|---|---|
| 1.0 | 2026-12-05 | İlkin baza |
| 1.1 | 2026-12-05 | Birləşdirilmiş buraxılış namizədi |

## v1.1 alətləri

CLI əmrləri üçün docs/RELAYDOC.md, tərtib və önbaxış üçün docs/WORKFLOW.md, tam şrift kataloqu üçün fonts/README.md.
