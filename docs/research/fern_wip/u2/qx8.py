import bat,os,itertools
S=os.environ['S']
src=open(S+'/u2/qx6.py').read(); exec(src[:src.index('SRC=[]')])
SRC=[]
for ps in ('u32 x, u32 y','u32 y, u32 x'):
 aa='x, y' if ps=='u32 x, u32 y' else 'y, x'
 for w in ('vt = VT013672b0; m_8 = y;','m_8 = y; vt = VT013672b0;','vt = VT013672b0; sy(y);','sy(y); vt = VT013672b0;','Ba* b = this; vt = VT013672b0; b->m_8 = y;'):
  for v3 in ('vt = VT01367268; m_16 = mk(k);',):
   for b0 in ('vt = VT01367238; m_12 = x;','m_12 = x; vt = VT01367238;'):
    for v in ('','v'):
     for own in (0,1):
      SRC.append('#include "wkc2.h"\n'+FN+'extern "C" void fn_00b2dde8(void*); extern void* VT01367238[]; extern void* VT013672b0[]; extern void* VT01367268[];\nstruct Ra { void** vt; u32 m_4; inline Ra() { fn_00b2dde8(this); } };\nstruct Ba : Ra { u32 m_8, m_12; inline Ba(u32 x) { %s } void sy(u32 y) { m_8 = y; } };\nstruct Bb : Ba { inline Bb(%s) : Ba(x) { %s } };\nstruct Bc : Bb { u32 m_16; Bc(u32 k, u32 x, u32 y); };\nBc::Bc(u32 k, u32 x, u32 y) : Bb(%s) { %s }\n// as ._ZN2BcC1Ejjj %%s\n'%(b0,ps,w,aa,v3))
      if v: SRC[-1]=SRC[-1].replace('struct Bb : Ba {','struct Bb : Ba { u32 z_[0];')
      if own: SRC[-1]=SRC[-1].replace('struct Ra {','struct Vb { u32 vt; };\nstruct Ra {').replace('vt = VT013672b0','((Vb*)this)->vt = (u32)VT013672b0')
# const/volatile extern tables with offsets in same object
for ad in ('00b4aecc','00b4b034'):
 V=[s%ad for s in SRC]; r,D=bat.score(ad,V,fl=['-O2']); k=r.index(min(r)); print(ad,r); bat.show(ad,D[k],600) if r[k] and k in D else 0
 if r[k]<10: open(S+('/gm/u2_%s.cpp' if not r[k] else '/keep/hj_%s.cpp')%ad,'w').write(V[k])
