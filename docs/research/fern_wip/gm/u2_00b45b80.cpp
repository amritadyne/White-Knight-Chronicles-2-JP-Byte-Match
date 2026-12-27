#include "wkc2.h"
union S8 { struct { u16 a, b; }; u32 v; }; struct Rs { char z[52]; S8 m_52; };
struct Cb { u32 m_0, m_4; u32* p; };
void f(Rs* d, Cb* c, S8* s) { if (d->m_52.v == s->v) return; d->m_52.v = s->v; u32 a = s->a | 512; u32 b = s->b; u32* q = c->p; q[0] = 0x80308; q[1] = a; q[2] = b; c->p = q + 3; }
// as ._Z1fP2RsP2CbP2S8 00b45b80
