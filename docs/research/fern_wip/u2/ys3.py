import os,sys,re
sys.path.insert(0,os.environ['S']); import bat
h='''#include "wkc2.h"
struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;
extern "C" { void fn_00adfefc(void*); void fn_00adf080(void*); void fn_00ae04ec(void*); void fn_00ab6ca0(void*, u32, u32); void fn_00ac93f0(void*); }
struct Rw { char z[24]; ~Rw() { fn_00ae04ec(this); } }; struct Lk { char z[40]; ~Lk() { fn_00adfefc(this); } }; struct Cn { char z[24]; ~Cn() { fn_00adf080(this); } };
struct Pl { Al* a; u32 m_4; u32* m_8; u32 m_12[4]; u32* m_28; u32 m_32, m_36; ~Pl() { m_36 = 0; if (m_28 != m_8) a->v4(m_28, m_4, 0, 0); } };
struct Bs { BSV char z[148]; BSD };
struct Da : Bs { Rw m_152; Lk m_176; char y[112]; Lk m_328; Cn m_368; char v[100]; Pl m_492; u32 pad; Lk m_536; V7 virtual ~Da(); static void operator delete(void* p) { fn_00ab6ca0(p, 0x10000100, 3); } };
extern "C" { static void __attribute__((noinline)) stub_00ac0860(Da*) { __asm__ volatile ("" : : : "memory"); } static void __attribute__((noinline)) stub_00ac076c(Da*) { __asm__ volatile ("" : : : "memory"); } }
Da::~Da() { stub_00ac0860(this); stub_00ac076c(this); CALL }
// as ._ZN2DaD2Ev 00ac15ec
// as ._ZN2DaD0Ev 00ac1718
// as ._ZN2DaD1Ev 00ac185c
'''
V=[]
v7=''.join('virtual void a%d(); '%i for i in range(9))
for bsv,bsd,vv,call in ((v7,'virtual ~Bs() { fn_00ac93f0(this); }','','a7();'),('virtual void a0();','~Bs() { fn_00ac93f0(this); }',v7[len('virtual void a0(); '):],'a7();'),(v7,'virtual ~Bs() { fn_00ac93f0(this); }','','((Da* volatile&)*this).a7();')):
  V.append(h.replace('BSV',bsv).replace('BSD',bsd).replace('V7',vv).replace('CALL',call))
  V.append(V[-1].replace('a7();','{ Da* q = this; q->a7(); }'))
V=V[:4]
for a in ('00ac15ec','00ac1718','00ac185c'):
  try:
    r,D=bat.score(a,V,fl=['-O2','-fno-exceptions']); print(a,r); k=r.index(min(r)); bat.show(a,D[k],700)
  except Exception as e: print(a,repr(e)[:200])
open(os.environ['S']+'/u2/ys3.cpp','w').write(V[0])
