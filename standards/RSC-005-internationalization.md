---
title: "Internationalization"
author: "n0hup // RELAY"
date: "2026-12-09"
version: "1.1.1"
document-id: "RSC-005"
status: "Stable release v1.1.0"
---

# Encoding and languages
New text sources, Markdown, JSON, logs, websites and CLI applications MUST use UTF-8. HTML declares UTF-8 and the correct language. Translate explanatory content without changing brand names, domains or callsigns. Support English as the baseline and maintain localized variants where available.

Handle right-to-left languages with appropriate direction and fonts. Test glyph coverage and shaping before publication. Legacy BBS/FidoNet code pages (e.g. CP437/CP866) MAY be used at compatibility boundaries; document conversion and avoid silent corruption.

Reference: [RFC 3629](https://www.rfc-editor.org/rfc/rfc3629.html).

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-05 | Initial baseline |
| 1.1 | 2026-12-05 | Consolidated release candidate |

## RFC and RSC hyperlinks / 1.1.1

2026-12-09. RFC and RSC hyperlinks.
