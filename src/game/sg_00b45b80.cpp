#include "wkc2.h"
union S8_00b45b80 { struct { u16 a, b; }; u32 v; }; struct Rs_00b45b80 { char z[52]; S8_00b45b80 m_52; };
struct Cb_00b45b80 { u32 m_0, m_4; u32* p; };
void f_00b45b80(Rs_00b45b80* d, Cb_00b45b80* c, S8_00b45b80* s) { if (d->m_52.v == s->v) return; d->m_52.v = s->v; u32 a = s->a | 512; u32 b = s->b; u32* q = c->p; q[0] = 0x80308; q[1] = a; q[2] = b; c->p = q + 3; }
// as ._Z10f_00b45b80P11Rs_00b45b80P11Cb_00b45b80P11S8_00b45b80 00b45b80
