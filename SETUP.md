# Local setup (macOS)

Check dependencies: `pandoc --version`, `xelatex --version`.

If missing, install Pandoc and a TeX distribution (for example Homebrew pandoc and MacTeX). Ensure XeLaTeX is on PATH. Install required fonts via Font Book: Arial, Times New Roman, Palatino and JetBrains Mono. Do not assume all fonts are installed. XeLaTeX will report unavailable fonts.

Run from this directory:

```sh
./bin/relay-doc examples/sample.md --profile business --output sample.pdf
```

Check all five profiles and visually inspect PDFs before using them for formal publication. The shared header implements basic formatting; exact title appearance may vary by document class. Arabic and other scripts may require additional font and language configuration.

No dependencies are installed automatically.

## Font library and validation

JetBrains Mono 2.304 was already installed, but XeLaTeX could not resolve its family name. The renderer now loads the bundled static TTF files directly. No system installation is needed for PDF conversion.

See [font library and installation](fonts/README.md).

All five profiles were rendered with the bundled font. New examples are in examples/pdf-jetbrains/. The earlier Menlo examples remain in examples/pdf/ for comparison.

Use --fallback-mono only when Menlo is explicitly desired. Proprietary fonts remain system prerequisites.

## Font embedding verification

The renderer invokes texlua (included with TeX Live) before publishing. Run independently: 

    texlua bin/check-pdf-fonts.lua examples/pdf-jetbrains/technical.pdf

All five sample PDFs passed. Audit output is in examples/font-audit/. Verify third-party PDFs and PDF/A separately.

## v1.1

Read [RelayDoc manual](docs/RELAYDOC.md) and [workflow](docs/WORKFLOW.md). Run ./bin/relay-doc doctor. Glow is only required for terminal preview.
