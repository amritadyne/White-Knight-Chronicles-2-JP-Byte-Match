// flags: -O2
#include "wkc2.h"
struct Cf { u32 m_0, m_4, z8[2], m_16, z20, m_24, m_28, m_32, m_36, m_40, z44, m_48, m_52; }; struct Oz { u32 m_0, m_4, m_8, m_12, m_16, m_20; };
static inline u32 al(u32 v, u32 a) { return (v + a - 1) & ~(a - 1); }
void f(const Cf* c, Oz* o) { unsigned long long h__ = (u32)c; o->m_0 = al(((const Cf*)(u32)h__)->m_48 * 256 * c->m_52 + c->m_0 * c->m_48 + (c->m_4 * al(c->m_0, 128) + al(c->m_4 * 12, 128) + 896), 128) + 30976; o->m_16 = al(al(c->m_40 * c->m_36, 128) + c->m_28, 128); o->m_8 = al(c->m_16 * c->m_24 + c->m_40 * c->m_32, 1 << 20); o->m_4 = 128; o->m_12 = 1 << 20; o->m_20 = 128;  }
// as ._Z1fPK2CfP2Oz 00b323c8
