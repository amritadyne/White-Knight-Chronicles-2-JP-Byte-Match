import nn7; from nn7 import *
from par import par
z=body(F['00b755b4'][8][1]); i=z.index('q->tab[__cntlzw(e->h264) - 16] = 0;'); print(z[z.index('int f('):][:1200])
F.clear()
for lf in ('u16 v = __lwarx(p); u16 m = e->h264; ok = __stwcx(p, v & ~m);','u16 m = e->h264; u16 v = __lwarx(p); ok = __stwcx(p, v & ~m);','u32 v = (u16)__lwarx(p); u16 m = e->h264; ok = __stwcx(p, v & ~m);','u32 m = e->h264; u16 v = __lwarx(p); ok = __stwcx(p, v & ~m);','u16 v = __lwarx(p); ok = __stwcx(p, v & ~e->h264);','u16 v = __lwarx(p); ok = __stwcx(p, v & (u16)~e->h264);','u16 m = e->h264; u16 v = __lwarx(p); v &= ~m; ok = __stwcx(p, v);','u16 m = e->h264; u16 v = __lwarx(p); u32 w = v & ~m; ok = __stwcx(p, w);'):
  for pd in ('volatile u32* p = &q->w2632; ','u32* p = &q->w2632; ','volatile u16* p = (volatile u16*)&q->w2632; '):
   for hd in ('q->tab[__cntlzw(e->h264) - 16] = 0;','q->tab[__cntlzw((u16)e->h264) - 16] = 0;','{ u16 h = e->h264; q->tab[__cntlzw(h) - 16] = 0; }','q->tab[__cntlzw(e->h264) - 16] = (E*)r;'):
    C('00b755b4','P1QP1Ei',z[:i]+hd+' { %su32 ok; do { %s } while (!ok); } return 0; }'%(pd,lf))
if __name__=='__main__': par('00b755b4',F['00b755b4'])
