# RelayDoc v1.1 | n0hup // DOCS

RelayDoc ist eine lokale CLI für Markdown-Publikationen. Sie erhält die RSC-Profilvorgaben und verwendet die enthaltene JetBrains Mono über Dateipfade. PDF-Schriftressourcen werden vor Veröffentlichung geprüft.

Aus dem RSC-Stammverzeichnis:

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

Der alte Aufruf ohne render bleibt unterstützt. --fallback-mono wählt ausdrücklich Menlo als Ersatz. Bestehende PDFs werden nie überschrieben. preview nutzt Glow mit Pager; open verwendet macOS Preview/Standard-PDF-Betrachter oder xdg-open unter Linux.

## Installation für beliebige Arbeitsverzeichnisse

Das Programm benötigt benachbarte Profile, Schriften, Vorlagen und Prüfprogramm. Nicht nur die ausführbare Datei kopieren. Die vollständige RSC-Distribution an einem stabilen Pfad halten. Deren bin-Verzeichnis zu PATH hinzufügen, etwa in ~/.zshrc:

    export PATH="$HOME/Documents/RELAY/RSC-v1.1/bin:$PATH"

An den tatsächlichen Installationsort anpassen. Shell neu laden oder vollständigen Pfad nutzen. Die Distribution ändert keine Systemdateien.

## Abhängigkeiten

macOS: Pandoc, TeX Live mit XeLaTeX und texlua, Glow (nur Vorschau). Fehlende Werkzeuge mit Homebrew installieren, z. B. brew install pandoc glow; brew install --cask mactex (oder BasicTeX mit erforderlichen LaTeX-Paketen). Linux: entsprechende Distributionspakete; lizenzierte Textschriften oder kompatible lokale Schriften über ein geprüftes Profil verwenden. Mit doctor prüfen; eine Werkzeugprüfung beweist keine Schriftverfügbarkeit.

## Grenzen

Der Renderer verwendet fünf Basisprofile. Die größere Schriftbibliothek dient redaktionellen, UI-, mehrsprachigen und zukünftigen Profilen; ihre Aufnahme ändert nicht automatisch ein Profil. Komplexe Schriftsysteme benötigen passende Spracheinstellungen und visuelle Prüfung. Die Schriftressourcenprüfung gilt für generierte PDFs und ist kein umfassender PDF/A-Validator. Externe PDFs bei Bedarf mit unabhängigen Werkzeugen wie pdffonts und qualifizierter Validierung prüfen.
