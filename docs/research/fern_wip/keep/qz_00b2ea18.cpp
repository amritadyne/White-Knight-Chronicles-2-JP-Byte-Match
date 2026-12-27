#include "wkc2.h"
struct Ls; struct Sb;
extern "C" { void fn_00b78b70(void*, void*); void fn_00b31fa8(Ls*); int fn_0105ad68(void*); void fn_00bcdc40(void*); extern void* g_01551ac4; }
struct Ls { u32 z[6]; void* m_24; };
struct Sb { Ls l; u32 z28; void* m_32; bool m_36; void* m_40; u32 m_44; u32 m_48, m_52; void* m_56; void r1() { if (m_32 && !m_36) fn_00bcdc40(m_32); } void r2() { if (m_32) { fn_0105ad68(m_32); if (!m_36) fn_00bcdc40(m_32); } } void r3() { if (m_56) fn_00b78b70(g_01551ac4, m_56); } void en() { m_36 = 0; m_32 = 0; m_44 = 0; m_48 = 0; } };
void f(Sb* b) { if (b->m_48 == 2) b->r2(); else if (b->m_48 > 2) b->r3(); else if (b->m_48 == 1) b->r1(); else { __asm__ volatile ("tw 31,1,1"); b->en(); return; } fn_00b31fa8(&b->l); b->en(); }
// as ._Z1fP2Sb 00b2ea18
