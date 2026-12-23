#!/usr/bin/env python3
"""Lands finished work on main in one command: rebuild, check, compare, update
the totals, commit, push. Stops, with nothing pushed, if a match was lost or
the GitHub build would fail.

    python3 tools/land.py "handle objects and copies" ["body line" ...]
    python3 tools/land.py --built "..."      build/check.log is already current: don't lift again

Run it in the background on a tree that holds only what should land (a
pipeline: one at a time). Update docs/handoff-history.md and HANDOFF.md's leads
first; the totals in HANDOFF.md and README.md are filled in here. The subject
becomes "N functions match: <text>". After a failure the work stays in a local
commit: fix the cause and run it again. Only matched totals that did not drop
are pushed; a tool change with no new match keeps the plain subject.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATHS = ['src', 'config', 'include', 'tools', 'docs', 'progress', '.github', 'AGENTS.md', 'CONTRIBUTING.md',
         'HANDOFF.md', 'README.md']
# Rebuilt below, so either side of a merge conflict will do.
REBUILT = re.compile(r'progress/|src/(lift|usa)/|config/symbols_usa\.txt$')
TRAILER = 'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>'


def git(*args, ok=False):
    r = subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
    if r.returncode and not ok:
        stop(f'git {args[0]}: {(r.stderr or r.stdout).strip()[-600:]}')
    return r.stdout.strip() if not ok else r


def stop(why):
    print(f'NOT LANDED: {why}')
    sys.exit(1)


def matched(text):
    """({matched addresses}, measures) of a report.json."""
    report = json.loads(text)
    return {int(f['metadata']['virtualAddress']) for u in report['units'] for f in u.get('functions', [])
            if f.get('fuzzyMatchPercent', 0) >= 100}, report['measures']


def build(built):
    log = ROOT / 'build' / 'check.log'
    if not built:
        for cmd in (['sh', 'tools/lift_all.sh', sys.executable.replace('\\', '/')],
                    [sys.executable, 'tools/port_usa.py', '--write']):
            r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace')
            if r.returncode and 'port_usa.py' in cmd[1]:
                stop(f'port_usa.py failed: {r.stderr[-600:]}')
    with log.open('w', encoding='utf-8') as out:
        r = subprocess.run([sys.executable, 'tools/check.py', '-v'], cwd=ROOT, stdout=out, stderr=subprocess.PIPE,
                           text=True, encoding='utf-8', errors='replace')
    text = log.read_text(encoding='utf-8', errors='replace')
    warnings = [x for x in text.splitlines() if x.startswith('warning:')]
    if r.returncode or warnings:
        stop(f'{len(warnings)} problems in build/check.log\n' + '\n'.join(warnings[:10]) + r.stderr[-400:])


def totals(m):
    """Writes the totals into HANDOFF.md and README.md."""
    n, pct, units = f'{m["matchedFunctions"]:,}', f'{m["matchedCodePercent"]:.2f}', f'{m["completeUnits"]:,}'
    for name, pattern, new in (
            ('HANDOFF.md', r'\*\*[\d,]+ of ([\d,]+) functions match\*\* \([\d.]+% of the code, [\d,]+ units',
             rf'**{n} of \1 functions match** ({pct}% of the code, {units} units'),
            ('README.md', r'\*\*[\d,]+ match\*\* \([\d.]+% of the code; [\d,]+ units',
             f'**{n} match** ({pct}% of the code; {units} units')):
        path = ROOT / name
        text, count = re.subn(pattern, new, path.read_text(encoding='utf-8'))
        if count != 1:
            stop(f'{name}: the line with the total has changed shape; update tools/land.py')
        path.write_text(text, encoding='utf-8', newline='\n')


def main():
    args = sys.argv[1:]
    built = '--built' in args
    args = [a for a in args if a != '--built']
    if not args or args[0].startswith('-'):
        sys.exit(__doc__)
    what, body = args[0], args[1:]
    if (ROOT / git('rev-parse', '--git-path', 'MERGE_HEAD')).exists():
        stop('a merge is in progress; finish it first')
    lines = (ROOT / 'HANDOFF.md').read_text(encoding='utf-8').count('\n')
    if lines > 200:
        stop(f'HANDOFF.md has {lines} lines; the limit is 200')
    git('fetch', '-q', 'origin')
    before, _ = matched(git('show', 'HEAD:progress/report.json'))

    # 1. Commit what is there and take in main.
    git('add', '-A', '--', *PATHS)
    bad = [f for f in git('ls-files').splitlines()
           if re.search(r'\.(elf|pkg|self|sprx)$|^Game Files/|^orig/(?!README)', f, re.I)]
    if bad:
        stop('game data is staged: ' + ' '.join(bad[:5]))
    own = bool(git('diff', '--cached', '--name-only'))
    if own:
        git('commit', '-q', '-m', what, '-m', TRAILER)
    if git('merge', '-q', '--no-edit', 'origin/main', ok=True).returncode:
        clash = git('diff', '--name-only', '--diff-filter=U').splitlines()
        hard = [f for f in clash if not REBUILT.match(f)]
        if hard or not clash:
            git('merge', '--abort', ok=True)
            stop('merge conflicts with main, resolve by hand: ' + ' '.join(hard[:10]))
        for f in clash:
            if git('checkout', '--ours', '--', f, ok=True).returncode:
                git('rm', '-q', '--cached', '--', f)
            else:
                git('add', '--', f)
        git('commit', '-q', '--no-edit')
        built = False
    main_was, main_total = matched(git('show', 'origin/main:progress/report.json'))

    # 2. Rebuild and compare with both sides.
    build(built)
    now, m = matched((ROOT / 'progress' / 'report.json').read_text(encoding='utf-8'))
    lost = sorted((before | main_was) - now)
    if lost:
        stop(f'{len(lost)} matches lost: ' + ' '.join(f'{a:08x}' for a in lost[:20]))

    # 3. Totals, one final commit, push (the pre-push hook compiles once more).
    totals(m)
    git('add', '-A', '--', *PATHS)
    new = len(now) - len(main_was)
    subject = f'{len(now):,} functions match: {what}' if new else what
    message = [subject, *(['\n'.join(body)] if body else []), TRAILER]
    flags = [x for part in message for x in ('-m', part)]
    if git('rev-parse', 'HEAD') != git('rev-parse', 'origin/main') and (own or git('rev-list', '--count', 'origin/main..HEAD') != '0'):
        git('commit', '-q', '--amend', *flags)
    elif git('diff', '--cached', '--name-only'):
        git('commit', '-q', *flags)
    else:
        print('nothing to land')
        return
    r = git('push', 'origin', 'HEAD:main', ok=True)
    if r.returncode:
        stop('push refused; if main moved, run this again:\n' + r.stderr.strip()[-800:])
    print(f'LANDED {git("rev-parse", "--short", "HEAD")}: {len(main_was):,} -> {len(now):,} (+{new}), '
          f'{main_total["matchedCodePercent"]:.2f}% -> {m["matchedCodePercent"]:.2f}% of code, nothing lost, 0 warnings')


if __name__ == '__main__':
    main()
