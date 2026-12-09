# RELAY Documentworkflow v1.1

1. Kies documenttype en profiel (business, technical, legal, editorial, terminal).
2. Kopieer templates/document.md of een geautoriseerd intern origineel. Ken document-ID, versie, status en datum toe.
3. Bewerk UTF-8 Markdown in vi/Vim of Zed.
4. Voorvertoning: relay-doc preview document.md (Glow moet geïnstalleerd zijn).
5. Renderen: relay-doc render document.md --profile business --output document.pdf.
6. Controleer lay-out, pagina-einden, tabellen, links, glyphs en handtekeningen. Voer relay-doc check document.pdf uit.
7. Controleer inhoud, verkrijg vereiste goedkeuringen en controleer dat geen tijdelijke aanduidingen of gevoelige metadata overblijven.
8. Publiceer de PDF; bewaar bron, assets, versie en goedgekeurde kopie.

## Vim

Open met vi document.md. Gebruik in opdrachtmodus :syntax on, :set filetype=markdown, :set wrap en :set linebreak. Optionele ~/.vimrc-configuratie:

```vim
syntax on
filetype plugin indent on
autocmd FileType markdown setlocal wrap linebreak
nnoremap <F5> :w<CR>:execute '!glow -p ' . shellescape(expand('%:p'))<CR>
```

F5 slaat op en toont Markdown in Glow. Test op je Vim-versie. Browser-/PDF-voorvertoning staat los van terminalweergave. Installatie: brew install glow.

## Releasechecklist

- Lees [RSC-001](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-001-brand-identity.html) tot [RSC-016](https://n0hup.nl/docs/standards/articles/nl--standards--RSC-016-font-library-licensing.html); controleer BRAND-BOOK.md.
- Valideer vijf PDF-profielen en alle lettertypecontroles.
- Behoud originele vermeldingen, controlesommen en naamsvermelding.
- Sluit internal/, lokale aangepaste lettertypen en gevoelige gegevens uit.
- Controleer licenties van code/documentatie vóór publicatie; neem niet aan dat lettertypelicenties projectcode omvatten.
- Tag de goedgekeurde release pas na beoordeling; publiceer niet automatisch.
