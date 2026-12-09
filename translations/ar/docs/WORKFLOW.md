# سير عمل وثائق RELAY v1.1

1. اختر نوع الوثيقة والملف التعريفي (business, technical, legal, editorial, terminal).
2. انسخ templates/document.md أو قالباً داخلياً معتمداً. حدد المعرف والنسخة والحالة والتاريخ.
3. حرر UTF-8 Markdown باستخدام vi/Vim أو Zed.
4. عاين: relay-doc preview document.md (يتطلب Glow).
5. حول: relay-doc render document.md --profile business --output document.pdf.
6. افحص التخطيط وفواصل الصفحات والجداول والروابط والمحارف والتوقيعات. نفذ relay-doc check document.pdf.
7. راجع المحتوى واحصل على الموافقات وتأكد من عدم وجود عناصر مؤقتة أو بيانات وصفية حساسة.
8. انشر PDF واحفظ المصدر والأصول والنسخة والنسخة المعتمدة.

## Vim

افتح باستخدام vi document.md. في وضع الأوامر استخدم :syntax on و:set filetype=markdown و:set wrap و:set linebreak. إعداد اختياري في ~/.vimrc:

```vim
syntax on
filetype plugin indent on
autocmd FileType markdown setlocal wrap linebreak
nnoremap <F5> :w<CR>:execute '!glow -p ' . shellescape(expand('%:p'))<CR>
```

يحفظ F5 الملف ويعرض Markdown في Glow. اختبره في نسختك من Vim. معاينة المتصفح وPDF مستقلة عن عرض الطرفية. للتثبيت: brew install glow.

## قائمة مراجعة الإصدار

- اقرأ [RSC-001](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-001-brand-identity.html) إلى [RSC-016](https://n0hup.nl/docs/standards/articles/ar--standards--RSC-016-font-library-licensing.html) وراجع BRAND-BOOK.md.
- تحقق من ملفات PDF التعريفية الخمسة وفحوص الخطوط.
- احفظ الإشعارات الأصلية والمجاميع الاختبارية ونسب التأليف.
- استبعد internal/ والخطوط المعدلة المحلية والبيانات الحساسة.
- راجع تراخيص الشفرة والوثائق قبل النشر؛ لا تفترض أن ترخيص الخط يغطي شفرة المشروع.
- ضع وسم الإصدار المعتمد بعد المراجعة فقط؛ لا تنشر تلقائياً.
