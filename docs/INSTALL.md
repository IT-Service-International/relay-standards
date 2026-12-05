# Installing relay-doc

## Requirements

Python 3, Bash, Pandoc, XeLaTeX, texlua. Glow is optional (Markdown preview). The installer copies the project locally, including bundled open fonts, profiles, documentation and their license notices. It never downloads dependencies or changes shell configuration.

macOS (Homebrew, if tools are missing):

```sh
brew install python pandoc glow
brew install --cask mactex
```

Ubuntu 24.04 (optional portable profiles):

```sh
sudo apt-get update
sudo apt-get install python3 pandoc texlive-xetex texlive-latex-extra texlive-fonts-recommended lmodern fonts-liberation fonts-texgyre fontconfig
```

The optional system package commands are separate from the user-local installer. Use licensed original office fonts if required by your document policy.

## Install

Clone the repository with Git; private repository access requires GitHub authorization.

```sh
git clone https://github.com/IT-Service-International/relay-standards.git
cd relay-standards
./install.sh install
```

On Linux, if Arial, Times New Roman and Palatino are not available:

```sh
./install.sh install --portable-fonts
```

Portable mode changes only the installed copy to Liberation Sans, Liberation Serif and TeX Gyre Pagella. It is a compatibility option, not an exact corporate typography match. JetBrains Mono remains bundled.

Add the user-local bin directory to PATH in your current shell:

```sh
export PATH="$HOME/.local/bin:$PATH"
relay-doc --version
relay-doc doctor
```

For permanent PATH configuration, add the export line to your shell startup file (e.g. ~/.zshrc or ~/.bashrc). The installer will not edit it.

## Update, status and uninstall

From the cloned repository directory:

```sh
git pull --ff-only
./install.sh update
./install.sh status
./install.sh uninstall
```

Update retains the selected font mode; use --portable-fonts or --original-fonts explicitly to switch. For an isolated or custom install, pass --prefix /path/to/user-owned-directory on every lifecycle command.

By default, installation uses ~/.local/share/relay-doc and ~/.local/bin/relay-doc. An existing unrelated installation or launcher is not overwritten. Uninstall removes only the managed installation and launcher, not your documents or system fonts. Keep personal files outside the managed directory. The repository clone remains separate.

No release tag is required to test this installer; installing main uses the current review candidate. Future signed/approved releases can be installed from a checked-out release tag.
