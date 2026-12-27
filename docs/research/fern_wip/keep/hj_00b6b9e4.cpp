#include "wkc2.h"
struct Nd { u32 m_0; char* m_4; u32 m_8, m_12; }; struct Tr { u32 z[4]; char* m_16; u32 m_20, m_24; u32 m_28; u32 m_32; Nd* m_36; char* m_40; char* al(u32 n) { if (!m_40) m_40 = m_16; char* p = (char*)(((u32)m_40 + 15) & ~15); m_40 = p + n; return p; } };
void f(Tr* t) { Nd* p = (Nd*)t->al(sizeof(Nd)); t->m_36 = p; p->m_0 = t->m_28; p->m_8 = t->m_32; p->m_4 = t->al(t->m_32 * 4 + 5); }
// as ._Z1fP2Tr 00b6b9e4
