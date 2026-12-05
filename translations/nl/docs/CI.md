# CI voor standaarden

De workflow draait bij pushes en pull requests gericht op main en bij handmatige start. Hij heeft alleen leesrechten op het repository en publiceert of deployt niets.

Controles:
- 16 standaard-ID's, vijf PDF-profielen, geen interne of aangepaste lettertypen.
- 180 gevolgde lettertypebestanden vergeleken met manifest en SHA-256-controlesommen; vermeldingen per familie.
- UTF-8 Markdown geparseerd door Pandoc, relatieve bestandslinks gecontroleerd (geen externe URL's of ankers).
- Bash-syntaxis en CLI-smoketests, inclusief vijf PDF-profielen, verificatie van insluiting, oude aanroep, weigering van overschrijven en ongeldige profielen.

Ubuntu-CI gebruikt in een tijdelijke kopie Liberation Sans, Liberation Serif en TeX Gyre Pagella in plaats van gelicentieerde systeemlettertypen Arial, Times New Roman en Palatino. JetBrains Mono blijft gebundeld en ongewijzigd. De officiële profielen in Git veranderen niet. CI certificeert geen exacte typografie, PDF/A, toegankelijkheid of juridische conformiteit; controleer einddocumenten op goedgekeurde systemen.

Lokale native controle:

    python3 tests/check_repository.py
    bash tests/smoke.sh

Linux-compatibele profielcontrole (afhankelijkheden uit workflow vereist):

    bash tests/ci-linux.sh

Het tabblad GitHub Actions toont resultaten. Onderzoek mislukte controles vóór release; branchregels veranderen niet door deze workflow.

De installatielifecycle-test controleert ook installeren, bijwerken, status, verwijderen, veilige weigering van niet-gerelateerde launchers en PDF-generatie vanuit de geïnstalleerde CLI in een pad met spaties.
