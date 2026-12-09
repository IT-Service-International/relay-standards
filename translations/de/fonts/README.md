# RELAY Schriftbibliothek v1.1

Dieses Repository enthält 12 OFL-Familiengruppen (180 Schriftdateien). Hack Nerd Font ist aus Kompatibilitätsgründen dokumentiert, aber ausgeschlossen. Das Manifest erfasst Schriftversionen und SHA-256. Freie Schriften sind unverändert; Lizenz- und Urheberrechtshinweise erhalten. Systemschriften sind nicht enthalten.

| Familie | Kategorie | Einsatz und Auswahl | Lizenz / Verteilung |
|---|---|---|---|
| JetBrains Mono | Monospace | Primär für Code, CLI, Terminal-PDFs; klare Programmierzeichen | OFL 1.1 |
| IBM Plex Mono | Monospace | Alternative für technische Berichte und Logs | OFL 1.1 |
| IBM Plex Sans | Sans | Technische Dokumentation, Überschriften, UI | OFL 1.1 |
| IBM Plex Serif | Serif | Technische Essays und analytische Publikationen | OFL 1.1 |
| IBM Plex Sans Condensed | Schmale Sans | Dichte Tabellen und Beschriftungen; nicht für langen Fließtext | OFL 1.1 |
| IBM Plex Math | Mathematik | Mathematische Notation mit kompatibler Satzengine | OFL 1.1 |
| Inter | Sans | Website, Dashboards, UI und Präsentationsbeschriftungen | OFL 1.1 |
| Source Sans 3 | Sans | Freie Alternative für Geschäftsberichte und Briefe | OFL 1.1 |
| Source Serif 4 | Serif | Freie Alternative für redaktionelle und rechtliche Texte | OFL 1.1 |
| Noto Sans | Sans | Mehrsprachig: Latein, Griechisch, Kyrillisch; Abdeckung prüfen | OFL 1.1 |
| Noto Serif | Serif | Mehrsprachige redaktionelle und formale Dokumente | OFL 1.1 |
| Noto Sans Arabic | Arabisch | Arabisch von rechts nach links; Formung und Richtungsparameter erforderlich | OFL 1.1 |
| Hack Nerd Font | Monospace | Lokale BBS-/Terminal-Icons; gepatchte Variante, nicht Original-Hack | Nur lokal bis zur Glyphenlizenzprüfung |

## Systemschriften (nicht enthalten)

| Familie | Empfohlene Rolle |
|---|---|
| Arial | Geschäfts- und technischer Text, E-Mail |
| Times New Roman | Rechtsdokumente |
| Palatino | Redaktion |
| Courier New | Signatur / traditionelle Marke |
| Menlo | Optionaler expliziter Terminal-Ersatz |
| Georgia | Optionale redaktionelle Alternative |

Systemschriften aus lizenzierter OS- oder Office-Installation beziehen; keine Verteilungsrechte voraussetzen. Original-Hack ist nicht enthalten. Die installierte Nerd-Variante ist vom öffentlichen Kandidaten ausgeschlossen. Der Noto-Arabic-Lizenzhinweis wurde aus offiziellem Copyright und lokalem OFL-Standardtext rekonstruiert; bei Freigabe gegen Originalquelle prüfen. OFL verlangt keine Änderung der Lizenz von mit diesen Schriften erstellten Dokumenten.

## Schriften verwenden

Mitgelieferte JetBrains Mono wird direkt ohne Systeminstallation verwendet. Andere freie Schriften sind Katalogbestandteile, keine automatischen Profilvorgaben. Für Desktop-Anwendungen Font Book (benötigten statischen oder variablen Schnitt auswählen, nicht beide) oder den integrierten Installer nutzen, der vorhandene Dateien überspringt. ./fonts/install-macos.sh aus dem Stammverzeichnis nur auf einem Rechner ausführen, auf dem die Installation gewünscht ist. Nur JetBrains Mono: brew install --cask font-jetbrains-mono. Anwendungen neu starten und Schriftduplikate prüfen.

Dateien mit SHA256SUMS je Familie prüfen. Manifest erfasst Lizenz, Quell-URL, Familie/Version und Einbettungsflags je Datei; keine Live-Installationsprüfung. Für nicht abgedeckte Schriftsysteme passende lizenzierte Schriften beziehen und Formung testen.

## PDF-Einbettung

Normale Veröffentlichung nutzt Teilmengeneinbettung. RelayDoc prüft eingebettete Schriftressourcen automatisch und stoppt bei Fehlern. Empfänger brauchen keine installierten Schriften. Einbettungsbeschränkungen niemals umgehen. PDF/A und Barrierefreiheit separat validieren. Siehe [RSC-016](https://n0hup.nl/docs/standards/articles/de--standards--RSC-016-font-library-licensing.html) und https://openfontlicense.org/ofl-faq/.
