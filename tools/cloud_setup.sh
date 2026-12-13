#!/bin/sh
# Prepares a fresh Linux checkout (a cloud session, a server) for the tools:
# fetches orig/EBOOT.elf and the built compiler (tools/ppu-gcc) from a
# PRIVATE repository you can read. The game file is never in this public
# repository. On Linux the tools run the compiler natively: no Docker.
#
#   sh tools/cloud_setup.sh [owner/private-repo]     (default: amritadyne/wkc2-orig)
#
# The private repository holds EBOOT.elf (JP v1.15, SHA-1 4c5d7751...) and
# ppu-gcc.tar.gz (tools/ppu-gcc as built by tools/build_compiler.sh).
#
# In a Claude Code cloud session, attach the private repository to the
# session first (its add_repo tool); the clone then goes through the
# session's git proxy.
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
REPO=${1:-amritadyne/wkc2-orig}
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
if command -v gh >/dev/null 2>&1 && gh auth status >/dev/null 2>&1; then
    gh repo clone "$REPO" "$TMP/orig" -- -q --depth 1
elif ! git clone -q --depth 1 "https://github.com/$REPO.git" "$TMP/orig"; then
    echo "cloud_setup.sh: cannot clone the private repository $REPO." >&2
    echo "  In a Claude Code cloud session, attach $REPO to the session with" >&2
    echo "  the add_repo tool first (gh auth does not work there), then rerun." >&2
    echo "  Elsewhere, log in with 'gh auth login' or give git a credential." >&2
    exit 1
fi
mkdir -p "$ROOT/orig"
cp "$TMP/orig/EBOOT.elf" "$ROOT/orig/EBOOT.elf"
if [ ! -x "$ROOT/tools/ppu-gcc/bin/ppu-lv2-g++" ]; then
    tar xzf "$TMP/orig/ppu-gcc.tar.gz" -C "$ROOT/tools"
fi
# Packed on Windows: no execute bits. Restore them on the executables.
find "$ROOT/tools/ppu-gcc" -type f -exec sh -c 'head -c4 "$1" | grep -q ELF && chmod +x "$1"; true' _ {} \;
echo "4c5d77516c2bfe14e9cf4936a5129f010bc2687a  $ROOT/orig/EBOOT.elf" | sha1sum -c -
version=$("$ROOT/tools/ppu-gcc/bin/ppu-lv2-g++" --version) || { echo "the compiler does not run" >&2; exit 1; }
echo "$version" | head -1
echo "ready: run python3 tools/check.py -v > build/check.log for the baseline"
