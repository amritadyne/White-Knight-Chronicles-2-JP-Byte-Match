import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00c49e20'; x=open(S+'/x9_%s.cpp'%a).read().replace('In m_8;','u32 p4; In m_8;'); J=[(x,0)]
sy='_ZN10T_%sD0Ev'%a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J); R2=run('00c49ef4','_ZN10T_%sD1Ev'%a,J,['-O2'])
if R2[0][0]==0 and R[0][0]==0: open(S+'/gm/u2_%s.cpp'%a,'a').write('// as ._ZN10T_%sD1Ev 00c49ef4\n'%a)
a='00cc2e68'; J=[]
H='#include "wkc2.h"\nstruct Fe { Fe* n; }; struct Fl { Fe* h; int c; void put(void* q) { Fe* p = (Fe*)q; c++; p->n = h; h = p; } }; struct Tk { u32 a[9]; int m_36; Fl m_40[17]; void fu(int r, void* p, int cl) __asm__("fn_00c8e590"); void fs(void* p) __asm__("fn_00c90708"); void fe(int r, void* p, int cl) { if (m_40[r].c >= m_36) fu(r, p, cl); else m_40[r].put(p); } }; extern __thread Tk* tls_00bdd1b0_0; extern __thread void* tls_a; \nstruct S { void* m_0; u32 z[15]; u8 m_64; };\n#define TM tls_00bdd1b0_0\n'
for c in ('if (s->m_0) { if (s->m_64) TM->fs(s->m_0); else TM->fu(9, s->m_0, 28); }','if (s->m_0) { if (s->m_64 == 0) TM->fu(9, s->m_0, 28); else TM->fs(s->m_0); }'):
  for d in ('if (tls_a) TM->fe(5, tls_a, 28); tls_a = 0;','void* q = tls_a; if (q) { TM->fe(5, q, 28); } tls_a = 0;'):
    J.append((H+'void f_%s(S* s) { %s %s }\n'%(a,c,d),(c,d)))
sy='_Z10f_%sP1S'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
