---
title: "Tarix, vaxt və jurnallaşdırma"
author: "n0hup // RELAY"
date: "2026-12-09"
version: "1.1.1"
document-id: "RSC-006"
status: "Sabit buraxılış v1.1.0"
---

# Vaxt nişanları
Maşın jurnalları MÜTLƏQ UTC [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html) vaxt nişanlarından istifadə etməlidir, məsələn 2026-12-04T20:00:00Z. Yerli görünüş konkret anı göstərdikdə vaxt fərqini daxil edir. Sənəd tarixləri YYYY-MM-DD. Tək tarixdən saat qurşağı çıxarmayın.

```text
2026-12-04T20:00:00Z [INFO] System started
2026-12-04T20:00:01Z [OK] BBS online
2026-12-04T20:00:02Z [WARN] Peer unavailable
```

Açıq sayt buraxılış jurnalı tarixi YYYY-MM-DD | EVENT | MESSAGE formatını saxlayır. Əməliyyat jurnallarında xidmət, hadisə və faydalı kontekst tövsiyə olunur. Jurnallara sirr yazmayın. [RFC 9557](https://www.rfc-editor.org/rfc/rfc9557.html) genişləndirmələrinə dəstək olduqda icazə verilir.

İstinadlar: [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), [RFC 9557](https://www.rfc-editor.org/rfc/rfc9557.html).

## Dəyişiklik tarixçəsi

| Versiya | Tarix | Dəyişiklik |
|---|---|---|
| 1.0 | 2026-12-05 | İlkin baza |
| 1.1 | 2026-12-05 | Birləşdirilmiş buraxılış namizədi |

## RFC və RSC hiperkeçidləri / 1.1.1

2026-12-09. RFC və RSC hiperkeçidləri.
