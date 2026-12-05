---
title: "Font Library & Licensing"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-016"
status: "Release candidate v1.1"
---

# Font library

A controlled library MUST retain unmodified original font files, license notices, source URL, font version and SHA-256. Prefer SIL OFL 1.1 families. System or proprietary fonts remain external prerequisites unless redistribution is explicitly licensed. Patched Nerd Fonts require a separate review of the included glyph licenses before external redistribution.

# PDF embedding

All externally delivered text PDFs MUST have their used font resources embedded wherever the font license permits. If embedding is prohibited or fails, use a licensed alternative and regenerate. Subset embedding is acceptable and preferred for normal publication. Never bypass embedding restrictions.

The local renderer MUST run the font check before publishing. Its check covers page font resources and nested Form XObjects of generated PDFs; other structures, external PDFs and archival compliance require independent validation (e.g. pdffonts and, if required, veraPDF). Embedded fonts do not certify PDF/A or accessibility.

# Inventory

See fonts/README.md and fonts/manifest.json. Open font licenses allow document embedding without changing the document's license. Review specific terms before font redistribution.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-05 | Initial baseline |
| 1.1 | 2026-12-05 | Consolidated release candidate |
