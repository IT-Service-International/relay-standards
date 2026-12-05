---
title: "Documentsjablonen en profielen"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-014"
status: "Stabiele release v1.1.0"
---

# Profielen
- business: brieven, voorstellen, commerciële rapporten.
- technical: handleidingen, runbooks, technische notities, incidentrapporten.
- legal: overeenkomsten en formele juridische documenten.
- editorial: manifesten, essays en analyses.
- terminal: statusbulletins en CLI-gerichte publicaties.

Profielen staan in profiles/*.yaml. Gedeelde LaTeX-lay-out: templates/layout.tex. Begin met templates/document.md. Gebruik standaard een licht afdrukbaar document. Een donkere terminalvariant en aparte omslagsjablonen blijven toekomstige uitbreidingen.

Voorbeeld: bin/relay-doc examples/sample.md --profile technical --output sample.pdf.

## Revisiegeschiedenis

| Versie | Datum | Wijziging |
|---|---|---|
| 1.0 | 2026-12-05 | Initiële basis |
| 1.1 | 2026-12-05 | Geconsolideerde releasekandidaat |

## v1.1 hulpmiddelen

Zie docs/RELAYDOC.md voor CLI-opdrachten, docs/WORKFLOW.md voor schrijven en voorvertoning, en fonts/README.md voor de volledige lettertypecatalogus.
