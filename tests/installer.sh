#!/bin/bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
prefix="$tmp/test prefix"
"$root/install.sh" install --prefix "$prefix" --portable-fonts
"$prefix/bin/relay-doc" --version
"$prefix/bin/relay-doc" profiles
"$prefix/bin/relay-doc" render "$root/examples/sample.md" --profile terminal --output "$tmp/installed.pdf"
"$prefix/bin/relay-doc" check "$tmp/installed.pdf"
"$root/install.sh" update --prefix "$prefix"
"$prefix/bin/relay-doc" --version
"$root/install.sh" status --prefix "$prefix"
"$root/install.sh" uninstall --prefix "$prefix"
[[ ! -e "$prefix/bin/relay-doc" && ! -e "$prefix/share/relay-doc" ]]
mkdir -p "$prefix/bin"
printf 'unmanaged\n' > "$prefix/bin/relay-doc"
if "$root/install.sh" install --prefix "$prefix"; then echo "Unexpected overwrite"; exit 1; fi
grep -qx unmanaged "$prefix/bin/relay-doc"
echo "[OK] Installer lifecycle and unmanaged-launcher protection"
