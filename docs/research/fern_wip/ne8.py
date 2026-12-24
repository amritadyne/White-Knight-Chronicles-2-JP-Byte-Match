import sys,os,itertools
import ne6; from ne6 import *
KK=[body(s) for l,s in F['00b7b244']]
F.clear()
from mam import main
C('00b7b244','PvP2Ob',*KK)
P=[]
ORD=[(0,1,2,3,4,5),(3,0,1,2,4,5),(0,3,1,2,5,4),(4,5,2,3,1,0),(1,2,5,3,0,4),(0,3,4,1,2,5)]
for fo in ORD:
 fw=' | '.join(f1[k] for k in fo)
 for lo in (('u32 fm = FW;','u32 re = WH;','u32 dp = DP;','u32 of = t->off; u32 rm = t->remap;'),('u32 of = t->off;','u32 fm = FW;','u32 re = WH;','u32 dp = DP; u32 rm = t->remap;'),('u32 fm = FW;','u32 dp = DP;','u32 re = WH;','u32 of = t->off; u32 rm = t->remap;')):
   for pt in ('u32* p = c->cur; u32* q = p; q[0] = A; q[1] = of; q[2] = fm; q = p + 3; q[0] = B; q[1] = re; q = p + 5; q[0] = C; q[1] = dp; q = p + 7; q[0] = D; q[1] = rm; p += 9; c->cur = p;',
     'u32* p = c->cur; p[0] = A; p[1] = of; p[2] = fm; p[3] = B; p[4] = re; p[5] = C; p[6] = dp; p[7] = D; p[8] = rm; c->cur = p + 9;',
     'w3(c, A, of, fm); w2(c, B, re); w2(c, C, dp); w2(c, D, rm);',
     'u32* p = c->cur; { u32* q = p; q[0] = A; q[1] = of; q[2] = fm; } { u32* q = p + 3; q[0] = B; q[1] = re; } { u32* q = p + 5; q[0] = C; q[1] = dp; } { u32* q = p + 7; q[0] = D; q[1] = rm; } c->cur += 9;',
     'u32* p = c->cur; p = v3(p, A, of, fm); p = v2(p, B, re); p = v2(p, C, dp); p = v2(p, D, rm); c->cur = p;'):
    pt=pt.replace('A','(2 << 18) | (0x1a00 + i * 32)').replace('B','(1 << 18) | (0x1a18 + i * 32)').replace('C,','(1 << 18) | (0x1840 + i * 4),').replace('C;','(1 << 18) | (0x1840 + i * 4);').replace('D,','(1 << 18) | (0x1a10 + i * 32),').replace('D;','(1 << 18) | (0x1a10 + i * 32);')
    hp='static inline void w2(Ct* c, u32 a, u32 b) { u32* p = c->cur; p[0] = a; p[1] = b; c->cur = p + 2; }\nstatic inline void w3(Ct* c, u32 a, u32 b, u32 d) { u32* p = c->cur; p[0] = a; p[1] = b; p[2] = d; c->cur = p + 3; }\nstatic inline u32* v2(u32* p, u32 a, u32 b) { p[0] = a; p[1] = b; return p + 2; }\nstatic inline u32* v3(u32* p, u32 a, u32 b, u32 d) { p[0] = a; p[1] = b; p[2] = d; return p + 3; }\n'
    P.append(SA+CT+TX+hp+'static inline void stx(Ct* c, u8 i, const Tx* t) { if (c->cur + 9 > c->end) { if (c->cb(c, 9) != 0) return; } %s %s }\nvoid f() { Tx* t = g.a->t; if (t) stx(g.b->c, g.i, t); }'%(' '.join(lo).replace('FW',fw).replace('WH','(t->w << 16) | t->h').replace('DP','(t->d << 20) | t->pitch'),pt))
C('00b82aa4','v',*P)
if __name__=='__main__': main()
