---
title: "Standaard voor PDF-publicatie"
author: "n0hup // RELAY"
date: "2026-12-09"
version: "1.1.1"
document-id: "RSC-013"
status: "Stabiele release v1.1.0"
---

# Verwerkingsketen
Schrijf in Zed of vi. Converteer met Pandoc en XeLaTeX, een profiel en gedeelde lay-out. Git bewaart bronnen. PDF is een afgeleide publicatie, niet de bewerkingsbron.

Alle extern geleverde tekst-PDF's MOETEN gelicentieerde lettertypebronnen insluiten. De renderer controleert pagina- en Form-lettertypebronnen vóór publicatie ([RSC-016](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-016-font-library-licensing.html)). Controleer vóór release pagina-einden, paginanummers, insluiting, tekenbereik, links, tabellen, code en metadata. Controleer bij meertalige publicaties glyphvorming en fallback. PDF/A of toegankelijkheidsconformiteit vereist een afzonderlijk gevalideerd proces; normale XeLaTeX-uitvoer impliceert geen conformiteit.

Gebruik bin/relay-doc als lokale renderer indien afhankelijkheden geïnstalleerd zijn. Het programma mag bestaande uitvoer niet overschrijven tenzij expliciet gevraagd. Bewaar bron, sjabloon, profiel en releaseversie samen.

## Revisiegeschiedenis

| Versie | Datum | Wijziging |
|---|---|---|
| 1.0 | 2026-12-05 | Initiële basis |
| 1.1 | 2026-12-05 | Geconsolideerde releasekandidaat |

## RFC- en RSC-hyperlinks / 1.1.1

2026-12-09. RFC- en RSC-hyperlinks.
