# Працэс падрыхтоўкі дакументаў RELAY v1.1

1. Выбраць тып і профіль (business, technical, legal, editorial, terminal).
2. Скапіяваць templates/document.md або дазволены ўнутраны арыгінал. Прызначыць ID, версію, статус і дату.
3. Рэдагаваць UTF-8 Markdown праз vi/Vim або Zed.
4. Прагляд: relay-doc preview document.md (патрэбны Glow).
5. Рэндэрынг: relay-doc render document.md --profile business --output document.pdf.
6. Праверыць макет, разрывы старонак, табліцы, спасылкі, гліфы і подпісы. Выканаць relay-doc check document.pdf.
7. Праверыць змесціва, атрымаць узгадненні і пераканацца ў адсутнасці запаўняльнікаў і адчувальных метаданых.
8. Апублікаваць PDF; захаваць крыніцу, рэсурсы, версію і зацверджаную копію.

## Vim

Адкрыць vi document.md. У камандным рэжыме :syntax on, :set filetype=markdown, :set wrap і :set linebreak. Неабавязковая канфігурацыя ~/.vimrc:

```vim
syntax on
filetype plugin indent on
autocmd FileType markdown setlocal wrap linebreak
nnoremap <F5> :w<CR>:execute '!glow -p ' . shellescape(expand('%:p'))<CR>
```

F5 захоўвае і паказвае Markdown у Glow. Праверыць у сваёй версіі Vim. Прагляд у браўзеры/PDF асобны ад тэрмінальнага. Усталёўка: brew install glow.

## Кантрольны спіс рэлізу

- Прачытаць [RSC-001](https://n0hup.nl/docs/standards/articles/be--standards--RSC-001-brand-identity.html) да [RSC-016](https://n0hup.nl/docs/standards/articles/be--standards--RSC-016-font-library-licensing.html); праверыць BRAND-BOOK.md.
- Праверыць пяць PDF-профіляў і ўсе праверкі шрыфтоў.
- Захаваць арыгінальныя паведамленні, кантрольныя сумы і атрыбуцыю.
- Выключыць internal/, лакальныя мадыфікаваныя шрыфты і адчувальныя даныя.
- Праверыць ліцэнзіі кода і дакументацыі перад публікацыяй; ліцэнзіі шрыфтоў не распаўсюджваюцца на код.
- Пазначаць зацверджаны рэліз тэгам толькі пасля праверкі; не публікаваць аўтаматычна.
