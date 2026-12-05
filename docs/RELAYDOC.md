# RelayDoc v1.1 | n0hup // DOCS

RelayDoc is a local Markdown publishing CLI. It preserves the RSC profile defaults and uses bundled JetBrains Mono by file path. PDF font resources are checked before publication.

From the RSC root:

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

The old invocation without render is still supported. Use --fallback-mono for an explicit Menlo fallback. The renderer never overwrites existing PDFs. Preview uses Glow with a pager; open uses macOS Preview/default PDF viewer or xdg-open on Linux.

## Installation from anywhere

The program needs its adjacent profiles, fonts, templates and verifier. Do not copy just the executable. Keep the complete RSC distribution at a stable path. Add its bin directory to PATH, for example in ~/.zshrc:

    export PATH="$HOME/Documents/RELAY/RSC-v1.1/bin:$PATH"

Adjust to the real installation location. Reload the shell. Alternatively use the full path. No system files are modified by this distribution.

## Dependencies

macOS: Pandoc, TeX Live with XeLaTeX and texlua, Glow (preview only). Install missing tools with Homebrew, e.g. brew install pandoc glow; brew install --cask mactex (or BasicTeX plus required LaTeX packages). Linux: equivalent distribution packages; install licensed body fonts or use compatible local fonts through a reviewed profile. Check with doctor; a tool check does not prove font availability.

## Boundaries

The current renderer uses the five baseline profiles. The broader font library is for editorial, interface, multilingual and future profile use; inclusion does not automatically change a profile. Complex scripts need appropriate language settings and visual verification. The font-resource check is for generated PDFs, not a comprehensive PDF/A validator. For external PDFs use independent tooling such as pdffonts and qualified validation as needed.
