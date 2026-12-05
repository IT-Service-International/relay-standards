# Dokumentationsportal

Der statische Katalog enthält alle 16 Standards, Markenrichtlinien, Schriftkatalog, Installationsanleitung, Lizenzierung und Release-Links. Die Startseiten unterstützen sieben Sprachen (EN, RU, DE, NL, BE, AZ, AR); die englische Quelle ist maßgeblich. Russisch und Deutsch umfassen alle 27 Katalogdokumente. Die übrigen vier Sprachen verwenden den mit EN gekennzeichneten englischen Ersatztext. PDF-Ausgaben sind in den jeweiligen Artikeln verfügbar. Die Suche filtert Dokumenttitel und Quellpfade. Das Portal überträgt keine Suchdaten.

Nach Änderungen an Markdown neu erstellen:

    python3 tools/build-portal.py

Erfordert Python 3.9+ und Pandoc. Generierte Änderungen vor dem Commit prüfen. Lokale Vorschau:

    python3 -m http.server 8765 --bind 127.0.0.1 --directory portal

http://127.0.0.1:8765 öffnen. Mit Ctrl+C beenden.

## Veröffentlichung

Der öffentliche Katalog ist für die bestehende Codeberg-Pages-Website unter https://n0hup.nl/docs/standards/ ausgelegt. GitHub bleibt primäre Quell- und CI-Plattform. Das generierte Portal kann im Website-Repository nach docs/standards/ kopiert werden. Das Quellrepository kann separat zu Codeberg gespiegelt werden; interne Dateien sind nicht enthalten. Keine lokalen kommerziellen Vorlagen oder gepatchten Schriftdateien kopieren.
