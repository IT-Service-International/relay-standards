# RELAY document workflow v1.1

1. Choose document type and profile (business, technical, legal, editorial, terminal).
2. Copy templates/document.md or an authorized internal master. Assign document ID, version, status and date.
3. Edit UTF-8 Markdown using vi/Vim or Zed.
4. Preview: relay-doc preview document.md (Glow must be installed).
5. Render: relay-doc render document.md --profile business --output document.pdf.
6. Inspect layout, page breaks, tables, links, glyphs and signature blocks. Run relay-doc check document.pdf.
7. Review content, obtain required approvals, confirm no placeholders or sensitive metadata remain.
8. Publish the PDF; retain source, assets, version and approved copy.

## Vim

Open with vi document.md. In command mode use :syntax on, :set filetype=markdown, :set wrap and :set linebreak. For Vim, optional ~/.vimrc configuration:

```vim
syntax on
filetype plugin indent on
autocmd FileType markdown setlocal wrap linebreak
nnoremap <F5> :w<CR>:execute '!glow -p ' . shellescape(expand('%:p'))<CR>
```

F5 saves then previews Markdown in Glow. Test on your Vim version. Browser/PDF preview is separate from terminal rendering. For installation: brew install glow.

## Release checklist

- Read [RSC-001](https://n0hup.nl/docs/standards/articles/standards--RSC-001-brand-identity.html) to [RSC-016](https://n0hup.nl/docs/standards/articles/standards--RSC-016-font-library-licensing.html); review BRAND-BOOK.md.
- Validate 5 PDF profiles and all font checks.
- Preserve original notices, checksums and attribution.
- Exclude internal/, local-only patched fonts and sensitive data.
- Review licenses for code/docs before public publication; do not assume font licenses cover project code.
- Tag the approved release only after review; do not publish automatically.
