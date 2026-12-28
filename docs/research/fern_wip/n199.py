import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00d820e0'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
o='for (int i = 0; i < t->p.n; i++) { t->p[i].o = o; o += t->p[i].n; }'; assert o in x
for q in ('for (int i = 0; i < t->p.n; i++) { P_X& e = t->p[i]; e.o = o; o += t->p[i].n; }','for (int i = 0; i < t->p.n; i++) { t->p.d[i].o = o; o += t->p.d[i].n; }','for (int i = 0; i < t->p.n; i++) { t->gp()[i].o = o; o += t->gp()[i].n; }','for (int i = 0; i < t->p.n; i++) { t->p[i].o = o; o = o + t->p[i].n; }','for (int i = 0; i < t->p.n; ++i) { t->p.d[i].o = o; o += t->gc(i); }','o = t->tot();'):
 for r in (0,1):
  for f in ('u32 f = m != 5;','const u32 f = (m != 5) ? 1 : 0;'):
   y=x.replace(o,q.replace('X',a)).replace('u32 f = m != 5;',f).replace('Hk_%s<u16> k; u8 m; };'%a,'Hk_%s<u16> k; u8 m; Hk_%s<P_%s>& gp() { return p; } int gc(int i) { return p[i].n; } int tot() { int o = 0; for (int i = 0; i < p.n; i++) { p[i].o = o; o += p[i].n; } return o; } };'%(a,a,a))
   if r: y=y.replace('T_%s* t, void* s, int m) {'%a,'T_%s* t0, void* s, int m) { T_%s* const t = t0;'%(a,a)) 
   J.append((y,(q,r,f)))
sy='_Z10f_%sP10T_%sPvi'%(a,a)
R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J); print([(r[0],J[r[2]][1]) for r in R][:5])
