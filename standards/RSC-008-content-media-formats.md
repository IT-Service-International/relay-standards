---
title: "Content & Media Formats"
author: "n0hup // RELAY"
date: "2026-12-09"
version: "1.1.1"
document-id: "RSC-008"
status: "Stable release v1.1.0"
---

# Media types
| Content | Type |
|---|---|
| Plain text | text/plain |
| HTML | text/html |
| PDF | application/pdf |
| JSON | application/json |
| PNG | image/png |
| ZIP | application/zip |

Automated rich email SHOULD include plain and HTML alternatives using multipart/alternative. Attachments use appropriate MIME types and meaningful filenames. Use standard libraries to serialize mail. Text versions MUST preserve essential content. Prefer text-based signatures, not image-only signatures.

Reference: [RFC 2046](https://www.rfc-editor.org/rfc/rfc2046.html) (MIME media types); listed modern media types follow their respective registrations.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-05 | Initial baseline |
| 1.1 | 2026-12-05 | Consolidated release candidate |

## RFC and RSC hyperlinks / 1.1.1

2026-12-09. RFC and RSC hyperlinks.
