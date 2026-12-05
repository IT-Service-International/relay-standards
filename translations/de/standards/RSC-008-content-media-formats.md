---
title: "Inhalts- und Medienformate"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-008"
status: "Stabile Version v1.1.0"
lang: de
---

# Medientypen

| Inhalt | Typ |
|---|---|
| Klartext | text/plain |
| HTML | text/html |
| PDF | application/pdf |
| JSON | application/json |
| PNG | image/png |
| ZIP | application/zip |

Automatische formatierte E-Mails SOLLTEN (SHOULD) Klartext- und HTML-Alternativen mittels multipart/alternative enthalten. Anhänge verwenden passende MIME-Typen und aussagekräftige Dateinamen. Standardbibliotheken zur Serialisierung nutzen. Textfassungen MÜSSEN wesentliche Inhalte erhalten. Textsignaturen gegenüber reinen Bildsignaturen bevorzugen.

Referenz: RFC 2046 (MIME-Medientypen); die genannten modernen Typen folgen ihren jeweiligen Registrierungen.

## Änderungshistorie

| Version | Datum | Änderung |
|---|---|---|
| 1.0 | 2026-12-05 | Erste Basisversion |
| 1.1 | 2026-12-05 | Konsolidierter Release-Kandidat |
