#include "wkc2.h"
struct Nd { u32 m_0, m_4; int m_8; u32 m_12; char z[20]; u32 m_36; }; struct Tr { u32 z[2]; u32 m_8; u32 m_12; volatile u32 m_16; u32 m_20; u32* m_24; };
u32 f(Tr* t) { u32 n = t->m_8; t->m_12 = (u32)n; ((Nd*)n)->m_8 = 0; ((Nd*)t->m_12)->m_12 = 0; ((Nd*)t->m_12)->m_36 = 0; if (t->m_16) { ((Nd*)t->m_16)->m_8 = t->m_12; ((Nd*)t->m_12)->m_12 = t->m_16; } u32* q = &t->m_24[t->m_20]; if (*q) ((Nd*)(*q))->m_12 = t->m_12; t->m_16 = t->m_12; t->m_20++; *q = t->m_12; return n; }
// as ._Z1fP2Tr 00b6b934
