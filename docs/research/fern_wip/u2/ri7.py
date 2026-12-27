from rf1 import *
A='00b2ebd4'; V=[]
h='''#include "wkc2.h"
extern "C" { int fn_0105ac48(void*, void*, u32*); void* fn_00bcdf30(u32, void*); void fn_00b321c8(void*, void*, void*, u32, u32); void fn_00b7e100(void*, void*, u32, void**); void fn_00b81318(void*, void**); void fn_00b81328(void*); u32 fn_00b8132c(void*); extern void* g_01551ac4; }
struct Sb { u32 z[8]; void* m_32; BT m_36; void* m_40; u32 m_44; u32 m_48, m_52; void* m_56; void st(void* p, u32 n, u32 k) { fn_00b321c8(this, p, m_40, n, k); } };
'''
MP='1048576'
C2='if (p) { b->m_36 = 1; b->m_32 = p; } else { b->m_36 = 0; p = fn_00bcdf30(1048576, n); b->m_32 = p; if (!p) TW } fn_0105ac48(p, n, &b->m_44); fn_00b321c8(b, b->m_32, n, b->m_44, 1);'
C1='if (p) { b->m_36 = 1; b->m_32 = p; } else { b->m_36 = 0; p = fn_00bcdf30(1048576, n); b->m_32 = p; if (!p) TW } fn_00b321c8(b, p, n, b->m_44, 2);'
C3='fn_00b7e100(g_01551ac4, n, 65536, &b->m_56); fn_00b81318(b->m_56, &b->m_32); fn_00b81328(b->m_56); b->m_44 = fn_00b8132c(b->m_56); fn_00b321c8(b, b->m_32, n, fn_00b8132c(b->m_56), 0);'
C3b='fn_00b7e100(g_01551ac4, n, 65536, &b->m_56); fn_00b81318(b->m_56, &b->m_32); fn_00b81328(b->m_56); b->m_44 = fn_00b8132c(b->m_56); void* q = b->m_32; fn_00b321c8(b, q, n, fn_00b8132c(b->m_56), 0);'
for c3 in (C3,C3b):
 for sw in ('switch (k) { case 1: C1 break; case 2: C2 break; case 3: C3 break; default: TW break; }','switch (k) { case 2: C2 break; case 3: C3 break; case 1: C1 break; default: TW }','if (k == 2) { C2 } else if (k == 3) { C3 } else if (k == 1) { C1 } else TW'):
  for bt in ('u8','bool'):
   for od in ('b->m_48 = k; b->m_40 = n; ','b->m_40 = n; b->m_48 = k; '):
    for n1 in (0,1):
     c1=C1 if not n1 else C1.replace('b->m_36 = 1; b->m_32 = p;','b->m_32 = p; b->m_36 = 1;'); c2=C2 if not n1 else C2.replace('b->m_36 = 1; b->m_32 = p;','b->m_32 = p; b->m_36 = 1;')
     V.append(h.replace('BT',bt)+('void f(Sb* b, void* n, u32 k, void* p) { '+od+sw+' }\n// as ._Z1fP2SbPvjS1_ 00b2ebd4\n').replace('C1',c1).replace('C2',c2).replace('C3',c3).replace('TW',TW))
try2(A,V,1800)
