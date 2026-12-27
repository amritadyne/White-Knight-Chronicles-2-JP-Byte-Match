import bat,os,itertools
S=os.environ['S']
src=open(S+'/u2/qx6.py').read(); exec(src[:src.index('SRC=[]')])
SRC=[]
CS3='switch (k) { case 1: m_16 = 1; break; case 2: m_16 = 2; break; case 3: m_16 = 3; break; case 4: m_16 = 4; break; case 5: m_16 = 5; break; case 7: m_16 = 7; break; case 0: case 6: default: m_16 = 6; break; }'
for tk in ('u32','int','E'):
 for tm in ('u32','int','u8 z_[0]; u32'):
  for tx in ('u32','int','void*'):
   for ps in ('X x, X y','X y, X x'):
    aa='x, y' if ps=='X x, X y' else 'y, x'
    ps=ps.replace('X',tx)
    for i1 in ('m_8(y), m_12(x)','m_12(x), m_8(y)'):
     for sw in (CS2,'m_16 = mk(k);','u32 r = mk(k); m_16 = r;',CS3):
      for mg in (0,1):
       s='#include "wkc2.h"\nenum E { E0, E1, E7 = 7 };\n'+FN.replace('mk(u32','mk(%s'%tk)+'struct Rb { u8 m_4; Rb() __asm__("fn_00b2dde8"); virtual void v0(); };\n'
       if mg: s+='struct Ba : Rb { %s m_8, m_12; virtual void v0(); inline Ba(%s) : %s {} };\nstruct Bb : Ba { virtual void v0(); inline Bb(%s) : Ba(%s) {} };\n'%(tx,ps,i1,ps,aa)
       else: s+='struct Ba : Rb { %s m_8, m_12; virtual void v0(); inline Ba(%s) : %s {} };\nstruct Bb : Ba { virtual void v0(); inline Bb(const %s& x, const %s& y) : Ba(%s) {} };\n'%(tx,ps,i1,tx,tx,aa); 
       s+='struct Bc : Bb { %s m_16; virtual void v0(); Bc(%s k, %s x, %s y); };\nBc::Bc(%s k, %s x, %s y) : Bb(%s) { %s }\n// as ._ZN2BcC1Ejjj %%s\n'%(tm,tk,tx,tx,tk,tx,tx,aa if mg else 'x, y',sw)
       SRC.append(s)
for ad in ('00b4aecc',):
 V=[s%ad for s in SRC]; r,D=bat.score(ad,V,fl=['-O2']); k=r.index(min(r)); print(ad,sorted(r)[:9],r.count(999)); bat.show(ad,D[k],600) if r[k] and k in D else 0
 if r[k]<10: open(S+('/gm/u2_%s.cpp' if not r[k] else '/keep/hj_%s.cpp')%ad,'w').write(V[k])
