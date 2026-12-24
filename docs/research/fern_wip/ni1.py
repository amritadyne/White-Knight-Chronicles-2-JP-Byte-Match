import sys,os,itertools,re
import ng5; from ng5 import *
F.clear()
from mam import main
P=[]
terms={'n':'(s & T) | ((0) << 4) | ((t & T) << 8) | ((u & T) << 12) | ((r & T) << 16) | ((g & T) << 20) | ((0) << 24) | ((z & T) << 28)'}
T0=['(s @)','((t @) << 8)','((u @) << 12)','((r @) << 16)','((g @) << 20)','((z @) << 28)']
exprs=[]
for p in ((0,1,2,3,4,5),(5,4,3,2,1,0),(0,1,3,2,5,4),(0,3,1,2,4,5),(5,2,3,1,0,4),(0,1,4,2,3,5),(3,2,5,0,1,4),(2,3,5,0,1,4)): exprs.append(' | '.join(T0[i] for i in p))
exprs+=['(%s | %s | %s) | (%s | %s | %s)'%tuple(T0[i] for i in p) for p in ((2,3,5,0,1,4),(0,1,4,2,3,5),(0,1,4,5,2,3),(5,2,3,0,1,4))]
for ty,mk in (('u8',''),('u32','& 0xff'),('u8','& 0xff')):
 for e in exprs:
  for ns in ('const u8 i','u32 i','u8 i'):
   for fl in ('T* t = G_.t; TA(G_.p->c, G_.i, t->a, t->b, t->c, t->d, t->e, t->f);','const T& t = *G_.t; TA(G_.p->c, G_.i, t.a, t.b, t.c, t.d, t.e, t.f);','TA(G_.p->c, G_.i, G_.t->a, G_.t->b, G_.t->c, G_.t->d, G_.t->e, G_.t->f);','go(G_.p->c, G_.i, G_.t);','go2(G_.p->c, G_.i, *G_.t);','Ct* c = G_.p->c; u32 i = G_.i; T* t = G_.t; TA(c, i, t->a, t->b, t->c, t->d, t->e, t->f);'):
    for q in ('u32* q = c->cur; q[0] = 0x40000 | (0x1a08 + i * 32); q[1] = %s; c->cur += 2;','u32* q = c->cur; q[1] = %s; q[0] = 0x40000 | (0x1a08 + i * 32); c->cur = q + 2;'):
     P.append(SA+CT+'struct T { u32 z[5]; u32 a, b, c, d, e, f; }; struct P3 { u32 z[5]; Ct* c; }; struct Gs { u32 z[2]; u32 i; T* t; P3* p; }; extern Gs G_ __asm__("lbl_G");\nstatic inline void TA(Ct* c, %s, %s) { if (c->cur + 2 > c->end) { if (c->cb(c, 2) != 0) return; } %s }\nstatic inline void go(Ct* c, u32 i, T* t) { TA(c, i, t->a, t->b, t->c, t->d, t->e, t->f); }\nstatic inline void go2(Ct* c, u32 i, const T& t) { TA(c, i, t.a, t.b, t.c, t.d, t.e, t.f); }\nvoid f() { %s }'%(ns,', '.join('%s %s'%(ty,x) for x in 'strUZG').replace('U','u').replace('Z','z').replace('G','g'),q%e.replace('@',mk),fl))
C('00b826fc','v',*P)
if __name__=='__main__': main()
