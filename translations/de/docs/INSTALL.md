# relay-doc installieren

## Voraussetzungen

Python 3, Bash, Pandoc, XeLaTeX, texlua. Glow ist optional (Markdown-Vorschau). Das Installationsprogramm kopiert das Projekt lokal samt freien Schriften, Profilen, Dokumentation und Lizenzhinweisen. Es lädt keine Abhängigkeiten herunter und verändert keine Shell-Konfiguration.

macOS (Homebrew, falls Werkzeuge fehlen):

```sh
brew install python pandoc glow
brew install --cask mactex
```

Ubuntu 24.04 (optionale portable Profile):

```sh
sudo apt-get update
sudo apt-get install python3 pandoc texlive-xetex texlive-latex-extra texlive-fonts-recommended lmodern fonts-liberation fonts-texgyre fontconfig
```

Optionale Systempaketbefehle sind vom benutzerlokalen Installationsprogramm getrennt. Lizenzierte Original-Office-Schriften nutzen, wenn die Dokumentenrichtlinie dies verlangt.

## Installation

Repository mit Git klonen; private Repositories benötigen GitHub-Berechtigung.

```sh
git clone https://github.com/IT-Service-International/relay-standards.git
cd relay-standards
./install.sh install
```

Unter Linux, wenn Arial, Times New Roman und Palatino fehlen:

```sh
./install.sh install --portable-fonts
```

Der portable Modus ändert nur die installierte Kopie auf Liberation Sans, Liberation Serif und TeX Gyre Pagella. Dies ist eine Kompatibilitätsoption, keine exakte Unternehmenstypografie. JetBrains Mono bleibt enthalten.

Das benutzerlokale bin-Verzeichnis in der aktuellen Shell zu PATH hinzufügen:

```sh
export PATH="$HOME/.local/bin:$PATH"
relay-doc --version
relay-doc doctor
```

Für dauerhaftes PATH die Exportzeile in die Shell-Startdatei (z. B. ~/.zshrc oder ~/.bashrc) aufnehmen. Das Installationsprogramm bearbeitet die Datei nicht.

## Aktualisierung, Status und Deinstallation

Im geklonten Repository:

```sh
git pull --ff-only
./install.sh update
./install.sh status
./install.sh uninstall
```

Updates behalten den Schriftmodus; zum Wechsel ausdrücklich --portable-fonts oder --original-fonts verwenden. Für isolierte oder angepasste Installation bei jedem Lebenszyklusbefehl --prefix /path/to/user-owned-directory angeben.

Standardmäßig werden ~/.local/share/relay-doc und ~/.local/bin/relay-doc verwendet. Fremde Installationen oder Startprogramme werden nicht überschrieben. Die Deinstallation entfernt nur die verwaltete Installation und das Startprogramm, nicht Dokumente oder Systemschriften. Persönliche Dateien außerhalb des verwalteten Verzeichnisses aufbewahren. Der Repository-Klon bleibt getrennt.

Zum Testen ist kein Release-Tag erforderlich; main installiert den aktuellen Prüfungskandidaten. Zukünftige signierte/genehmigte Releases können aus dem ausgecheckten Release-Tag installiert werden.
