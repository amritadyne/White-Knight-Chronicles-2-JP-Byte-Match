"""Bring the USA project's matched source over to the JP executable.

The USA and JP builds come from one codebase and one compiler, so much of
the code is the same apart from addresses. This compiles every source file
of the USA repository, compares each compiled function with every JP
function of the same size (masking only the fields a linker fills in, as
tools/check.py does) and keeps those that equal exactly one JP function.

    python tools/port_usa.py [USA repo]     # default: build/usa-repo
    python tools/port_usa.py --write        # also write src/usa/ and config/symbols_usa.txt

Clone the USA repository first:
    git clone --depth 1 https://github.com/WK2D/White-Knight-Chronicles-2-Byte-Match.git build/usa-repo   (done automatically if missing)

In the copied files every fn_<USA address> becomes u_<USA address>, so no
name claims a JP address by itself; config/symbols_usa.txt maps the
compiled symbols of the matching functions to their JP addresses. The rest
of each file stays (it compiles, and tools/check.py ignores unmapped
functions under src/usa/). Files with no match are not copied. JP functions
already matched by other sources are left alone. tools/check.py verifies
every ported function again like any other.

A USA function equal to several JP functions (identical small functions:
empty destructors and the like) goes to the free candidate nearest where its
USA neighbours landed: the unique matches give a USA -> JP address offset,
and the nearest one by USA address predicts where it should be. Any of the
candidates has the same bytes, so this only decides naming and units.
"""
import bisect
import fnmatch
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import compare, reloc_masks
from common import BUILD, CFLAGS, COMPILER, ROOT, Object, Original, load_functions, load_symbols

WORK = BUILD / 'usa'                       # its own build folder: never shares objects with check.py
FN = re.compile(r'\bfn_([0-9a-f]{8})(?![0-9a-f])')
USA_NAME = re.compile(r'u_([0-9a-f]{8})(?![0-9a-f])')


def usa_symbols(repo):
    """{compiled symbol: USA address} from the USA config (names without fn_)."""
    out = {}
    for name in ('symbols.txt', 'symbols_gen.txt', 'symbols_cls.txt'):
        path = repo / 'config' / name
        if path.exists():
            for line in path.read_text().splitlines():
                line = line.split('#', 1)[0].strip()
                if line:
                    a, sym = line.split()
                    out[sym] = int(a, 16)
    return out


def usa_flags(repo):
    out = []
    path = repo / 'config' / 'flags.txt'
    if path.exists():
        for line in path.read_text().splitlines():
            words = line.split('#', 1)[0].split()
            if words:
                out.append((words[0], words[1:]))
    return out


