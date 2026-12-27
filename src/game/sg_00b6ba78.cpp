#include "wkc2.h"
struct V4_00b6ba78 { u32 a; char* b; }; struct Nd_00b6ba78 { char z[16]; u32 m_16; V4_00b6ba78* m_20; }; struct Tr_00b6ba78 { u32 z[4]; char* m_16; u32 y[5]; char* m_40; char* al(u32 n) { if (!m_40) m_40 = m_16; char* p = (char*)(((u32)m_40 + 7) & ~7); m_40 = p + n; return p; } };
void f_00b6ba78(Tr_00b6ba78* t, Nd_00b6ba78* p, u32 n) { if (n == 0) return; p->m_16 = n; V4_00b6ba78* q = (V4_00b6ba78*)t->al(n * 8); p->m_20 = q; for (u32 i = 0; i < n; i++) { p->m_20[i].b = 0; p->m_20[i].a = 0; } }
// as ._Z10f_00b6ba78P11Tr_00b6ba78P11Nd_00b6ba78j 00b6ba78
