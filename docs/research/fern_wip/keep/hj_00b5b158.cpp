#include "wkc2.h"
struct E { u16 t; u32 a, b; }; struct Sr { char z[16]; u32 m_16; char y[12]; u32 m_32, m_36; char x[8]; u32 m_48; char w[12]; E e[8]; };
struct Ou { u32 m_0, m_4, m_8, m_12; u16 h[2]; u32 a[2], b[2]; };
void f(Sr* s, Ou* o) { u32 q = (u32)s + s->m_16; o->m_0 = q; o->m_4 = q + s->m_48; o->m_8 = q + s->m_32; o->m_12 = s->m_36; o->h[0] = s->e[0].t; o->a[0] = s->e[0].a; o->b[0] = s->e[0].b; o->h[1] = s->e[1].t; o->a[1] = s->e[1].a; o->b[1] = s->e[1].b; }
// as ._Z1fP2SrP2Ou 00b5b158
