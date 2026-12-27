from rd8 import *
A='00b34424'; V=[]
h='''#include "wkc2.h"
struct Cx { u32 m_0, m_4, m_8; }; extern "C" { void fn_00b33864(void*, u8); u32 fn_00b34268(void*, u32*, u32*); void fn_00bcdf50(Cx*, u32); u32 fn_00bcdf60(); void fn_01058cc8(void*, u32*); void fn_00ae3564(Cx*, u32); void fn_00ae33f8(Cx*); extern Cx* g_015502b0; }
struct Rn { u32 m_0; u32 m_4, m_8, m_12; void in(u32 v, u32 p, u32 n) { m_0 = v; m_4 = p; m_8 = n; m_12 = 0; } };
struct Lk { u32 z[6]; u32 m_24, m_28, m_32; void in() { m_24 = 0; m_28 = (u32)this; m_32 = 0; } };
struct Nd { u32 m_0, m_4, m_8, m_12, m_16, m_20; bool m_24; u32 m_28[6]; u32 m_52, m_56, m_60; u32 m_64, m_68; u8 m_72; u32 m_76; bool m_80; u32 y[3]; char m_96[4]; INI };
struct T { char z[1448]; u32 al[26]; Nd* m_1552; u32 m_1556; };
'''
INS=['Nd(u32 v, u32 p, u32 n, u8 k) : m_0(v), m_4(p), m_8(n), m_12(0), m_16(n), m_20(0), m_24(false), m_52(0), m_56((u32)m_28), m_60(0), m_72(k), m_76(0), m_80(false) { }',
'void ini(u32 v, u32 p, u32 n, u8 k) { m_0 = v; m_4 = p; m_8 = n; m_12 = 0; m_16 = n; m_20 = 0; m_24 = false; m_52 = 0; m_56 = (u32)m_28; m_60 = 0; m_72 = k; m_76 = 0; m_80 = false; }']
ST=['if (g_015502b0->m_4 - g_015502b0->m_8 < 128) fn_00bcdf50(g_015502b0, 32); ','Cx* c = g_015502b0; if (c->m_4 - c->m_8 < 128) fn_00bcdf50(c, 32); ']
for ii,i in enumerate(INS):
 for s in ST:
  for b in ('if (t->m_1556) { fn_00b33864(t->al, 0); t->m_1556 = 0; } u32 n, v; u32 a = fn_00b34268(t->al, &n, &v); n -= 96; ',):
   mk='Nd* d = new ((void*)a) Nd(v, a + 96, n, k); ' if ii==0 else 'Nd* d = (Nd*)a; d->ini(v, a + 96, n, k); '
   for e in ('u32 o; u32 l = fn_00bcdf60(); d->m_68 = l; fn_01058cc8((void*)l, &o); fn_00ae3564(g_015502b0, o); fn_01058cc8((void*)fn_00bcdf60(), &d->m_64); __asm__ volatile ("lwsync" : : : "memory"); fn_00ae33f8(g_015502b0); t->m_1552 = d; return d;','u32 o; d->m_68 = fn_00bcdf60(); fn_01058cc8((void*)d->m_68, &o); fn_00ae3564(g_015502b0, o); fn_01058cc8((void*)fn_00bcdf60(), &d->m_64); __asm__ volatile ("lwsync" : : : "memory"); fn_00ae33f8(g_015502b0); t->m_1552 = d; return d;'):
    V.append((h.replace('INI',i).replace('#include "wkc2.h"\n','#include "wkc2.h"\ninline void* operator new(unsigned long, void* p) { return p; }\n') if ii==0 else h.replace('INI',i))+'Nd* f(T* t, u8 k) { '+b+mk+s+e+' }\n// as ._Z1fP1Th 00b34424\n')
g3(A,V,1500)
print('----'); W=[]
for v in V:
  v=v.replace('u32 m_1556;','void* m_1556;')
  for rt in ('int','void*','u32'):
    w=v.replace('u32 fn_00b34268','%s fn_00b34268'%rt)
    if rt=='void*': w=w.replace('u32 a = fn_00b34268','char* a = (char*)fn_00b34268').replace('(v, a + 96','(v, (u32)(a + 96)').replace('((void*)a)','(a)')
    if rt=='int': w=w.replace('u32 a = ','int a = ')
    W.append(w); W.append(w.replace('Nd* m_1552','u32 m_1552').replace('t->m_1552 = d','t->m_1552 = (u32)a'))
g3(A,W,1500)
