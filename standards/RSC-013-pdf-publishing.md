---
title: "PDF Publishing Standard"
author: "n0hup // RELAY"
date: "2026-12-09"
version: "1.1.1"
document-id: "RSC-013"
status: "Stable release v1.1.0"
---

# Pipeline
Author in Zed or vi. Convert using Pandoc and XeLaTeX with a profile and shared layout. Git tracks sources. PDF is a derived publication, not the editing master.

All externally delivered text PDFs MUST embed licensed font resources. The renderer checks generated page and Form font resources before publication ([RSC-016](https://n0hup.nl/docs/standards/articles/standards--RSC-016-font-library-licensing.html)). Before release check page breaks, page numbers, font embedding, glyph coverage, links, tables, code and metadata. For multilingual releases verify shaping and fallback. PDF/A or accessibility conformance requires a dedicated validated workflow; normal XeLaTeX output does not imply conformance.

Use bin/relay-doc as a local renderer if dependencies are installed. It must not overwrite an existing output unless explicitly requested. Keep source, template, profile and release version together.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-05 | Initial baseline |
| 1.1 | 2026-12-05 | Consolidated release candidate |

## RFC and RSC hyperlinks / 1.1.1

2026-12-09. RFC and RSC hyperlinks.
