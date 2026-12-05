---
title: "Schriftbibliothek und Lizenzierung"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-016"
status: "Stabile Version v1.1.0"
lang: de
---

# Schriftbibliothek

Eine verwaltete Bibliothek MUSS (MUST) unveränderte Originalschriftdateien, Lizenzhinweise, Quell-URL, Schriftversion und SHA-256 erhalten. SIL OFL 1.1-Familien bevorzugen. System- oder proprietäre Schriften bleiben externe Voraussetzungen, sofern Weitergabe nicht ausdrücklich lizenziert ist. Modifizierte Nerd Fonts erfordern vor externer Weitergabe eine gesonderte Prüfung der Glyphenlizenzen.

# PDF-Einbettung

Alle extern weitergegebenen Text-PDFs MÜSSEN verwendete Schriftressourcen einbetten, soweit die Lizenz es erlaubt. Bei Verbot oder Fehlschlag eine lizenzierte Alternative wählen und neu erzeugen. Teileinbettung ist für normale Veröffentlichungen zulässig und bevorzugt. Einbettungsbeschränkungen niemals umgehen.

Der lokale Renderer MUSS vor Veröffentlichung die Schriftprüfung ausführen. Sie umfasst Seitenressourcen und verschachtelte Form XObjects erzeugter PDFs; andere Strukturen, externe PDFs und Archivkonformität benötigen unabhängige Validierung (z. B. pdffonts und bei Bedarf veraPDF). Eingebettete Schriften zertifizieren weder PDF/A noch Barrierefreiheit.

# Inventar

Siehe fonts/README.md und fonts/manifest.json. Offene Schriftlizenzen erlauben die Einbettung ohne Änderung der Dokumentlizenz. Spezifische Bedingungen vor Weitergabe der Schrift prüfen.

## Änderungshistorie

| Version | Datum | Änderung |
|---|---|---|
| 1.0 | 2026-12-05 | Erste Basisversion |
| 1.1 | 2026-12-05 | Konsolidierter Release-Kandidat |
