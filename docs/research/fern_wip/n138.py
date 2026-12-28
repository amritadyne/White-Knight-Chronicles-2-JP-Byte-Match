import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00df2bd8'; J=[]
for q in ('(int)&b->m_16','(int)b + 16'):
 for l in ('const Ar& v = a->m_96; for (int i = 0; i < v.n; i++) { const Ce& c = v.d[i]; if (c.k == q) return c.a->m_8; } return 0;','const Ar& v = a->m_96; for (int i = 0; i < v.n; i++) { if (v.d[i].k == q) return v.d[i].a->m_8; } return 0;'):
  for o in ('u32 q = Q;','int q = Q;'):
   J.append(('#include "wkc2.h"\nstruct Ag { u32 z[2]; void* m_8; }; struct Ce { Ag* a; int k; }; struct Ar { Ce* d; int n; int c; }; struct Ob { u32 z[24]; Ar m_96; }; struct Oc { u32 z[4]; int m_16; };\nvoid* f_%s(Ob* a, Oc* b) { %s %s }\n'%(a,o.replace('Q',q),l),(q,l,o)))
sy='_Z10f_%sP2ObP2Oc'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00b26b44'; J=[]
D='#include "wkc2.h"\nextern "C" void fn_00b2ac1c(void*, u32); struct E { u8 a, m_1; u16 m_2; u32 z[5]; u32 m_24; u32 y[3]; }; struct W { u32 z[2]; u32 m_8[192]; E m_776[128]; E* at(u32 i) { return i < 128 ? &m_776[i] : 0; } E* at2(u32 i) { if (i > 127) return 0; return m_776 + i; } E* fi(u32 h) { E* e = at(h >> 16); if (e->m_2 != (h & 0xffff)) __asm__ volatile("tw 31,1,1"); return e; } }; struct T { W* m_0; };\n'
for g in ('E* e = w->at(h >> 16);','E* e = w->at2(h >> 16);','u32 i = h >> 16; E* e = 0; if (i <= 127) e = &w->m_776[i];'):
  for r in ('if (e->m_1) return; fn_00b2ac1c(w->m_8, e->m_24); e->m_1 = 1;','if (e->m_1 == 0) { fn_00b2ac1c(w->m_8, e->m_24); e->m_1 = 1; }'):
    for k in ('W* w = t->m_0; u32 k = h & 0xffff;','W* w = t->m_0; int k = (u16)h;'):
      J.append((D.replace('struct E { u8 a, m_1; u16 m_2; u32 z[5]; u32 m_24; u32 y[3]; }','struct E { u8 a, m_1; u16 m_2; u32 z[5]; u32 m_24; u32 y[3]; }')+'void f_%s(T* t, u32 h) { %s %s if (e->m_2 != k) __asm__ volatile("tw 31,1,1"); %s }\n'%(a,k,g,r),(g,r,k)))
sy='_Z10f_%sP1Tj'%a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
a='00bb0aa8'; J=[]
for p in ('void','int'):
 for th in ('',' throw()'):
  J.append(('#include "wkc2.h"\nextern "C" { int fn_00bb3234(void (*)())%s; void* fn_00b900b0(u32)%s; void fn_00bb0c8c(); }\nstruct N { N* n; void* f; }; extern N* g_01552cc0_;\nextern "C" void fn_%s(void* f) { if (g_01552cc0_ == 0) fn_00bb3234(&fn_00bb0c8c); N* n = (N*)fn_00b900b0(8); if (n) { n->n = g_01552cc0_; n->f = f; g_01552cc0_ = n; } }\n'%(th,th,a),(p,th)))
sy='fn_'+a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
a='00b938e8'; J=[]
for t in ('const char* s, const char* r',):
 for b in ('const char* p = s; for (; *p; ++p) for (const char* q = r; *q; ++q) if (*q == *p) return p - s; return p - s;','const char* p; const char* q; for (p = s; *p; ++p) for (q = r; *q; ++q) if (*p == *q) return p - s; return p - s;','const char* p = s; while (*p) { const char* q = r; while (*q) { if (*q == *p) return p - s; q++; } p++; } return p - s;','const char* p; const char* q; char c, d; for (p = s; (c = *p) != 0; ++p) for (q = r; (d = *q) != 0; ++q) if (d == c) return p - s; return p - s;'):
  for rt in ('u32','int'):
   for f in ('','(char*)'):
    J.append(('#include "wkc2.h"\nextern "C" %s fn_%s(%s) { %s }\n'%(rt,a,t,b),(b,rt)))
sy='fn_'+a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
