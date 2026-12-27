from rf1 import *
V=[]
h='''#include "wkc2.h"
extern "C" { void fn_00b78b70(void*, void*); void fn_00b31fa8(void*); int fn_0105ad68(void*); void fn_00bcdc40(void*); extern void* g_01551ac4; }
struct Sb { u32 z[8]; void* m_32; BT m_36; void* m_40; u32 m_44; u32 m_48, m_52; void* m_56; void r1() { if (m_32 && !m_36) fn_00bcdc40(m_32); } void r2() { if (m_32) { fn_0105ad68(m_32); if (!m_36) fn_00bcdc40(m_32); } } void r3() { if (m_56) fn_00b78b70(g_01551ac4, m_56); } void en() { EN } void al() { if (m_48 == 2) r2(); else if (m_48 > 2) r3(); else if (m_48 == 1) r1(); else { TW en(); return; } fn_00b31fa8(this); en(); } };
'''
for sw in ('if (b->m_48 == 2) b->r2(); else if (b->m_48 > 2) b->r3(); else if (b->m_48 == 1) b->r1(); else { TW b->en(); return; } fn_00b31fa8(b); b->en();',
 'if (b->m_48 == 2) b->r2(); else if (b->m_48 > 2) b->r3(); else if (b->m_48 == 1) b->r1(); else { TW goto e; } fn_00b31fa8(b); e: b->en();',
 'Sb* c = b; if (c->m_48 == 2) c->r2(); else if (c->m_48 > 2) c->r3(); else if (c->m_48 == 1) c->r1(); else { TW c->en(); return; } fn_00b31fa8(b); c->en();',
 'switch (b->m_48) { case 0: TW b->en(); return; case 1: b->r1(); break; case 2: b->r2(); break; default: b->r3(); break; } fn_00b31fa8(b); b->en();',
 'switch (b->m_48) { case 0: TW break; case 1: b->r1(); FF break; case 2: b->r2(); FF break; default: b->r3(); FF break; } b->en();','b->al();'):
 for en in ('m_36 = 0; m_44 = 0; m_32 = 0; m_48 = 0;','m_48 = 0; m_32 = 0; m_36 = 0; m_44 = 0;','m_36 = 0; m_48 = 0; m_32 = 0; m_44 = 0;','m_48 = 0; m_36 = 0; m_32 = 0; m_44 = 0;','m_32 = 0; m_36 = 0; m_44 = 0; m_48 = 0;','m_32 = 0; m_44 = 0; m_48 = 0; m_36 = 0;','m_48 = 0; m_32 = 0; m_44 = 0; m_36 = 0;'):
  for bt in ('u8','bool'):
    V.append(h.replace('TW',TW).replace('EN',en).replace('{ m_48 =','{ m_48 =').replace('BT',bt)+('static inline bool sq(Sb* c) { switch (c->m_48) { case 0: TW return false; case 1: c->r1(); break; case 2: c->r2(); break; default: c->r3(); break; } return true; }\nstatic inline void sr(Sb* b) { switch (b->m_48) { case 1: b->r1(); FF break; case 2: b->r2(); FF break; case 0: TW break; default: b->r3(); FF break; } }\nvoid f(Sb* b) { '+sw+' }\n// as ._Z1fP2Sb 00b2ea18\n').replace('FF','fn_00b31fa8(b);').replace('(TT)','(b->m_48)').replace('TW',TW))
try2('00b2ea18',V)
