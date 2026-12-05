#!/bin/bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
# Test only a disposable copy, retaining approved production profile fonts.
for d in bin profiles templates fonts examples tests; do cp -R "$root/$d" "$tmp/$d"; done
python3 - "$tmp/profiles" <<'PYCODE'
from pathlib import Path
import sys
for path in Path(sys.argv[1]).glob("*.yaml"):
    text = path.read_text()
    for old, new in [("Arial", "Liberation Sans"), ("Times New Roman", "Liberation Serif"), ("Palatino", "TeX Gyre Pagella")]:
        text = text.replace(f'"{old}"', f'"{new}"')
    path.write_text(text)
PYCODE
for font in "Liberation Sans" "Liberation Serif" "TeX Gyre Pagella"; do
  actual="$(fc-match -f '%{family}\n' "$font")"
  [[ "$actual" == "$font"* ]] || { echo "Required CI font missing: $font ($actual)" >&2; exit 1; }
done
"$tmp/tests/smoke.sh"
