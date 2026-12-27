#include "wkc2.h"
struct Ls; struct Sb;
extern "C" { void fn_00b78b70(void*, void*); void fn_00b31fa8(Sb*); int fn_0105ad68(void*); void fn_00bcdc40(void*); extern void* g_01551ac4; }
struct Ls { u32 z[6]; void* m_24; u32 z28; };
struct Sb  {  Ls l;  void* m_32; bool m_36; void* m_40; u32 m_44; u32 m_48, m_52; void* m_56; void r1()  { if (m_32 && !m_36) fn_00bcdc40(m_32); } void r2()  { if (m_32) { fn_0105ad68(m_32); if (!m_36) fn_00bcdc40(m_32); } } void r3()  { if (m_56) fn_00b78b70(g_01551ac4, m_56); } void en() { m_36 = 0; m_32 = 0; m_44 = 0; m_48 = 0; } void go(); };
static inline void en2(volatile Sb* q) { ((Sb*)q)->en(); }
void Sb::go() { if (m_48 == 2) r2(); else if (m_48 > 2) r3(); else if (m_48 == 1) r1(); else { __asm__ volatile ("tw 31,1,1"); en(); return; } fn_00b31fa8(this); en(); }
// as ._ZN2Sb2goEv 00b2ea18
