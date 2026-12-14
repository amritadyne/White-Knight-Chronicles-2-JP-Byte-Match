"""Families of unmatched functions with the same code: template instances and
copied shapes, ranked by the code bytes they hold. Call and branch targets are
always masked; with --loose the 16-bit immediates of loads, stores, adds and
compares too (other offsets and constants: another instantiation).

    python tools/research/families.py build/check.log [N] [--loose]

Solve one member (tools/lift_try.py, then by hand) and the rest follow.
"""
import collections
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import Original, load_functions

IMMEDIATE_OPS = (7, 10, 11, 14, 15, 24, 25, 28, 32, 34, 36, 38, 40, 42, 44, 48, 50, 52, 54, 58, 62)
TOC_OPS = (14, 32, 34, 36, 40, 48, 50, 58, 62)


def key(words, loose):
    out = []
    for x in words:
        op = x >> 26
        if op in (16, 18):
            out.append(x & 0xFC000003 if op == 18 else x)    # calls and jumps: target masked
        elif loose and op in IMMEDIATE_OPS or op in TOC_OPS and (x >> 16) & 31 == 2:
            out.append(x & 0xFFFF0000)
        else:
            out.append(x)
    return tuple(out)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        sys.exit(__doc__)
    loose = '--loose' in sys.argv
    log = Path(args[0]).read_text(encoding='utf-8', errors='replace')
    matched = {int(m.group(1), 16) for m in re.finditer(r'^([0-9a-f]{8}) +[\d.]+% MATCH', log, re.M)}
    orig, functions = Original(), load_functions()
    groups = collections.defaultdict(list)
    for a, size in functions.items():
        if a not in matched:
            groups[key(struct.unpack(f'>{size // 4}I', orig.read(a, size)), loose)].append(a)
    fams = sorted(((len(v) * functions[v[0]], v) for v in groups.values() if len(v) > 1), reverse=True)
    print(f'{len(fams)} families, {sum(b for b, _ in fams)} bytes')
    print('  bytes count x  size  first    last')
    for b, v in fams[:int(args[1]) if len(args) > 1 else 40]:
        print(f'{b:7d} {len(v):4d} x {functions[v[0]]:5d}  {min(v):08x} {max(v):08x}')


if __name__ == '__main__':
    main()
