import mt3; from mt3 import BO as B0
from mt1 import CB
from mab import *
F.clear()
from mam import main
import itertools as it
BO=[]
N='((h->n << 4) & 0xff0)'
V1s=['s1 | (%s | h->t)'%N,'(%s | h->t) | s1'%N,'s1 | (h->t | %s)'%N,'(h->t | %s) | s1'%N]
V2s=['(o1 + h->o) | o2','o2 | (o1 + h->o)','(h->o + o1) | o2','o2 | (h->o + o1)']
pre=['u32 s1 = (s & 255) << 8;','u32 o1 = o & 0x7fffffff;','u32 o2 = o & 0x80000000;']
st='t->a[h->i + 128] = 1; t->a[h->i + 144] = 0;'
for a in V1s:
 for b in V2s:
  for p in (pre,[pre[0],pre[2],pre[1]],[pre[2],pre[0],pre[1]]):
   for pos in (0,1,2):
    P0=' '.join(p)
    if pos==0: pr=P0+' '+st
    elif pos==1: pr=st+' '+P0
    else: pr=p[0]+' '+st+' '+' '.join(p[1:])
    for od in ('u32 v1 = %s; u32 v2 = %s; u32 r1 = (h->i * 4 + 5952) | 0x40000; u32 r2 = (h->i * 4 + 5760) | 0x40000;','u32 v1 = %s; u32 r1 = (h->i * 4 + 5952) | 0x40000; u32 v2 = %s; u32 r2 = (h->i * 4 + 5760) | 0x40000;'):
     for w in ('u32* p = c->p; p[0] = r1; p[1] = v1; p += 2; p[0] = r2; p[1] = v2; c->p = p + 2;','u32* p = c->p; p[1] = v1; p[0] = r1; p += 2; p[1] = v2; p[0] = r2; p += 2; c->p = p;'):
      BO.append(CB%''+'void f(T* t, Cb* c, Hv* h, u32 s, u32 o) { %s %s %s }'%(pr,od%(a,b),w))
C('00b40f7c','P1TP2CbP2Hvjj',*BO)
if __name__=='__main__': main()