def compile_sources(sources, flags):
    """Compile {relative path under WORK/src: flags}; {path: object or None}."""
    jobs, results = [], {}
    tools = '/c' if os.name == 'nt' else str(COMPILER)
    for rel in sources:
        obj = WORK / 'obj' / (rel + '.o')
        obj.parent.mkdir(parents=True, exist_ok=True)
        obj.unlink(missing_ok=True)
        src = (WORK / 'src' / rel).relative_to(ROOT).as_posix()
        driver = 'gcc' if rel.endswith('.c') else 'g++'
        jobs.append(f'{tools}/bin/ppu-lv2-{driver} {src} {obj.relative_to(ROOT).as_posix()} {",".join(flags[rel])}\n')
        results[rel] = obj
    (WORK / 'jobs.txt').write_text(''.join(jobs), newline='\n')
    one = (f'"$0" -B{tools}/libexec/gcc/ppu-lv2/4.1.1/ -B{tools}/bin/ppu-lv2- $(echo "$3" | tr , " ") -Iinclude '
           '-c "$1" -o "$2" 2> "$2.log" || echo FAILED "$1"')
    script = ['#!/bin/sh', f"xargs -P \"$(nproc)\" -n 4 sh -c '{one}' < build/usa/jobs.txt"]
    (WORK / 'compile.sh').write_text('\n'.join(script) + '\n', newline='\n')
    if os.name == 'nt':
        cmd = ['docker', 'run', '--rm', '-v', f'{COMPILER}:/c:ro', '-v', f'{ROOT}:/w', '-w', '/w',
               os.environ.get('WKC2_CC_IMAGE', 'ubuntu:14.04'), 'sh', 'build/usa/compile.sh']
    else:
        cmd = ['sh', 'build/usa/compile.sh']
    subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, env=dict(os.environ, MSYS_NO_PATHCONV='1'))
    return {rel: (obj if obj.exists() else None) for rel, obj in results.items()}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    repo = Path(args[0]) if args else BUILD / 'usa-repo'
    if not args and not repo.exists():                 # a fresh clone: fetch the USA source once
        subprocess.run(['git', 'clone', '--depth', '1',
                        'https://github.com/WK2D/White-Knight-Chronicles-2-Byte-Match.git', str(repo)], check=True)
    if not (repo / 'src').is_dir():
        raise SystemExit(f'{repo} is not a checkout of the USA repository (see the top of this file)')
    write = '--write' in sys.argv

    # Copy every USA source with its fn_ names renamed.
    if (WORK / 'src').exists():
        shutil.rmtree(WORK / 'src')
    overrides = usa_flags(repo)
    sources, flags = [], {}
    for path in sorted(p for ext in ('*.c', '*.cpp') for p in (repo / 'src').rglob(ext)):
        rel = path.relative_to(repo / 'src').as_posix()
        out = WORK / 'src' / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(FN.sub(r'u_\1', path.read_text(encoding='utf-8')), encoding='utf-8', newline='\n')
        sources.append(rel)
        flags[rel] = next((f for pattern, f in overrides if fnmatch.fnmatch('src/' + rel, pattern)), CFLAGS)
    print(f'{len(sources):,} USA sources; compiling')
    objects = compile_sources(sources, flags)
    failed = [rel for rel, obj in objects.items() if obj is None]
    print(f'  {len(sources) - len(failed):,} compiled, {len(failed)} failed')

    # JP functions by size, without those other sources already match.
    orig = Original()
    functions = load_functions()
    # Matches from other sources only: this tool's own earlier output
    # (src/usa/, config/symbols_usa.txt, compiled names with u_) is rewritten.
    own = ROOT / 'config' / 'symbols_usa.txt'
    ours = {l.split()[1] for l in own.read_text().splitlines() if l and not l.startswith('#')} if own.exists() else set()
    taken = {a for name, a in load_symbols().items() if name not in ours}
    log = BUILD / 'check.log'
    if log.exists():
        taken |= {int(l[:8], 16) for l in log.read_text().splitlines()
                  if ' MATCH ' in l and l.split()[-1] not in ours}
    by_size = defaultdict(list)
    for a, s in functions.items():
        if a not in taken:
            by_size[s].append(a)
    jp_bytes = {}

    named = usa_symbols(repo)
    found = {}            # JP address -> (source, symbol)
    unique, several = [], []   # (USA address, JP address(es), source, symbol)
    compared = 0
    for rel, obj_path in objects.items():
        if obj_path is None:
            continue
        obj = Object(obj_path)
        for name, section, start, size in obj.functions():
            if name.startswith('.stub_') or size not in by_size:
                continue
            compared += 1
            ours = obj.section_bytes(section)[start:start + size]
            masks = reloc_masks(obj, section, start, size)
            hits = []
            for a in by_size[size]:
                theirs = jp_bytes.get(a)
                if theirs is None:
                    theirs = jp_bytes[a] = orig.read(a, size)
                if ours[:4] != theirs[:4] and 0 not in masks:
                    continue
                if compare(ours, theirs, masks)[1]:
                    hits.append(a)
            if not hits:
                continue
            m = USA_NAME.search(name)
            usa = int(m.group(1), 16) if m else named.get(name)
            if len(hits) == 1:
                unique.append((usa, hits[0], rel, name))
            elif usa is not None:
                several.append((usa, hits, rel, name))
    for usa, a, rel, name in unique:
        found.setdefault(a, (rel, name))
    anchors = sorted((u, a) for u, a, _, _ in unique if u is not None)
    keys = [u for u, _ in anchors]
    placed = 0
    for usa, hits, rel, name in sorted(several):
        i = bisect.bisect(keys, usa)
        near = [anchors[j] for j in (i - 1, i) if 0 <= j < len(anchors)]
        if not near:
            continue
        u0, a0 = min(near, key=lambda x: abs(x[0] - usa))
        free = [a for a in hits if a not in found]
        if free:
            found[min(free, key=lambda a: abs(a - (a0 + usa - u0)))] = (rel, name)
            placed += 1
    by_file = defaultdict(list)
    for a, (rel, name) in found.items():
        by_file[rel].append((a, name))
    print(f'{compared:,} USA functions compared: {len(unique):,} equal exactly one JP function, '
          f'{len(several):,} equal several ({placed:,} placed by position)')
    print(f'{len(found):,} JP functions ported from {len(by_file):,} files')

    if write:
        dest = ROOT / 'src' / 'usa'
        if dest.exists():
            shutil.rmtree(dest)
        lines = ['# address  compiled function symbol',
                 '# Written by tools/port_usa.py: USA project functions that compile to the JP bytes.']
        for rel, entries in sorted(by_file.items()):
            out = dest / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(WORK / 'src' / rel, out)
            lines += [f'{a:08x} {name}' for a, name in sorted(entries)]
        (ROOT / 'config' / 'symbols_usa.txt').write_text('\n'.join(lines) + '\n', newline='\n')
        extra = [(p, f) for p, f in overrides if p.startswith('src/')]
        if extra:
            print('USA per-file flags (add those that apply to config/flags.txt as src/usa/...):')
            for p, f in extra:
                print(f'  {p} {" ".join(f)}')
        print(f'wrote src/usa/ ({len(by_file):,} files) and config/symbols_usa.txt')


if __name__ == '__main__':
    main()
