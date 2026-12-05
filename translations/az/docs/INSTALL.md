# relay-doc quraşdırılması

## Tələblər

Python 3, Bash, Pandoc, XeLaTeX, texlua. Glow seçmədir (Markdown önbaxış). Quraşdırıcı açıq şriftlər, profillər, sənədlər və lisenziya bildirişləri ilə layihəni lokal köçürür. Asılılıqları endirmir və shell konfiqurasiyasını dəyişmir.

macOS (alətlər yoxdursa Homebrew):

```sh
brew install python pandoc glow
brew install --cask mactex
```

Ubuntu 24.04 (seçmə portativ profillər):

```sh
sudo apt-get update
sudo apt-get install python3 pandoc texlive-xetex texlive-latex-extra texlive-fonts-recommended lmodern fonts-liberation fonts-texgyre fontconfig
```

Sistem paket əmrləri lokal istifadəçi quraşdırıcısından ayrıdır. Sənəd siyasəti tələb edərsə lisenziyalı orijinal Office şriftləri istifadə edin.

## Quraşdırma

Repo-nu Git ilə klonlayın; şəxsi repo GitHub səlahiyyəti tələb edir.

```sh
git clone https://github.com/IT-Service-International/relay-standards.git
cd relay-standards
./install.sh install
```

Linux-da Arial, Times New Roman və Palatino olmadıqda:

```sh
./install.sh install --portable-fonts
```

Portativ rejim yalnız quraşdırılmış nüsxəni Liberation Sans, Liberation Serif və TeX Gyre Pagella-ya dəyişir. Bu uyğunluq seçimidir, dəqiq korporativ tipoqrafiya deyil. JetBrains Mono daxil qalır.

Cari shell-də lokal bin-i PATH-ə əlavə edin:

```sh
export PATH="$HOME/.local/bin:$PATH"
relay-doc --version
relay-doc doctor
```

Daimi PATH üçün export sətrini shell başlanğıc faylına (məsələn ~/.zshrc və ya ~/.bashrc) əlavə edin. Quraşdırıcı onu dəyişmir.

## Yeniləmə, status və silinmə

Klonlanmış repo-dan:

```sh
git pull --ff-only
./install.sh update
./install.sh status
./install.sh uninstall
```

Yeniləmə seçilmiş şrift rejimini saxlayır; dəyişmək üçün --portable-fonts və ya --original-fonts. İzolyasiya və ya xüsusi quraşdırma üçün hər əmrdə --prefix /path/to/user-owned-directory verin.

Standart olaraq ~/.local/share/relay-doc və ~/.local/bin/relay-doc. Əlaqəsiz quraşdırma və launcher əvəz olunmur. Silinmə yalnız idarə olunan quraşdırma və launcher-i silir, sənədləri və sistem şriftlərini yox. Şəxsi faylları idarə olunan qovluqdan kənar saxlayın. Repo klonu ayrıdır.

Quraşdırıcını yoxlamaq üçün tag lazım deyil; main cari namizədi quraşdırır. Gələcək imzalanmış/təsdiqlənmiş buraxılışlar müvafiq tag-dan quraşdırıla bilər.
