#include "wkc2.h"
struct V4 { u32 a, b; }; struct Nd { char z[16]; u32 m_16; V4* m_20; }; struct Tr { u32 z[4]; u32 m_16; u32 y[5]; u32 m_40; u32 al(u32 n) { if (!m_40) m_40 = m_16; u32 p = (m_40 + 7) & ~7; m_40 = p + n; return p; } };
void f(Tr* t, Nd* p, u32 n) { if (n == 0) return; p->m_16 = n; p->m_20 = (V4*)t->al(n * 8); for (u32 i = 0; i < n; i++) { p->m_20[i].a = 0; p->m_20[i].b = 0; } }
// as ._Z1fP2TrP2Ndj 00b6ba78
