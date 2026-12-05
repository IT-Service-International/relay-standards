# CI für Standards

Der Workflow läuft bei Pushes und Pull Requests auf main sowie bei manuellem Start. Er hat nur Leserechte für das Repository und veröffentlicht keine Artefakte oder Deployments.

Prüfungen:

- 16 Standardkennungen, fünf PDF-Profile, keine internen oder gepatchten Schriftdateien.
- 180 versionierte Schriftdateien gegen Manifest und SHA-256-Prüfsummen geprüft; Hinweise je Familie.
- UTF-8-Markdown durch Pandoc geparst; relative Dateilinks geprüft (keine externen URLs oder Anker).
- Bash-Syntax und CLI-Smoke-Tests einschließlich fünf PDF-Profilen, Einbettungsprüfung, alter Aufrufsyntax, Ablehnung von Überschreiben und ungültigen Profilen.

Ubuntu-CI nutzt Liberation Sans, Liberation Serif und TeX Gyre Pagella in einer temporären Kopie statt lizenzierter Systemschriften Arial, Times New Roman und Palatino. JetBrains Mono bleibt unverändert enthalten. Die offiziellen Git-Profile werden nicht verändert. CI bescheinigt keine exakte Typografie, PDF/A-Konformität, Barrierefreiheit oder Rechtskonformität; endgültige Dokumente auf genehmigten Systemen prüfen.

Lokale native Prüfung:

    python3 tests/check_repository.py
    bash tests/smoke.sh

Linux-kompatible Profilprüfung (Abhängigkeiten gemäß Workflow erforderlich):

    bash tests/ci-linux.sh

Die Registerkarte GitHub Actions zeigt Ergebnisse. Fehlgeschlagene Prüfungen vor Freigabe untersuchen; Branch-Regeln werden nicht verändert.

Der Installations-Lebenszyklustest prüft auch Installation, Aktualisierung, Status, Deinstallation, sichere Ablehnung fremder Startprogramme und PDF-Erstellung aus der installierten CLI in einem Pfad mit Leerzeichen.
