#!/usr/bin/env python3
"""Validate tracked documentation and bundled font integrity."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
tracked = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"]).decode().split("\0")
files = {Path(x) for x in tracked if x}
errors = []
def require(ok, message):
    if not ok:
        errors.append(message)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

standards = sorted((root / "standards").glob("*.md"))
ids = {re.match(r"RSC-([0-9]{3})-", f.name).group(1) for f in standards if re.match(r"RSC-([0-9]{3})-", f.name)}
require(ids == {f"{i:03d}" for i in range(1, 17)}, "Missing standard IDs")
require(len(standards) == 16, "Expected 16 standards")
profiles = {p.stem for p in (root / "profiles").glob("*.yaml")}
require(profiles == {"business", "technical", "legal", "editorial", "terminal"}, "Unexpected profiles")
require(not any(str(p).startswith(("internal/", "fonts/HackNerdFont/")) for p in files), "Private assets tracked")

manifest = json.loads((root / "fonts/manifest.json").read_text())
expected = set()
for item in manifest:
    rel = Path("fonts") / item["directory"] / item["file"]
    require(rel not in expected, f"Duplicate manifest entry: {rel}")
    expected.add(rel)
    f = root / rel
    require(f.is_file(), f"Missing font: {rel}")
    if f.is_file():
        require(digest(f) == item["sha256"], f"Font checksum mismatch: {rel}")
actual = {p for p in files if p.parts[0] == "fonts" and p.suffix.lower() in {".ttf", ".otf"}}
require(actual == expected, "Tracked font files and manifest differ")
require(len(expected) == 180, "Expected 180 bundled font files")
for directory in sorted({p.parent for p in expected}):
    d = root / directory
    checks = d / "SHA256SUMS"
    require(checks.is_file(), f"Missing checksums: {directory}")
    require(any(x.is_file() and (x.name.startswith("LICENSE") or x.name.startswith("OFL")) for x in d.iterdir()), f"Missing license: {directory}")
    if checks.is_file():
        for row in checks.read_text().splitlines():
            if not row.strip():
                continue
            parts = row.split(maxsplit=1)
            if len(parts) != 2:
                errors.append(f"Malformed checksum: {directory}")
                continue
            value, name = parts
            f = d / name.lstrip("*")
            require(f.is_file() and digest(f) == value, f"Checksum mismatch: {directory}/{name}")

for rel in sorted(files):
    if rel.suffix.lower() != ".md":
        continue
    f = root / rel
    text = f.read_text(encoding="utf-8")
    # Pandoc parsing is a compatibility check, not a prose/style linter.
    subprocess.run(["pandoc", "--from=markdown", "--to=json", str(f)], stdout=subprocess.DEVNULL, check=True)
    text = re.sub(r"(?ms)^\s*```[^\n]*\n.*?^\s*```[ \t]*$", "", text)
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        target = unquote(link.split("#", 1)[0])
        if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
            continue
        base = (root / Path(*rel.parts[2:])).parent if rel.parts[0] == "translations" and len(rel.parts) > 2 else f.parent
        require((base / target).exists(), f"Broken link: {rel} -> {target}")

if errors:
    print("\n".join(errors))
    raise SystemExit(1)
print(f"[OK] {len(standards)} standards, {len(expected)} font files, Markdown parsing and relative links")
