#include "wkc2.h"
struct Hh { char z[20]; u16 m_20, m_22; int y[2]; }; struct En { u16 t, v; }; struct Rs { char z[16]; u32 m_16; char y[36]; u32 m_56; };
u32 f(Rs* p) { u32 r = 0; char* a = (char*)p + p->m_16; Hh* h = (Hh*)(a + p->m_56); char* w = (char*)(h + 1); w += h->m_22 * 16; En* e = (En*)w; u32 n = h->m_20; for (; n; n--, e++) { switch (e->t) { case 5: r |= 1; continue; case 7: r |= 2; continue; case 9: r |= 4; continue; case 11: r |= 8; continue; } } return r; }
// as ._Z1fP2Rs 00b5c5f8
