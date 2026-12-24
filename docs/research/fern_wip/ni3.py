import sys,os,itertools,re
import ng5; from ng5 import *
F.clear()
from mam import main
P=[]
from ni2 import TX,CK
F.clear()
WR='u32* q = c->cur; q[0] = (2 << 18) | (0x1a00 + i * 32); q[1] = t->off; q[2] = @f; c->cur += 3; q = c->cur; q[0] = (1 << 18) | (0x1a18 + i * 32); q[1] = t->h | (t->w << 16); c->cur += 2; q = c->cur; q[0] = (1 << 18) | (0x1840 + i * 4); q[1] = t->pitch | (t->d << 20); c->cur += 2; q = c->cur; q[0] = (1 << 18) | (0x1a10 + i * 32); q[1] = t->remap; c->cur += 2;'
T=['(t->loc + 1)','8','(t->fmt << 8)','(t->cube << 2)','(t->dim << 4)','(t->mip << 16)']
E=[]
for p in itertools.permutations(range(6)):
  if p.index(0)<p.index(1): E.append(' | '.join(T[i] for i in p))
for a in itertools.permutations((0,1,2)):
  for b in itertools.permutations((3,4,5)):
    A=' | '.join(T[i] for i in a);B=' | '.join(T[i] for i in b)
    E+=['(%s) | (%s)'%(A,B),'(%s) | (%s)'%(B,A)]
for pre in (0,1,2):
 for e in E:
  w=WR.replace('@f','(%s)'%e if not pre else 'fm')
  if pre==1: w='const u32 fm = %s; '%e+CK+' '+w
  elif pre==2: w=CK+' const u32 of = t->off; const u32 fm = %s; '%e+w.replace('q[1] = t->off','q[1] = of')
  else: w=CK+' '+w
  P.append(SA+CT+TX+'struct T { u32 z[19]; Tx* t; }; struct P3 { u32 z[5]; Ct* c; }; struct Gs { u32 z[2]; u32 i; T* t; P3* p; }; extern Gs G_ __asm__("lbl_G");\nstatic inline void ST(Ct* c, const u8 i, const Tx* t) { %s }\nvoid f() { const Tx* t = G_.t->t; if (t) ST(G_.p->c, G_.i, t); }'%w)
C('00b82aa4','v',*P)
if __name__=='__main__': main()
