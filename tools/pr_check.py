#!/usr/bin/env python3
"""Screens a pull request without running anything from it: game files, files
contributors leave out (CONTRIBUTING.md, "Pull requests") and changes that need
a closer look. It reads git objects only. .github/workflows/pr-check.yml runs
the copy on main, so a pull request can't change its own check.

    python3 tools/pr_check.py BASE HEAD     two commits; exit status 1 on an error
"""
import re
import subprocess
import sys

GAME_PATH = re.compile(r'(^|/)(orig/(?!README\.md$)|game files/)|\.(elf|self|sprx|prx|pkg|rap|edat|iso|bin|pup)$', re.I)
MAGIC = {b'\x7fELF': 'an ELF', b'SCE\0': 'a signed PS3 executable', b'\x7fPKG': 'a PS3 package',
         b'\x1f\x8b': 'a gzip archive', b'PK\x03\x04': 'a zip archive', b"7z\xbc\xaf": 'a 7z archive', b'Rar!': 'a RAR archive'}
MAX_BYTES = 1 << 20
LEAVE_OUT = re.compile(r'progress/|src/(gen|lift|perm|cls|usa|hk|hkcls)/|config/symbols_(gen|cls|hk|usa)\.txt$|config/jobs\.txt$'
                       r'|HANDOFF\.md$|docs/handoff-history\.md$')
LOOK = re.compile(r'tools/|\.github/|\.claude/|\.git|(.*/)?(AGENTS|CLAUDE)\.md$|config/(units|functions|constants_known)\.txt$')
TOTALS = re.compile(rb'^[-+].*\*\*[\d,]+ match\*\*', re.M)


def git(*args, data=None):
    return subprocess.run(['git', *args], input=data, capture_output=True, check=True).stdout


def show(path):
    """A path safe to print: no control characters, no workflow commands."""
    return ascii(path)[1:-1].replace('::', ': :').replace('%', '%25')


def blobs(base, head):
    """(path, size, first bytes, binary) of each new file version in any commit
    of the branch: a file added and deleted again would still enter the history."""
    seen = {}
    raw = git('log', '-m', '--raw', '-z', '--no-abbrev', '--no-renames', '--format=', f'{base}..{head}').split(b'\0')
    for meta, path in zip(raw[::2], raw[1::2]):
        _, mode, _, sha, status = meta.strip().lstrip(b':').split()
        if status != b'D':
            seen[path.decode('utf-8', 'replace'), sha.decode()] = mode.decode()
    for (path, sha), mode in seen.items():
        if mode == '160000':
            yield path, mode, 0, b'', False
            continue
        size = int(git('cat-file', '-s', sha))
        text = git('cat-file', 'blob', sha) if size <= 16 * MAX_BYTES else b''
        yield path, mode, size, text[:8], b'\0' in text


def check(base, head):
    errors, notes = [], []
    base = git('merge-base', base, head).decode().strip()
    for path, mode, size, start, binary in blobs(base, head):
        kind = next((k for m, k in MAGIC.items() if start.startswith(m)), None)
        if mode in ('120000', '160000'):
            errors.append((path, 'is a link or a submodule'))
        elif GAME_PATH.search(path):
            errors.append((path, 'looks like a game file. Remove it from every commit of the branch, not only the last'))
        elif kind or binary:
            errors.append((path, f'is {kind or "a binary file"}. Remove it from every commit of the branch, not only the last'))
        elif size > MAX_BYTES and not LEAVE_OUT.match(path):
            errors.append((path, f'is {size >> 10} KB: too large for source'))
    raw = git('diff', '--name-status', '--no-renames', '-z', base, head).decode('utf-8', 'replace').split('\0')
    for status, path in zip(raw[::2], raw[1::2]):
        if LEAVE_OUT.match(path):
            errors.append((path, 'is regenerated or kept by the maintainer: leave it out (git checkout main -- <path>)'))
        elif LOOK.match(path):
            notes.append((path, 'needs a closer look by the maintainer'))
        elif status == 'D':
            notes.append((path, 'is deleted'))
    if TOTALS.search(git('diff', '-U0', base, head, '--', 'README.md')):
        errors.append(('README.md', 'changes the totals: the maintainer updates them'))
    return sorted(set(errors)), sorted(set(notes))


def main():
    errors, notes = check(*sys.argv[1:3])
    for level, found in (('error', errors), ('warning', notes)):
        for path, why in found[:50]:
            print(f'::{level}::{show(path)} {why}')
        if len(found) > 50:
            print(f'::{level}::and {len(found) - 50} more')
    print(f'{len(errors)} to fix, {len(notes)} to look at. Matches and constants are not checked here: the maintainer does that with the game file.')
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main())
