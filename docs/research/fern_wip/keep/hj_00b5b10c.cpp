#include "wkc2.h"
struct E { u16 t; u32 a, b; }; struct Sr { char z[16]; char* m_16; char y[12]; char* m_32; u32 m_36; char x[8]; char* m_48; char w[12]; E e[8]; };
struct Ou { u32 m_0; u32 m_4; u32 m_8; u32 m_12; u16 h[1]; u32 a[1], b[1]; };
void f(Sr* s, Ou* o) { const E* e = &s->e[0]; o->m_12 = s->m_36; o->h[0] = e->t; o->m_8 = (u32)((u32)s + (u32)s->m_16 + (u32)s->m_32); o->a[0] = e->a; o->m_4 = (u32)((u32)s + (u32)s->m_16 + (u32)s->m_48); o->b[0] = e->b; o->m_0 = (u32)((u32)s + (u32)s->m_16); }
// as ._Z1fP2SrP2Ou 00b5b10c
