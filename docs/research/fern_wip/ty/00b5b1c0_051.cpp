// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct E { u16 t; u32 a, b; }; struct Sr { char z[16]; u32 m_16; char y[12]; u32 m_32, m_36; char x[8]; u32 m_48; char w[12]; E e[8]; };
struct Ou { u32 m_0, m_4, m_8, m_12; u16 h[3]; u32 a[3], b[3]; };
void f(Sr* s, Ou* o) { u32 q = (u32)s + s->m_16; o->m_0 = q; o->m_4 = q + s->m_48; o->m_8 = q + s->m_32; o->m_12 = s->m_36; { const E* e = &s->e[0]; o->h[1] = e->t; o->a[1] = e->a; o->b[1] = e->b; } { const E* e = &s->e[1]; unsigned long long h__ = (u32)e; o->h[2] = e->t; o->a[2] = ((const E*)(u32)h__)->a; o->b[2] = e->b; } { const E* e = &s->e[2]; o->h[0] = e->t; o->a[0] = e->a; o->b[0] = e->b; } }
// as ._Z1fP2SrP2Ou 00b5b1c0
