#include "wkc2.h"
struct Vb { int m_0; u32 m_4; u32 m_8; u16 m_12, m_14, m_16, m_18, m_20; char m_24[4]; }; extern "C" void* fn_00bc80a0(void*, int, u32);
void f(Vb* p, int k, u32 n, u32 f) { if (!(n <= 8)) __asm__ volatile ("tw 31,1,1"); p->m_0 = k; p->m_4 = f; p->m_8 = n; p->m_12 = 0; p->m_16 = 0; p->m_18 = 0; p->m_20 = 0; switch (k) { case 1: p->m_12 = 12; p->m_14 = 1; break; case 3: p->m_12 = 20; p->m_14 = 2; p->m_16 = 0; p->m_18 = 12; break; case 7: p->m_12 = 36; p->m_14 = 3; p->m_16 = 0; p->m_18 = 12; p->m_20 = 20; break; } fn_00bc80a0(p->m_24, 0, p->m_12 * p->m_8); }
// as ._Z1fP2Vbijj 00b007cc
