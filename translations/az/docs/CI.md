# Standartlar üçün CI

Workflow main-ə yönələn push və pull request, həmçinin əl ilə işə salınmada işləyir. Repo üçün yalnız oxuma icazəsinə malikdir, artefakt nəşr etmir və heç nə deploy etmir.

Yoxlamalar:
- 16 standart identifikatoru, beş PDF profili, daxili və dəyişdirilmiş şrift resurslarının olmaması.
- 180 izlənən şrift faylının manifest və SHA-256 ilə uyğunluğu, ailə üzrə bildirişlər.
- Pandoc UTF-8 Markdown təhlili və nisbi fayl keçidləri (xarici URL və anchor yoxlanmır).
- Bash sintaksisi və CLI smoke testləri: beş profil, şrift yerləşdirilməsi, köhnə çağırış, əvəzləmənin və yanlış profilin rəddi.

Ubuntu CI müvəqqəti nüsxədə Arial, Times New Roman və Palatino əvəzinə Liberation Sans, Liberation Serif və TeX Gyre Pagella istifadə edir. JetBrains Mono dəyişməz qalır. Git-də rəsmi profillər dəyişmir. CI dəqiq tipoqrafiya, PDF/A, əlçatanlıq və hüquqi uyğunluğu təsdiq etmir; yekun sənədləri təsdiqli sistemlərdə yoxlayın.

Lokal yoxlama:

    python3 tests/check_repository.py
    bash tests/smoke.sh

Linux uyğunluğu (workflow asılılıqları tələb olunur):

    bash tests/ci-linux.sh

Nəticələr GitHub Actions bölməsindədir. Buraxılışdan əvvəl uğursuzluğu araşdırın; workflow branch qaydalarını dəyişmir.

Quraşdırıcının həyat dövrü testi quraşdırma, yeniləmə, status, silinmə, əlaqəsiz launcher-in təhlükəsiz rəddi və boşluqlu yolda quraşdırılmış CLI-dən PDF yaratmanı yoxlayır.
