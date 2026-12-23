"""Unmatched functions (above 0xbd0000) that call any of the given
addresses: python3 tools/research/callers.py dd358c f0225c ..."""
import sys, struct, bisect
sys.path.insert(0, 'tools'); sys.path.insert(0, 'tools/research')
from common import Original
sys.argv=sys.argv
from shape_scan import fs
o = Original()
m = set(int(x, 16) for x in open('/tmp/claude-0/s/551377546439/scratchpad/m_now.txt').read().split())
targets = set(int(x, 16) for x in sys.argv[1:])
units = [l.split() for l in open('config/units.txt') if l.strip() and not l.startswith('#')]
units = sorted([(int(u[1], 16), u[0]) for u in units if len(u) >= 3]); st = [u[0] for u in units]
U = lambda a: units[bisect.bisect_right(st, a) - 1][1]
for a in sorted(fs):
    if a in m: continue
    s = fs[a]; b = o.read(a, s); calls = []
    for i in range(0, s, 4):
        w = struct.unpack('>I', b[i:i + 4])[0]
        if w >> 26 == 18 and w & 1:
            off = w & 0x3fffffc
            if off & 0x2000000: off -= 0x4000000
            calls.append(a + i + off)
    hit = [hex(c) for c in calls if c in targets]
    if hit: print('%08x %5d %-40s %s' % (a, s, U(a), ' '.join(hex(c)[2:] for c in calls[:8])))
