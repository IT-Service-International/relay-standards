# RELAY Gids voor lettertypekeuze v1.1

## Kies het juiste lettertype

| Document of oppervlak | Goedgekeurde standaard | Open alternatief / toepassing |
|---|---|---|
| Klantenrapport, voorstel, factuur, acceptatie | Arial 11 pt | Source Sans 3 of IBM Plex Sans voor toekomstig draagbaar profiel |
| Technische notitie, procedure, runbook | Arial 11 pt + JetBrains Mono 10 pt | IBM Plex Sans + IBM Plex Mono |
| Contract, NDA, juridische kennisgeving | Times New Roman 12 pt | Source Serif 4 of Noto Serif na beoordeling |
| Lang artikel, manifest | Palatino 12 pt | Source Serif 4, IBM Plex Serif |
| CLI en terminaluitvoer | JetBrains Mono 10 pt PDF, 12-14 pt interactief | IBM Plex Mono, Menlo |
| Website, appnavigatie | Bestaand RELAY-monospaceontwerp | Inter voor leesbare UI, IBM Plex Sans voor technische dashboards |
| Dichte tabel of labels | Standaard hoofdlettertype | IBM Plex Sans Condensed |
| Wiskunde | Compatibel TeX-wiskundelettertype | IBM Plex Math met passende engine |
| Meertalig Latijn/Grieks/Cyrillisch | Getest voor schrift | Noto Sans of Noto Serif |
| Arabisch en RTL | Taalbewuste lay-out vereist | Noto Sans Arabic |
| E-mailhandtekening | Courier New 10 pt | Behoud conventionele platteteksthandtekening |
| Lokale terminalpictogrammen | JetBrains Mono of geverifieerd systeemlettertype | Hack Nerd Font alleen lokaal tot licentieaudit |

Alternatieven zijn keuzehulp, geen geïmplementeerde automatische CLI-profielen. Controleer metrics, regelafbreking, glyphdekking, bestandsgrootte en PDF-insluiting vóór invoering. Meng geen ongerelateerde lettertypen ter decoratie. Gebruik normaal voor hoofdtekst, vet voor hiërarchie, cursief voor nadruk en monospace voor opdrachten. Houd typografie leesbaar bij gebruikelijke drukgroottes.

Systeemfamilies blijven externe afhankelijkheden. Catalogus fonts/README.md vermeldt lokale families, bron en licentieclassificatie; fonts/manifest.json registreert ieder bestand, exacte versie, SHA-256 en insluitingsflags. Individuele licenties en controlesommen staan in familiemappen. Installeer alleen benodigde varianten om dubbele variabele/statische families te vermijden. Origineel Hack is niet beschikbaar; lokale variant verschilt.

Gebruik expliciete bestandsselectie in XeLaTeX wanneer familiezoekactie mislukt. Test bij Arabisch of andere complexe schriften werkelijke glyphvorming en rechts-naar-links-lay-out, niet enkel glyphaanwezigheid. Ingesloten subsets behouden normale weergave zonder installatie bij ontvangers.
