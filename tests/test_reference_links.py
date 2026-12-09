import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from link_references import link_markdown
class References(unittest.TestCase):
 def test_prose_and_language(self):
  s=link_markdown('See RFC 9557 and RSC-006.','ru');self.assertIn('rfc9557.html',s);self.assertIn('ru--standards--RSC-006-date-time-logging.html',s)
 def test_protected_content(self):
  for s in ['`RFC 9557`','```text\nRFC 9557\n```\n','~~~\nRSC-006\n~~~\n','[RFC 9557](https://example.org/a)','[RFC 9557][x]','[x]: https://example.org/RFC-9557','RSC-006-date-time-logging.md','https://example.org/RSC-006','> RFC 9557\n','---\ndocument-id: RSC-006\n---\n','<a href="/x">RFC 9557</a>','    RFC 9557\n']:
   with self.subTest(s=s):self.assertEqual(s,link_markdown(s))
 def test_idempotent(self):
  s='RFC 3339, RFC 9557 and RSC-001 through RSC-016.';first=link_markdown(s);self.assertEqual(first,link_markdown(first))
 def test_unknown_and_punctuation(self):
  self.assertEqual('RSC-999',link_markdown('RSC-999'));self.assertIn('[RSC-006]',link_markdown('(RSC-006).'));self.assertIn('rfc9557.html',link_markdown('RFC\u00a09557'))
if __name__=='__main__':unittest.main()
