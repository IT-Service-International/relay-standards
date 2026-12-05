---
title: "Markdown Authoring Standard"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-011"
status: "Release candidate v1.1"
---

# Source format
Markdown is the source. PDF is the publication.

All new document sources MUST be UTF-8 Markdown unless an external requirement dictates otherwise. Use Pandoc-compatible Markdown, fenced code, logical heading hierarchy, accessible tables and descriptive links. Store assets alongside sources and use relative paths. Do not embed secrets. Avoid manual line wrapping in normal prose.

YAML metadata SHOULD include title, author, date, version and document-id. Use ISO dates. Use one designated profile per publication. Keep original sources and assets with the published version.

See templates/document.md.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-05 | Initial baseline |
| 1.1 | 2026-12-05 | Consolidated release candidate |
