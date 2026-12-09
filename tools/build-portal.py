#!/usr/bin/env python3
"""Build a static, self-contained, read-only documentation catalogue from tracked Markdown."""
from pathlib import Path
from html import escape
from urllib.parse import quote, unquote
from link_references import link_markdown
import json, re, shutil, subprocess, tempfile
root=Path(__file__).resolve().parents[1]
cfg=json.loads((root/'tools/portal-config.json').read_text())
out=root/'portal'
sources=[root/'BRAND-BOOK.md',root/'README.md',root/'LICENSING.md',root/'RELEASE-CHECKLIST.md',root/'fonts/README.md',*sorted((root/'standards').glob('*.md')),*sorted((root/'docs').glob('*.md'))]
sources=[p for p in sources if p.exists()]
paths={p.relative_to(root).as_posix():f"articles/{p.relative_to(root).as_posix().replace('/', '--').removesuffix('.md')}.html" for p in sources}
def title(p):
 text=p.read_text()
 m=re.search(r'^title:\s*"?([^"\n]+)"?\s*$',text,re.M) or re.search(r'^#\s+(.+)$',text,re.M)
 return m.group(1).strip() if m else p.stem
def wrap(name, body, lang='en', prefix='', title_suffix=True):
 ui={'en':('Home','Catalogue','Repository','Release','Licensing'),'ru':('Главная','Каталог','Репозиторий','Релиз','Лицензии'),'de':('Startseite','Katalog','Repository','Version','Lizenzen'),'nl':('Home','Catalogus','Repository','Release','Licenties'),'be':('Галоўная','Каталог','Рэпазіторый','Рэліз','Ліцэнзіі'),'az':('Ana səhifə','Kataloq','Repozitori','Buraxılış','Lisenziyalar'),'ar':('الرئيسية','الدليل','المستودع','الإصدار','التراخيص')}
 home,cat,repo,release,lic=ui[lang]
 skip={'en':'Skip to content','ru':'К содержанию','de':'Zum Inhalt','nl':'Naar inhoud','be':'Да змесціва','az':'Məzmuna keç','ar':'انتقل إلى المحتوى'}[lang]
 landing='index.html?lang=en' if lang=='en' else 'index-'+lang+'.html'
 licpath=article_path('LICENSING.md',lang)
 return f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(name)} | {escape(cfg['brand'])}</title><link rel="stylesheet" href="{prefix}style.css"></head><body><a class="skip" href="#content">{skip}</a><header><div class="header-inner"><a class="brand" href="{prefix}{landing}">{escape(cfg['brand'])}</a><span class="version">{escape(cfg['version'])}</span><nav><a href="https://n0hup.nl/">{home}</a><a href="{prefix}{landing}">{cat}</a><a href="{escape(cfg['repo'])}">{repo}</a><a href="{escape(cfg['release'])}">{release}</a></nav></div></header><main id="content">{body}</main><footer>{escape(cfg['footer'])} · <a href="{prefix}{licpath}">{lic}</a></footer><script src="{prefix}search.js" defer></script></body></html>'''
def translated(rel,lang):
 return root/'translations'/lang/rel if lang!='en' else root/rel
def article_path(rel,lang):
 if lang!='en' and translated(rel,lang).is_file():
  return 'articles/'+lang+'--'+Path(paths[rel]).name
 return paths[rel]
def content_link(src,val,lang='en'):
 if val.startswith(('#','https:','http:','mailto:','data:')): return val
 if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',val): return '#'
 name,sep,anchor=val.partition('#')
 try: rel=(src.parent/unquote(name)).resolve().relative_to(root).as_posix()
 except ValueError: return '#'
 suffix=('#'+anchor) if sep else ''
 if rel in paths: return '../'+article_path(rel,lang)+suffix
 if rel in copied: return '../'+copied[rel]+suffix
 return cfg['repo']+'/blob/main/'+quote(rel,safe='/')+suffix
def convert(src,lang='en'):
 actual=translated(src.relative_to(root).as_posix(),lang)
 raw=subprocess.check_output(['pandoc','--from=markdown-raw_html-raw_tex','--to=html5'],input=link_markdown(actual.read_text(),lang),text=True)
 raw = re.sub(r'(?m)^-- $', '--&#32;', raw)
 raw = re.sub(r'^<h1[^>]*>.*?</h1>\s*', '', raw, count=1, flags=re.S) if not actual.read_text().startswith('---\n') else raw
 raw = re.sub(r'<(/?)h([1-5])(?=[ >])', lambda m: '<'+m[1]+'h'+str(int(m[2])+1), raw)
 return re.sub(r'(href|src)="([^"]+)"',lambda m: m[1]+'="'+escape(content_link(src,m[2],lang),quote=True)+'"',raw)
locales={
'en':('Documentation catalogue','Standards, guides, fonts and publishing tools.','Search documents','Standards','Guides and references','English source documents.'),
'ru':('Каталог документации','Стандарты, руководства, шрифты и инструменты публикации.','Поиск документов','Стандарты','Руководства и справочные материалы','Исходные документы на английском языке.'),
'de':('Dokumentationskatalog','Standards, Leitfäden, Schriften und Publikationswerkzeuge.','Dokumente suchen','Standards','Leitfäden und Referenzen','Quelldokumente auf Englisch.'),
'nl':('Documentatiecatalogus','Normen, handleidingen, lettertypen en publicatietools.','Documenten zoeken','Normen','Handleidingen en referenties','Brondocumenten in het Engels.'),
'be':('Каталог дакументацыі','Стандарты, кіраўніцтвы, шрыфты і інструменты публікацыі.','Пошук дакументаў','Стандарты','Кіраўніцтвы і даведкі','Зыходныя дакументы па-англійску.'),
'az':('Sənədləşmə kataloqu','Standartlar, təlimatlar, şriftlər və nəşr alətləri.','Sənədləri axtar','Standartlar','Təlimatlar və istinadlar','Mənbə sənədləri ingilis dilindədir.'),
'ar':('دليل الوثائق','المعايير والأدلة والخطوط وأدوات النشر.','البحث في الوثائق','المعايير','الأدلة والمراجع','الوثائق الأصلية باللغة الإنجليزية.')}
labels={'en':'English','ru':'Русский','de':'Deutsch','nl':'Nederlands','be':'Беларуская','az':'Azərbaycan dili','ar':'العربية'}
with tempfile.TemporaryDirectory(dir=root) as tmp:
 stage=Path(tmp)/'portal';stage.mkdir();(stage/'articles').mkdir();(stage/'files').mkdir()
 copied={}
 for source in [*sorted((root/'docs').rglob('*.pdf')),*sorted((root/'assets').rglob('*.png')),*sorted((root/'assets').rglob('*.svg'))]:
  rel=source.relative_to(root).as_posix();dest='files/'+rel.replace('/','--');shutil.copy2(source,stage/dest);copied[rel]=dest
 langs=cfg['languages']
 for src in sources:
  rel=src.relative_to(root).as_posix()
  for lang in langs:
   actual=translated(rel,lang)
   if not actual.is_file():continue
   switch=' '.join(f'<a lang="{l}" href="../{article_path(rel,l)}"'+(' data-language-choice="'+l+'"' if l=='en' or translated(rel,l).exists() else '')+f'>{labels[l]}'+(' (EN)' if l!='en' and not translated(rel,l).exists() else '')+'</a>' for l in langs)
   notice='<p class="muted">Перевод для ознакомления; нормативным остаётся английский оригинал.</p>' if lang=='ru' else ''
   if lang=='az':notice='<p class="muted">Məlumat üçün tərcümə; ingilis versiyası normativdir.</p>'
   if lang=='ar':notice='<p class="muted">ترجمة للإطلاع؛ النسخة الإنجليزية هي المرجع المعياري.</p>'
   if lang=='be':notice='<p class="muted">Пераклад для азнаямлення; нарматыўнай застаецца англійская версія.</p>'
   if lang=='nl':notice='<p class="muted">Vertaling ter informatie; de Engelse versie is normatief.</p>'
   if lang=='de':notice='<p class="muted">Übersetzung zur Orientierung; maßgeblich ist die englische Fassung.</p>'
   pdf=copied.get('docs/pdf/localized/'+lang+'/'+rel.replace('/','--').removesuffix('.md')+'.pdf')
   if pdf:notice+=f'<p><a class="button" href="../{pdf}">PDF ({lang.upper()})</a></p>'
   cat='index.html?lang=en' if lang=='en' else f'index-{lang}.html'
   body=f'<article><p class="crumb"><a href="../{cat}">{dict(ru="Каталог",de="Katalog",nl="Catalogus",be="Каталог",ar="الدليل",az="Kataloq").get(lang,"Catalogue")}</a> / {escape(rel)}</p><p class="lang">{switch}</p>{notice}<h1>{escape(title(actual))}</h1>{convert(src,lang)}</article>'
   (stage/article_path(rel,lang)).write_text(wrap(title(actual),body,lang=lang,prefix='../'))
 def tile(src,lang):
  rel=src.relative_to(root).as_posix();actual=translated(rel,lang);name=title(actual) if actual.exists() else title(src)
  badge=' <span class="code">EN</span>' if lang!='en' and not actual.exists() else ''
  return f'<a class="tile" data-card href="{article_path(rel,lang)}"><span class="code">{escape(src.stem.split("-")[0] if src.parent.name!="standards" else "-".join(src.stem.split("-")[:cfg["id_parts"]]))}{badge}</span><strong>{escape(name)}</strong><span class="path">{escape(rel)}</span></a>'
 langs=cfg['languages']
 language_nav=' '.join(f'<a lang="{l}" data-language-choice="{l}" href="{"index.html?lang=en" if l=="en" else "index-"+l+".html"}">{labels[l]}</a>' for l in langs)
 for l in langs:
  heading,desc,search,std,guide,notice=locales[l]
  stats={'en':('Standards','Font files','PDF profiles','Release / Download'),'ru':('Стандартов','Файлов шрифтов','Профилей PDF','Релиз / Скачать'),'de':('Standards','Schriftdateien','PDF-Profile','Version / Download'),'nl':('Normen','Lettertypebestanden','PDF-profielen','Release / Download'),'be':('Стандартаў','Файлаў шрыфтоў','Профіляў PDF','Рэліз / Спампаваць'),'az':('Standart','Şrift faylı','PDF profili','Buraxılış / Yüklə'),'ar':('معايير','ملفات خطوط','ملفات تعريف PDF','الإصدار / التنزيل')}
  stat1,stat2,stat3,download=stats[l]
  count=sum(translated(src.relative_to(root).as_posix(),l).is_file() for src in sources)
  if l=='ru':notice=f'Переведено {count}/{len(sources)} документов. PDF доступны в каждом документе. Английский оригинал является нормативным.'
  elif l=='de':notice=f'{count}/{len(sources)} Dokumente übersetzt. PDF je Dokument; fehlende Übersetzungen: EN.'
  elif l=='nl':notice=f'{count}/{len(sources)} documenten vertaald. PDF per document; ontbrekende vertalingen: EN.'
  elif l=='be':notice=f'Перакладзена {count}/{len(sources)} дакументаў. PDF у кожным дакуменце; адсутныя пераклады: EN.'
  elif l=='ar':notice=f'تُرجم {count}/{len(sources)} من الوثائق. PDF لكل وثيقة مترجمة؛ EN للترجمات غير المتاحة.'
  elif l=='az':notice=f'{count}/{len(sources)} sənəd tərcümə edilib. Hər sənəd üçün PDF.'
  elif l!='en':notice+=f' · {count}/{len(sources)} · EN'
  standards=[x for x in sources if x.parent.name=='standards'];guides=[x for x in sources if x.parent.name!='standards']
  pdfs=''.join(f'<a class="button secondary" href="{v}">{escape(Path(k).name)}</a>' for k,v in copied.items() if k.endswith('.pdf') and '/localized/' not in k)
  body=f'<section class="hero"><span class="eyebrow">{escape(cfg["eyebrow"])}</span><h1>{escape(heading)}</h1><p>{escape(desc)}</p><p class="lang">{language_nav}</p><p class="muted">{escape(notice)}</p><div class="buttons"><a class="button" href="{escape(cfg["release"])}">{download}</a>{pdfs}</div></section><div class="stats"><div><b>16</b><span> {stat1}</span></div><div><b>180</b><span> {stat2}</span></div><div><b>5</b><span> {stat3}</span></div></div><label for="search">{escape(search)}</label><input id="search" type="search" placeholder="{escape(search)}" autocomplete="off"><p id="count" role="status"></p><section><h2>{escape(std)}</h2><div class="grid">{"".join(tile(x,l) for x in standards)}</div></section><section><h2>{escape(guide)}</h2><div class="grid">{"".join(tile(x,l) for x in guides)}</div></section>'
  (stage/('index.html' if l=='en' else f'index-{l}.html')).write_text(wrap(heading,body,lang=l))
 css='''*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.65 system-ui,sans-serif}a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}a:focus-visible,input:focus-visible{outline:2px solid var(--accent);outline-offset:4px}.skip{position:absolute;left:-100vw}.skip:focus{left:1rem;top:1rem;z-index:9;background:var(--bg);padding:1rem}header{border-bottom:1px solid var(--line);background:var(--panel)}.header-inner{max-width:1120px;margin:auto;padding:1rem 24px;display:flex;align-items:center;gap:1rem;flex-wrap:wrap}.brand{font-weight:800;font-size:1.12rem}.version{font-family:monospace;color:var(--muted);font-size:.85rem}nav{margin-inline-start:auto;display:flex;gap:1rem}main{max-width:1120px;margin:auto;padding:36px 24px 70px}.hero{border:1px solid var(--line);background:var(--panel);padding:32px;border-radius:12px}.eyebrow,.code{font:700 .8rem monospace;color:var(--muted);letter-spacing:.05em}h1{font-size:clamp(2rem,5vw,3.2rem);line-height:1.15;margin:.4rem 0 1rem}h2{margin:2rem 0 1rem}.hero p{max-width:70ch}.muted,.path,.crumb{color:var(--muted);font-size:.85rem}.lang{display:flex;flex-wrap:wrap;gap:12px}.buttons{display:flex;gap:10px;flex-wrap:wrap}.button{border:1px solid var(--accent);padding:8px 15px;border-radius:6px;font-weight:600}.stats{display:flex;gap:1rem;margin:24px 0;flex-wrap:wrap}.stats div{background:var(--panel);border:1px solid var(--line);padding:13px 20px;flex:1;min-width:130px;border-radius:6px}.stats b{font-size:1.5rem;color:var(--accent)}label{display:block;font-weight:600}input{width:100%;padding:12px;background:var(--panel);color:var(--fg);border:1px solid var(--line);border-radius:6px;font:inherit}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}.tile{display:flex;flex-direction:column;gap:8px;border:1px solid var(--line);background:var(--panel);border-radius:8px;padding:16px;min-height:120px;color:var(--fg)}.tile:hover{border-color:var(--accent);text-decoration:none}.tile strong{font-size:1.05rem}.path{overflow-wrap:anywhere}.tile[hidden]{display:none}article{max-width:900px;margin:auto;overflow-wrap:anywhere}article h1{font-size:2.2rem}pre,code{font-family:ui-monospace,monospace}html[dir=rtl] pre{direction:ltr;text-align:left}pre{overflow:auto;padding:16px;background:var(--panel);border:1px solid var(--line)}table{border-collapse:collapse;width:100%;display:block;overflow:auto}td,th{border:1px solid var(--line);padding:.55rem;text-align:start}img{max-width:100%;height:auto}footer{padding:24px;border-top:1px solid var(--line);text-align:center;color:var(--muted)}@media(max-width:600px){nav{margin-inline-start:0}.hero{padding:20px}main{padding:22px 16px}}'''
 (stage/'style.css').write_text(':root{'+''.join(f'--{k}:{v};' for k,v in cfg['colors'].items())+'}'+css)
 (stage/'search.js').write_text( """try{const supported=['en','ru','de','nl','be','az','ar'];const nav=document.querySelectorAll('[data-language-choice]');for(const a of nav){a.addEventListener('click',()=>localStorage.setItem('relay.language.v1',a.dataset.languageChoice));}const page=location.pathname.split('/').pop();if((page===''||page==='index.html')&&!new URLSearchParams(location.search).has('lang')){const value=localStorage.getItem('relay.language.v1');if(value&&value!=='en'&&supported.includes(value))location.replace('index-'+value+'.html');}}catch(e){}const input=document.querySelector('#search');if(input){const cards=[...document.querySelectorAll('[data-card]')];const count=document.querySelector('#count');function filter(){const q=input.value.toLocaleLowerCase().trim();let n=0;for(const c of cards){c.hidden=!c.textContent.toLocaleLowerCase().includes(q);if(!c.hidden)n++;}count.textContent=n+' / '+cards.length;}input.addEventListener('input',filter);filter();}""")
 if out.exists(): shutil.rmtree(out)
 shutil.copytree(stage,out)
print(f"Built {len(sources)} articles, {len(langs)} localized catalogue pages in {out}")
