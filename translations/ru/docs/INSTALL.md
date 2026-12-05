# Установка relay-doc

## Требования

Python 3, Bash, Pandoc, XeLaTeX, texlua. Glow необязателен (просмотр Markdown). Установщик копирует проект локально, включая свободные шрифты, профили, документацию и лицензии. Он не загружает зависимости и не меняет настройки оболочки.

macOS (Homebrew, если отсутствуют инструменты):

```sh
brew install python pandoc glow
brew install --cask mactex
```

Ubuntu 24.04 (необязательные переносимые профили):

```sh
sudo apt-get update
sudo apt-get install python3 pandoc texlive-xetex texlive-latex-extra texlive-fonts-recommended lmodern fonts-liberation fonts-texgyre fontconfig
```

Команды системных пакетов отделены от пользовательского установщика. Используйте лицензированные исходные офисные шрифты, если это требует политика документов.

## Установка

Клонируйте репозиторий через Git; для закрытого репозитория нужна авторизация GitHub.

```sh
git clone https://github.com/IT-Service-International/relay-standards.git
cd relay-standards
./install.sh install
```

В Linux, если Arial, Times New Roman и Palatino отсутствуют:

```sh
./install.sh install --portable-fonts
```

Переносимый режим меняет только установленную копию на Liberation Sans, Liberation Serif и TeX Gyre Pagella. Это совместимость, а не точное соответствие корпоративной типографике. JetBrains Mono включён в комплект.

Добавьте локальный bin в PATH текущей оболочки:

```sh
export PATH="$HOME/.local/bin:$PATH"
relay-doc --version
relay-doc doctor
```

Для постоянной настройки добавьте строку export в файл запуска оболочки (например ~/.zshrc или ~/.bashrc). Установщик не редактирует его.

## Обновление, статус, удаление

Из каталога клонированного репозитория:

```sh
git pull --ff-only
./install.sh update
./install.sh status
./install.sh uninstall
```

Обновление сохраняет режим шрифтов; для переключения явно используйте --portable-fonts или --original-fonts. Для отдельной установки указывайте --prefix /path/to/user-owned-directory в каждой команде жизненного цикла.

По умолчанию установка использует ~/.local/share/relay-doc и ~/.local/bin/relay-doc. Чужая установка или команда не перезаписывается. Удаление затрагивает только управляемую установку и команду, не документы и не системные шрифты. Храните личные файлы вне управляемого каталога. Клон репозитория остаётся отдельно.

Для проверки установщика тег релиза не требуется; установка main использует текущего кандидата. Будущие подписанные или утверждённые релизы можно установить из выбранного тега.
