from rf1 import *
import sys
h='#include "wkc2.h"\n'
V=[]
for sw in ('switch (b->m_48) { case E1: if (b->m_32 && !b->m_36) fn_00bcdc40(b->m_32); fn_00b31fa8(b); break; case E2: if (b->m_32) { fn_0105ad68(b->m_32); if (!b->m_36) fn_00bcdc40(b->m_32); } fn_00b31fa8(b); break; default: TW break; case E3: if (b->m_56) fn_00b78b70(g_01551ac4, b->m_56); fn_00b31fa8(b); break; }',
 'switch (b->m_48) { default: TW break; case E1: if (b->m_32 && !b->m_36) fn_00bcdc40(b->m_32); fn_00b31fa8(b); break; case E2: if (b->m_32) { fn_0105ad68(b->m_32); if (!b->m_36) fn_00bcdc40(b->m_32); } fn_00b31fa8(b); break; case E3: if (b->m_56) fn_00b78b70(g_01551ac4, b->m_56); fn_00b31fa8(b); break; }',
 'if (b->m_48 == 2) { if (b->m_32) { fn_0105ad68(b->m_32); if (!b->m_36) fn_00bcdc40(b->m_32); } } else if (b->m_48 > 2) { if (b->m_56) fn_00b78b70(g_01551ac4, b->m_56); } else if (b->m_48 == 1) { if (b->m_32 && !b->m_36) fn_00bcdc40(b->m_32); } else { TW goto e; } fn_00b31fa8(b); e:'):
 for en in ('b->m_48 = E0; b->m_36 = 0; b->m_32 = 0; b->m_44 = 0;','b->m_36 = 0; b->m_48 = E0; b->m_32 = 0; b->m_44 = 0;','b->m_32 = 0; b->m_44 = 0; b->m_48 = E0; b->m_36 = 0;','b->m_44 = 0; b->m_32 = 0; b->m_36 = 0; b->m_48 = E0;'):
  for bt in ('u8','bool'):
   for p44 in ('u32','void*'):
    V.append(h+('extern "C" { void fn_00b78b70(void*, void*); void fn_00b31fa8(void*); int fn_0105ad68(void*); void fn_00bcdc40(void*); extern void* g_01551ac4; }\nenum Et { E0, E1, E2, E3 };\nstruct Sb { u32 z[8]; void* m_32; BT m_36; void* m_40; PT m_44; Et m_48; u32 m_52; void* m_56; };\nvoid f(Sb* b) { '+sw+' '+en+' }\n// as ._Z1fP2Sb 00b2ea18\n').replace('BT',bt).replace('PT',p44).replace('TW',TW))
try2('00b2ea18',V)
