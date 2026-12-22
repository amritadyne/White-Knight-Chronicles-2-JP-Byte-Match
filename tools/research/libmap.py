"""Find an open-source library's functions in the original: compile its sources
and map each compiled function to an address.

    python3 tools/research/libmap.py -r LO-HI[,LO-HI] [-f FLAGS] [-s] SOURCE...

SOURCE: files the project's compiler can build (from the repository's root,
with -Iinclude). -f: compiler flags, comma separated (default -O2; add -I and
-D here). -s: print config/symbols.txt lines of the exact functions instead of
the report.

It starts from functions whose bytes occur once in the range, reads the
addresses of what they call from their `bl`s, aligns those that differ and
goes on from there. Copies of a constructor or destructor, and small functions
that occur more than once, are told apart by the order in the object file,
which the linker kept. The report lists the functions that have an address but
differ: a difference many share is usually one line of a header.

This is how Squirrel (src/game/squirrel) was matched; see
docs/handoff-history.md.
"""
import argparse
import collections
import difflib
import os
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import ROOT, Object, Original, load_functions

NOP, TOC_LOAD = 0x60000000, 0xe8410028


def build(path, flags, folder):
    tools = Path(os.environ.get('WKC2_GCC', ROOT / 'tools' / 'ppu-gcc')).resolve()
    out = Path(folder) / (path.name + '.o')
    r = subprocess.run([str(tools / 'bin' / 'ppu-lv2-g++' if path.suffix != '.c' else tools / 'bin' / 'ppu-lv2-gcc'),
                        f'-B{tools}/libexec/gcc/ppu-lv2/4.1.1/', f'-B{tools}/bin/ppu-lv2-', *flags, '-Iinclude',
                        '-c', str(path), '-o', str(out)], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        print(f'{path}: {r.stderr[:400]}', file=sys.stderr)
        return None
    return Object(out.read_bytes())


def shape(x):
    """An instruction without its registers and addresses."""
    op = x >> 26
    if op == 18:
        return op << 26
    if op in (32, 14, 48, 50) and x >> 16 & 31 == 2:
        return op << 26 | 2 << 16
    if op == 31:
        return op << 26 | x & 0x7ff
    if op == 16:
        return op << 26
    if x in (NOP, TOC_LOAD):
        return 1
    return op << 26 | x & 0xffff


def target(address, x):
    d = x & 0x3fffffc
    return address + d - ((d & 0x2000000) << 1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('-r', required=True)
    p.add_argument('-f', default='-O2')
    p.add_argument('-s', action='store_true')
    p.add_argument('sources', nargs='+')
    args = p.parse_args()
    ranges = [tuple(int(y, 16) for y in x.split('-')) for x in args.r.split(',')]
    sizes, orig = load_functions(), Original()
    addresses = sorted(a for a in sizes if any(lo <= a < hi for lo, hi in ranges) and sizes[a] % 4 == 0)
    theirs = {a: struct.unpack(f'>{sizes[a] // 4}I', orig.read(a, sizes[a])) for a in addresses}
    ours, order = {}, {}                  # name -> (file, words, {index: (type, symbol)})
    with tempfile.TemporaryDirectory() as folder:
        for s in args.sources:
            obj = build(Path(s), args.f.split(','), folder)
            if obj is None:
                continue
            rel = collections.defaultdict(dict)
            for section, l in obj.relocations.items():
                for offset, kind, symbol in l:
                    rel[section][offset & ~3] = (kind, symbol)
            order[s] = []
            for f, section, start, size in sorted(obj.functions(), key=lambda x: (x[1], x[2])):
                order[s].append(f)
                ours.setdefault(f, (s, struct.unpack(f'>{size // 4}I', obj.section_bytes(section)[start:start + size]),
                                    {(k - start) // 4: v for k, v in rel[section].items() if start <= k < start + size}))
    their_shape = {a: [shape(x) for x in w] for a, w in theirs.items()}
    our_shape = {f: [shape(x) for x in v[1]] for f, v in ours.items()}
    by_shape = collections.defaultdict(list)
    for a in addresses:
        by_shape[tuple(their_shape[a])].append(a)

    def exact(f, a):
        _, words, rel = ours[f]
        if len(words) != len(theirs[a]):
            return False
        for i, (x, y) in enumerate(zip(words, theirs[a])):
            if x == y or i and x == NOP and y == TOC_LOAD and words[i - 1] >> 26 in (18, 19):
                continue
            if i not in rel or (x ^ y) & ~(0x3fffffc if rel[i][0] == 10 else 0xffff):
                return False
        return True

    def candidates(f):
        return [a for a in by_shape.get(tuple(our_shape[f]), []) if exact(f, a)]

    found, votes, aligned = {}, collections.defaultdict(collections.Counter), {}
    for f in ours:
        c = candidates(f)
        if len(c) == 1 and len(ours[f][1]) > 9:
            found[f] = c[0]
    while True:
        before = len(found)
        for f, a in list(found.items()):
            if f in aligned or a not in theirs:
                continue
            m = difflib.SequenceMatcher(None, our_shape[f], their_shape[a], autojunk=False)
            aligned[f] = m.ratio()
            if aligned[f] < 0.5:
                continue
            for i, j, k in m.get_matching_blocks():
                for q in range(k if k > 2 else 0):
                    if ours[f][1][i + q] >> 26 == 18 and ours[f][2].get(i + q, (0,))[0] == 10:
                        votes[ours[f][2][i + q][1]][target(a + 4 * (j + q), theirs[a][j + q])] += max(1, int(10 * aligned[f]))
        for f, c in votes.items():
            if f in ours and f not in found:
                found[f] = c.most_common(1)[0][0]
        if len(found) == before:
            break
    # The copies of a constructor or destructor, in emission order (C2, C1; D2, D0, D1).
    groups = collections.defaultdict(list)
    for f in ours:
        m = re.search(r'[CD]([12])E\w+$', f)
        if m:
            groups[f[:m.start(1)] + f[m.end(1):]].append((m.group(1) == '1', f))
    for l in groups.values():
        l = [f for _, f in sorted(l)]
        c = sorted({a for f in l for a in candidates(f)})
        known = {found[f] for f in l if f in found} & set(c)
        if len(c) > 1 and known:
            c = sorted(sorted(c, key=lambda a: abs(a - min(known)))[:len(l)])
            found.update(zip(l, c))
    # Between two known neighbours of one file.
    for s, l in order.items():
        i = 0
        while i < len(l):
            if l[i] in found or ours[l[i]][0] != s:
                i += 1
                continue
            j = i
            while j < len(l) and l[j] not in found:
                j += 1
            here = lambda names: next((found[f] for f in names if ours[f][0] == s and f in found), None)
            lo, hi = here(reversed(l[:i])), here(l[j:])
            if hi and lo is None:
                lo = hi - 600
            if lo and hi and lo < hi:
                for f in l[i:j]:
                    c = [a for a in candidates(f) if lo < a < hi and a not in found.values()]
                    if c:
                        found[f] = lo = min(c)
            i = j
    found = {f: a for f, a in found.items() if a in theirs}
    good = {f for f, a in found.items() if exact(f, a)}
    if args.s:
        for f, a in sorted(found.items(), key=lambda x: x[1]):
            print(f'{a:08x} ' + (f'{ours[f][0]}:{f}' if '_GLOBAL_' in f else f))
        return
    print(f'{len(ours)} functions, {len(found)} with an address, {len({found[f] for f in good})} addresses exact, '
          f'{sum(sizes[a] for a in {found[f] for f in good}):,} bytes')
    for f, a in sorted(found.items(), key=lambda x: x[1]):
        if f not in good:
            r = difflib.SequenceMatcher(None, our_shape[f], their_shape[a], autojunk=False).ratio()
            print(f'{a:08x} {r:4.0%} {4 * len(ours[f][1])}/{sizes[a]} {f}')
    print('no address:', ' '.join(sorted(set(ours) - set(found))))


if __name__ == '__main__':
    main()
