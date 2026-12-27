#include "wkc2.h"
struct Al { u32 m_0; u32 m_4, m_8, m_12, m_16; int m_20, m_24; };
static inline u32 g(Al* p, u32* o) { if (p->m_0 != 0xabcdbcba) { p->m_24 = 5; return false; } if (p->m_24) { p->m_24 = 0; return false; } if (p->m_8 >= p->m_12 && p->m_12 && o) { *o = p->m_12 - p->m_4; return true; } p->m_24 = 2; return false; }
u32 f(Al* p, u32* o) { return g(p, o); }
// as ._Z1fP2AlPj 00a419b0
