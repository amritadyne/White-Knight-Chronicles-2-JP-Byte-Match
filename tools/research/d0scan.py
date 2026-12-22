"""Unmatched Havok-style D0 (deleting) destructors: the function ends by
calling fn_00c8f930(tls, this, m_memSizeAndFlags (lhz 4), 40). Prints
address, size, unit and the earlier calls (* = matched)."""
import sys, struct, bisect
sys.path.insert(0, 'tools'); sys.path.insert(0, 'tools/research')
from common import Original
from shape_scan import fs
o = Original(); m = set(int(x, 16) for x in open('build/m_base.txt').read().split())
units = [l.split() for l in open('config/units.txt') if l.strip() and not l.startswith('#')]
units = sorted([(int(u[1], 16), u[0]) for u in units if len(u) >= 3]); st = [u[0] for u in units]
U = lambda a: units[bisect.bisect_right(st, a) - 1][1]
lim = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
for a in sorted(fs):
    if a < 0xbd0000 or a in m or fs[a] > lim: continue
    b = o.read(a, fs[a]); ws = [struct.unpack('>I', b[i:i + 4])[0] for i in range(0, fs[a], 4)]
    if 0x38c00028 not in ws or not any((w >> 26) == 40 and (w & 0xffff) == 4 and ((w >> 21) & 31) == 5 for w in ws):
        continue
    calls = []
    for i, w in enumerate(ws):
        if w >> 26 == 18 and w & 1:
            off = w & 0x3fffffc
            if off & 0x2000000: off -= 0x4000000
            calls.append(a + 4 * i + off)
    if calls and calls[-1] == 0xc8f930:
        print('%08x %4d %-40s %s' % (a, fs[a], U(a), ' '.join('%x%s' % (c, '*' if c in m else '') for c in calls[:-1])))
