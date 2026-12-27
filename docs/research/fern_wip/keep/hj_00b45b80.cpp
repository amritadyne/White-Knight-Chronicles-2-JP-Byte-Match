#include "wkc2.h"
union S8 { int v; struct { u16 a, b; }; }; struct Rs { char z[52]; int m_52; };
struct Cb { u32 m_0, m_4; u32 p; };
void f(Rs* d, Cb* c, S8* s) { if (d->m_52 == *(int*)s) return; d->m_52 = *(int*)s; u32 a = s->a | 512; u32 b = s->b; u32* q = (u32*)c->p; c->p = (u32)(q + 3); q[0] = 0x80308; q[1] = a; q[2] = b; }
// as ._Z1fP2RsP2CbP2S8 00b45b80
