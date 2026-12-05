---
title: "Datum, Zeit und Protokollierung"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-006"
status: "Stabile Version v1.1.0"
lang: de
---

# Zeitstempel

Maschinenprotokolle MÜSSEN (MUST) UTC-Zeitstempel nach RFC 3339 verwenden, z. B. 2026-12-04T20:00:00Z. Lokale Anzeigen enthalten beim Darstellen eines Zeitpunkts den Offset. Dokumentdaten: YYYY-MM-DD. Keine Zeitzone aus einem reinen Datum ableiten.

```text
2026-12-04T20:00:00Z [INFO] System started
2026-12-04T20:00:01Z [OK] BBS online
2026-12-04T20:00:02Z [WARN] Peer unavailable
```

Das öffentliche Release-Protokoll der Website bewahrt das historische Format YYYY-MM-DD | EVENT | MESSAGE. Betriebsprotokolle SOLLTEN (SHOULD) Dienst, Ereignis und handlungsrelevanten Kontext enthalten. Keine Geheimnisse protokollieren. Erweiterungen nach RFC 9557 DÜRFEN verwendet werden, sofern die Empfänger sie unterstützen.

Referenzen: RFC 3339, RFC 9557.

## Änderungshistorie

| Version | Datum | Änderung |
|---|---|---|
| 1.0 | 2026-12-05 | Erste Basisversion |
| 1.1 | 2026-12-05 | Konsolidierter Release-Kandidat |
