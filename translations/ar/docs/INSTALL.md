# تثبيت relay-doc

## المتطلبات

Python 3 وBash وPandoc وXeLaTeX وtexlua. Glow اختياري للمعاينة. ينسخ المثبت المشروع محلياً بما فيه الخطوط المفتوحة وملفات التعريف والوثائق وإشعارات الترخيص. لا ينزل التبعيات ولا يغير إعدادات الصدفة.

macOS (Homebrew عند غياب الأدوات):

```sh
brew install python pandoc glow
brew install --cask mactex
```

Ubuntu 24.04 (ملفات تعريف محمولة اختيارية):

```sh
sudo apt-get update
sudo apt-get install python3 pandoc texlive-xetex texlive-latex-extra texlive-fonts-recommended lmodern fonts-liberation fonts-texgyre fontconfig
```

أوامر حزم النظام منفصلة عن مثبت المستخدم المحلي. استخدم خطوط Office الأصلية المرخصة إذا تطلبت سياسة الوثائق ذلك.

## التثبيت

استنسخ المستودع عبر Git؛ الوصول إلى المستودعات الخاصة يتطلب تخويل GitHub.

```sh
git clone https://github.com/IT-Service-International/relay-standards.git
cd relay-standards
./install.sh install
```

في Linux عند غياب Arial وTimes New Roman وPalatino:

```sh
./install.sh install --portable-fonts
```

يغير الوضع المحمول النسخة المثبتة فقط إلى Liberation Sans وLiberation Serif وTeX Gyre Pagella. هذا خيار توافق وليس تطابقاً دقيقاً للطباعة المؤسسية. يبقى JetBrains Mono مضمناً.

أضف مجلد bin المحلي للمستخدم إلى PATH في الصدفة الحالية:

```sh
export PATH="$HOME/.local/bin:$PATH"
relay-doc --version
relay-doc doctor
```

لإعداد دائم أضف سطر export إلى ملف بدء الصدفة (مثل ~/.zshrc أو ~/.bashrc). لا يعدله المثبت.

## التحديث والحالة والإزالة

من المستودع المستنسخ:

```sh
git pull --ff-only
./install.sh update
./install.sh status
./install.sh uninstall
```

يحفظ التحديث وضع الخطوط؛ استخدم --portable-fonts أو --original-fonts صراحة للتبديل. للتثبيت المعزول أو المخصص مرر --prefix /path/to/user-owned-directory في كل أمر.

افتراضياً ~/.local/share/relay-doc و~/.local/bin/relay-doc. لا يستبدل تثبيتاً أو مشغلاً غير مرتبط. تزيل الإزالة التثبيت والمشغل المدارين فقط، لا وثائقك أو خطوط النظام. احفظ الملفات الشخصية خارج المجلد المدار. يبقى استنساخ المستودع مستقلاً.

لا يلزم وسم إصدار لاختبار المثبت؛ تثبيت main يستخدم مرشح المراجعة الحالي. يمكن تثبيت الإصدارات المستقبلية الموقعة أو المعتمدة من وسم الإصدار.
