#!/usr/bin/env python3
"""Render catalogue editions with RelayDoc; retain canonical links and verify embedding."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse, os, re, subprocess, tempfile
from urllib.parse import quote
from link_references import link_markdown
root=Path(__file__).resolve().parents[1]
repo='https://github.com/IT-Service-International/relay-standards/blob/main/'
sources=[root/'BRAND-BOOK.md',root/'README.md',root/'LICENSING.md',root/'RELEASE-CHECKLIST.md',root/'fonts/README.md',*sorted((root/'standards').glob('*.md')),*sorted((root/'docs').glob('*.md'))]
parser=argparse.ArgumentParser();parser.add_argument('languages',nargs='+');parser.add_argument('--jobs',type=int,default=3);parser.add_argument('--available-only',action='store_true');parser.add_argument('--document',action='append',default=[]);args=parser.parse_args()
if args.document:
 sources=[p for p in sources if p.relative_to(root).as_posix() in args.document]
 if len(sources)!=len(set(args.document)):raise RuntimeError('Unknown document path')
def render(task):
 src,lang=task
 rel=src.relative_to(root)
 source=src if lang=='en' else root/'translations'/lang/rel
 if not source.is_file() and args.available_only:
  print(f'[SKIP] {lang}/{rel}',flush=True);return
 if not source.is_file():raise RuntimeError(f'Missing translation {source}')
 out=root/'docs/pdf/localized'/lang/(rel.as_posix().replace('/','--').removesuffix('.md')+'.pdf')
 out.parent.mkdir(parents=True,exist_ok=True)
 text=link_markdown(source.read_text(),lang)
 # PDF links must work outside the original checkout. SVG previews become labelled links.
 def rewrite(m):
  image,label,url=m.groups()
  if image and url.endswith(".png") and not url.startswith(("http:","https:")):
   return "!["+label+"]("+str((src.parent/url).resolve())+")"
  if url.startswith(('http:','https:','mailto:','#')):target=url
  else:
   raw,sep,anchor=url.partition('#')
   target=repo+quote((src.parent/raw).resolve().relative_to(root).as_posix(),safe='/')+(('#'+anchor) if sep else '')
  return '['+label+']('+target+')'
 text=re.sub(r'(!?)\[([^\]\n]+)\]\(([^)\s]+)\)',rewrite,text)
 with tempfile.TemporaryDirectory() as tmp:
  tmp=Path(tmp);inp=tmp/'document.md';pdf=tmp/'output.pdf'
  inp.write_text(text)
  if lang=='ar':
   cache=Path(os.environ.get('TEXMFVAR',str(Path(tempfile.gettempdir())/'relay-tex-cache')))
   cache.mkdir(parents=True,exist_ok=True)
   env={**os.environ,'TEXMFVAR':str(cache),'TEXMFCACHE':str(cache)}
   result=subprocess.run(['pandoc',str(inp),'--pdf-engine=lualatex','--template='+str(root/'templates/localized-ar.tex'),'--lua-filter='+str(root/'tools/rtl-code.lua'),'--syntax-highlighting=none','-o',str(pdf)],cwd=root,capture_output=True,text=True,env=env)
   if not result.returncode:
    subprocess.run(['texlua',str(root/'bin/check-pdf-fonts.lua'),str(pdf)],check=True,capture_output=True,text=True)
  else:
   result=subprocess.run([str(root/'bin/relay-doc'),'render',str(inp),'--profile','business','--output',str(pdf)],cwd=root,capture_output=True,text=True)
  if result.returncode or 'Missing character:' in result.stderr:
   raise RuntimeError(f'{lang}/{rel}: {result.stdout}\n{result.stderr}')
  pdf.replace(out)
 print(f'[OK] {lang}/{rel}',flush=True)
with ThreadPoolExecutor(max_workers=args.jobs) as pool:
 list(pool.map(render,[(p,l) for l in args.languages for p in sources]))
