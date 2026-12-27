#include "wkc2.h"
struct Cf { u32 m_0, m_4, z8[2], m_16, z20, m_24, m_28, m_32, m_36, m_40, z44, m_48, m_52; }; struct Oz { u32 m_0, m_4, m_8, m_12, m_16, m_20; };
static inline u32 al(u32 v, u32 a) { return (v + a - 1) & ~(a - 1); }
static inline void am(u32& v, u32 a) { v = (v + a - 1) & ~(a - 1); }
struct Sz { u32 n, a; }; struct Bz { u32 v; Bz() : v(0) {} void ad(u32 s, u32 a) { v = al(v, a) + s; } };
void f(const Cf* c, Oz* o) { u32 v8 = al(c->m_40 * c->m_32 + c->m_16 * c->m_24, 1 << 20); u32 v0 = al(c->m_0, 128) * c->m_4 + al(c->m_4 * 12, 128); v0 = v0 + 896 + (c->m_48 * 256 * c->m_52 + c->m_48 * c->m_0); v0 = al(v0, 128) + 30976; u32 v16 = al(al(c->m_40 * c->m_36, 128) + c->m_28, 128); o->m_20 = 128; o->m_4 = 128; o->m_8 = v8; o->m_16 = v16; o->m_12 = 1 << 20; o->m_0 = v0; }
// as ._Z1fPK2CfP2Oz 00b323c8
