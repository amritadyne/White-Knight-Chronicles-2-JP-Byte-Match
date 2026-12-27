import bat,os,itertools
S=os.environ['S']
CS2='switch (k) { case 0: m_16 = 6; break; case 1: m_16 = 1; break; case 2: m_16 = 2; break; case 3: m_16 = 3; break; case 4: m_16 = 4; break; case 5: m_16 = 5; break; case 6: m_16 = 6; break; case 7: m_16 = 7; break; default: m_16 = 6; break; }'
FN='static inline u32 mk(u32 k) { %s }\n'%CS2.replace('m_16 =','return').replace(' break;','')
SRC=[]
for ps in ('u32 x, u32 y','u32 y, u32 x'):
 for bo in itertools.permutations(('vt = VT01367238;','m_12 = x;','m_8 = y;')):
  for bb in ('','u32 z_[0];'):
   for ci in ('Bb(x, y)','Bb(y, x)'):
    aa='x, y' if ps=='u32 x, u32 y' else 'y, x'
    if ci!='Bb(%s)'%aa: continue
    for vt in ('void**','const void*'):
     for ma in ('','a'):
      SRC.append('#include "wkc2.h"\n'+FN+'extern "C" void fn_00b2dde8(void*); extern void* VT01367238[]; extern void* VT013672b0[]; extern void* VT01367268[];\nstruct Ra { %s vt; u32 m_4; inline Ra() { fn_00b2dde8(this); } };\nstruct Ba : Ra { u32 m_8, m_12; inline Ba(%s) { %s } };\nstruct Bb : Ba { inline Bb(%s) : Ba(%s) { vt = VT013672b0; } };\nstruct Bc : Bb { u32 m_16; Bc(u32 k, u32 x, u32 y); };\nBc::Bc(u32 k, u32 x, u32 y) : %s { vt = VT01367268; %s }\n// as ._ZN2BcC1Ejjj %%s\n'%(vt,ps,' '.join(bo),ps,aa,ci,'m_16 = mk(k);' if ma else CS2))
# real virtual classes
for ps in ('u32 x, u32 y','u32 y, u32 x'):
  aa='x, y' if ps=='u32 x, u32 y' else 'y, x'
  for bo in ('m_12 = x; m_8 = y;','m_8 = y; m_12 = x;'):
   SRC.append('#include "wkc2.h"\n'+FN+'struct Rz { u32 a[2]; Rz() __asm__("._Z10f_00b2dde8Pv"); };\nstruct Ba { virtual void v1(); u32 m_4, m_8, m_12; inline Ba(%s); };\nextern "C" void fn_00b2dde8(void*);\ninline Ba::Ba(%s) { fn_00b2dde8(this); %s }\nstruct Bb : Ba { virtual void v1(); inline Bb(%s) : Ba(%s) { } };\nstruct Bc : Bb { u32 m_16; virtual void v1(); Bc(u32 k, u32 x, u32 y); };\nBc::Bc(u32 k, u32 x, u32 y) : Bb(%s) { m_16 = mk(k); }\n// as ._ZN2BcC1Ejjj %%s\n'%(ps,ps,bo,ps,aa,aa))
for ad in ('00b4aecc','00b4b034'):
 V=[s%ad for s in SRC]; r,D=bat.score(ad,V,fl=['-O2']); k=r.index(min(r)); print(ad,r); bat.show(ad,D[k],600) if r[k] and k in D else 0
 open(S+('/gm/u2_%s.cpp' if not r[k] else '/keep/hj_%s.cpp')%ad,'w').write(V[k])
