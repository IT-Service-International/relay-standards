#!/usr/bin/env python3
"""User-local installer; never installs system dependencies or modifies shell settings."""
import argparse
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import tempfile

NAME = "relay-doc"
SOURCE = Path(__file__).resolve().parent
MARKER = ".managed-install.json"
parser = argparse.ArgumentParser(description=f"Install, update or remove {NAME}")
parser.add_argument("action", nargs="?", default="install", choices=["install", "update", "uninstall", "status"])
parser.add_argument("--prefix", type=Path, default=Path.home()/".local", help="User-owned installation prefix")
font_mode = parser.add_mutually_exclusive_group()
font_mode.add_argument("--portable-fonts", dest="portable_fonts", action="store_true", default=None, help="Use open substitutes for office fonts")
font_mode.add_argument("--original-fonts", dest="portable_fonts", action="store_false", help="Use approved original office fonts")
args = parser.parse_args()
prefix = args.prefix.expanduser().resolve()
target = prefix / "share" / NAME
launcher = prefix / "bin" / NAME
marker = target / MARKER
signature = f"# Managed by {NAME} installer"
def fail(msg):
    raise SystemExit(msg)
def managed():
    try:
        return not target.is_symlink() and marker.is_file() and json.loads(marker.read_text()).get("product") == NAME
    except (OSError, ValueError):
        return False
def owned_launcher():
    try:
        return not launcher.is_symlink() and launcher.is_file() and launcher.read_text().splitlines()[1] == signature
    except (OSError, UnicodeError, IndexError):
        return False
def present(path):
    return path.exists() or path.is_symlink()
def dependency_report():
    for executable in ["pandoc", "xelatex", "texlua", "glow"]:
        location = shutil.which(executable)
        print(f"[{'OK' if location else 'WARN'}] {executable}: {location or 'not found'}")
    print("Glow is optional. Install missing dependencies separately; no sudo is used by this installer.")
if args.action == "status":
    print(f"Install: {target} ({'managed' if managed() else 'not managed/not installed'})")
    print(f"Launcher: {launcher} ({'managed' if owned_launcher() else 'not managed/not installed'})")
    dependency_report()
    raise SystemExit(0)
if present(target) and not managed():
    fail(f"Refusing to modify unrelated directory: {target}")
if present(launcher) and not owned_launcher():
    fail(f"Refusing to modify unrelated launcher: {launcher}")
if args.action == "uninstall":
    if managed():
        shutil.rmtree(target)
    if owned_launcher():
        launcher.unlink()
    print(f"Removed {NAME}; user documents and system fonts were not touched.")
    raise SystemExit(0)
if args.action == "update" and not managed():
    fail("No managed installation; use install first.")
if args.action == "install" and managed():
    fail("Already installed; use update.")
portable = args.portable_fonts
if portable is None:
    portable = bool(json.loads(marker.read_text()).get("portable_fonts")) if args.action == "update" else False
target.parent.mkdir(parents=True, exist_ok=True)
launcher.parent.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory(prefix=f".{NAME}-", dir=target.parent) as scratch:
    scratch = Path(scratch)
    stage = scratch / "new"
    stage.mkdir()
    for d in ("bin", "fonts", "profiles", "templates", "examples", "docs", "standards", "assets"):
        shutil.copytree(SOURCE / d, stage / d)
    for f in SOURCE.glob("LICENSE*"):
        if f.is_file():
            shutil.copy2(f, stage / f.name)
    for f in ["LICENSING.md", "README.md", "REPOSITORY-NOTICE.md", "BRAND-BOOK.md", "RELEASE-CHECKLIST.md", "REFERENCES.md", "CHANGELOG.md", "SETUP.md"]:
        if (SOURCE / f).is_file():
            shutil.copy2(SOURCE / f, stage / f)
    if portable:
        for f in (stage / "profiles").glob("*.yaml"):
            text = f.read_text()
            for old, new in [("Arial", "Liberation Sans"), ("Times New Roman", "Liberation Serif"), ("Palatino", "TeX Gyre Pagella")]:
                text = text.replace(f'"{old}"', f'"{new}"')
            f.write_text(text)
    version = subprocess.check_output([str(stage/"bin"/NAME), "--version"], text=True).strip()
    (stage/MARKER).write_text(json.dumps({"product": NAME, "version": version, "portable_fonts": portable}, indent=2)+"\n")
    script = "#!/bin/bash\n" + signature + "\nexec " + shlex.quote(str(target/"bin"/NAME)) + ' "$@"\n'
    fd, temporary = tempfile.mkstemp(prefix=f".{NAME}-", dir=launcher.parent)
    temp_launcher = Path(temporary)
    backup = scratch / "old"
    moved_old = False
    installed_new = False
    try:
        with os.fdopen(fd, "w") as stream:
            stream.write(script)
        temp_launcher.chmod(0o755)
        if managed():
            target.rename(backup)
            moved_old = True
        stage.rename(target)
        installed_new = True
        temp_launcher.replace(launcher)
    except BaseException:
        if installed_new:
            shutil.rmtree(target)
        if moved_old:
            backup.rename(target)
        raise
    finally:
        if temp_launcher.exists():
            temp_launcher.unlink()
print(f"Installed {version}: {launcher}")
print(f"Profiles: {'portable open substitutes' if portable else 'original approved fonts'}")
dependency_report()
print(f"Add {launcher.parent} to PATH if necessary; no shell configuration was modified.")
