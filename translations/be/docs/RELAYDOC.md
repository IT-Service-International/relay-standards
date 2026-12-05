# RelayDoc v1.1 | n0hup // DOCS

RelayDoc - лакальны CLI для публікацыі Markdown. Захоўвае параметры профіляў RSC і выкарыстоўвае JetBrains Mono з камплекта па шляхах файлаў. Шрыфтавыя рэсурсы PDF правяраюцца перад публікацыяй.

З каранёвай папкі RSC:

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

Стары выклік без render падтрымліваецца. --fallback-mono для яўнага выбару Menlo. Рэндэрэр не перазапісвае існыя PDF. preview выкарыстоўвае Glow з pager; open - macOS Preview/стандартны праглядальнік або xdg-open у Linux.

## Усталёўка для працы з любога месца

Патрэбны суседнія профілі, шрыфты, шаблоны і правяральнік. Не капіяваць толькі выканальны файл. Захоўваць поўны камплект RSC у стабільным месцы. Дадаць bin у PATH, напрыклад у ~/.zshrc:

    export PATH="$HOME/Documents/RELAY/RSC-v1.1/bin:$PATH"

Адаптаваць да сапраўднага шляху. Перазагрузіць абалонку або карыстацца поўным шляхам. Сістэмныя файлы не мяняюцца.

## Залежнасці

macOS: Pandoc, TeX Live з XeLaTeX і texlua, Glow (толькі прагляд). Homebrew для адсутных інструментаў, напрыклад brew install pandoc glow; brew install --cask mactex (або BasicTeX з патрэбнымі пакетамі). Linux: адпаведныя пакеты; ліцэнзаваныя асноўныя шрыфты або сумяшчальныя лакальныя праз правераны профіль. Праверыць doctor; праверка інструмента не гарантуе шрыфты.

## Межы

Рэндэрэр выкарыстоўвае пяць базавых профіляў. Шырокая бібліятэка прызначана для рэдакцыйных, інтэрфейсных, шматмоўных і будучых профіляў; уключэнне не мяняе профіль аўтаматычна. Складаныя пісьменнасці патрабуюць моўных налад і візуальнай праверкі. Праверка шрыфтоў датычыцца згенераваных PDF, не з'яўляецца поўным валідатарам PDF/A. Для знешніх PDF выкарыстоўваць незалежныя інструменты, напрыклад pdffonts, і кваліфікаваную праверку пры патрэбе.
