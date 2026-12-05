# Standards CI

The workflow runs on pushes and pull requests targeting main, and manual dispatch. It has read-only repository permissions and does not publish artifacts or deploy anything.

Checks:
- 16 standard identifiers, five PDF profiles, no internal or patched font assets.
- 180 tracked font files matched to the manifest and SHA-256 checksums; per-family notices.
- UTF-8 Markdown parsed by Pandoc, and relative file links checked (not external URLs or anchors).
- Bash syntax and CLI smoke tests, including five PDF profiles, embedded font verification, legacy invocation, overwrite rejection and invalid profile rejection.

Ubuntu CI uses Liberation Sans, Liberation Serif and TeX Gyre Pagella in a disposable copy instead of licensed/system Arial, Times New Roman and Palatino. JetBrains Mono remains bundled and unchanged. The official profiles in Git are not modified. CI does not certify exact typography, PDF/A, accessibility or legal conformity; review final documents on approved systems.

Local native check:

    python3 tests/check_repository.py
    bash tests/smoke.sh

Linux-compatible profile check (requires dependencies listed in the workflow):

    bash tests/ci-linux.sh

GitHub Actions tab shows results. A failed check requires investigation before release; branch rules are not changed by this workflow.

The installer lifecycle test also checks install, update, status, uninstall, safe refusal of unrelated launchers, and PDF generation from the installed CLI in a path containing spaces.
