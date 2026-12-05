# Documentatieportaal

De statische catalogus bevat alle 16 standaarden, merkrichtlijnen, lettertypecatalogus, installatiehandleiding, licenties en releaselinks. De startpagina's ondersteunen zeven talen (EN, RU, DE, NL, BE, AZ, AR); Engels is normatieve bron. De catalogus toont de vertaalstatus en markeert Engelse vervangende tekst met EN. PDF-uitgaven zijn beschikbaar per artikel. Zoeken filtert documenttitels en bronpaden. Het portaal verzendt geen zoekgegevens.

Opnieuw bouwen na wijzigingen aan Markdown:

    python3 tools/build-portal.py

Vereist Python 3.9+ en Pandoc. Controleer gegenereerde wijzigingen vóór commit. Lokale voorvertoning:

    python3 -m http.server 8765 --bind 127.0.0.1 --directory portal

Open http://127.0.0.1:8765. Stop met Ctrl+C.

## Publiceren

De openbare catalogus is ontworpen voor de bestaande Codeberg Pages-website op https://n0hup.nl/docs/standards/. GitHub blijft het primaire bron- en CI-platform. Kopieer het gegenereerde portaal naar docs/standards/ in het websiterepository. Het bronrepository is afzonderlijk gespiegeld naar Codeberg; interne bestanden zijn niet opgenomen. Kopieer geen lokale commerciële sjablonen of aangepaste lettertypen.
