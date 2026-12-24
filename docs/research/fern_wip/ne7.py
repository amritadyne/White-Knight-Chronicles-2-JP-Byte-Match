import sys,os,itertools
import ne6; from ne6 import *
F.clear()
from mam import main
P=[]
for fo in ((0,1,2,3,4,5),(3,0,1,2,4,5),(0,3,1,2,5,4),(4,5,2,3,1,0),(1,2,5,3,0,4),(0,3,4,1,2,5)):
 fw=' | '.join(f1[k] for k in fo)
 for lo in itertools.permutations(('u32 fm = FW;','u32 re = WH;','u32 dp = DP;','u32 of = t->off; u32 rm = t->remap;')):
  if lo.index('u32 fm = FW;')>1: continue
  for wh in ('(t->w << 16) | t->h',):
   for dp in ('(t->d << 20) | t->pitch','t->pitch | (t->d << 20)'):
    P.append(SA+CT+TX+'static inline void stx(Ct* c, u8 i, const Tx* t) { if (c->cur + 9 > c->end) { if (c->cb(c, 9) != 0) return; } %s u32* p = c->cur; p[0] = (2 << 18) | (0x1a00 + i * 32); p[1] = of; p[2] = fm; p += 3; p[0] = (1 << 18) | (0x1a18 + i * 32); p[1] = re; p += 2; p[0] = (1 << 18) | (0x1840 + i * 4); p[1] = dp; p += 2; p[0] = (1 << 18) | (0x1a10 + i * 32); p[1] = rm; p += 2; c->cur = p; }\nvoid f() { Tx* t = g.a->t; if (t) stx(g.b->c, g.i, t); }'%(' '.join(lo).replace('FW',fw).replace('WH',wh).replace('DP',dp)))
C('00b82aa4','v',*P)
if __name__=='__main__': main()
