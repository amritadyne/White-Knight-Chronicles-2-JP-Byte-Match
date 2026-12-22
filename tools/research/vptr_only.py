"""List unmatched functions above 0xbd0000 that only load TOC words (and
addi offsets of them) and store them: call-free D2 destructors and
finish-style constructors. Usage: vptr_only.py [matchset file]"""
import sys, struct, bisect
sys.path.insert(0, 'tools')
from common import Original, load_functions
o = Original(); fs = load_functions()
m = set(open(sys.argv[1] if len(sys.argv) > 1 else 'build/m_base.txt').read().split())
units = [l.split() for l in open('config/units.txt') if l.strip() and not l.startswith('#')]
units = sorted([(int(u[1], 16), u[0]) for u in units if len(u) >= 3]); st = [u[0] for u in units]
U = lambda a: units[bisect.bisect_right(st, a) - 1][1]
for a, s in sorted(fs.items()):
    if a < 0xbd0000 or '%08x' % a in m or s > 128: continue
    w = struct.unpack('>%dI' % (s // 4), o.read(a, s))
    ok = True; nst = 0
    for x in w[:-1]:
        op = x >> 26
        if op == 32 and (x >> 16) & 31 == 2: continue          # lwz rX,toc
        if op == 14: continue                                  # addi
        if op == 36: nst += 1; continue                        # stw
        if op == 30 and (x >> 2) & 7 == 0: continue            # clrldi
        if op == 31 and (x >> 1) & 0x3ff == 444: continue      # mr
        if op in (62, 58): continue                            # std/ld (saves)
        ok = False; break
    if ok and nst >= 2 and w[-1] == 0x4e800020:
        print('%08x %3d stores=%d %s' % (a, s, nst, U(a)))
