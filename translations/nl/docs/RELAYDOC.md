# RelayDoc v1.1 | n0hup // DOCS

RelayDoc is een lokale Markdown-publicatie-CLI. Het behoudt de RSC-profielinstellingen en gebruikt gebundelde JetBrains Mono via bestandspaden. PDF-lettertypebronnen worden vóór publicatie gecontroleerd.

Vanuit de RSC-hoofdmap:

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

De oude aanroep zonder render wordt nog ondersteund. Gebruik --fallback-mono voor expliciete Menlo-fallback. De renderer overschrijft nooit bestaande PDF's. preview gebruikt Glow met een pager; open gebruikt macOS Preview/standaard PDF-viewer of xdg-open op Linux.

## Installatie vanuit elke locatie

Het programma heeft naastgelegen profielen, lettertypen, sjablonen en verificatieprogramma nodig. Kopieer niet alleen het uitvoerbare bestand. Bewaar de volledige RSC-distributie op een stabiel pad. Voeg de bin-map toe aan PATH, bijvoorbeeld in ~/.zshrc:

    export PATH="$HOME/Documents/RELAY/RSC-v1.1/bin:$PATH"

Pas aan de werkelijke installatielocatie aan. Herlaad de shell of gebruik het volledige pad. De distributie wijzigt geen systeembestanden.

## Afhankelijkheden

macOS: Pandoc, TeX Live met XeLaTeX en texlua, Glow (alleen voorvertoning). Installeer ontbrekende hulpmiddelen met Homebrew, bijv. brew install pandoc glow; brew install --cask mactex (of BasicTeX met vereiste LaTeX-pakketten). Linux: equivalente distributiepakketten; installeer gelicentieerde tekstlettertypen of gebruik compatibele lokale lettertypen via een beoordeeld profiel. Controleer met doctor; een hulpmiddelcontrole bewijst geen beschikbaarheid van lettertypen.

## Grenzen

De huidige renderer gebruikt vijf basisprofielen. De bredere bibliotheek dient redactionele, interface-, meertalige en toekomstige profielen; opname verandert een profiel niet automatisch. Complexe schriften vereisen taalinstellingen en visuele verificatie. De lettertypebroncontrole geldt voor gegenereerde PDF's, niet als uitgebreide PDF/A-validator. Gebruik voor externe PDF's onafhankelijke hulpmiddelen zoals pdffonts en gekwalificeerde validatie indien nodig.
