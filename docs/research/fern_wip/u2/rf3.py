from rf1 import *
import sys
h='#include "wkc2.h"\n'
V=[]
for sw in ('switch (b->m_48) { case 1: if (b->m_32 && !b->m_36) fn_00bcdc40(b->m_32); fn_00b31fa8(b); break; case 2: if (b->m_32) { fn_0105ad68(b->m_32); if (!b->m_36) fn_00bcdc40(b->m_32); } fn_00b31fa8(b); break; case 0: TW break; default: if (b->m_56) fn_00b78b70(g_01551ac4, b->m_56); fn_00b31fa8(b); break; }',
 'switch (b->m_48) { case 0: TW break; case 1: if (b->m_32 && !b->m_36) fn_00bcdc40(b->m_32); fn_00b31fa8(b); break; case 2: if (b->m_32) { fn_0105ad68(b->m_32); if (!b->m_36) fn_00bcdc40(b->m_32); } fn_00b31fa8(b); break; default: if (b->m_56) fn_00b78b70(g_01551ac4, b->m_56); fn_00b31fa8(b); break; }',
 'if (b->m_48 == 2) { if (b->m_32) { fn_0105ad68(b->m_32); if (!b->m_36) fn_00bcdc40(b->m_32); } } else if (b->m_48 > 2) { if (b->m_56) fn_00b78b70(g_01551ac4, b->m_56); } else if (b->m_48 == 1) { if (b->m_32 && !b->m_36) fn_00bcdc40(b->m_32); } else { TW goto e; } fn_00b31fa8(b); e:'):
 for en in ('b->m_48 = 0; b->m_36 = 0; b->m_32 = 0; b->m_44 = 0;','b->m_36 = 0; b->m_48 = 0; b->m_32 = 0; b->m_44 = 0;','b->m_32 = 0; b->m_44 = 0; b->m_48 = 0; b->m_36 = 0;','b->m_44 = 0; b->m_32 = 0; b->m_36 = 0; b->m_48 = 0;'):
  for bt in ('u8','bool'):
   for p44 in ('u32','void*'):
    V.append(h+('extern "C" { void fn_00b78b70(void*, void*); void fn_00b31fa8(void*); int fn_0105ad68(void*); void fn_00bcdc40(void*); extern void* g_01551ac4; }\nstruct Sb { u32 z[8]; void* m_32; BT m_36; void* m_40; PT m_44; u32 m_48, m_52; void* m_56; };\nvoid f(Sb* b) { '+sw+' '+en+' }\n// as ._Z1fP2Sb 00b2ea18\n').replace('BT',bt).replace('PT',p44).replace('TW',TW))
try2('00b2ea18',V)
V=[]
for bd in ('if (i > 31) TW Sb* b = GA; if (fn_00b31d50(b)) TW o->a = b->m_40; o->b = b->m_32; o->c = b->m_44; o->d = b->m_44; o->e = b->m_48; if (b->m_48 == 2) o->d = b->m_44 | 0x80000000; b->m_52 = 1;',
 'if (i > 31) TW Sb* b = GA; if (fn_00b31d50(b)) TW b->m_52 = 1; o->a = b->m_40; o->b = b->m_32; o->c = b->m_44; o->d = b->m_44; o->e = b->m_48; if (b->m_48 == 2) o->d = b->m_44 | 0x80000000;',
 'if (i > 31) TW Sb* b = GA; if (fn_00b31d50(b)) TW b->m_52 = 1; o->a = b->m_40; o->b = b->m_32; o->d = o->c = b->m_44; o->e = b->m_48; if (o->e == 2) o->d = o->d | 0x80000000;',
 'if (i > 31) TW Sb* b = GA; if (fn_00b31d50(b)) TW b->m_52 = 1; o->a = b->m_40; o->b = b->m_32; o->d = b->m_44; o->c = b->m_44; u32 t = b->m_48; o->e = t; if (t == 2) o->d |= 0x80000000;'):
 for ga,ex in (('&g_01550498_.b[i]','extern Gm g_01550498_;'),('gb(g_01550498_, i)','extern Gm g_01550498_; static inline Sb* gb(Gm& g, u32 i) { return &g.b[i]; }'),('gc(i)','extern Gm g_01550498_; static inline Sb* gc(u32 i) { return g_01550498_.b + i; }'),('&((Sb*)(g_01550498_ + 4))[i]','extern char g_01550498_[];'),('(Sb*)((char*)&g_01550498_.b[0] + i * 60)','extern Gm g_01550498_;'),('(Sb*)(i * 60 + (u32)&g_01550498_.b[0])','extern Gm g_01550498_;'),('&bs()[i]','extern Gm g_01550498_; static inline Sb* bs() { return g_01550498_.b; }')):
  for tt in ('u32','int'):
   V.append(h+('extern "C" int fn_00b31d50(void*);\nstruct Sb { u32 z[8]; u32 m_32; u8 m_36; u32 m_40, m_44; TT m_48; bool m_52; u32 m_56; }; struct Gm { u32 rw; Sb b[31]; u64 m[3]; }; struct Ou { u32 a, b, d_[0]; u32 c, d; TT e; };\n').replace('TT',tt)+ex+'\nvoid f(u32 i, Ou* o) { '+bd.replace('GA',ga).replace('TW',TW)+' }\n// as ._Z1fjP2Ou 00b2e754\n')
try2('00b2e754',V)
