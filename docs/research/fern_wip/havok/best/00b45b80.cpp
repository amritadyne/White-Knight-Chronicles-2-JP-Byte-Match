#include "wkc2.h"
struct Cx { u32 *a, *b, *m_8; };
struct S8 { union { u32 m_0; struct { u16 a, b; }; u8 c[4]; }; }; struct Rs { char z[48]; u16 x; u16 m_50; u32 m_52, m_56; }; extern const u16 g_011be370_[]; struct Hf { u16 v[15]; u16 w[1]; };
void f(Rs* p, Cx* c, S8* s) { if (p->m_52 == s->m_0) return; p->m_52 = s->m_0; u32 a = s->a, b = s->b; u32* q = c->m_8; q[0] = 0x80308; q[1] = a | 512; q[2] = b; c->m_8 = q + 3; }
// as ._Z1fP2RsP2CxP2S8 00b45b80
