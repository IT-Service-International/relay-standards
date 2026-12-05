# Documentation portal

The static catalogue contains all 16 standards, brand guidance, font catalogue, installation manual, licensing and release links. Landing pages support seven languages (EN, RU, DE, NL, BE, AZ, AR); English is the normative source. Russian translations are available for all 27 catalogue documents; German translations cover all 16 standards; remaining documents and the other four languages use English fallback marked EN. PDF editions are available on individual articles in English, Russian and German where translated. Search filters document titles and source paths. The portal does not transmit search data.

Rebuild after changing Markdown:

    python3 tools/build-portal.py

Requires Python 3.9+ and Pandoc. Review generated changes before committing. Preview locally:

    python3 -m http.server 8765 --bind 127.0.0.1 --directory portal

Open http://127.0.0.1:8765. Stop with Ctrl+C.

## Publishing

The public catalogue is designed for the existing Codeberg Pages website at https://n0hup.nl/docs/standards/. GitHub remains the primary source and CI platform. The generated portal can be copied into the website repository at docs/standards/. The source repository may be mirrored to Codeberg separately; no internal files are included. Do not copy local commercial templates or patched font assets.
