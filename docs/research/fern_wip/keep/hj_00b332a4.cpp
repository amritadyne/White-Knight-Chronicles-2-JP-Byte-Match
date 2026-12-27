#include "wkc2.h"
struct Q7 { u32 m[6]; Q7* m_24; }; struct Pl { u32 a; u32 m_4; u32 b; u32 m_12, m_16; char z[36]; Q7* m_56; u32 m_60; };
static inline Q7* al(Pl* p) { Q7* q = 0; if (p->m_16 - p->m_12 >= 28) { p->m_16 -= 28; q = (Q7*)(p->m_4 + p->m_16); } return q; }
void f(Pl* p, u32 a, u32 b, u32 c, u32 d, u32 e, u32 f) { Q7* q = al(p); q->m[5] = f; q->m[1] = b; p->m_56->m_24 = q; p->m_56 = q; p->m_60 += b; q->m[0] = a; q->m[2] = d; q->m[4] = e; q->m_24 = 0; q->m[3] = c; }
// as ._Z1fP2Pljjjjjj 00b332a4
