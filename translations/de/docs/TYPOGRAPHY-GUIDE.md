# RELAY Leitfaden zur Schriftauswahl v1.1

## Die passende Schrift wählen

| Dokument oder Oberfläche | Genehmigte Vorgabe | Freie Alternative / Einsatz |
|---|---|---|
| Kundenbericht, Angebot, Rechnung, Abnahme | Arial 11 pt | Source Sans 3 oder IBM Plex Sans für zukünftiges portables Profil |
| Technische Notiz, Verfahren, Runbook | Arial 11 pt + JetBrains Mono 10 pt | IBM Plex Sans + IBM Plex Mono |
| Vertrag, NDA, Rechtshinweis | Times New Roman 12 pt | Source Serif 4 oder Noto Serif nach Prüfung |
| Langer Artikel, Manifest | Palatino 12 pt | Source Serif 4, IBM Plex Serif |
| CLI- und Terminalausgaben | JetBrains Mono 10 pt PDF, 12–14 pt interaktiv | IBM Plex Mono, Menlo |
| Website, Anwendungsnavigation | Bestehendes RELAY-Monospace-Design | Inter für lesbare UI, IBM Plex Sans für technische Dashboards |
| Dichte Tabelle oder Beschriftung | Standard-Textschrift | IBM Plex Sans Condensed |
| Mathematik | Kompatible TeX-Matheschrift | IBM Plex Math mit passender Satzengine |
| Mehrsprachig Latein/Griechisch/Kyrillisch | Für das Schriftsystem geprüfte Schrift | Noto Sans oder Noto Serif |
| Arabisch und RTL | Sprachbewusstes Layout erforderlich | Noto Sans Arabic |
| E-Mail-Signatur | Courier New 10 pt | Konventionelle Klartextsignatur erhalten |
| Lokale Terminal-Icons | JetBrains Mono oder geprüfte Systemschrift | Hack Nerd Font nur lokal bis zur Lizenzprüfung |

Alternativen sind Auswahlhilfe, keine implementierten automatischen CLI-Profile. Metriken, Zeilenumbrüche, Glyphenabdeckung, Dateigrößen und PDF-Einbettung vor Übernahme prüfen. Keine unzusammenhängenden Schriften als Dekoration mischen. Normal für Fließtext, fett für Hierarchie, kursiv für Hervorhebung, Monospace für Befehle. Typografie bei üblichen Druckgrößen lesbar halten.

Systemfamilien bleiben externe Abhängigkeiten. Der Katalog fonts/README.md listet lokale Schriftfamilien, Quellen und Lizenzklassifikation; fonts/manifest.json erfasst jede Datei, genaue Version, SHA-256 und Einbettungsflags. Einzellizenzen und Prüfsummen liegen in den Familienverzeichnissen. Nur benötigte Schnitte installieren, um doppelte variable/statische Familien zu vermeiden. Original-Hack fehlt; die lokale Variante ist anders.

Bei fehlgeschlagener Namenssuche in XeLaTeX explizite Schriftdateiauswahl verwenden. Für Arabisch oder andere komplexe Schriftsysteme tatsächliche Formung und Rechts-nach-links-Layout testen, nicht nur Glyphenpräsenz. Eingebettete Teilmengen erhalten normale Darstellung ohne Schriftinstallation beim Empfänger.
