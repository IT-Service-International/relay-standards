---
title: "Dokumentvorlagen und Profile"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-014"
status: "Stabile Version v1.1.0"
lang: de
---

# Profile

- business: Briefe, Angebote, Geschäftsberichte.
- technical: Handbücher, Betriebsanleitungen, technische Notizen, Incident-Berichte.
- legal: Verträge und formelle juristische Dokumente.
- editorial: Manifeste, Essays und Analysen.
- terminal: Statusmeldungen und CLI-orientierte Publikationen.

Profile befinden sich in profiles/*.yaml. Gemeinsames LaTeX-Layout: templates/layout.tex. Mit templates/document.md beginnen. Standardmäßig ein helles druckbares Dokument verwenden. Dunkle Terminalvariante und eigene Deckblattvorlagen bleiben zukünftige Verbesserungen.

Beispiel: bin/relay-doc examples/sample.md --profile technical --output sample.pdf.

## Änderungshistorie

| Version | Datum | Änderung |
|---|---|---|
| 1.0 | 2026-12-05 | Erste Basisversion |
| 1.1 | 2026-12-05 | Konsolidierter Release-Kandidat |


## Werkzeuge v1.1

Siehe docs/RELAYDOC.md für CLI-Befehle, docs/WORKFLOW.md für Schreiben und Vorschau sowie fonts/README.md für den vollständigen Schriftkatalog.
