# RELAY Lettertypebibliotheek v1.1

Dit repository bevat 12 OFL-familiegroepen (180 lettertypebestanden). Hack Nerd Font is gedocumenteerd voor compatibiliteit maar uitgesloten. Het manifest registreert versies en SHA-256. Open lettertypen zijn ongewijzigd; behoud licentie- en auteursrechtvermeldingen. Systeemlettertypen zijn niet inbegrepen.

| Familie | Categorie | Gebruik en selectie | Licentie / distributie |
|---|---|---|---|
| JetBrains Mono | Monospace | Primair voor code, CLI, terminal-PDF's; duidelijke programmeertekens | OFL 1.1 |
| IBM Plex Mono | Monospace | Alternatief voor technische rapporten en logs | OFL 1.1 |
| IBM Plex Sans | Sans | Technische documentatie, koppen, UI | OFL 1.1 |
| IBM Plex Serif | Serif | Technische essays en analytische publicaties | OFL 1.1 |
| IBM Plex Sans Condensed | Smalle sans | Dichte tabellen, labels; niet voor lange hoofdtekst | OFL 1.1 |
| IBM Plex Math | Wiskunde | Wiskundige notatie met compatibele engine | OFL 1.1 |
| Inter | Sans | Website, dashboards, UI en presentatielabels | OFL 1.1 |
| Source Sans 3 | Sans | Open alternatief voor zakelijke rapporten en brieven | OFL 1.1 |
| Source Serif 4 | Serif | Open alternatief voor redactionele en juridische tekst | OFL 1.1 |
| Noto Sans | Sans | Meertalig Latijn, Grieks, Cyrillisch; controleer dekking | OFL 1.1 |
| Noto Serif | Serif | Meertalige redactionele en formele documenten | OFL 1.1 |
| Noto Sans Arabic | Arabisch | Rechts naar links; glyphvorming en richtingsinstellingen vereist | OFL 1.1 |
| Hack Nerd Font | Monospace | Lokale BBS-/terminalpictogrammen; aangepaste variant, niet origineel Hack | Alleen lokaal tot glyphlicentiecontrole |

## Systeemlettertypen (niet inbegrepen)

| Familie | Aanbevolen rol |
|---|---|
| Arial | Zakelijke en technische hoofdtekst, e-mail |
| Times New Roman | Juridisch |
| Palatino | Redactioneel |
| Courier New | Handtekening / klassiek merk |
| Menlo | Optionele expliciete terminal-fallback |
| Georgia | Optioneel redactioneel alternatief |

Installeer systeemlettertypen vanuit een gelicentieerd OS of Office; veronderstel geen redistributierechten. Origineel Hack is niet inbegrepen. De geïnstalleerde Nerd-variant is uitgesloten van de openbare kandidaat. Noto Arabic-licentievermelding is gereconstrueerd uit officieel auteursrecht en lokale standaard-OFL-tekst; controleer tegen bron bij release. OFL vereist geen wijziging van de licentie van geproduceerde documenten.

## Lettertypen gebruiken

Gebundelde JetBrains Mono wordt direct zonder systeeminstallatie gebruikt. Andere open lettertypen zijn catalogusassets, geen automatische profielstandaarden. Gebruik voor desktopapps Font Book (selecteer benodigde statische of variabele variant, niet beide) of meegeleverde installer die bestaande bestanden overslaat. Voer ./fonts/install-macos.sh uit vanuit hoofdmap alleen op gewenste machine. Alleen JetBrains Mono: brew install --cask font-jetbrains-mono. Herstart apps en controleer duplicaten.

Controleer bestanden met SHA256SUMS per familie. Het manifest registreert licentie, bron-URL, familie/versie en insluitingsflags per bestand; geen live-installatiecontrole. Verkrijg passende gelicentieerde lettertypen voor niet-gedekte schriften en test glyphvorming.

## PDF-insluiting

Normale publicatie gebruikt subset-insluiting. RelayDoc controleert ingesloten lettertypen automatisch en stopt bij mislukking. Ontvanger heeft geen geïnstalleerde lettertypen nodig. Omzeil nooit licentiebeperkingen. PDF/A en toegankelijkheid vereisen aparte validatie. Zie [RSC-016](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-016-font-library-licensing.html) en https://openfontlicense.org/ofl-faq/.
