# Sənədləşmə portalı

Statik kataloq 16 standartı, brend təlimatını, şrift kataloqunu, quraşdırmanı, lisenziyalaşdırmanı və buraxılış keçidlərini əhatə edir. Yeddi dil (EN, RU, DE, NL, BE, AZ, AR) dəstəklənir; ingilis dili normativ mənbədir. Kataloq tərcümə əhatəsini göstərir və ingilis əvəzedici mətni EN ilə işarələyir. Tərcümə edilmiş məqalələrdə PDF mövcuddur. Axtarış sənəd adları və mənbə yollarını filtrləyir. Portal axtarış məlumatını ötürmür.

Markdown dəyişəndə yenidən qurun:

    python3 tools/build-portal.py

Python 3.9+ və Pandoc tələb olunur. Commit-dən əvvəl yaranmış dəyişiklikləri yoxlayın. Lokal önbaxış:

    python3 -m http.server 8765 --bind 127.0.0.1 --directory portal

http://127.0.0.1:8765 açın. Ctrl+C ilə dayandırın.

## Nəşr

Açıq kataloq mövcud Codeberg Pages saytı https://n0hup.nl/docs/standards/ üçün hazırlanıb. GitHub əsas mənbə və CI platformasıdır. Portal sayt repositoriyasındakı docs/standards/ yoluna köçürülə bilər. Mənbə repositoriyası ayrıca Codeberg-ə güzgülənə bilər; daxili fayllar daxil edilmir. Lokal kommersiya şablonları və dəyişdirilmiş şriftləri köçürməyin.
