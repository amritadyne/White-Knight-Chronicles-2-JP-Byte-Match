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
commit: fix the cause and run it again. If main moves meanwhile, it merges and
rebuilds by itself, up to four times. Only matched totals that did not drop
are pushed; a tool change with no new match keeps the plain subject.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATHS = ['.gitattributes', 'src', 'config', 'include', 'tools', 'docs', 'progress', '.github', 'AGENTS.md', 'CONTRIBUTING.md',
         'HANDOFF.md', 'README.md']
# Rebuilt below, or (src/perm) the same functions matched twice: either side of a
# merge conflict will do, and a match that goes missing stops the landing.
REBUILT = re.compile(r'progress/|src/(lift|perm|usa)/|config/symbols_usa\.txt$')
TOTALS = (('HANDOFF.md', r'\*\*[\d,]+ of ([\d,]+) functions match\*\* \([\d.]+% of the code, [\d,]+ units'),
          ('README.md', r'\*\*[\d,]+ match\*\* \([\d.]+% of the code; [\d,]+ units'))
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
    for (name, pattern), new in zip(TOTALS, (rf'**{n} of \1 functions match** ({pct}% of the code, {units} units',
                                             f'**{n} match** ({pct}% of the code; {units} units')):
        path = ROOT / name
        text, count = re.subn(pattern, new, path.read_text(encoding='utf-8'))
        if count != 1:
            stop(f'{name}: the line with the total has changed shape; update tools/land.py')
        path.write_text(text, encoding='utf-8', newline='\n')


def adopt_totals():
    """Takes main's totals line before a merge: both sides change it, and it is written again anyway."""
    for name, pattern in TOTALS:
        path = ROOT / name
        theirs = re.search(pattern, git('show', f'origin/main:{name}'))
        if theirs:
            text = re.sub(pattern, lambda _: theirs[0], path.read_text(encoding='utf-8'))
            path.write_text(text, encoding='utf-8', newline='\n')
    git('add', '--', *(name for name, _ in TOTALS))
    if git('diff', '--cached', '--name-only'):
        git('commit', '-q', '-m', 'Take the totals of main', '-m', TRAILER)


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
    for attempt in range(4):
        if land(what, body, before, own, built):
            return
        print('main moved meanwhile: merging it and building again', flush=True)
        own = built = False
    stop('main moved every time; run it again later')


def land(what, body, before, own, built):
    """Merge main, build, compare, push. False if main moved before the push."""
    git('fetch', '-q', 'origin')
    if git('merge-base', 'HEAD', 'origin/main') != git('rev-parse', 'origin/main'):
        adopt_totals()
        built = False
    if git('merge', '-q', '--no-edit', 'origin/main', ok=True).returncode:
        clash = git('diff', '--name-only', '--diff-filter=U').splitlines()
        hard = [f for f in clash if not REBUILT.match(f)]
        if hard or not clash:
            git('merge', '--abort', ok=True)
            stop('merge conflicts with main, resolve by hand: ' + ' '.join(hard[:10]))
        for f in clash:
            if f.startswith('src/perm/'):        # both sides matched functions into one file name: keep both files
                ours, theirs = git('show', f':2:{f}', ok=True), git('show', f':3:{f}', ok=True)
                if not ours.returncode and not theirs.returncode:
                    spare = next(x for i in range(2, 99) if not (x := (ROOT / f).with_name(f'{Path(f).stem}_{i}.cpp')).exists())
                    spare.write_text(ours.stdout, encoding='utf-8', newline='\n')
                    (ROOT / f).write_text(theirs.stdout, encoding='utf-8', newline='\n')
                    git('add', '--', f, spare.relative_to(ROOT).as_posix())
                    continue
            if git('checkout', '--ours', '--', f, ok=True).returncode:
                git('rm', '-q', '--cached', '--', f)
            else:
                git('add', '--', f)
        git('commit', '-q', '--no-edit')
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
        return True
    r = git('push', 'origin', 'HEAD:main', ok=True)
    if r.returncode:
        if 'fetch first' in r.stderr or 'non-fast-forward' in r.stderr or 'cannot lock ref' in r.stderr:
            return False
        stop('push refused:\n' + r.stderr.strip()[-800:])
    print(f'LANDED {git("rev-parse", "--short", "HEAD")}: {len(main_was):,} -> {len(now):,} (+{new}), '
          f'{main_total["matchedCodePercent"]:.2f}% -> {m["matchedCodePercent"]:.2f}% of code, nothing lost, 0 warnings')
    return True


if __name__ == '__main__':
    main()
