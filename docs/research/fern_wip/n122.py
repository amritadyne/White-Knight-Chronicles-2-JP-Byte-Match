import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
# 1
a='00ae93b0'; J=[]
for d in ('struct M { ~M() __asm__("fn_00ae9770"); int z; };','struct M { ~M(); int z; };\n'):
  for th in ('','throw()'):
    for h in ('R','H'):
      J.append(('#include "wkc2.h"\nstruct M { ~M(); int z; }; extern "C" void fn_00ae80e8(void*)%s;\nstruct R_%s { virtual ~R_%s() {} static void operator delete(void* p) __asm__("fn_00bc8190"); }; struct H_%s : R_%s { };\nstruct T_%s : %s_%s { u32 z[3]; M m; virtual ~T_%s(); };\nT_%s::~T_%s() { fn_00ae80e8(this); }\n'%(' '+th if th else '',a,a,a,a,a,h,a,a,a,a),(th,h)))
sy='_ZN10T_%sD0Ev'%a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
# 2
a='00c467c4'; s=open('src/game/hkt_ehs1.cpp').read(); s=s[:s.index('struct stub_R')]; J=[]
for r in ('struct R_%s { virtual void k(); virtual ~R_%s() {} };'%(a,a),'struct R_%s { virtual void k(); virtual ~R_%s() {} }; struct H_%s : R_%s {};'%(a,a,a,a),'struct R_%s { virtual ~R_%s() {} virtual void k(); };'%(a,a)):
  b='H' if 'H_' in r else 'R'
  J.append((s+r+'\nstruct C_%s : %s_%s { Hd m; virtual void k(); virtual ~C_%s(); };\nC_%s::~C_%s() {}\n'%(a,b,a,a,a,a),r))
sy='_ZN10C_%sD0Ev'%a
for f in (['-O2'],['-O3']):
  R=run(a,sy,J,f); 
  if R[0][0]==0: keep(a,sy,'u2' if f==['-O2'] else 'o3',R,J); break
# 3
a='00cdadfc'; s=rd('hk3_00f2b1e4').replace('00f2b1e4',a); i=s.index('struct DF_%s {'%a); J=[]
s2=s[:i]+'extern "C" void fn_00c90708(void*, void*);\nstruct Tm_X; extern __thread Tm_X* tls_00bdd1b0_0_;\n'
for lp in ('for (int i = 0; i < a.m_size; i++) { if (a[i] == p) { rm(a, i); TM->freeStack(p); return; } }','for (int i = 0; i < a.m_size; i++) { if (a[i] == p) { rm(a, i); TM->freeStack(p); break; } }','int k = ix(a, p); if (k >= 0) { rm(a, k); TM->freeStack(p); }'):
  for rr in ('hkArray_%s<void*>& a = m_52;'%a,):
    J.append((s[:i]+'struct DF_%s { u32 z[13]; hkArray_%s<void*> m_52; void r(void* p); };\nvoid DF_%s::r(void* p) { %s %s }\n'%(a,a,a,rr,lp),lp))
sy='_ZN11DF_%s1rEPv'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
# 4 fdd984
a='00fdd984'; s=rd('hk3_00fe1008').replace('00fe1008',a); i=s.index('struct Wc_%s {'%a); 
W='struct Wc_X { virtual float ad(const Bh_X* h, int i); u32 z1; Fi_X* m_8; Co_X* m_12; void* m_16; const Cd_X* m_20; int m_24; u32 z; In_X m_32; }; float Wc_X::ad(const Bh_X* h, int i) { const Cd_X* c = ow(h); const Sh_X* s = c->m_0; if (s && (void*)m_12 != (void*)m_20) { if (m_8->en(*m_20, *c)) { Fp fn = m_32.m_0->ge(m_24, s->m_12).f3; fn(*m_20, *c, m_32, *m_12, m_16); } } return m_12->m_4; }\n'
s=s.replace('virtual void a(); virtual void b(); virtual hkBool_%s en'%a,'virtual hkBool_%s en'%a)
J=[(s[:i]+W.replace('X',a),0),(s[:i]+W.replace('(void*)m_12 != (void*)m_20','c != m_20').replace('X',a),1)]
sy='_ZN11Wc_%s2adEPK11Bh_%si'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
# 5 5dabc
a='00a5dabc'; J=[]
E=['fn_00a4163c(h, o + 0)','fn_00a4163c(h, o + 4)','fn_00a4163c(h, o + 8)','fn_00a4163c(h, o + 12)']
