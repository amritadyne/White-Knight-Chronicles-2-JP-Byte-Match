from rf1 import *
import tryd,re,itertools
s=open(S+'/keep/qz_00b2fad0.cpp').read(); V=[];N=[]
ST=['g.beg = off; g.cur = off; g.end = e; ','g.beg = off; g.end = e; g.cur = off; ','g.end = e; g.beg = off; g.cur = off; ','s1(off, e); ']
UP=['m_12 = g.beg;','m_12 = gb();','u32 v = g.beg; m_12 = v;']
CC=['up();','sm(gb());']
AS=['Sb* q = o.p; p = q; if (q) q->ad();','set(o.p);','Sb* q = o.p; p = q; if (q) { q->ad(); }','p = o.p; if (p) p->ad();']
Z=['u32 z = s.sz();','Sb* sp = s.p; u32 z = sp->m_12;','u32 z = s.p->m_12;']
TY=[('void ass(volatile Rf& o)','(void*)this != (void*)&o'),('void ass(volatile Rf& o)','this != &o'),('void ass(volatile Rf& o)','(u32)this != (u32)&o')]
for st in ST:
 for up in UP:
  for cc in CC:
   if cc!='up();' and up!=UP[0]: continue
   for as_ in AS:
    for z in Z:
     for ty in TY[:2]:
      x=s.replace(ST[0],st).replace('up() const { m_12 = g.beg; }','up() const { %s }'%up).replace(' up(); }',' %s }'%cc).replace(AS[0],as_).replace('u32 z = s.sz();',z).replace(TY[0][1],ty[1]); V.append(x); N.append((st,up,cc,as_,z,ty[1]))
r=tryd.score('00b2fad0',V,['-O3']); print(sorted(x[0] for x in r)[:20]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:1000]); open(S+'/u2/fad0.cpp','w').write(V[i])
