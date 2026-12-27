#include "wkc2.h"
struct Lh { char z[16]; u32 m_16; char y[20]; u32 m_40; };
u32 f(Lh* p, u32 n, u32 a) { if (!p->m_40) p->m_40 = p->m_16; u32 c = (p->m_40 + a - 1) & -a; p->m_40 = c + n; return c; }
// as ._Z1fP2Lhjj 00b6b5d0
