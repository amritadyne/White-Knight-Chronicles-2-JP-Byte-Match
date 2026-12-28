// flags: -O2
#include "wkc2.h"
struct Tx { char z[36]; volatile u32 m_36, m_40, m_44; char y[8]; volatile u32 m_56, m_60, m_64; };
static inline u32 mp(u32 v) { switch (v) { case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; default: return 1; } }
void f(Tx* t, u32 a, u32 b, u32 c) { u32 h__ = (u32)t; ((Tx*)h__)->m_36 = a; u32 x = t->m_36; t->m_44 = c; t->m_40 = b; u32 x1 = mp(x); const u32 y = t->m_40; t->m_56 = x1; u32 y1 = mp(y); u32 z = t->m_44; t->m_60 = y1; t->m_64 = mp(z); }
// as ._Z1fP2Txjjj 00b48040
