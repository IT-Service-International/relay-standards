# Процесс подготовки документов RELAY v1.1

1. Выберите тип и профиль документа (business, technical, legal, editorial, terminal).
2. Скопируйте templates/document.md или разрешённый внутренний оригинал. Назначьте ID, версию, статус и дату.
3. Редактируйте UTF-8 Markdown в vi/Vim или Zed.
4. Просмотр: relay-doc preview document.md (требуется Glow).
5. Генерация: relay-doc render document.md --profile business --output document.pdf.
6. Проверьте макет, разрывы страниц, таблицы, ссылки, глифы и подписи. Выполните relay-doc check document.pdf.
7. Проверьте содержание, получите согласования, убедитесь в отсутствии незаполненных полей и чувствительных метаданных.
8. Опубликуйте PDF; сохраните исходник, материалы, версию и утверждённую копию.

## Vim

Откройте vi document.md. В командном режиме используйте :syntax on, :set filetype=markdown, :set wrap и :set linebreak. Необязательная настройка ~/.vimrc:

```vim
syntax on
filetype plugin indent on
autocmd FileType markdown setlocal wrap linebreak
nnoremap <F5> :w<CR>:execute '!glow -p ' . shellescape(expand('%:p'))<CR>
```

F5 сохраняет файл и открывает Markdown в Glow. Проверьте на вашей версии Vim. Просмотр в браузере/PDF отличается от терминального просмотра. Для установки: brew install glow.

## Контрольный список релиза

- Прочитайте [RSC-001](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-001-brand-identity.html) – [RSC-016](https://n0hup.nl/docs/standards/articles/ru--standards--RSC-016-font-library-licensing.html), проверьте BRAND-BOOK.md.
- Проверьте 5 профилей PDF и все шрифты.
- Сохраните оригинальные уведомления, контрольные суммы и атрибуцию.
- Исключите internal/, локальные модифицированные шрифты и чувствительные данные.
- Проверьте лицензии кода и документов до публичного выпуска; лицензии шрифтов не распространяются автоматически на код.
- Пометьте тегом утверждённый релиз только после проверки; не публикуйте автоматически.
