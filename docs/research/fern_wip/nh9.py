import sys,os,itertools,re
import nh8; from nh8 import *
z=body(F['00b835f8'][3][1])
F.clear()
from mam import main
P=[]
pre=z[:z.index('void f(V* v) {')]
a,b,c,d=['vp(%s, v->x, v->y, v->w, v->h, v->mn, v->mx, v->sc, v->of);','sci(%s, v->sx, v->sy, v->sw, v->sh);','w1(%s, 0x41d90, v->w56);','w1(%s, 0x41d8c, v->w60);']
for ga in ('g->a->c','p->a->c','cx()','cy(g)','cy(p)','q->a->c'):
 for sig in ('V* v','V& v_'):
  for m in (0,1,2):
   for vf in (0,1,2):
    for tt in (0,1):
     t0=''
     if ga=='q->a->c' : t0='G* const q = g; '
     if ga[0]=='p' or ga=='cy(p)': t0='G* p = g; '
     if vf==1 : t0+='const V* w = v; '
     if vf==2: t0='const V& w_ = *v; const V* w = &w_; '+t0
     s=[x%ga for x in (a,b,c,d)]
     if vf: s=[x.replace('v->','w->') for x in s]
     z0=['v->d72 = 0;','v->d76 = 0;','v->d64 = 0;','v->d68 = 0;']
     co=['v->d72','v->d76','v->d64','v->d68']
     if m==1: co=[k+' != 0' for k in co]
     bd=' '.join('if (%s) { %s %s }'%((k,o,i) if m<2 else (k,i,o)) for k,i,o in zip(co,s,z0)) if m==2 else ' '.join('if (%s) { %s %s }'%(k,i,o) for k,i,o in zip(co,s,z0))
     p2=pre+'static inline Ct* cx() { return g->a->c; }\nstatic inline Ct* cy(G* p) { return p->a->c; }\n'
     if tt: p2=p2.replace('u32 d64, d68, d72, d76;','int d64, d68, d72, d76;')
     P.append((sig,p2+'void f(%s) { %s%s%s }'%(sig,'V* v = &v_; ' if '&' in sig else '',t0,bd)))
C('00b835f8','P1V',*[p for s,p in P if '*' in s]);C('00b835f8','R1V',*[p for s,p in P if '&' in s])
if __name__=='__main__': main()
