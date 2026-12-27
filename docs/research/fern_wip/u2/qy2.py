import bat,os,itertools
S=os.environ['S']
src=open(S+'/u2/qx6.py').read(); exec(src[:src.index('SRC=[]')])
SRC=[]
for vd in ('virtual void v0();','virtual ~%s();','virtual ~%s() {}'):
 for ps in ('u32 x, u32 y','u32 y, u32 x'):
  aa='x, y' if ps=='u32 x, u32 y' else 'y, x'
  for i1,b1 in (('m_8(y), m_12(x)',''),('m_12(x), m_8(y)',''),('m_12(x)','m_8 = y;'),('m_8(y)','m_12 = x;'),('','m_12 = x; m_8 = y;')):
   for sw in (CS2,'m_16 = mk(k);'):
    vv=lambda n: vd%n if '%s' in vd else vd
    s='#include "wkc2.h"\n'+FN+'struct Rb { u8 m_4; Rb() __asm__("fn_00b2dde8"); %s };\n'%('virtual void v0();' if '~' not in vd else 'virtual ~Rb() throw();')
    v1=vv('Ba').replace('() {}','() throw() {}').replace('();','() throw();') if '~' in vd else vd
    v2=v1.replace('Ba','Bb'); v3=v1.replace('Ba','Bc')
    s+='struct Ba : Rb { u32 m_8, m_12; %s inline Ba(%s)%s { %s } };\nstruct Bb : Ba { %s inline Bb(%s) : Ba(%s) {} };\nstruct Bc : Bb { u32 m_16; %s Bc(u32 k, u32 x, u32 y); };\nBc::Bc(u32 k, u32 x, u32 y) : Bb(%s) { %s }\n// as ._ZN2BcC1Ejjj %%s\n'%(v1,ps,(' : '+i1) if i1 else '',b1,v2,ps,aa,v3,aa,sw)
    SRC.append(s)
for ad in ('00b4aecc','00b4b034'):
 V=[s%ad for s in SRC]; r,D=bat.score(ad,V,fl=['-O2']); k=r.index(min(r)); print(ad,r); bat.show(ad,D[k],600) if r[k] and k in D else 0
 if r[k]<10: open(S+('/gm/u2_%s.cpp' if not r[k] else '/keep/hj_%s.cpp')%ad,'w').write(V[k])
