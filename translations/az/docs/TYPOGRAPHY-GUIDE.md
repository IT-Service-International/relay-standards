# RELAY şrift seçimi təlimatı v1.1

## Uyğun şrift seçin

| Sənəd və ya səth | Təsdiqli standart | Açıq alternativ / istifadə |
|---|---|---|
| Müştəri hesabatı, təklif, faktura, qəbul | Arial 11 pt | Source Sans 3 və ya IBM Plex Sans gələcək portativ profil üçün |
| Texniki qeyd, prosedur, runbook | Arial 11 pt + JetBrains Mono 10 pt | IBM Plex Sans + IBM Plex Mono |
| Müqavilə, NDA, hüquqi bildiriş | Times New Roman 12 pt | Source Serif 4 və ya Noto Serif yoxlamadan sonra |
| Uzun məqalə, manifest | Palatino 12 pt | Source Serif 4, IBM Plex Serif |
| CLI və terminal | JetBrains Mono 10 pt PDF, 12-14 pt interaktiv | IBM Plex Mono, Menlo |
| Sayt, tətbiq naviqasiyası | Mövcud RELAY monospace dizaynı | Inter oxunaqlı UI, IBM Plex Sans texniki panel |
| Sıx cədvəl və etiket | Əsas mətn şrifti | IBM Plex Sans Condensed |
| Riyaziyyat | Uyğun TeX riyazi şrifti | IBM Plex Math uyğun mühərriklə |
| Latın/yunan/kiril | Yazıya görə yoxlanmış şrift | Noto Sans və ya Noto Serif |
| Ərəb və RTL | Dilə uyğun tərtibat | Noto Sans Arabic |
| Poçt imzası | Courier New 10 pt | Sadə mətn imza konvensiyasını qoruyun |
| Lokal terminal ikonları | JetBrains Mono və ya yoxlanmış sistem şrifti | Hack Nerd Font auditədək lokal |

Alternativlər seçim tövsiyəsidir, avtomatik CLI profili deyil. Qəbuldan əvvəl metrikaları, sətir bölünməsini, qlif əhatəsini, ölçü və PDF yerləşdirilməsini yoxlayın. Dekorasiya üçün əlaqəsiz şriftləri qarışdırmayın. Adi mətn üçün normal, iyerarxiya üçün qalın, vurğu üçün kursiv, əmr üçün monospace. Adi çap ölçülərində oxunaqlılıq.

Sistem ailələri xarici asılılıqdır. fonts/README.md lokal ailələri, mənbələri və lisenziya təsnifatını, fonts/manifest.json hər faylı, dəqiq versiyanı, SHA-256 və yerləşdirmə parametrlərini göstərir. Lisenziya və yoxlama cəmləri ailə qovluqlarındadır. Statik/dəyişən dublikatlardan qaçmaq üçün yalnız lazım olan variantları quraşdırın. Orijinal Hack mövcud deyil; lokal variant fərqlidir.

XeLaTeX ailə axtarışı uğursuzdursa faylı açıq seçin. Ərəb və mürəkkəb yazılar üçün yalnız simvol mövcudluğunu deyil, həqiqi formalaşma və RTL tərtibatını yoxlayın. Yerləşdirilmiş alt çoxluqlar alıcıda şrift quraşdırılmadan görünüşü saxlayır.
