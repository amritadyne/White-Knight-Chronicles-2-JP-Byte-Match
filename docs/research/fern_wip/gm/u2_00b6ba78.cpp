#include "wkc2.h"
struct V4 { u32 a; char* b; }; struct Nd { char z[16]; u32 m_16; V4* m_20; }; struct Tr { u32 z[4]; char* m_16; u32 y[5]; char* m_40; char* al(u32 n) { if (!m_40) m_40 = m_16; char* p = (char*)(((u32)m_40 + 7) & ~7); m_40 = p + n; return p; } };
void f(Tr* t, Nd* p, u32 n) { if (n == 0) return; p->m_16 = n; V4* q = (V4*)t->al(n * 8); p->m_20 = q; for (u32 i = 0; i < n; i++) { p->m_20[i].b = 0; p->m_20[i].a = 0; } }
// as ._Z1fP2TrP2Ndj 00b6ba78
