# RSC v1.1.0 | Stable release

- [x] 16 standards and consolidated Brand Book
- [x] Five PDF profiles and embedded font smoke tests
- [x] RelayDoc command help, diagnostics, render, preview, check, profiles and fonts
- [x] Legacy command and overwrite protection tested
- [x] Full font catalog, license notices and per-file manifest
- [x] Internal templates kept separately
- [x] Confirm code and documentation distribution license with owner (MIT / CC BY 4.0; supersedes earlier proprietary model, approved 2026-12-05; see LICENSING.md)
- [ ] Review public brand identity, personal details and license notices
- [x] Review Noto Arabic upstream OFL copy and patched-glyph exclusions (byte-identical upstream OFL; patched font files excluded)
- [x] Run macOS smoke tests and verify PDF font embedding
- [x] Extract and review text of all 12 bundled PDF files
- [x] Check tracked filenames and common secret patterns across all five pre-audit commits
- [x] Verify all 180 bundled font files against SHA256SUMS
- [ ] Complete cross-platform validation and visual review of final publication
- [x] Owner explicitly authorized public access to the v1.1 release candidate (2026-12-05)
- [x] Approve final version tag

The owner approved v1.1.0 on 2026-12-06. The local full archive contains private files; do not upload it.

## Audit evidence (2026-12-05)

All macOS smoke tests passed, including five profiles, legacy CLI, overwrite protection and invalid-profile handling. Noto Sans Arabic OFL matches the upstream Google Fonts copy. No common credential-pattern matches or obvious private-file names were found in the reviewed Git history; this is not a guarantee of absence. PDFs contain sample text and brand guidance, including public RELAY contact addresses and references to Eurodesign. Linux/Windows execution and full visual review remain unverified.

Version 1.1.0 was approved for public release by the owner on 2026-12-06.
macOS smoke tests passed; Linux and Windows compatibility has not been independently verified.
