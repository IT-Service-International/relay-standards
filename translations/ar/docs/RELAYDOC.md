# RelayDoc v1.1 | n0hup // DOCS

RelayDoc أداة CLI محلية لنشر Markdown. تحافظ على إعدادات RSC وتستخدم JetBrains Mono المضمن عبر مسارات الملفات. تُفحص موارد خطوط PDF قبل النشر.

من جذر RSC:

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

يبقى الاستدعاء القديم دون render مدعوماً. استخدم --fallback-mono لاختيار Menlo صراحة. لا يكتب المصير فوق ملفات PDF الموجودة. preview يستخدم Glow مع عارض صفحات؛ open يستخدم Preview أو عارض PDF الافتراضي في macOS أو xdg-open في Linux.

## التثبيت للعمل من أي مكان

يحتاج البرنامج ملفات التعريف والخطوط والقوالب وأداة التحقق المجاورة. لا تنسخ الملف التنفيذي وحده. احتفظ بتوزيعة RSC كاملة في مسار ثابت. أضف مجلد bin إلى PATH، مثلاً في ~/.zshrc:

    export PATH="$HOME/Documents/RELAY/RSC-v1.1/bin:$PATH"

عدل المسار إلى موقع التثبيت الفعلي. أعد تحميل الصدفة أو استخدم المسار الكامل. لا تعدل التوزيعة ملفات النظام.

## التبعيات

macOS: Pandoc وTeX Live مع XeLaTeX وtexlua وGlow (للمعاينة فقط). ثبت الأدوات الناقصة عبر Homebrew، مثلاً brew install pandoc glow؛ brew install --cask mactex (أو BasicTeX مع حزم LaTeX المطلوبة). Linux: الحزم المقابلة؛ استخدم الخطوط المرخصة أو الخطوط المحلية المتوافقة عبر ملف تعريف مراجع. افحص بواسطة doctor؛ لا يثبت فحص الأدوات توفر الخطوط.

## الحدود

المصير الحالي يستخدم ملفات التعريف الأساسية الخمسة. مكتبة الخطوط الأوسع مخصصة للتحرير والواجهات واللغات وملفات التعريف المستقبلية؛ لا يغير إدراج خط ملف التعريف تلقائياً. تتطلب الكتابات المعقدة إعدادات اللغة والتحقق البصري. فحص موارد الخطوط لملفات PDF المولدة وليس مدقق PDF/A شاملاً. استخدم للأخرى أدوات مستقلة مثل pdffonts والتحقق المتخصص عند الحاجة.
