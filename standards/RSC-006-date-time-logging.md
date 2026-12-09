---
title: "Date, Time & Logging"
author: "n0hup // RELAY"
date: "2026-12-09"
version: "1.1.1"
document-id: "RSC-006"
status: "Stable release v1.1.0"
---

# Timestamp conventions
Machine logs MUST use UTC [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html) timestamps, for example 2026-12-04T20:00:00Z. Local displays include an offset when representing a specific instant. Document dates use YYYY-MM-DD. Do not infer a timezone from a bare date.

```text
2026-12-04T20:00:00Z [INFO] System started
2026-12-04T20:00:01Z [OK] BBS online
2026-12-04T20:00:02Z [WARN] Peer unavailable
```

Public website release log retains the historical format YYYY-MM-DD | EVENT | MESSAGE. Operational logs SHOULD include service, event and actionable context. Never write secrets into logs. [RFC 9557](https://www.rfc-editor.org/rfc/rfc9557.html) extensions MAY be used where consumers support them.

References: [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), [RFC 9557](https://www.rfc-editor.org/rfc/rfc9557.html).

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-05 | Initial baseline |
| 1.1 | 2026-12-05 | Consolidated release candidate |

## RFC and RSC hyperlinks / 1.1.1

2026-12-09. RFC and RSC hyperlinks.
