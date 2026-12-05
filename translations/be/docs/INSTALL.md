# Усталёўка relay-doc

## Патрабаванні

Python 3, Bash, Pandoc, XeLaTeX, texlua. Glow неабавязковы (прагляд Markdown). Усталёўшчык капіруе праект лакальна, уключаючы адкрытыя шрыфты, профілі, дакументацыю і ліцэнзіі. Не спампоўвае залежнасці і не мяняе канфігурацыю абалонкі.

macOS (Homebrew, калі інструментаў няма):

```sh
brew install python pandoc glow
brew install --cask mactex
```

Ubuntu 24.04 (неабавязковыя пераносныя профілі):

```sh
sudo apt-get update
sudo apt-get install python3 pandoc texlive-xetex texlive-latex-extra texlive-fonts-recommended lmodern fonts-liberation fonts-texgyre fontconfig
```

Сістэмныя каманды асобныя ад карыстальніцкага ўсталёўшчыка. Выкарыстоўваць ліцэнзаваныя арыгінальныя Office-шрыфты, калі патрабуе палітыка дакументаў.

## Усталёўка

Кланаваць рэпазіторый Git; прыватны доступ патрабуе аўтарызацыі GitHub.

```sh
git clone https://github.com/IT-Service-International/relay-standards.git
cd relay-standards
./install.sh install
```

У Linux, калі Arial, Times New Roman і Palatino недаступныя:

```sh
./install.sh install --portable-fonts
```

Пераносны рэжым змяняе толькі ўсталяваную копію на Liberation Sans, Liberation Serif і TeX Gyre Pagella. Гэта сумяшчальнасць, не дакладная карпаратыўная тыпаграфіка. JetBrains Mono застаецца ў камплекце.

Дадаць карыстальніцкі bin у PATH бягучай абалонкі:

```sh
export PATH="$HOME/.local/bin:$PATH"
relay-doc --version
relay-doc doctor
```

Для пастаяннага PATH дадаць export у файл запуску (напрыклад ~/.zshrc або ~/.bashrc). Усталёўшчык не рэдагуе яго.

## Абнаўленне, статус і выдаленне

У клонаваным рэпазіторыі:

```sh
git pull --ff-only
./install.sh update
./install.sh status
./install.sh uninstall
```

Абнаўленне захоўвае рэжым шрыфтоў; --portable-fonts або --original-fonts для яўнага пераключэння. Для ізаляванай усталёўкі задаваць --prefix /path/to/user-owned-directory у кожнай камандзе.

Па змаўчанні ~/.local/share/relay-doc і ~/.local/bin/relay-doc. Чужыя ўсталёўкі або launcher не перазапісваюцца. Выдаленне закранае толькі кіраваную ўсталёўку і launcher, не дакументы або сістэмныя шрыфты. Асабістыя файлы захоўваць па-за кіраванай папкай. Клон застаецца асобным.

Для тэсту тэг не патрабуецца; main усталёўвае бягучага кандыдата. Будучыя падпісаныя/зацверджаныя рэлізы можна ўсталяваць з адпаведнага тэга.
