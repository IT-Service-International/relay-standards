#!/bin/bash
set -euo pipefail
[[ "$(uname -s)" == Darwin ]] || { echo "macOS only" >&2; exit 1; }
root="$(cd "$(dirname "$0")" && pwd)"
dest="$HOME/Library/Fonts"
mkdir -p "$dest"
shopt -s nullglob
for f in "$root"/*/*.ttf "$root"/*/*.otf; do
  name="$(basename "$f")"
  if [[ -e "$dest/$name" ]]; then
    if cmp -s "$f" "$dest/$name"; then echo "[OK] Already installed: $name"
    else echo "[WARN] Different existing file; skipped: $name"; fi
  else
    cp -n "$f" "$dest/$name"
    echo "[OK] Installed: $name"
  fi
done
