#!/bin/bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
doc="$root/bin/relay-doc"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
"$doc" --version
"$doc" doctor
"$doc" profiles
"$doc" fonts >/dev/null
for profile in business technical legal editorial terminal; do
  "$doc" render "$root/examples/sample.md" --profile "$profile" --output "$tmp/$profile.pdf"
  "$doc" check "$tmp/$profile.pdf"
done
"$doc" "$root/examples/sample.md" --profile technical --output "$tmp/legacy.pdf"
if "$doc" render "$root/examples/sample.md" --profile business --output "$tmp/business.pdf"; then echo "Unexpected overwrite" >&2; exit 1; fi
if "$doc" render "$root/examples/sample.md" --profile bad --output "$tmp/bad.pdf"; then echo "Unexpected invalid profile" >&2; exit 1; fi
echo "[OK] All smoke tests passed"
