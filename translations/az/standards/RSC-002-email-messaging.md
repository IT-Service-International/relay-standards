---
title: "Elektron poçt və mesajlaşma"
author: "n0hup // RELAY"
date: "2026-12-09"
version: "1.1.1"
document-id: "RSC-002"
status: "Sabit buraxılış v1.1.0"
---

# Tərtibat
Yeni HTML mesajları üçün Arial 11 pt, #202124 TÖVSİYƏ OLUNUR (SHOULD). Cavablar və yönləndirmələr: Arial 11 pt, #34495E. Brend sətri: Courier New 10 pt, #526B57.

Hər RELAY imzası boş sətirdən sonra iki ASCII defisi və dəqiq bir boşluqla başlamalı, sonra yeni sətir gəlməlidir. Növbəti sətir Best regards, olmalıdır. Sadə mətndə son boşluğu qoruyun.

```text
Confirmed. Please proceed.

-- 
Best regards,
[Operator name]
n0hup // RELAY
n0hup.nl
Connection lost. Mission continues.
```

Cavablarda operator adı və n0hup // RELAY ilə qısa imzaya İCAZƏ VERİLİR (MAY). Mənalı mövzu seçin və rəsmi yazışmada From, Date, To və Subject saxlayın. Texniki müzakirələrdə yalnız aid olan hissəni > ilə sitat gətirin; dərin səviyyələr >> və >>>. Tam qeydləri ayrıca saxlayın.

| Mac üçün Outlook parametri | Tövsiyə |
|---|---|
| CC göstərilsin | AKTİV |
| BCC göstərilsin | QEYRİ-AKTİV |
| Özünü avtomatik əlavə et | Əlavə etmə |
| Ayrı yazı pəncərəsi | AKTİV |
| Göndərişi geri qaytar | Dəstəklənirsə 10 saniyə |
| Orijinalı girintilə | QEYRİ-AKTİV |
| Orijinal format | Uyğundursa QEYRİ-AKTİV |
| Yalnız seçilmiş mətnə cavab | QEYRİ-AKTİV |
| Göndərdikdən sonra orijinalı bağla | AKTİV |
| Atribusiya | From, Date, To, Subject |
| Poçt birləşdirmə hesabı | Nəzərdə tutulan hesabı yoxla; Eurodesign yalnız Eurodesign işi üçün |

Sadə mətn üçün 72 simvol hədəflənir; Format=Flowed sitat işarələri və boşluqlar daxil 78 simvoldan artıq olmamalıdır. HTML mətnini əl ilə bölməyin. Kod və ASCII sxemlərin sabit tərtibatını qoruyun. Açıq və tünd poçt görünüşünü yoxlayın.

Poçt qutuları: relay@n0hup.nl (ümumi); engage@n0hup.nl (müştəri/müqavilə); talent@n0hup.nl (işə qəbul).

Avtomatik mövzular: [RELAY][CATEGORY] Description, INCIDENT, MAINTENANCE, RELEASE, SECURITY, RECOVERY və ya REPORT. Poçt kitabxanasında Message-ID, In-Reply-To və References saxlanmalıdır.

İstinadlar: [RFC 3676](https://www.rfc-editor.org/rfc/rfc3676.html), [RFC 5322](https://www.rfc-editor.org/rfc/rfc5322.html). İmza ayırıcısı sadə mətn konvensiyasıdır; boş sətir və salamlaşmanın yerləşməsi RELAY-a məxsusdur.

## Dəyişiklik tarixçəsi

| Versiya | Tarix | Dəyişiklik |
|---|---|---|
| 1.0 | 2026-12-05 | İlkin baza |
| 1.1 | 2026-12-05 | Birləşdirilmiş buraxılış namizədi |

## RFC və RSC hiperkeçidləri / 1.1.1

2026-12-09. RFC və RSC hiperkeçidləri.
