# RelayDoc v1.1 | n0hup // DOCS

RelayDoc lokal Markdown nəşr CLI-sidir. RSC profil parametrlərini saxlayır və daxil edilmiş JetBrains Mono-nu fayl yolu ilə istifadə edir. PDF şrift resursları nəşrdən əvvəl yoxlanılır.

RSC kökündən:

```sh
./bin/relay-doc --help
./bin/relay-doc --version
./bin/relay-doc doctor
./bin/relay-doc profiles
./bin/relay-doc fonts
./bin/relay-doc preview examples/sample.md
./bin/relay-doc render examples/sample.md --profile technical --output sample.pdf
./bin/relay-doc check sample.pdf
./bin/relay-doc open sample.pdf
```

render olmadan köhnə çağırış dəstəklənir. Menlo ehtiyatı üçün --fallback-mono. Render mövcud PDF-i əvəz etmir. preview Glow və pager, open macOS Preview/standart PDF baxıcısı və ya Linux xdg-open istifadə edir.

## İstənilən yerdən istifadə

Proqrama qonşu profillər, şriftlər, şablonlar və yoxlayıcı lazımdır. Tək icra faylını köçürməyin. Tam RSC paketini sabit yolda saxlayın. bin qovluğunu PATH-ə əlavə edin, məsələn ~/.zshrc:

    export PATH="$HOME/Documents/RELAY/RSC-v1.1/bin:$PATH"

Həqiqi quraşdırma yoluna uyğunlaşdırın. Shell-i yenidən yükləyin və ya tam yoldan istifadə edin. Paket sistem fayllarını dəyişmir.

## Asılılıqlar

macOS: Pandoc, XeLaTeX və texlua ilə TeX Live, Glow (yalnız önbaxış). Çatışmayan alətləri Homebrew ilə quraşdırın: brew install pandoc glow; brew install --cask mactex (və ya tələb olunan paketlərlə BasicTeX). Linux: ekvivalent paketlər; lisenziyalı əsas şriftlər və ya yoxlanmış profil vasitəsilə uyğun lokal şriftlər. doctor ilə yoxlayın; alət yoxlaması şrift mövcudluğunu sübut etmir.

## Məhdudiyyətlər

Cari render beş baza profilindən istifadə edir. Geniş kitabxana redaksiya, interfeys, çoxdilli və gələcək profillər üçündür; daxil etmə profili avtomatik dəyişmir. Mürəkkəb yazılar dil parametrləri və vizual yoxlama tələb edir. Şrift resursu yoxlaması yaradılmış PDF-lər üçündür, tam PDF/A validatoru deyil. Xarici PDF üçün pdffonts və lazım olduqda ixtisaslı yoxlama istifadə edin.
