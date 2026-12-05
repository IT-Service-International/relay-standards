---
title: "Document Templates & Profiles"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-014"
status: "Release candidate v1.1"
---

# Profiles
- business: letters, proposals, commercial reports.
- technical: manuals, runbooks, technical notes, incident reports.
- legal: agreements and formal legal documents.
- editorial: manifestos, essays and analysis.
- terminal: status bulletins and CLI-oriented publications.

Profiles reside in profiles/*.yaml. Shared LaTeX layout is templates/layout.tex. Start with templates/document.md. Use a light printable document by default. A dark terminal variant and dedicated cover templates remain future enhancements.

Example: bin/relay-doc examples/sample.md --profile technical --output sample.pdf.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-05 | Initial baseline |
| 1.1 | 2026-12-05 | Consolidated release candidate |

## v1.1 tooling

See docs/RELAYDOC.md for CLI commands, docs/WORKFLOW.md for authoring and preview, and fonts/README.md for the full font catalog.
