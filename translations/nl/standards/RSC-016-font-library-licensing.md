---
title: "Lettertypebibliotheek en licenties"
author: "n0hup // RELAY"
date: "2026-12-05"
version: "1.1"
document-id: "RSC-016"
status: "Stabiele release v1.1.0"
---

# Lettertypebibliotheek

Een beheerde bibliotheek MOET ongewijzigde originele lettertypebestanden, licentievermeldingen, bron-URL, versie en SHA-256 behouden. Geef de voorkeur aan SIL OFL 1.1-families. Systeem- of bedrijfseigen lettertypen blijven externe vereisten tenzij distributie expliciet is toegestaan. Aangepaste Nerd Fonts vereisen afzonderlijke controle van glyphlicenties vóór externe herdistributie.

# PDF-insluiting

Alle extern geleverde tekst-PDF's MOETEN gebruikte lettertypebronnen insluiten waar de licentie dit toestaat. Indien insluiting verboden is of mislukt, gebruik een gelicentieerd alternatief en genereer opnieuw. Subset-insluiting is toegestaan en aanbevolen voor normale publicatie. Omzeil nooit insluitingsbeperkingen.

De lokale renderer MOET de lettertypecontrole uitvoeren vóór publicatie. De controle omvat paginalettertypebronnen en geneste Form XObjects van gegenereerde PDF's; andere structuren, externe PDF's en archiefconformiteit vereisen onafhankelijke validatie (bijv. pdffonts en zo nodig veraPDF). Ingesloten lettertypen certificeren geen PDF/A of toegankelijkheid.

# Inventaris

Zie fonts/README.md en fonts/manifest.json. Open lettertypelicenties staan documentinsluiting toe zonder de documentlicentie te wijzigen. Controleer specifieke voorwaarden vóór herdistributie.

## Revisiegeschiedenis

| Versie | Datum | Wijziging |
|---|---|---|
| 1.0 | 2026-12-05 | Initiële basis |
| 1.1 | 2026-12-05 | Geconsolideerde releasekandidaat |
