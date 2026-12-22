"""Unmatched C2/C1 (or D2/D1) pairs above 0xbd0000: two unmatched functions
with the same normalized code within 0x2000 bytes, storing a TOC word to
0(rX) (a vptr). Prints size, calls and unit."""
import sys, struct, bisect
sys.path.insert(0, 'tools'); sys.path.insert(0, 'tools/research')
from common import Original
from shape_scan import norm, fs
o = Original()
m = set(int(x, 16) for x in open(sys.argv[1] if len(sys.argv) > 1 else 'build/m_base.txt').read().split())
units = [l.split() for l in open('config/units.txt') if l.strip() and not l.startswith('#')]
units = sorted([(int(u[1], 16), u[0]) for u in units if len(u) >= 3]); st = [u[0] for u in units]
U = lambda a: units[bisect.bisect_right(st, a) - 1][1]
groups = {}
for a, s in fs.items():
    if a < 0xbd0000 or a in m or s < 20 or s > 400: continue
    groups.setdefault(norm(a), []).append(a)
for k, v in sorted(groups.items(), key=lambda kv: min(kv[1])):
    if len(v) != 2 or abs(v[0] - v[1]) > 0x2000: continue
    a = min(v); s = fs[a]
    w = struct.unpack('>%dI' % (s // 4), o.read(a, s))
    if not any(x >> 26 == 36 and (x & 0xffff) == 0 for x in w): continue
    bl = sorted(set('%x' % (a + 4 * i + (((x & 0x3fffffc) ^ 0x2000000) - 0x2000000)) for i, x in enumerate(w) if x >> 26 == 18 and x & 1))
    print('%08x %08x %3d %-40s %s' % (a, max(v), s, U(a), ' '.join(bl)))
