---
title: "Standard für Markdown-Erstellung"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-011"
status: "Stabile Version v1.1.0"
lang: de
---

# Quellformat

Markdown ist die Quelle. PDF ist die Veröffentlichung.

Alle neuen Dokumentquellen MÜSSEN (MUST) UTF-8 Markdown sein, sofern externe Anforderungen nichts anderes vorgeben. Pandoc-kompatibles Markdown, abgegrenzte Codeblöcke, logische Überschriftenhierarchie, zugängliche Tabellen und beschreibende Links nutzen. Assets bei den Quellen speichern, relative Pfade verwenden. Keine Geheimnisse einbetten. Manuelle Zeilenumbrüche im normalen Fließtext vermeiden.

YAML-Metadaten SOLLTEN (SHOULD) title, author, date, version und document-id enthalten. ISO-Daten, ein festgelegtes Profil pro Veröffentlichung und gemeinsame Ablage von Quellen und Assets mit der veröffentlichten Version verwenden.

Siehe templates/document.md.

## Änderungshistorie

| Version | Datum | Änderung |
|---|---|---|
| 1.0 | 2026-12-05 | Erste Basisversion |
| 1.1 | 2026-12-05 | Konsolidierter Release-Kandidat |
