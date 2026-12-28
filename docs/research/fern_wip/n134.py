import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00cda9b8'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
for q in ('u32','u64','s64','u16','s8','unsigned long','R'): J.append((x.replace('bool f_00cda9b8','typedef enum { R0, R1 } R; %s f_00cda9b8'%q),q))
sy='_Z10f_00cda9b8P1TPKv'
R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00ddbe74'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
i=x.index('void* f_'); H=x[:i]
for b in ('E* e = &t->m_32->m_16; return e->v6(t->m_36[i]);','O* o = t->m_32; E* e = &o->m_16; return e->v6(t->m_36[i]);','void* k = t->m_36[i]; E* e = &t->m_32->m_16; return e->v6(k);','const E* e = &t->m_32->m_16; void* k = t->m_36[i]; return ((E*)e)->v6(k);','O* o = t->m_32; void* k = t->m_36[i]; E* e = &o->m_16; return e->v6(k);'):
  for h in (0,1,2):
    y=H+'void* f_%s(T* t, int i) { %s }\n'%(a,b)
    if h==1: y=y.replace('struct O { u32 z[4]; E m_16; }','struct O0 { u32 z[4]; }; struct O : O0, E { }').replace('&t->m_32->m_16','t->m_32').replace('&o->m_16','o')
    if h==2: y=y.replace('struct O { u32 z[4]; E m_16; }','struct O { u32 z[4]; E m_16[1]; }').replace('&t->m_32->m_16','t->m_32->m_16').replace('&o->m_16','o->m_16')
    J.append((y,(b,h)))
sy='_Z10f_%sP1Ti'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
# a41f6c
a='00a41f6c'; J=[]
D='#include "wkc2.h"\nstruct En { u32 a, b, c, d; }; struct Gs { u32 z[2]; u8 m_8; En* m_12; u32 m_16, m_20, m_24; }; extern Gs g_015346b8_;\n#define G g_015346b8_\n'
for rt in ('u32','int'):
 for g in ('if (p) { *p = 0; if (G.m_8 == 1 && likely(G.m_12 != 0) && likely(G.m_16 != 0)) { if (G.m_20 > a && G.m_24 > b) { En* e = &G.m_12[a * G.m_24 + b]; *p = e; if (e->a != 0 || e->c != 0) return 0 & 7; } return 2 & 7; } return 5 & 7; } return 2 & 7;',
  'if (!p) return 2; *p = 0; if (G.m_8 != 1 || !G.m_12 || !G.m_16) return 5; if (G.m_20 <= a || G.m_24 <= b) return 2; En* e = &G.m_12[b + a * G.m_24]; *p = e; if (e->a == 0 && e->c == 0) return 2; return 0;'):
   J.append((D+'extern "C" %s fn_%s(u32 a, u32 b, En** p) { %s }\n'%(rt,a,g),(rt,g[:20])))
sy='fn_'+a
R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
