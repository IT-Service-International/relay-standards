# RELAY Font Library v1.1

This repository includes 12 OFL family groups (180 font files). Hack Nerd Font is documented for compatibility but excluded. The manifest records font versions and SHA-256. Open fonts are unmodified; retain license/copyright notices. System fonts are not bundled.

| Family | Category | Use and selection | License / distribution |
|---|---|---|---|
| JetBrains Mono | Monospace | Primary code, CLI, terminal PDFs; clear programming glyphs | OFL 1.1 |
| IBM Plex Mono | Monospace | Alternative technical reports and logs | OFL 1.1 |
| IBM Plex Sans | Sans | Engineering documentation, headings, UI | OFL 1.1 |
| IBM Plex Serif | Serif | Technical essays and analytical publications | OFL 1.1 |
| IBM Plex Sans Condensed | Sans condensed | Dense tables, labels; not long body copy | OFL 1.1 |
| IBM Plex Math | Math | Mathematical notation; use with a compatible math engine | OFL 1.1 |
| Inter | Sans | Website, dashboards, UI and presentation labels | OFL 1.1 |
| Source Sans 3 | Sans | Open alternative for business reports and letters | OFL 1.1 |
| Source Serif 4 | Serif | Open alternative for editorial and legal text | OFL 1.1 |
| Noto Sans | Sans | Multilingual Latin, Greek, Cyrillic; verify script coverage | OFL 1.1 |
| Noto Serif | Serif | Multilingual editorial and formal documents | OFL 1.1 |
| Noto Sans Arabic | Arabic | Right-to-left Arabic; requires shaping and direction settings | OFL 1.1 |
| Hack Nerd Font | Monospace | Local BBS/terminal icons; patched variant, not original Hack | Local only pending glyph-license review |

## System fonts (not included)

| Family | Recommended role |
|---|---|
| Arial | Business and technical body, email |
| Times New Roman | Legal |
| Palatino | Editorial |
| Courier New | Signature/legacy brand |
| Menlo | Optional explicit terminal fallback |
| Georgia | Optional editorial alternative |

Install system fonts from a licensed OS or Office installation; no redistribution rights are assumed. Original Hack is not included. The installed Nerd variant is excluded from the public candidate. The Noto Arabic license notice was reconstructed from the official copyright and local standard OFL text; verify against upstream at release review. OFL does not require changing the license of documents created with the fonts.

## Using fonts

Bundled JetBrains Mono is used directly without a system install. Other open fonts are catalog assets, not automatic profile defaults. For desktop apps use Font Book (select the needed static or variable face, not both), or the included installer which skips existing files. Run ./fonts/install-macos.sh from the root only on a machine where installation is desired. For JetBrains Mono alone: brew install --cask font-jetbrains-mono. Restart apps and check duplicate fonts.

Verify files with the per-family SHA256SUMS. The manifest records per-file license, source URL, family/version, embedding flags ; this is not a live installation check. For scripts outside the bundled coverage, obtain licensed matching fonts and test shaping.

## PDF embedding

Normal publication uses subset embedding. RelayDoc verifies embedded font resources automatically and stops if the check fails. The recipient does not need the installed fonts. Never override a license embedding restriction. PDF/A and accessibility require separate validation. See [RSC-016](https://n0hup.nl/docs/standards/articles/standards--RSC-016-font-library-licensing.html) and https://openfontlicense.org/ofl-faq/.
