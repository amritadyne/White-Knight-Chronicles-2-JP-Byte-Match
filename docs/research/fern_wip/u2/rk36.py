from rf1 import *
import tryd,re,itertools
s=open(S+'/u2/f5a8_d.cpp').read(); print(s[s.index('void Bs::st'):]); V=[]
Zs=['u32 z = s.sz(); if (z > off) { if (!n) n = z - off; u32 e = n + off;','if (s.sz() > off) { u32 z = s.sz(); if (!n) n = z - off; u32 e = n + off;','u32 z = s.sz(); if (z > off) { if (n == 0) n = z - off; u32 e = off + n;','u32 z = s.p->m_12; if (off < z) { if (!n) n = z - off; u32 e = n + off;','Sb* sp = s.p; u32 z = sp->m_12; if (off < z) { if (!n) n = z - off; u32 e = n + off;','u32 z = s.sz(); if (z <= off) return; { if (!n) n = z - off; u32 e = n + off;','u32 z = s.sz(); if (z > off) { u32 e; if (!n) n = z - off; e = n + off;','u32 z = s.sz(); if (z > off) { u32 k = n ? n : z - off; u32 e = k + off;']
UP=['up();','const Bs* k = this; k->up();','m_12 = g.beg;','m_12 = gb();']
AS=['r.ass(s);','Rf& d = r; d.ass(s);','volatile Rf& t = s; r.ass(t);','(&r)->ass(s);']
for z in Zs:
 for u in UP:
  for a in AS:
   x=s.replace(Zs[0],z).replace('r.ass(s);',a); i=x.index('void Bs::st'); x=x[:i]+x[i:].replace('up();',u); V.append(x)
r=tryd.score('00b2f5a8',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(i,r[i]); open(S+'/u2/f5a8_e.cpp','w').write(V[i])
