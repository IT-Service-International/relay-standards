---
title: "Standard für PDF-Veröffentlichung"
author: "n0hup // RELAY"
date: "2026-12-09"
version: "1.1.1"
document-id: "RSC-013"
status: "Stabile Version v1.1.0"
lang: de
---

# Ablauf

In Zed oder vi schreiben. Mit Pandoc und XeLaTeX unter Nutzung eines Profils und eines gemeinsamen Layouts konvertieren. Git verfolgt Quellen. PDF ist eine abgeleitete Veröffentlichung, kein Bearbeitungsoriginal.

Alle extern weitergegebenen Text-PDFs MÜSSEN (MUST) verwendete Schriften einbetten, soweit die Lizenz es erlaubt. Der Renderer prüft Seiten- und Form-XObject-Schriftressourcen vor Veröffentlichung ([RSC-016](https://n0hup.nl/docs/standards/articles/de--standards--RSC-016-font-library-licensing.html)). Seitenumbrüche, Nummerierung, Einbettung, Zeichenabdeckung, Links, Tabellen, Code und Metadaten prüfen. Bei mehrsprachigen Releases Glyphenformung und Ersatzschriften prüfen. PDF/A oder Barrierefreiheit erfordern einen eigens validierten Ablauf; reguläre XeLaTeX-Ausgabe ist kein Konformitätsnachweis.

bin/relay-doc lokal verwenden, wenn Abhängigkeiten installiert sind. Vorhandene Ausgaben dürfen ohne expliziten Wunsch nicht überschrieben werden. Quelle, Vorlage, Profil und Release-Version gemeinsam aufbewahren.

## Änderungshistorie

| Version | Datum | Änderung |
|---|---|---|
| 1.0 | 2026-12-05 | Erste Basisversion |
| 1.1 | 2026-12-05 | Konsolidierter Release-Kandidat |

## RFC- und RSC-Hyperlinks / 1.1.1

2026-12-09. RFC- und RSC-Hyperlinks.
