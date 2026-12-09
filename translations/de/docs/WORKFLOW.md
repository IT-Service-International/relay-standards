# RELAY Dokumentenworkflow v1.1

1. Dokumenttyp und Profil wählen (business, technical, legal, editorial, terminal).
2. templates/document.md oder eine genehmigte interne Vorlage kopieren. Dokument-ID, Version, Status und Datum vergeben.
3. UTF-8-Markdown mit vi/Vim oder Zed bearbeiten.
4. Vorschau: relay-doc preview document.md (Glow muss installiert sein).
5. Rendern: relay-doc render document.md --profile business --output document.pdf.
6. Layout, Seitenumbrüche, Tabellen, Links, Glyphen und Signaturen prüfen. relay-doc check document.pdf ausführen.
7. Inhalt prüfen, erforderliche Freigaben einholen und sicherstellen, dass keine Platzhalter oder vertraulichen Metadaten verbleiben.
8. PDF veröffentlichen; Quelle, Anlagen, Version und genehmigte Ausgabe aufbewahren.

## Vim

Mit vi document.md öffnen. Im Befehlsmodus :syntax on, :set filetype=markdown, :set wrap und :set linebreak verwenden. Optionale Vim-Konfiguration in ~/.vimrc:

```vim
syntax on
filetype plugin indent on
autocmd FileType markdown setlocal wrap linebreak
nnoremap <F5> :w<CR>:execute '!glow -p ' . shellescape(expand('%:p'))<CR>
```

F5 speichert und zeigt Markdown in Glow an. Mit der eigenen Vim-Version testen. Browser-/PDF-Vorschau ist vom Terminalrendering getrennt. Installation: brew install glow.

## Freigabecheckliste

- [RSC-001](https://n0hup.nl/docs/standards/articles/de--standards--RSC-001-brand-identity.html) bis [RSC-016](https://n0hup.nl/docs/standards/articles/de--standards--RSC-016-font-library-licensing.html) lesen; BRAND-BOOK.md prüfen.
- Fünf PDF-Profile und sämtliche Schriftprüfungen validieren.
- Originalhinweise, Prüfsummen und Namensnennung bewahren.
- internal/, lokale gepatchte Schriften und vertrauliche Daten ausschließen.
- Code- und Dokumentationslizenzen vor öffentlicher Veröffentlichung prüfen; Schriftlizenzen nicht auf Projektcode übertragen.
- Genehmigte Version erst nach Prüfung mit einem Tag versehen; nicht automatisch veröffentlichen.
