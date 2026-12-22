"""Groups of unmatched functions from 0xbd0000 up with the same code shape,
largest saving first, and the nearest matched function by opcode sequence.
  python3 tools/research/hkgroups.py [loose] [minsize]
Prints: count, size, addresses, and M:<addr> when a matched function has the
same shape. `loose` compares opcodes only (registers masked too)."""
import sys, struct
sys.path.insert(0, 'tools'); sys.path.insert(0, 'tools/research')
from shape_scan import norm, fs, o, m
loose = 'loose' in sys.argv
mn = int(next((x for x in sys.argv[1:] if x.isdigit()), 20))
def key(a):
    n = norm(a)
    if not loose: return n
    r = []
    for x in n:
        op = x >> 26
        r.append((op, x & 0x7ff) if op in (31, 63, 59, 4, 19, 30) else (op, 0))
    return tuple(r)
G, M = {}, {}
for a, s in fs.items():
    if s < mn: continue
    if a in m:
        M.setdefault(key(a), a)
    elif a >= 0xbd0000:
        G.setdefault(key(a), []).append(a)
R = [(len(v) * (len(k)), k, v) for k, v in G.items() if len(v) > 1 or k in M]
for t, k, v in sorted(R, key=lambda r: -len(r[2])):
    print('%3d x %4d %s %s' % (len(v), 4 * len(k), 'M:%08x' % M[k] if k in M else '', ' '.join('%x' % a for a in sorted(v)[:20])))
