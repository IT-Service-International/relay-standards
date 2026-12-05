# RELAY typography selection guide v1.1

## Choose the right font

| Document or surface | Approved default | Open alternative / use case |
|---|---|---|
| Client report, proposal, invoice, acceptance | Arial 11 pt | Source Sans 3 or IBM Plex Sans for a future portable profile |
| Technical note, procedure, runbook | Arial 11 pt + JetBrains Mono 10 pt | IBM Plex Sans + IBM Plex Mono |
| Contract, NDA, legal notice | Times New Roman 12 pt | Source Serif 4 or Noto Serif after review |
| Long-form article, manifesto | Palatino 12 pt | Source Serif 4, IBM Plex Serif |
| CLI and terminal output | JetBrains Mono 10 pt PDF, 12-14 pt interactive | IBM Plex Mono, Menlo |
| Website, application navigation | Existing RELAY monospace design | Inter for readable UI, IBM Plex Sans for technical dashboards |
| Dense table or labels | Default body font | IBM Plex Sans Condensed |
| Mathematics | Compatible TeX math font | IBM Plex Math with an appropriate math engine |
| Multilingual Latin/Greek/Cyrillic | Font tested for the script | Noto Sans or Noto Serif |
| Arabic and RTL | Language-aware layout required | Noto Sans Arabic |
| Email signature | Courier New 10 pt | Preserve conventional plain-text signature |
| Local terminal icons | JetBrains Mono or verified system font | Hack Nerd Font only for local use pending licensing audit |

The alternatives are selection guidance, not implemented automatic CLI profiles. Review metrics, line wrapping, glyph coverage, file sizes and PDF embedding before adopting them. Do not mix unrelated typefaces for decoration. Use regular for body text, bold for hierarchy, italics for emphasis and monospace for commands. Keep typography readable at typical print sizes.

System families remain external dependencies. The catalog at fonts/README.md lists every local family group, source and license classification; fonts/manifest.json records each font file, exact version, SHA-256 and embedding flags. Individual licenses and checksum lists reside in the family directories. Install only the faces needed to avoid duplicated variable/static families. Original Hack is unavailable; the local variant is different.

Use explicit font file selection in XeLaTeX when family lookup fails. For Arabic or other complex scripts, test actual shaping and right-to-left layout, not merely glyph presence. Embedded subsets preserve normal rendering without requiring recipients to install fonts.
