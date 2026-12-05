# RELAY sənəd iş axını v1.1

1. Sənəd növünü və profili seçin (business, technical, legal, editorial, terminal).
2. templates/document.md və ya səlahiyyətli daxili şablonu köçürün. ID, versiya, status və tarix verin.
3. UTF-8 Markdown-u vi/Vim və ya Zed-də redaktə edin.
4. Önbaxış: relay-doc preview document.md (Glow tələb olunur).
5. Render: relay-doc render document.md --profile business --output document.pdf.
6. Tərtibat, səhifə keçidləri, cədvəllər, keçidlər, qliflər, imzaları yoxlayın. relay-doc check document.pdf işlədin.
7. Məzmunu yoxlayın, razılıqları alın, müvəqqəti sahə və həssas metadata qalmadığını təsdiqləyin.
8. PDF-i dərc edin; mənbə, resurslar, versiya və təsdiqli nüsxəni saxlayın.

## Vim

vi document.md ilə açın. Əmr rejimində :syntax on, :set filetype=markdown, :set wrap və :set linebreak. ~/.vimrc üçün əlavə konfiqurasiya:

```vim
syntax on
filetype plugin indent on
autocmd FileType markdown setlocal wrap linebreak
nnoremap <F5> :w<CR>:execute '!glow -p ' . shellescape(expand('%:p'))<CR>
```

F5 saxlayır və Markdown-u Glow-da göstərir. Vim versiyanızda yoxlayın. Brauzer/PDF önbaxışı terminaldan ayrıdır. Quraşdırma: brew install glow.

## Buraxılış siyahısı

- RSC-001-dən RSC-016-dək oxuyun; BRAND-BOOK.md yoxlayın.
- 5 PDF profili və şrift yoxlamalarını təsdiqləyin.
- Orijinal bildirişləri, yoxlama cəmlərini və atribusiyanı qoruyun.
- internal/, lokal dəyişdirilmiş şriftləri və həssas məlumatları çıxarın.
- Açıq nəşrdən əvvəl kod və sənəd lisenziyalarını yoxlayın; şrift lisenziyası kodu əhatə etmir.
- Yalnız yoxlamadan sonra təsdiq edilmiş buraxılışı tag edin; avtomatik dərc etməyin.
