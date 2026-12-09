"""Link prose RFC/RSC references without rewriting code, metadata or existing links."""
from pathlib import Path
import re,json
ROOT=Path(__file__).resolve().parents[1]
RSC={p.name[:7]:p.stem for p in (ROOT/'standards').glob('RSC-*.md')}
REFERENCE=re.compile(r'(?<![\w/.-])(?:RFC[ \t\u00a0-]+(?P<rfc>[1-9][0-9]{2,4})|(?P<rsc>RSC-[0-9]{3}))(?![\w/-])')
# Protect complete inline constructs before searching prose. Existing reference links
# and raw anchors are deliberately retained; filenames cannot match REFERENCE.
INLINE=re.compile(r'(`+)([^`]|`(?!`))*?\1|!?\[[^\]\n]*(?:\][^\]\n]*)?\]\([^\n]*?\)|!?\[[^\]\n]+\]\[[^\]\n]*\]|<a\b[^>]*>.*?</a>|<!--.*?-->|<[^>]+>|https?://[^\s<>]+',re.S)
def target(match,language='en'):
 if match['rfc']:return 'https://www.rfc-editor.org/rfc/rfc'+match['rfc']+'.html'
 key=match['rsc']
 if key not in RSC:return None
 prefix='' if language=='en' else language+'--'
 return 'https://n0hup.nl/docs/standards/articles/'+prefix+'standards--'+RSC[key]+'.html'
def link_text(text,language='en'):
 def replace(m):
  url=target(m,language)
  return '['+m[0]+']('+url+')' if url else m[0]
 parts=[];last=0
 for m in INLINE.finditer(text):
  parts.extend([REFERENCE.sub(replace,text[last:m.start()]),m[0]]);last=m.end()
 parts.append(REFERENCE.sub(replace,text[last:]));return ''.join(parts)
def link_markdown(text,language='en'):
 lines=text.splitlines(keepends=True);out=[];front=False;fence=None;comment=False
 for i,line in enumerate(lines):
  stripped=line.lstrip()
  if i==0 and line.strip()=='---':front=True;out.append(line);continue
  if front:
   out.append(line)
   if line.strip() in ('---','...'):front=False
   continue
  if comment:
   out.append(line)
   if '-->' in line:comment=False
   continue
  if '<!--' in line and '-->' not in line:comment=True;out.append(line);continue
  found=re.match(r'^\s{0,3}(`{3,}|~{3,})',line)
  if fence:
   out.append(line)
   if found and found[1][0]==fence[0] and len(found[1])>=len(fence):fence=None
   continue
  if found:fence=found[1];out.append(line);continue
  if line.startswith(('    ','\t')) or stripped.startswith('>') or re.match(r'^\s*\[[^]]+\]:',line):out.append(line);continue
  out.append(link_text(line,language))
 return ''.join(out)
def language_for(path):
 parts=Path(path).parts
 return parts[parts.index('translations')+1] if 'translations' in parts else 'en'
if __name__=='__main__':
 import argparse
 parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true');args=parser.parse_args();changed=[]
 for file in sorted(ROOT.rglob('*.md')):
  if any(p in file.relative_to(ROOT).parts for p in ['.git','portal','assets']):continue
  if 'fonts' in file.parts and file.name!='README.md':continue
  before=file.read_text();after=link_markdown(before,language_for(file))
  if before!=after:
   changed.append(str(file.relative_to(ROOT)))
   if args.write:file.write_text(after)
 print(json.dumps(changed,indent=2))
