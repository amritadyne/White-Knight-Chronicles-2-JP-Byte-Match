#include "wkc2.h"
struct Op { int (*f)(struct Sq*); }; struct Cm { int m_0, m_4, m_8, m_12; int z[12]; }; struct Sq { char z[26]; s16 m_26; char z1[24]; int (*m_52)(Sq*); int (*m_56)(Sq*); char z2[26]; u16 m_86, m_88; }; extern "C" int fn_00a843c4(int, Cm*);
void f(void* z, Sq* s, int b, int m) { int k = s->m_52(s); int v = s->m_52(s); int a = b; if (v == 0) m = 0; if (((s->m_88 >> a) & 1) && !m) return; Cm c; if ((s->m_86 >> b) & 1) { c.m_0 = 10; c.m_4 = a; fn_00a843c4(s->m_26, &c); } if (m) { c.m_0 = 5; c.m_4 = k | (b << 24); c.m_8 = k; c.m_12 = v * 32; } else { c.m_0 = 6; c.m_4 = k | (b << 24); c.m_8 = m; } fn_00a843c4(s->m_26, &c); }
// as ._Z1fPvP2Sqii 00a9851c
