---
title: "Datum, tijd en logging"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-006"
status: "Stabiele release v1.1.0"
---

# Tijdstempelconventies
Machinelogs MOETEN UTC-tijdstempels volgens RFC 3339 gebruiken, bijvoorbeeld 2026-12-04T20:00:00Z. Lokale weergaven bevatten een offset wanneer zij een specifiek tijdstip voorstellen. Documentdatums gebruiken YYYY-MM-DD. Leid geen tijdzone af uit een kale datum.

```text
2026-12-04T20:00:00Z [INFO] System started
2026-12-04T20:00:01Z [OK] BBS online
2026-12-04T20:00:02Z [WARN] Peer unavailable
```

Het openbare releaselog behoudt het historische formaat YYYY-MM-DD | EVENT | MESSAGE. Operationele logs BEHOREN dienst, gebeurtenis en bruikbare context te bevatten. Schrijf nooit geheimen naar logs. RFC 9557-uitbreidingen MOGEN worden gebruikt waar consumenten ze ondersteunen.

Referenties: RFC 3339, RFC 9557.

## Revisiegeschiedenis

| Versie | Datum | Wijziging |
|---|---|---|
| 1.0 | 2026-12-05 | Initiële basis |
| 1.1 | 2026-12-05 | Geconsolideerde releasekandidaat |
