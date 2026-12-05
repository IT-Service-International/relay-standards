# relay-doc installeren

## Vereisten

Python 3, Bash, Pandoc, XeLaTeX, texlua. Glow is optioneel (Markdown-voorvertoning). Het installatieprogramma kopieert het project lokaal inclusief open lettertypen, profielen, documentatie en licentievermeldingen. Het downloadt geen afhankelijkheden en wijzigt geen shellconfiguratie.

macOS (Homebrew, indien hulpmiddelen ontbreken):

```sh
brew install python pandoc glow
brew install --cask mactex
```

Ubuntu 24.04 (optionele draagbare profielen):

```sh
sudo apt-get update
sudo apt-get install python3 pandoc texlive-xetex texlive-latex-extra texlive-fonts-recommended lmodern fonts-liberation fonts-texgyre fontconfig
```

De optionele systeempakketopdrachten staan los van het lokale gebruikersinstallatieprogramma. Gebruik gelicentieerde originele Office-lettertypen als documentbeleid dit vereist.

## Installeren

Kloon het repository met Git; toegang tot privé-repositories vereist GitHub-autorisatie.

```sh
git clone https://github.com/IT-Service-International/relay-standards.git
cd relay-standards
./install.sh install
```

Op Linux, als Arial, Times New Roman en Palatino niet beschikbaar zijn:

```sh
./install.sh install --portable-fonts
```

Draagbare modus wijzigt alleen de geïnstalleerde kopie naar Liberation Sans, Liberation Serif en TeX Gyre Pagella. Dit is een compatibiliteitsoptie, geen exacte bedrijfstypografie. JetBrains Mono blijft inbegrepen.

Voeg de lokale gebruikersmap bin toe aan PATH in de huidige shell:

```sh
export PATH="$HOME/.local/bin:$PATH"
relay-doc --version
relay-doc doctor
```

Voor permanente PATH-configuratie voeg de exportregel toe aan het shellstartbestand (bijv. ~/.zshrc of ~/.bashrc). Het installatieprogramma bewerkt dit niet.

## Bijwerken, status en verwijderen

Vanuit het gekloonde repository:

```sh
git pull --ff-only
./install.sh update
./install.sh status
./install.sh uninstall
```

Bijwerken behoudt de lettertypemodus; gebruik --portable-fonts of --original-fonts expliciet om te wisselen. Gebruik voor een geïsoleerde of aangepaste installatie --prefix /path/to/user-owned-directory bij elke lifecycle-opdracht.

Standaard gebruikt installatie ~/.local/share/relay-doc en ~/.local/bin/relay-doc. Bestaande niet-gerelateerde installaties of launchers worden niet overschreven. Verwijderen wist alleen de beheerde installatie en launcher, niet documenten of systeemlettertypen. Bewaar persoonlijke bestanden buiten de beheerde map. Het gekloonde repository blijft afzonderlijk.

Geen releasetag nodig om dit installatieprogramma te testen; installatie vanaf main gebruikt de huidige beoordelingskandidaat. Toekomstige ondertekende/goedgekeurde releases kunnen vanaf een uitgecheckte releasetag worden geïnstalleerd.
