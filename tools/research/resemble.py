"""Unmatched functions that resemble a matched function anywhere in the binary:
port its source (offsets, constants, callees). Compares opcodes only, so also
finds the ones clone.py's exact shapes and copies.py's neighbours miss.
Needs a current build/check.log.
  python tools/research/resemble.py [LOW HIGH] [MIN]   hex range, least similarity (default 0.9)
Prints: size, address, matched address, its size, share of equal opcodes, where
the matched source is."""
import re
import subprocess
import struct
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher

sys.path.insert(0, 'tools')
from common import Original, load_functions

LOW, HIGH = [int(x, 16) for x in sys.argv[1:3]] if len(sys.argv) > 2 else (0x10240, 0xa1ff20)
MIN = float(sys.argv[3]) if len(sys.argv) > 3 else 0.9
F = load_functions()
ORIG = Original()
MATCHED = {int(l[:8], 16) for l in open('build/check.log') if ' MATCH' in l}


def toks(a):
    b = ORIG.read(a, F[a])
    out = []
    for x in struct.unpack('>%dI' % (len(b) // 4), b):
        op = x >> 26
        if op in (4, 19, 31, 59, 63): out.append((op, x & 0x7ff))
        elif op == 18: out.append((op, x & 1))
        elif op == 16: out.append((op, (x >> 21) & 31))
        elif op in (32, 14) and (x >> 16) & 31 == 2: out.append((op, 'toc'))
        else: out.append((op,))
    return out


T = {a: toks(a) for a in F if 60 <= F[a] <= 1400}
N = 5
grams = {a: {tuple(t[i:i + N]) for i in range(len(t) - N + 1)} for a, t in T.items()}
idx = defaultdict(list)
for a in T:
    if a in MATCHED:
        for g in grams[a]: idx[g].append(a)
hits = []
for a in sorted(T):
    if a in MATCHED or not LOW <= a < HIGH: continue
    c = Counter()
    for g in grams[a]:
        l = idx.get(g, ())
        if len(l) < 600:
            for b in l: c[b] += 1
    best = (0, 0)
    for b, n in c.most_common(25):
        if abs(F[b] - F[a]) > 0.2 * F[a]: continue
        r = SequenceMatcher(None, T[a], T[b], False).ratio()
        if r > best[0]: best = (r, b)
    if best[0] >= MIN: hits.append((-best[0], a, best[1]))
src = {}
names = subprocess.run(['grep', '-rnoE', r'[0-9a-f]{8}', 'src', '--include=*.cpp', '-h', '-H'],
                       capture_output=True, text=True).stdout
for l in names.splitlines():
    p, _, h = l.split(':')
    if 'stub' not in l: src.setdefault(h, p)
for r, a, b in sorted(hits, key=lambda h: h):
    print('%5d %08x %08x %5d %.3f %s' % (F[a], a, b, F[b], -r, src.get('%08x' % b, '')))
