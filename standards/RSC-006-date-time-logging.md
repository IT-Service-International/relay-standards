---
title: "Date, Time & Logging"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-006"
status: "Release candidate v1.1"
---

# Timestamp conventions
Machine logs MUST use UTC RFC 3339 timestamps, for example 2026-12-04T20:00:00Z. Local displays include an offset when representing a specific instant. Document dates use YYYY-MM-DD. Do not infer a timezone from a bare date.

```text
2026-12-04T20:00:00Z [INFO] System started
2026-12-04T20:00:01Z [OK] BBS online
2026-12-04T20:00:02Z [WARN] Peer unavailable
```

Public website release log retains the historical format YYYY-MM-DD | EVENT | MESSAGE. Operational logs SHOULD include service, event and actionable context. Never write secrets into logs. RFC 9557 extensions MAY be used where consumers support them.

References: RFC 3339, RFC 9557.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-05 | Initial baseline |
| 1.1 | 2026-12-05 | Consolidated release candidate |
