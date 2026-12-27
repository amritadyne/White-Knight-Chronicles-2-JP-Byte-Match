#include "wkc2.h"
struct Al { u32 m_0; u32 m_4, m_8, m_12, m_16; int m_20, m_24; };
struct Bb { u32 b : 1; };
static inline u32 g(Al& p, u32 a, u32 b, u32 c) { u32 r = 0; if (&p) { p.m_24 = 0; p.m_0 = 0xabcdbcba; p.m_12 = a; p.m_8 = b; p.m_16 = c; p.m_4 = a; p.m_20 = 0; if (!a || !b) p.m_24 = 2; else { r = 1; if (a >= b) { p.m_24 = 2; r = 0; } } } return r & 1; }
u32 f(Al& p, u32 a, u32 b, u32 c) { return g(p, a, b, c); }
// as ._Z1fR2Aljjj 00a41a38
